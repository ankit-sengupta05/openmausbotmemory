#!/usr/bin/env python3
r"""
Sonic Contact-Sheet Audio Cue Spotting & Storyboard Gate Enforcer
=================================================================
Enforces Ankit Sengupta's standing directive & C:\AI Video Editor\Refferences\sa1.jpg standard:
1. ZERO FRAME-BY-FRAME INGESTION: Never extracts individual JPG/PNG frames.
   Visual inspection uses a single dual-aspect timestamped contact sheet generated via
   generate_contact_sheet.py. Every tile fits the complete source image without cropping
   or stretching, has a legible top-left M:SS, and remains flush with no tile gutters:
   - Landscape (16:9): 6x6 (36 tiles @ 320x180 px = 1920x1080 px, exact sa1.jpg match)
   - Portrait  (9:16): 6x4 (24 tiles @ 180x320 px = 1080x1280 px for <= 65s)
                       or 9x4 (36 tiles @ 180x320 px = 1620x1280 px for > 65s)
2. AUDIO-STREAM DSP SPOTTING: Inspects audio via ffprobe + ffmpeg silencedetect + ebur128
   (zero per-frame video extraction).
3. PRE-EXECUTION STORYBOARD APPROVAL GATE: Aligns POP_SWOOSH (-4f lead), GLASS_TAP,
   CASH_REGISTER (max 1), DEEP_SUB_BOOM, -14.0 to -16.0 LUFS dialogue, and -18dB to -22dB
   bed ducking to storyboard M:SS tiles, renders the storyboard contact sheet, and blocks
   full mastering/SFX execution until storyboard_approved=True.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PIL import Image

SONIC_WORKSPACE = Path(
    r"C:\Users\Lenovo\.openmausbot\workspaces\327ea223-d665-4b04-b915-9e2defb270e9"
)
APEX_GENERATOR = Path(
    r"C:\Users\Lenovo\.openmausbot\workspaces\63f3f433-7165-48a6-b897-0b10670f14ae\scripts\generate_contact_sheet.py"
)
BENCHMARK_IMAGE = Path(r"C:\AI Video Editor\Refferences\sa1.jpg")

FRAME_DUMP_PATTERN = re.compile(r"^(frame|img|thumb|shot)[_-]?\d+\.(png|jpe?g|webp|bmp)$", re.I)

CUE_DEFAULTS = {
    "POP_SWOOSH": {"lead_frames": -4, "gain_db": -17.0, "ducking_db": -21.0},
    "GLASS_TAP": {"lead_frames": 0, "gain_db": -16.0, "ducking_db": -20.0},
    "CASH_REGISTER": {"lead_frames": 0, "gain_db": -16.0, "ducking_db": -19.0, "max_per_edit": 1},
    "DEEP_SUB_BOOM": {"lead_frames": 0, "gain_db": -16.0, "ducking_db": -21.0},
    "TACTILE_CLICK": {"lead_frames": 0, "gain_db": -16.0, "ducking_db": -21.0},
    "PAPER_GLIDE": {"lead_frames": -4, "gain_db": -18.0, "ducking_db": -21.0},
    "SUBTLE_WHOOSH": {"lead_frames": -4, "gain_db": -17.5, "ducking_db": -21.0},
    "TACTILE_TOGGLE": {"lead_frames": 0, "gain_db": -16.5, "ducking_db": -21.0},
    "SUBTLE_AIR_POP": {"lead_frames": -4, "gain_db": -17.0, "ducking_db": -21.0},
    "SILENCE_POCKET": {"lead_frames": 0, "gain_db": -60.0, "ducking_db": -60.0},
}


def run_cmd(cmd: List[str]) -> subprocess.CompletedProcess:
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        raise RuntimeError(
            f"Command failed ({proc.returncode}): {' '.join(cmd)}\nSTDERR:\n{proc.stderr}"
        )
    return proc


def check_no_frame_dumps(directory: Path) -> List[str]:
    violations: List[str] = []
    if not directory.exists():
        return violations
    for item in directory.iterdir():
        if item.is_file() and FRAME_DUMP_PATTERN.match(item.name):
            violations.append(str(item))
    return violations


def format_mss(seconds: float) -> str:
    sec_int = max(0, int(round(seconds)))
    return f"{sec_int // 60}:{sec_int % 60:02d}"


def parse_mss(label: str) -> float:
    parts = label.strip().split(":")
    if len(parts) == 2:
        return int(parts[0]) * 60.0 + float(parts[1])
    if len(parts) == 3:
        return int(parts[0]) * 3600.0 + int(parts[1]) * 60.0 + float(parts[2])
    return float(label)


def expected_sheet_geometry(aspect: str, duration_sec: float) -> Dict[str, Any]:
    if aspect == "16:9":
        return {"aspect": "16:9", "cols": 6, "rows": 6, "tile_w": 320, "tile_h": 180, "width": 1920, "height": 1080}
    if aspect == "9:16":
        cols = 9 if duration_sec > 65.0 else 6
        rows = 4
        return {"aspect": "9:16", "cols": cols, "rows": rows, "tile_w": 180, "tile_h": 320, "width": cols * 180, "height": rows * 320}
    raise ValueError(f"Unsupported aspect: {aspect}")


def probe_media(video_path: Path) -> Dict[str, Any]:
    proc = run_cmd([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", str(video_path)
    ])
    data = json.loads(proc.stdout)
    streams = data.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not v_stream:
        raise RuntimeError(f"No video stream found in {video_path}")

    width = int(v_stream.get("width", 1080))
    height = int(v_stream.get("height", 1920))
    r_fps = v_stream.get("r_frame_rate", "30/1")
    num, den = r_fps.split("/")
    fps = float(num) / float(den) if float(den) != 0 else 30.0
    duration = float(data.get("format", {}).get("duration") or v_stream.get("duration") or 0.0)
    aspect = "16:9" if width >= height else "9:16"

    return {
        "width": width,
        "height": height,
        "aspect": aspect,
        "fps": round(fps, 3),
        "duration_sec": round(duration, 3),
        "has_audio": a_stream is not None,
        "sample_rate_hz": int(a_stream["sample_rate"]) if a_stream and a_stream.get("sample_rate") else None,
    }


def analyze_audio_stream(video_path: Path, has_audio: bool) -> Dict[str, Any]:
    if not has_audio:
        return {"has_audio": False, "silences": [], "integrated_lufs": None, "true_peak_dbfs": None}

    proc = subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-i", str(video_path),
            "-vn", "-af", "silencedetect=noise=-45dB:d=0.15,ebur128=peak=true",
            "-f", "null", "-"
        ],
        capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    stderr = proc.stderr

    silences: List[Dict[str, float]] = []
    cur_start: Optional[float] = None
    for line in stderr.splitlines():
        m_start = re.search(r"silence_start:\s*([0-9.]+)", line)
        m_end = re.search(r"silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)", line)
        if m_start:
            cur_start = float(m_start.group(1))
        elif m_end and cur_start is not None:
            silences.append({
                "start_sec": round(cur_start, 3),
                "end_sec": round(float(m_end.group(1)), 3),
                "duration_sec": round(float(m_end.group(2)), 3),
            })
            cur_start = None

    lufs_match = re.findall(r"I:\s*(-?[0-9.]+)\s*LUFS", stderr)
    tp_match = re.findall(r"Peak:\s*(-?[0-9.]+)\s*dBFS", stderr)
    return {
        "has_audio": True,
        "silences": silences,
        "integrated_lufs": float(lufs_match[-1]) if lufs_match else None,
        "true_peak_dbfs": float(tp_match[-1]) if tp_match else None,
        "frame_000_dead_air_detected": any(s["start_sec"] <= 0.02 for s in silences),
    }


def compute_cue_time_sec(tile_sec: float, lead_frames: int, fps: float) -> float:
    return max(0.0, round(tile_sec + (lead_frames / max(1.0, fps)), 4))


def cmd_spot(args: argparse.Namespace) -> int:
    video_path = Path(args.input).resolve()
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    # Guardrail: fail if stray frame-by-frame dumps already exist in out_dir
    frame_dumps = check_no_frame_dumps(out_dir)
    if frame_dumps:
        raise RuntimeError(f"Frame-by-frame artifacts prohibited in {out_dir}: {frame_dumps}")

    if not APEX_GENERATOR.exists():
        raise FileNotFoundError(f"Shared contact sheet generator missing: {APEX_GENERATOR}")

    media = probe_media(video_path)
    audio_info = analyze_audio_stream(video_path, media["has_audio"])
    geom = expected_sheet_geometry(media["aspect"], media["duration_sec"])

    # 1. Generate single video ingestion contact sheet (zero frame-by-frame extraction)
    ingest_sheet_path = out_dir / f"{video_path.stem}_ingest_contact_sheet.jpg"
    ingest_proc = run_cmd([
        sys.executable, str(APEX_GENERATOR), "ingest",
        "--input", str(video_path),
        "--output", str(ingest_sheet_path),
        "--aspect", media["aspect"],
    ])
    ingest_meta = json.loads(ingest_proc.stdout)
    if ingest_meta.get("tile_fit_policy") != "preserve-full-image-no-crop-no-stretch":
        raise RuntimeError("Contact-sheet generator did not confirm full-image fit without crop/stretch.")
    if ingest_meta.get("timestamps_every_sampled_tile") is not True:
        raise RuntimeError("Contact-sheet generator did not confirm a timestamp for every sampled tile.")

    with Image.open(ingest_sheet_path) as im:
        w, h = im.size
        if (w, h) != (geom["width"], geom["height"]):
            raise RuntimeError(
                f"Contact sheet geometry mismatch: got {w}x{h}, expected {geom['width']}x{geom['height']}"
            )

    # 2. Build or align audio storyboard beats
    if args.storyboard:
        sb = json.loads(Path(args.storyboard).read_text(encoding="utf-8-sig"))
        beats = sb.get("beats", [])
    else:
        dur = max(4.0, media["duration_sec"])
        sample_times = [0.0, min(3.0, dur * 0.25), min(6.0, dur * 0.50), min(10.0, dur * 0.75)]
        default_cues = ["DEEP_SUB_BOOM", "POP_SWOOSH", "GLASS_TAP", "CASH_REGISTER"]
        titles = ["FRAME-1 STINGER", "HOOK METRIC POP", "UI CALLOUT TILT", "ROI PROOF BEAT"]
        beats = []
        for idx, t in enumerate(sample_times):
            cid = default_cues[idx]
            cfg = CUE_DEFAULTS[cid]
            beats.append({
                "time": format_mss(t),
                "tile_sec": round(t, 3),
                "title": titles[idx],
                "visual": f"Spotted via {media['aspect']} contact sheet tile {format_mss(t)}",
                "caption": f"Beat {idx + 1}",
                "sfx": f"{cid} ({cfg['lead_frames']}f, {cfg['gain_db']}dB)" if cfg["lead_frames"] else f"{cid} ({cfg['gain_db']}dB)",
                "sfx_cue_id": cid,
                "lead_frames": cfg["lead_frames"],
                "cue_gain_db": cfg["gain_db"],
                "ducking_db": cfg["ducking_db"],
            })

    fps = media["fps"]
    aligned_cues = []
    for beat in beats:
        tile_sec = float(beat.get("tile_sec", parse_mss(str(beat.get("time", "0:00")))))
        cid = beat.get("sfx_cue_id", "POP_SWOOSH")
        lead_frames = int(beat.get("lead_frames", CUE_DEFAULTS.get(cid, {}).get("lead_frames", 0)))
        cue_sec = compute_cue_time_sec(tile_sec, lead_frames, fps)
        beat["tile_sec"] = tile_sec
        beat["lead_frames"] = lead_frames
        beat["sfx_trigger_sec"] = cue_sec
        aligned_cues.append({
            "tile_time": beat.get("time", format_mss(tile_sec)),
            "tile_sec": tile_sec,
            "sfx_cue_id": cid,
            "lead_frames": lead_frames,
            "sfx_trigger_sec": cue_sec,
            "cue_gain_db": beat.get("cue_gain_db", CUE_DEFAULTS.get(cid, {}).get("gain_db", -17.0)),
            "ducking_db": beat.get("ducking_db", -21.0),
        })

    storyboard_obj = {
        "schema_version": "2.5.0",
        "project": f"Sonic Storyboard — {video_path.stem}",
        "aspect": media["aspect"],
        "cols": geom["cols"],
        "rows": geom["rows"] if args.storyboard else max(1, (len(beats) + geom["cols"] - 1) // geom["cols"]),
        "fps": fps,
        "source_video": str(video_path),
        "ingest_contact_sheet": str(ingest_sheet_path),
        "benchmark_reference": str(BENCHMARK_IMAGE),
        "approval_gate": {
            "storyboard_approved": False,
            "confirmed_by": None,
            "confirmed_at": None,
            "blocking_rule": "Wait for Ankit Sengupta confirmation of storyboard_contact_sheet before full audio mix/SFX rendering."
        },
        "audio_master_targets": {
            "preset": "original_audio_dominance",
            "dialogue_lufs_target": -14.0,
            "dialogue_lufs_gate": [-16.0, -14.0],
            "true_peak_ceiling_dbfs": -1.0,
            "bed_ducking_db_range": [-22.0, -18.0],
            "bed_ducking_nominal_db": -21.0,
            "zero_frame_000_dead_air": True
        },
        "audio_telemetry": audio_info,
        "beats": beats,
        "cue_sheet": aligned_cues,
    }

    sb_json_path = out_dir / f"{video_path.stem}_audio_storyboard.json"
    sb_json_path.write_text(json.dumps(storyboard_obj, indent=2) + "\n", encoding="utf-8")

    # 3. Render pre-execution storyboard contact sheet for owner approval
    sb_sheet_path = out_dir / f"{video_path.stem}_audio_storyboard_sheet.jpg"
    sb_proc = run_cmd([
        sys.executable, str(APEX_GENERATOR), "storyboard",
        "--spec", str(sb_json_path),
        "--output", str(sb_sheet_path),
    ])
    sb_meta = json.loads(sb_proc.stdout)
    if sb_meta.get("tile_fit_policy") != "preserve-full-image-no-crop-no-stretch":
        raise RuntimeError("Storyboard generator did not confirm full-image fit without crop/stretch.")
    if sb_meta.get("timestamps_every_sampled_tile") is not True:
        raise RuntimeError("Storyboard generator did not confirm a timestamp for every sampled tile.")

    # Confirm zero frame-by-frame dumps were created
    post_dumps = check_no_frame_dumps(out_dir)
    if post_dumps:
        raise RuntimeError(f"Frame-by-frame artifacts detected after spot: {post_dumps}")

    result = {
        "status": "AWAITING_STORYBOARD_APPROVAL",
        "frame_by_frame_ingestion_used": False,
        "media": media,
        "ingest_contact_sheet": ingest_meta,
        "storyboard_contact_sheet": sb_meta,
        "storyboard_json": str(sb_json_path),
        "storyboard_approved": False,
        "cues_spotted": len(aligned_cues),
    }
    print(json.dumps(result, indent=2))
    return 0


def cmd_gate_check(args: argparse.Namespace) -> int:
    sb_path = Path(args.storyboard).resolve()
    sb = json.loads(sb_path.read_text(encoding="utf-8-sig"))

    errors: List[str] = []
    gate = sb.get("approval_gate", {})
    if gate.get("storyboard_approved") is not True:
        errors.append("PRE-EXECUTION GATE BLOCKED: approval_gate.storyboard_approved is not true. Wait for Ankit Sengupta storyboard contact-sheet confirmation.")

    targets = sb.get("audio_master_targets", {})
    dialog_lufs = float(targets.get("dialogue_lufs_target", -14.0))
    if not (-16.0 <= dialog_lufs <= -14.0):
        errors.append(f"Dialogue LUFS target {dialog_lufs} outside [-16.0, -14.0].")

    duck_nom = float(targets.get("bed_ducking_nominal_db", -21.0))
    if not (-22.0 <= duck_nom <= -18.0):
        errors.append(f"Bed ducking {duck_nom} dB outside [-22.0, -18.0] dB.")

    cash_count = 0
    for idx, beat in enumerate(sb.get("beats", [])):
        cid = beat.get("sfx_cue_id")
        if cid == "POP_SWOOSH" and int(beat.get("lead_frames", 0)) != -4:
            errors.append(f"Beat {idx} POP_SWOOSH must use -4f lead (got {beat.get('lead_frames')}).")
        if cid == "CASH_REGISTER":
            cash_count += 1
        d_db = beat.get("ducking_db")
        if cid != "SILENCE_POCKET" and d_db is not None and not (-22.0 <= float(d_db) <= -18.0):
            errors.append(f"Beat {idx} ducking_db {d_db} outside [-22.0, -18.0] dB.")

    if cash_count > 1:
        errors.append(f"CASH_REGISTER used {cash_count} times (max 1 per edit).")

    dumps = check_no_frame_dumps(sb_path.parent)
    if dumps:
        errors.append(f"Prohibited frame-by-frame dumps detected: {dumps}")

    report = {
        "gate_passed": len(errors) == 0,
        "storyboard": str(sb_path),
        "storyboard_approved": gate.get("storyboard_approved") is True,
        "errors": errors,
    }
    print(json.dumps(report, indent=2))
    return 0 if not errors else 1


def cmd_verify_workspace(args: argparse.Namespace) -> int:
    ws = Path(args.workspace).resolve()
    required_files = [
        ws / "SONIC_AUDIO_CONTACT_SHEET_AND_STORYBOARD_SOP.md",
        ws / "sfx-playbook.md",
        ws / "audio-mastering-template.json",
        ws / "audio_radar_index.json",
        ws / "scripts" / "spot_audio_from_contact_sheet.py",
        ws / "scripts" / "audio_cue_storyboard_template.json",
    ]
    missing = [str(p) for p in required_files if not p.exists()]
    tpl = json.loads((ws / "audio-mastering-template.json").read_text(encoding="utf-8-sig"))
    radar = json.loads((ws / "audio_radar_index.json").read_text(encoding="utf-8-sig"))
    sb_tpl = json.loads((ws / "scripts" / "audio_cue_storyboard_template.json").read_text(encoding="utf-8-sig"))
    playbook_txt = (ws / "sfx-playbook.md").read_text(encoding="utf-8")
    sop_txt = (ws / "SONIC_AUDIO_CONTACT_SHEET_AND_STORYBOARD_SOP.md").read_text(encoding="utf-8")
    department_generator = Path(APEX_GENERATOR)
    generator_txt = department_generator.read_text(encoding="utf-8") if department_generator.exists() else ""
    contact_policy = sb_tpl.get("contact_sheet_policy", {})

    checks = {
        "all_required_files_exist": len(missing) == 0,
        "missing_files": missing,
        "apex_generator_exists": APEX_GENERATOR.exists(),
        "sa1_benchmark_exists": BENCHMARK_IMAGE.exists(),
        "template_bans_frame_by_frame": tpl.get("visual_cue_spotting_policy", {}).get("frame_by_frame_ingestion_banned") is True,
        "template_has_16_9_and_9_16": (
            "16:9" in tpl.get("visual_cue_spotting_policy", {}).get("aspect_grids", {})
            and "9:16_standard_le_65s" in tpl.get("visual_cue_spotting_policy", {}).get("aspect_grids", {})
            and "9:16_extended_gt_65s" in tpl.get("visual_cue_spotting_policy", {}).get("aspect_grids", {})
        ),
        "template_enforces_storyboard_gate": tpl.get("pre_execution_storyboard_gate", {}).get("mandatory") is True,
        "template_has_all_required_cues": all(
            k in tpl["tactile_audio_matrix"]["tactile_foley_bus"]["cues"]
            for k in ["POP_SWOOSH", "GLASS_TAP", "CASH_REGISTER", "DEEP_SUB_BOOM"]
        ),
        "radar_enforces_contact_sheet_gate": radar.get("compliance", {}).get("zero_frame_by_frame_ingestion") is True,
        "storyboard_template_defaults_unapproved": sb_tpl.get("approval_gate", {}).get("storyboard_approved") is False,
        "storyboard_template_requires_no_crop_or_stretch": contact_policy.get("fit") == "preserve full frame or still; no crop and no stretch",
        "storyboard_template_covers_both_aspects": contact_policy.get("supported_aspects") == ["16:9", "9:16"],
        "department_generator_uses_full_image_fit": "def resize_fit(" in generator_txt and "def resize_cover(" not in generator_txt,
        "department_generator_stamps_each_sampled_tile": "Keep the timestamp on every sampled tile" in generator_txt,
        "department_generator_reports_fit_policy": '"tile_fit_policy": "preserve-full-image-no-crop-no-stretch"' in generator_txt,
        "playbook_and_sop_cover_both_aspects_and_gate": (
            "1920x1080" in playbook_txt and "1080x1280" in playbook_txt and "1620x1280" in playbook_txt
            and "POP_SWOOSH" in playbook_txt and "GLASS_TAP" in playbook_txt
            and "never crop or stretch" in playbook_txt
            and "CASH_REGISTER" in playbook_txt and "DEEP_SUB_BOOM" in playbook_txt
            and "1920 x 1080" in sop_txt and "1080 x 1280" in sop_txt and "1620 x 1280" in sop_txt
        ),
    }
    passed = all(v is True for k, v in checks.items() if k != "missing_files")
    print(json.dumps({"status": "PASS" if passed else "FAIL", "checks": checks}, indent=2))
    return 0 if passed else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sonic Dual-Aspect Contact-Sheet Audio Cue Spotting & Storyboard Gate CLI"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_spot = sub.add_parser("spot", help="Spot audio cues from single contact sheet + FFmpeg audio telemetry")
    p_spot.add_argument("--input", required=True, help="Source MP4/MOV video")
    p_spot.add_argument("--out-dir", required=True, help="Output directory for contact sheet & storyboard JSON")
    p_spot.add_argument("--storyboard", default=None, help="Optional existing storyboard JSON to align")

    p_gate = sub.add_parser("gate-check", help="Enforce Ankit storyboard confirmation before full audio mix")
    p_gate.add_argument("--storyboard", required=True, help="Path to *_audio_storyboard.json")

    p_ver = sub.add_parser("verify-workspace", help="Audit Sonic workspace files for compliance")
    p_ver.add_argument("--workspace", default=str(SONIC_WORKSPACE), help="Sonic workspace path")

    args = parser.parse_args()
    if args.command == "spot":
        return cmd_spot(args)
    if args.command == "gate-check":
        return cmd_gate_check(args)
    return cmd_verify_workspace(args)


if __name__ == "__main__":
    raise SystemExit(main())

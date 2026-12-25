#!/usr/bin/env python3
r"""
Cyclops Kinetic Code & Animation — Contact-Sheet Ingestion & Storyboard Gate CLI

Implements Ankit Sengupta's standing directive matching C:\AI Video Editor\Refferences\sa1.jpg:
1. Visual Ingestion (`ingest`): Never review video frame-by-frame. Sample selected timestamps
   and produce resized edge-to-edge timestamped contact sheets in both target aspect ratios.
2. Pre-Execution Storyboard (`storyboard`): Compile static beat/keyframe artwork into complete
   16:9 and 9:16 grids before any full animation, compositing, editing, or video rendering.

Presets matching sa1.jpg:
- Landscape (16:9): 320x180 tiles, 6 columns x up to 6 rows (max 36 tiles -> 1920x1080)
- Portrait  (9:16): 216x384 tiles, 6 columns x up to 4 rows (max 24 tiles -> 1296x1536)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PIL import Image, ImageDraw, ImageFont


LANDSCAPE_PRESET = {
    "name": "16:9",
    "tile_w": 320,
    "tile_h": 180,
    "cols": 6,
    "max_rows": 6,
    "max_tiles_per_sheet": 36,
}

PORTRAIT_PRESET = {
    "name": "9:16",
    "tile_w": 216,
    "tile_h": 384,
    "cols": 6,
    "max_rows": 4,
    "max_tiles_per_sheet": 24,
}


def load_font(size: int = 13) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def format_timestamp(seconds: float) -> str:
    seconds = max(0.0, float(seconds))
    total_s = int(round(seconds))
    mins = total_s // 60
    secs = total_s % 60
    return f"{mins}:{secs:02d}"


def probe_video(video_path: Path) -> Tuple[int, int, float]:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=width,height:format=duration",
        "-of",
        "json",
        str(video_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    data = json.loads(res.stdout)
    streams = data.get("streams") or []
    if not streams:
        raise RuntimeError(f"No video stream found in {video_path}")
    w = int(streams[0]["width"])
    h = int(streams[0]["height"])
    dur_raw = data.get("format", {}).get("duration") or streams[0].get("duration") or 0
    dur = float(dur_raw)
    return w, h, dur


def fit_tile(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    img.load()
    if img.mode != "RGB":
        if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
            bg = Image.new("RGB", img.size, (9, 11, 14))
            rgba = img.convert("RGBA")
            bg.paste(rgba, mask=rgba.split()[3])
            img = bg
        else:
            img = img.convert("RGB")
    src_w, src_h = img.size
    if src_w == target_w and src_h == target_h:
        return img.copy()
    scale = min(target_w / src_w, target_h / src_h)
    new_w = max(1, int(round(src_w * scale)))
    new_h = max(1, int(round(src_h * scale)))
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    if new_w == target_w and new_h == target_h:
        return resized
    canvas = Image.new("RGB", (target_w, target_h), (0, 0, 0))
    offset_x = (target_w - new_w) // 2
    offset_y = (target_h - new_h) // 2
    canvas.paste(resized, (offset_x, offset_y))
    return canvas


def draw_timestamp_badge(
    tile: Image.Image,
    label: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    sub_label: Optional[str] = None,
) -> Image.Image:
    out = tile.convert("RGBA")
    overlay = Image.new("RGBA", out.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    pad_x = 4
    pad_y = 2
    x0, y0 = 3, 2
    bbox = draw.textbbox((0, 0), label, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]

    draw.rectangle(
        [x0 - 2, y0 - 1, x0 + tw + pad_x, y0 + th + pad_y + 2],
        fill=(0, 0, 0, 175),
    )
    draw.text((x0 + 1, y0), label, font=font, fill=(255, 255, 0, 255))

    if sub_label:
        sub_bbox = draw.textbbox((0, 0), sub_label, font=font)
        stw = sub_bbox[2] - sub_bbox[0]
        sth = sub_bbox[3] - sub_bbox[1]
        sx = out.width - stw - 6
        sy = 2
        draw.rectangle(
            [sx - 3, sy - 1, sx + stw + 3, sy + sth + 3],
            fill=(0, 0, 0, 165),
        )
        draw.text((sx, sy), sub_label, font=font, fill=(0, 240, 255, 245))

    return Image.alpha_composite(out, overlay).convert("RGB")


def pack_contact_sheets(
    items: List[Tuple[Path, str, Optional[str]]],
    output_path: Path,
    preset: Dict[str, Any],
    cols_override: Optional[int] = None,
    quality: int = 90,
) -> List[Path]:
    if not items:
        raise ValueError("No frames supplied to pack_contact_sheets.")

    tile_w = preset["tile_w"]
    tile_h = preset["tile_h"]
    cols = cols_override or preset["cols"]
    max_rows = preset["max_rows"]
    max_per_sheet = cols * max_rows

    font_size = 16
    font = load_font(font_size)

    chunks = [items[i : i + max_per_sheet] for i in range(0, len(items), max_per_sheet)]
    written: List[Path] = []

    output_path.parent.mkdir(parents=True, exist_ok=True)

    for idx, chunk in enumerate(chunks, start=1):
        actual_cols = min(cols, len(chunk)) if len(chunks) == 1 and len(chunk) < cols else cols
        rows = math.ceil(len(chunk) / actual_cols)
        sheet_w = actual_cols * tile_w
        sheet_h = rows * tile_h
        sheet = Image.new("RGB", (sheet_w, sheet_h), (0, 0, 0))

        for pos, (img_path, ts_label, beat_label) in enumerate(chunk):
            r = pos // actual_cols
            c = pos % actual_cols
            with Image.open(img_path) as im:
                tile = fit_tile(im, tile_w, tile_h)
            tile = draw_timestamp_badge(tile, ts_label, font, beat_label)
            sheet.paste(tile, (c * tile_w, r * tile_h))

        if len(chunks) == 1:
            out_file = output_path
        else:
            out_file = output_path.with_name(f"{output_path.stem}_sheet_{idx:02d}{output_path.suffix}")

        sheet.save(out_file, format="JPEG", quality=quality, optimize=True)
        written.append(out_file)

    return written


def extract_video_frames(
    video_path: Path,
    timestamps: List[float],
    temp_dir: Path,
) -> List[Path]:
    paths: List[Path] = []
    for i, t in enumerate(timestamps):
        out_png = temp_dir / f"tile_{i:04d}.png"
        cmd = [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-ss",
            f"{max(0.0, t):.3f}",
            "-i",
            str(video_path),
            "-frames:v",
            "1",
            "-vf",
            "scale=640:640:force_original_aspect_ratio=decrease",
            str(out_png),
        ]
        subprocess.run(cmd, check=True)
        if not out_png.exists():
            fallback_t = max(0.0, t - 0.1)
            cmd[5] = f"{fallback_t:.3f}"
            subprocess.run(cmd, check=True)
        paths.append(out_png)
    return paths


def pack_both_contact_sheets(
    items: List[Tuple[Path, str, Optional[str]]], output_path: Path, quality: int = 90
) -> Dict[str, List[Path]]:
    """Write the same complete sequence in both target aspect ratios, preserving source ratio."""
    outputs: Dict[str, List[Path]] = {}
    for aspect_key, preset, suffix in (
        ("16:9", LANDSCAPE_PRESET, "16x9"),
        ("9:16", PORTRAIT_PRESET, "9x16"),
    ):
        aspect_path = output_path.with_name(f"{output_path.stem}_{suffix}{output_path.suffix}")
        outputs[aspect_key] = pack_contact_sheets(items, aspect_path, preset, quality=quality)
    return outputs


def sha256_files(paths: List[Path]) -> Dict[str, str]:
    return {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}


def parse_beats(beats_str: str, fps: float = 60.0) -> List[Tuple[float, Optional[str]]]:
    p = Path(beats_str)
    if p.exists() and p.is_file():
        data = json.loads(p.read_text(encoding="utf-8"))
        out: List[Tuple[float, Optional[str]]] = []
        for entry in data:
            if isinstance(entry, dict):
                if "t" in entry:
                    t = float(entry["t"])
                elif "timestamp_sec" in entry:
                    t = float(entry["timestamp_sec"])
                elif "frame" in entry:
                    t = float(entry["frame"]) / fps
                else:
                    raise ValueError(f"Unsupported beat JSON entry: {entry}")
                out.append((t, entry.get("label")))
            else:
                out.append((float(entry), None))
        return out

    out = []
    for raw in beats_str.split(","):
        tok = raw.strip()
        if not tok:
            continue
        if tok.lower().startswith("f") and tok[1:].isdigit():
            out.append((int(tok[1:]) / fps, None))
        elif tok.lower().endswith("f") and tok[:-1].isdigit():
            out.append((int(tok[:-1]) / fps, None))
        elif ":" in tok:
            parts = tok.split(":")
            if len(parts) == 2:
                out.append((int(parts[0]) * 60 + float(parts[1]), None))
            else:
                raise ValueError(f"Invalid MM:SS token: {tok}")
        else:
            out.append((float(tok), None))
    return out


def cmd_ingest(args: argparse.Namespace) -> int:
    video_path = Path(args.video).resolve()
    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")

    w, h, dur = probe_video(video_path)
    if args.interval:
        step = float(args.interval)
        timestamps = []
        cur = 0.0
        while cur < max(0.05, dur - 0.02):
            timestamps.append(cur)
            cur += step
        if not timestamps:
            timestamps = [0.0]
    else:
        count = args.count or LANDSCAPE_PRESET["max_tiles_per_sheet"]
        if dur <= 0.1 or count <= 1:
            timestamps = [0.0]
        else:
            span = max(0.05, dur - 0.05)
            if count > dur * 2 and args.count is None:
                count = max(6, min(LANDSCAPE_PRESET["max_tiles_per_sheet"], int(round(dur / 0.5)) + 1))
            step = span / max(1, count - 1)
            timestamps = [min(span, i * step) for i in range(count)]

    output_path = Path(args.out).resolve()
    with tempfile.TemporaryDirectory(prefix="cyclops_ingest_") as tmp:
        tmp_dir = Path(tmp)
        frame_paths = extract_video_frames(video_path, timestamps, tmp_dir)
        items = [
            (fp, format_timestamp(t), None)
            for fp, t in zip(frame_paths, timestamps)
        ]
        written_by_aspect = pack_both_contact_sheets(items, output_path, quality=args.quality)

    manifest = {
        "mode": "ingest",
        "source_video": str(video_path),
        "source_resolution": f"{w}x{h}",
        "duration_sec": round(dur, 3),
        "aspect_presets": {"16:9": "320x180", "9:16": "216x384"},
        "tile_count": len(timestamps),
        "timestamps_sec": [round(t, 3) for t in timestamps],
        "aspect_sheets": {aspect: [str(p) for p in sheets] for aspect, sheets in written_by_aspect.items()},
        "sheets": [str(p) for sheets in written_by_aspect.values() for p in sheets],
        "sheet_sha256": sha256_files([p for sheets in written_by_aspect.values() for p in sheets]),
    }
    manifest_path = output_path.with_suffix(".json")
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0


def cmd_storyboard(args: argparse.Namespace) -> int:
    output_path = Path(args.out).resolve()
    items: List[Tuple[Path, str, Optional[str]]] = []
    beat_records: List[Dict[str, Any]] = []
    frames_dir = Path(args.frames_dir).resolve()
    if not frames_dir.exists():
        raise FileNotFoundError(f"Frames directory not found: {frames_dir}")

    manifest_beats: Optional[List[Dict[str, Any]]] = None
    if args.manifest:
        manifest_beats = json.loads(Path(args.manifest).read_text(encoding="utf-8"))

    if manifest_beats:
        for beat in manifest_beats:
            fp = frames_dir / beat["file"]
            ts = float(beat.get("t", beat.get("frame", 0) / args.fps))
            items.append((fp, format_timestamp(ts), beat.get("label")))
            beat_records.append({"file": beat["file"], "t_sec": round(ts, 3), "label": beat.get("label")})
    else:
        imgs = sorted(
            [p for p in frames_dir.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")]
        )
        if not imgs:
            raise RuntimeError(f"No image files found in {frames_dir}")
        beats = parse_beats(args.beats, fps=args.fps) if args.beats else []
        for idx, fp in enumerate(imgs):
            if idx < len(beats):
                t, label = beats[idx]
            else:
                match = re.search(r"(\d+(?:\.\d+)?)s", fp.stem)
                if match:
                    t = float(match.group(1))
                else:
                    frame_match = re.search(r"f(?:rame)?[_-]?(\d+)", fp.stem, re.IGNORECASE)
                    t = (int(frame_match.group(1)) / args.fps) if frame_match else float(idx * args.interval)
                label = None
            items.append((fp, format_timestamp(t), label))
            beat_records.append({"file": fp.name, "t_sec": round(t, 3), "label": label})

    written_by_aspect = pack_both_contact_sheets(items, output_path, quality=args.quality)
    manifest = {
        "mode": "storyboard_gate",
        "gate_status": "AWAITING_OWNER_CONFIRMATION",
        "aspect_presets": {"16:9": "320x180", "9:16": "216x384"},
        "tile_count": len(items),
        "beats": beat_records,
        "aspect_sheets": {aspect: [str(p) for p in sheets] for aspect, sheets in written_by_aspect.items()},
        "sheets": [str(p) for sheets in written_by_aspect.values() for p in sheets],
        "sheet_sha256": sha256_files([p for sheets in written_by_aspect.values() for p in sheets]),
    }
    output_path.with_suffix(".json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Cyclops Contact-Sheet Visual Ingestion & Pre-Execution Storyboard Gate"
    )
    sub = p.add_subparsers(dest="command", required=True)

    ing = sub.add_parser("ingest", help="Convert reference or render video into contact sheet(s)")
    ing.add_argument("--video", required=True, help="Path to input video")
    ing.add_argument("--out", required=True, help="Output contact sheet JPEG path")
    ing.add_argument("--interval", type=float, default=None, help="Sample interval in seconds")
    ing.add_argument("--count", type=int, default=None, help="Total frames to sample")
    ing.add_argument("--quality", type=int, default=90, help="JPEG quality (1-95)")

    sb = sub.add_parser("storyboard", help="Compile static storyboard artwork into both contact-sheet aspect ratios")
    sb.add_argument("--frames-dir", default=None, help="Directory of pre-rendered storyboard PNGs")
    sb.add_argument("--manifest", default=None, help="JSON manifest mapping files & timestamps")
    sb.add_argument("--beats", default=None, help="Comma-separated timestamps/frames or JSON file")
    sb.add_argument("--fps", type=float, default=60.0, help="Composition FPS (default 60)")
    sb.add_argument("--interval", type=float, default=2.0, help="Fallback interval if no beats given")
    sb.add_argument("--out", required=True, help="Output storyboard contact sheet JPEG path")
    sb.add_argument("--quality", type=int, default=90, help="JPEG quality (1-95)")

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.command == "ingest":
        return cmd_ingest(args)
    if args.command == "storyboard":
        return cmd_storyboard(args)
    return 1


if __name__ == "__main__":
    sys.exit(main())

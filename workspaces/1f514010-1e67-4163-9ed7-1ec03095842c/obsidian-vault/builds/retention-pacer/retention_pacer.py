"""
Retention Pacer — Sub-0.3s Dead-Air Stripper & Minimal-Motion Emphasis Zoom
Built for @editorcyclops to demonstrate clean, retention-first talking-head pacing.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path


def run_cmd(cmd: list[str]) -> tuple[int, str, str]:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return proc.returncode, proc.stdout, proc.stderr


def generate_demo_clip(output_path: Path) -> None:
    """Generate a 12-second 1080x1920 synthetic talking-head-style test clip with intentional dead air."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Create 3 speech-like tone bursts separated by 0.8s-1.2s dead-air gaps
    filter_complex = (
        "color=c=#111318:s=1080x1920:d=12[bg];"
        "[bg]drawtext=text='RAW TALKING HEAD (WITH DEAD AIR)':fontcolor=white:fontsize=42:x=(w-text_w)/2:y=(h-text_h)/2[v];"
        "sine=f=220:d=2.5[a1];"
        "anullsrc=r=44100:cl=stereo:d=1.2[s1];"
        "sine=f=260:d=2.8[a2];"
        "anullsrc=r=44100:cl=stereo:d=1.0[s2];"
        "sine=f=300:d=3.0[a3];"
        "anullsrc=r=44100:cl=stereo:d=1.5[s3];"
        "[a1][s1][a2][s2][a3][s3]concat=n=6:v=0:a=1[a]"
    )
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo:d=12",
        "-filter_complex", filter_complex,
        "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "aac", "-b:a", "192k", "-t", "12",
        str(output_path)
    ]
    code, _, err = run_cmd(cmd)
    if code != 0:
        raise RuntimeError(f"Failed to generate demo clip: {err}")


def get_duration(video_path: Path) -> float:
    cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(video_path)
    ]
    code, out, err = run_cmd(cmd)
    if code != 0:
        raise RuntimeError(f"ffprobe failed: {err}")
    return float(out.strip())


def detect_silences(video_path: Path, noise_db: float, min_silence: float) -> list[tuple[float, float]]:
    cmd = [
        "ffmpeg", "-i", str(video_path),
        "-af", f"silencedetect=noise={noise_db}dB:d={min_silence}",
        "-f", "null", "-"
    ]
    _, _, stderr = run_cmd(cmd)
    starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", stderr)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*([0-9.]+)", stderr)]
    return list(zip(starts, ends))


def build_keep_segments(duration: float, silences: list[tuple[float, float]], pad: float = 0.06) -> list[tuple[float, float]]:
    """Invert silence intervals into speech segments with a natural breath pad."""
    keeps = []
    cursor = 0.0
    for s_start, s_end in silences:
        seg_end = min(duration, s_start + pad)
        if seg_end - cursor > 0.15:
            keeps.append((round(cursor, 3), round(seg_end, 3)))
        cursor = max(cursor, s_end - pad)
    if duration - cursor > 0.15:
        keeps.append((round(cursor, 3), round(duration, 3)))
    return keeps


def render_paced_video(video_path: Path, keeps: list[tuple[float, float]], output_path: Path) -> None:
    """Trim dead air and apply subtle 1.06x minimal-motion emphasis zoom on alternating segments."""
    filter_parts = []
    concat_inputs = []
    for idx, (start, end) in enumerate(keeps):
        zoom = "1.06" if idx % 2 == 1 else "1.0"
        if zoom == "1.06":
            v_filter = (
                f"[0:v]trim=start={start}:end={end},setpts=PTS-STARTPTS,"
                f"scale=iw*1.06:ih*1.06,crop=iw/1.06:ih/1.06,scale=1080:1920,setsar=1[v{idx}];"
            )
        else:
            v_filter = f"[0:v]trim=start={start}:end={end},setpts=PTS-STARTPTS,setsar=1[v{idx}];"
        a_filter = f"[0:a]atrim=start={start}:end={end},asetpts=PTS-STARTPTS[a{idx}];"
        filter_parts.append(v_filter + a_filter)
        concat_inputs.append(f"[v{idx}][a{idx}]")

    filter_complex = "".join(filter_parts) + "".join(concat_inputs) + f"concat=n={len(keeps)}:v=1:a=1[vout][aout]"
    cmd = [
        "ffmpeg", "-y", "-v", "error", "-i", str(video_path),
        "-filter_complex", filter_complex,
        "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
        str(output_path)
    ]
    code, _, err = run_cmd(cmd)
    if code != 0:
        raise RuntimeError(f"Render failed: {err}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Strip dead air & add minimal-motion emphasis zooms.")
    parser.add_argument("--input", type=Path, help="Input talking-head video")
    parser.add_argument("--output", type=Path, default=Path("paced_output.mp4"), help="Output MP4 path")
    parser.add_argument("--noise-db", type=float, default=-32.0, help="Silence threshold in dB")
    parser.add_argument("--min-silence", type=float, default=0.28, help="Minimum dead-air duration in seconds")
    parser.add_argument("--demo", action="store_true", help="Generate synthetic raw clip and run full pipeline")
    args = parser.parse_args()

    work_dir = args.output.parent
    work_dir.mkdir(parents=True, exist_ok=True)

    if args.demo:
        input_path = work_dir / "demo_raw_input.mp4"
        print(f"[1/4] Generating synthetic talking-head clip -> {input_path}")
        generate_demo_clip(input_path)
    else:
        if not args.input or not args.input.exists():
            print("Error: --input file is required unless --demo is set.", file=sys.stderr)
            sys.exit(1)
        input_path = args.input

    raw_dur = get_duration(input_path)
    print(f"[2/4] Detecting dead air (>{args.min_silence}s @ {args.noise_db}dB)...")
    silences = detect_silences(input_path, args.noise_db, args.min_silence)
    keeps = build_keep_segments(raw_dur, silences)

    print(f"[3/4] Rendering paced cut ({len(keeps)} segments) -> {args.output}")
    render_paced_video(input_path, keeps, args.output)
    paced_dur = get_duration(args.output)

    report = {
        "input": str(input_path),
        "output": str(args.output),
        "raw_duration_sec": round(raw_dur, 2),
        "paced_duration_sec": round(paced_dur, 2),
        "dead_air_removed_sec": round(raw_dur - paced_dur, 2),
        "pacing_gain_pct": round(((raw_dur - paced_dur) / raw_dur) * 100, 1) if raw_dur else 0.0,
        "segments_kept": len(keeps),
        "silences_detected": len(silences),
    }
    report_path = work_dir / "pacing_report.json"
    report_path.write_text(json.dumps(report, indent=2))
    print(f"[4/4] Done! Report saved -> {report_path}")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

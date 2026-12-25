#!/usr/bin/env python3
"""
Cyclops Client Ingest & Media Lab — Dual-Aspect Timestamped Contact Sheet Generator
Reference Format: C:\\AI Video Editor\\Refferences\\sa1.jpg
- Edge-to-edge multi-frame grid (default 6x6 = 36 tiles, 0px padding/gap)
- Crisp top-left M:SS timestamp overlay on every tile
- Dual aspect support: Landscape (16:9 -> 1920x1080) & Portrait (9:16 -> 1080x1920 or 9x4 1944x1536)
- Zero cropping, zero stretching (tile height always derived from effective display aspect ratio)
- Emits JSON manifest sidecar for @Ingest, @Diagnostic, and @Relay QA verification
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont


def round_even(val: float) -> int:
    return max(2, int(round(val / 2.0)) * 2)


def format_timestamp(seconds: float) -> str:
    total = max(0, int(math.floor(seconds + 1e-6)))
    hrs = total // 3600
    mins = (total % 3600) // 60
    secs = total % 60
    if hrs > 0:
        return f"{hrs}:{mins:02d}:{secs:02d}"
    return f"{mins}:{secs:02d}"


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\calibri.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def probe_video(video_path: Path) -> dict[str, Any]:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=width,height,codec_name,pix_fmt,r_frame_rate,avg_frame_rate,sample_aspect_ratio,display_aspect_ratio:stream_tags=rotate:stream_side_data=rotation",
        "-show_entries",
        "format=duration,size,bit_rate",
        "-of",
        "json",
        str(video_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    data = json.loads(proc.stdout)
    streams = data.get("streams") or []
    if not streams:
        raise RuntimeError(f"No video stream found in {video_path}")
    stream = streams[0]
    fmt = data.get("format") or {}

    raw_w = int(stream["width"])
    raw_h = int(stream["height"])
    duration = float(fmt.get("duration") or stream.get("duration") or 0.0)
    if duration <= 0.0:
        raise RuntimeError(f"Invalid or zero duration ({duration}) in {video_path}")

    # Detect rotation from tags or side_data_list (e.g., iPhone 9:16 stored as 1920x1080 rotate=-90)
    rotation = 0
    tags = stream.get("tags") or {}
    if "rotate" in tags:
        try:
            rotation = int(float(tags["rotate"]))
        except ValueError:
            rotation = 0
    for sd in stream.get("side_data_list") or []:
        if "rotation" in sd:
            try:
                rotation = int(float(sd["rotation"]))
            except ValueError:
                pass

    # Account for SAR if non-1:1
    sar_str = stream.get("sample_aspect_ratio") or "1:1"
    sar_num, sar_den = 1.0, 1.0
    if ":" in sar_str and sar_str != "0:1":
        parts = sar_str.split(":")
        try:
            n, d = float(parts[0]), float(parts[1])
            if n > 0 and d > 0:
                sar_num, sar_den = n, d
        except ValueError:
            pass

    eff_w = raw_w * (sar_num / sar_den)
    eff_h = float(raw_h)
    if abs(rotation) % 180 == 90:
        eff_w, eff_h = eff_h, eff_w

    disp_w = round_even(eff_w)
    disp_h = round_even(eff_h)

    if disp_w > disp_h:
        orientation = "landscape"
    elif disp_h > disp_w:
        orientation = "portrait"
    else:
        orientation = "square"

    aspect_ratio = disp_w / disp_h
    if abs(aspect_ratio - (16.0 / 9.0)) < 0.03:
        aspect_label = "16:9_landscape"
    elif abs(aspect_ratio - (9.0 / 16.0)) < 0.03:
        aspect_label = "9:16_portrait"
    else:
        aspect_label = f"{orientation}_custom_{disp_w}x{disp_h}"

    return {
        "raw_width": raw_w,
        "raw_height": raw_h,
        "rotation": rotation,
        "sample_aspect_ratio": sar_str,
        "effective_width": disp_w,
        "effective_height": disp_h,
        "orientation": orientation,
        "aspect_label": aspect_label,
        "aspect_ratio": round(aspect_ratio, 6),
        "duration_sec": round(duration, 3),
        "codec": stream.get("codec_name", "unknown"),
        "pix_fmt": stream.get("pix_fmt", "unknown"),
        "r_frame_rate": stream.get("r_frame_rate", "unknown"),
        "size_bytes": int(fmt.get("size") or 0),
    }


def extract_tile(
    video_path: Path,
    timestamp_sec: float,
    tile_w: int,
    tile_h: int,
    out_file: Path,
    duration_sec: float,
) -> Path:
    safe_t = min(max(0.0, timestamp_sec), max(0.0, duration_sec - 0.05))
    vf = f"scale={tile_w}:{tile_h}:flags=lanczos,setsar=1"
    cmd = [
        "ffmpeg",
        "-y",
        "-v",
        "error",
        "-ss",
        f"{safe_t:.3f}",
        "-i",
        str(video_path),
        "-frames:v",
        "1",
        "-vf",
        vf,
        "-q:v",
        "2",
        str(out_file),
    ]
    subprocess.run(cmd, check=True)
    if not out_file.exists() or out_file.stat().st_size == 0:
        # Fallback slightly earlier near EOF
        fallback_t = max(0.0, safe_t - 0.25)
        cmd[5] = f"{fallback_t:.3f}"
        subprocess.run(cmd, check=True)
    return out_file


def compute_grid_geometry(
    probe: dict[str, Any],
    cols: int | None,
    rows: int | None,
    tile_width: int | None,
    portrait_layout: str,
) -> tuple[int, int, int, int]:
    orientation = probe["orientation"]
    disp_w = probe["effective_width"]
    disp_h = probe["effective_height"]

    if orientation == "landscape":
        c = cols or 6
        r = rows or 6
        tw = tile_width or 320
    elif orientation == "portrait":
        if portrait_layout == "wide9x4":
            c = cols or 9
            r = rows or 4
            tw = tile_width or 216
        else:  # grid6x6 default: exact 1080x1920 transpose of 1920x1080 sa1.jpg
            c = cols or 6
            r = rows or 6
            tw = tile_width or 180
    else:  # square
        c = cols or 6
        r = rows or 6
        tw = tile_width or 240

    # Derive tile_height strictly from effective display aspect ratio -> zero crop, zero stretch
    tw = round_even(tw)
    th = round_even(tw * (disp_h / disp_w))
    return c, r, tw, th


def compute_timestamps(
    duration_sec: float,
    tiles_per_sheet: int,
    max_interval: float,
    single_sheet: bool,
) -> list[list[float]]:
    if single_sheet or max_interval <= 0 or duration_sec <= tiles_per_sheet * max_interval:
        # Single sheet covering entire video evenly from 0.00s
        step = duration_sec / tiles_per_sheet
        times = [round(i * step, 3) for i in range(tiles_per_sheet)]
        return [times]

    # Paginate long-form video so interval stays <= max_interval
    total_tiles_needed = max(tiles_per_sheet, int(math.ceil(duration_sec / max_interval)))
    num_sheets = int(math.ceil(total_tiles_needed / tiles_per_sheet))
    total_slots = num_sheets * tiles_per_sheet
    step = duration_sec / total_slots
    all_times = [round(i * step, 3) for i in range(total_slots)]
    return [
        all_times[s * tiles_per_sheet : (s + 1) * tiles_per_sheet]
        for s in range(num_sheets)
    ]


def draw_timestamp_overlay(
    tile_img: Image.Image,
    label: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
) -> Image.Image:
    rgba = tile_img.convert("RGBA")
    draw = ImageDraw.Draw(rgba)
    pad_x = max(4, round(tile_img.width * 0.016))
    pad_y = max(2, round(tile_img.height * 0.014))
    stroke_w = max(1, round(font.size / 7)) if hasattr(font, "size") else 1
    # Crisp warm light-gold text with dark stroke matching sa1.jpg readability
    draw.text(
        (pad_x, pad_y),
        label,
        font=font,
        fill=(255, 232, 138, 255),
        stroke_width=stroke_w,
        stroke_fill=(0, 0, 0, 235),
    )
    return rgba.convert("RGB")


def build_contact_sheets(
    video_path: Path,
    out_dir: Path,
    prefix: str | None = None,
    cols: int | None = None,
    rows: int | None = None,
    tile_width: int | None = None,
    portrait_layout: str = "grid6x6",
    max_interval: float = 6.0,
    single_sheet: bool = False,
    jpeg_quality: int = 88,
    workers: int = 6,
) -> dict[str, Any]:
    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")

    out_dir.mkdir(parents=True, exist_ok=True)
    stem = prefix or video_path.stem
    probe = probe_video(video_path)
    c, r, tw, th = compute_grid_geometry(probe, cols, rows, tile_width, portrait_layout)
    tiles_per_sheet = c * r

    sheet_batches = compute_timestamps(
        duration_sec=probe["duration_sec"],
        tiles_per_sheet=tiles_per_sheet,
        max_interval=max_interval,
        single_sheet=single_sheet,
    )

    sheet_w = c * tw
    sheet_h = r * th
    font_size = max(10, min(16, round(min(tw, th) * 0.068)))
    font = load_font(font_size)

    # Aspect distortion check (must remain <= 1.5% due to even-pixel rounding)
    src_ar = probe["effective_width"] / probe["effective_height"]
    tile_ar = tw / th
    aspect_delta_pct = abs(tile_ar - src_ar) / src_ar * 100.0

    sheets_meta: list[dict[str, Any]] = []
    with tempfile.TemporaryDirectory(prefix="cyclops_cs_") as tmpdir:
        tmp_path = Path(tmpdir)
        tasks = []
        for s_idx, ts_list in enumerate(sheet_batches, start=1):
            for t_idx, ts in enumerate(ts_list):
                tile_file = tmp_path / f"s{s_idx:02d}_t{t_idx:03d}.jpg"
                tasks.append((s_idx, t_idx, ts, tile_file))

        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            futures = {
                pool.submit(
                    extract_tile,
                    video_path,
                    ts,
                    tw,
                    th,
                    tile_file,
                    probe["duration_sec"],
                ): (s_idx, t_idx, ts, tile_file)
                for (s_idx, t_idx, ts, tile_file) in tasks
            }
            for fut in concurrent.futures.as_completed(futures):
                fut.result()

        for s_idx, ts_list in enumerate(sheet_batches, start=1):
            canvas = Image.new("RGB", (sheet_w, sheet_h), (10, 10, 14))
            tiles_meta = []
            for t_idx, ts in enumerate(ts_list):
                row_i = t_idx // c
                col_i = t_idx % c
                x0 = col_i * tw
                y0 = row_i * th
                tile_file = tmp_path / f"s{s_idx:02d}_t{t_idx:03d}.jpg"
                with Image.open(tile_file) as im:
                    if im.size != (tw, th):
                        im = im.resize((tw, th), Image.Resampling.LANCZOS)
                    label = format_timestamp(ts)
                    stamped = draw_timestamp_overlay(im, label, font)
                    canvas.paste(stamped, (x0, y0))
                tiles_meta.append(
                    {
                        "index": t_idx,
                        "row": row_i,
                        "col": col_i,
                        "x": x0,
                        "y": y0,
                        "width": tw,
                        "height": th,
                        "timestamp_sec": ts,
                        "timestamp_label": format_timestamp(ts),
                    }
                )

            if len(sheet_batches) == 1:
                sheet_name = f"{stem}_contact_sheet.jpg"
            else:
                sheet_name = f"{stem}_contact_sheet_{s_idx:02d}.jpg"
            sheet_path = out_dir / sheet_name
            canvas.save(sheet_path, format="JPEG", quality=jpeg_quality, optimize=True)
            sheets_meta.append(
                {
                    "sheet_index": s_idx,
                    "path": str(sheet_path.resolve()),
                    "width": sheet_w,
                    "height": sheet_h,
                    "file_size_bytes": sheet_path.stat().st_size,
                    "time_start_sec": ts_list[0],
                    "time_end_sec": ts_list[-1],
                    "tile_count": len(tiles_meta),
                    "tiles": tiles_meta,
                }
            )

    manifest = {
        "schema": "cyclops_contact_sheet_v1",
        "reference_spec": r"C:\AI Video Editor\Refferences\sa1.jpg",
        "ingestion_mode": "contact_sheet_grid",
        "frame_by_frame_prohibited": True,
        "source_video": str(video_path.resolve()),
        "probe": probe,
        "geometry": {
            "orientation": probe["orientation"],
            "aspect_label": probe["aspect_label"],
            "portrait_layout": portrait_layout if probe["orientation"] == "portrait" else "standard_landscape",
            "cols": c,
            "rows": r,
            "tiles_per_sheet": tiles_per_sheet,
            "tile_width": tw,
            "tile_height": th,
            "padding_px": 0,
            "border_px": 0,
            "edge_to_edge": True,
            "sheet_width": sheet_w,
            "sheet_height": sheet_h,
            "crop_applied": False,
            "stretch_applied": False,
            "aspect_delta_pct": round(aspect_delta_pct, 4),
            "timestamp_format": "M:SS",
            "timestamp_position": "top-left",
        },
        "sheet_count": len(sheets_meta),
        "sheets": sheets_meta,
    }

    manifest_path = out_dir / f"{stem}_contact_sheet_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    manifest["manifest_path"] = str(manifest_path.resolve())
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate dual-aspect (16:9 & 9:16) edge-to-edge timestamped contact sheets matching sa1.jpg."
    )
    parser.add_argument("video", type=Path, help="Input video file path")
    parser.add_argument(
        "-o",
        "--out-dir",
        type=Path,
        default=Path("."),
        help="Output directory for contact sheet JPG(s) and JSON manifest",
    )
    parser.add_argument("--prefix", type=str, default=None, help="Output filename prefix")
    parser.add_argument("--cols", type=int, default=None, help="Grid columns (default: 6, or 9 for wide9x4)")
    parser.add_argument("--rows", type=int, default=None, help="Grid rows (default: 6, or 4 for wide9x4)")
    parser.add_argument("--tile-width", type=int, default=None, help="Tile width in px (height auto-computed)")
    parser.add_argument(
        "--portrait-layout",
        choices=["grid6x6", "wide9x4"],
        default="grid6x6",
        help="Portrait 9:16 preset: grid6x6 (180x320 tiles -> 1080x1920) or wide9x4 (216x384 tiles -> 1944x1536)",
    )
    parser.add_argument(
        "--max-interval",
        type=float,
        default=6.0,
        help="Max seconds between tiles before auto-paginating long videos into multiple sheets (0 = disable)",
    )
    parser.add_argument(
        "--single-sheet",
        action="store_true",
        help="Force entire video onto 1 contact sheet regardless of duration",
    )
    parser.add_argument("--quality", type=int, default=88, help="JPEG quality (default: 88)")
    parser.add_argument("--workers", type=int, default=6, help="Parallel ffmpeg seek workers")
    args = parser.parse_args()

    result = build_contact_sheets(
        video_path=args.video,
        out_dir=args.out_dir,
        prefix=args.prefix,
        cols=args.cols,
        rows=args.rows,
        tile_width=args.tile_width,
        portrait_layout=args.portrait_layout,
        max_interval=args.max_interval,
        single_sheet=args.single_sheet,
        jpeg_quality=args.quality,
        workers=args.workers,
    )
    print(json.dumps(
        {
            "status": "ok",
            "aspect_label": result["geometry"]["aspect_label"],
            "grid": f"{result['geometry']['cols']}x{result['geometry']['rows']}",
            "tile_size": f"{result['geometry']['tile_width']}x{result['geometry']['tile_height']}",
            "sheet_size": f"{result['geometry']['sheet_width']}x{result['geometry']['sheet_height']}",
            "aspect_delta_pct": result["geometry"]["aspect_delta_pct"],
            "sheet_count": result["sheet_count"],
            "sheets": [s["path"] for s in result["sheets"]],
            "manifest_path": result["manifest_path"],
        },
        indent=2,
    ))
    return 0


if __name__ == "__main__":
    sys.exit(main())

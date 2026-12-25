#!/usr/bin/env python3
r"""
Cyclops Dual-Aspect Contact Sheet & Storyboard Grid Generator
=============================================================
Enforces Ankit Sengupta's standing directive & C:\AI Video Editor\Refferences\sa1.jpg standard:
1. NO frame-by-frame ingestion: compresses any 16:9 or 9:16 video into a single
   resized, edge-to-edge timestamped contact sheet with crisp top-left M:SS labels.
   Each source image is fitted inside its tile without cropping or stretching; tile
   cells remain flush with no gutters or borders.
2. Pre-execution storyboard approval gate: renders planned shot/animation beats
   into the exact same timestamped contact-sheet grid format before full editing,
   After Effects compositing, or animation begins.

Grid Standards:
- Landscape (16:9): 6 cols x 6 rows (36 tiles @ 320x180 = 1920x1080) [matches sa1.jpg]
- Portrait  (9:16): 6 cols x 4 rows (24 tiles @ 180x320 = 1080x1280) for <= 65s
                    or 9 cols x 4 rows (36 tiles @ 180x320 = 1620x1280) for > 65s / dense
"""

import argparse
import json
import math
import os
import textwrap
from typing import List, Optional, Tuple

import cv2
from PIL import Image, ImageDraw, ImageFont


# ---------------------------------------------------------------------------
# Font Helpers
# ---------------------------------------------------------------------------
def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = (
        [
            r"C:\Windows\Fonts\segoeuib.ttf",
            r"C:\Windows\Fonts\arialbd.ttf",
            r"C:\Windows\Fonts\calibrib.ttf",
        ]
        if bold
        else [
            r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arial.ttf",
            r"C:\Windows\Fonts\calibri.ttf",
        ]
    )
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                continue
    return ImageFont.load_default()


def format_timestamp(seconds: float) -> str:
    total_sec = max(0, int(round(seconds)))
    minutes = total_sec // 60
    secs = total_sec % 60
    return f"{minutes}:{secs:02d}"


def draw_timestamp_badge(
    draw: ImageDraw.ImageDraw,
    x0: int,
    y0: int,
    label: str,
    font: ImageFont.FreeTypeFont,
) -> None:
    """Draws crisp top-left M:SS timestamp matching sa1.jpg."""
    tx = x0 + 6
    ty = y0 + 4
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1), (0, 2), (2, 0)]:
        draw.text((tx + dx, ty + dy), label, font=font, fill=(10, 10, 12, 235))
    draw.text((tx, ty), label, font=font, fill=(248, 200, 60, 255))


def resize_fit(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """Fit the full image in a flush tile without cropping or stretching."""
    src_w, src_h = img.size
    if src_w <= 0 or src_h <= 0:
        raise ValueError("Cannot fit an image with an empty dimension.")
    scale = min(target_w / src_w, target_h / src_h)
    new_w = int(round(src_w * scale))
    new_h = int(round(src_h * scale))
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    tile = Image.new("RGB", (target_w, target_h), (14, 14, 18))
    left = (target_w - new_w) // 2
    top = (target_h - new_h) // 2
    tile.paste(resized.convert("RGB"), (left, top))
    return tile


# ---------------------------------------------------------------------------
# Mode 1: Video Ingestion Contact Sheet
# ---------------------------------------------------------------------------
def detect_video_spec(video_path: str) -> Tuple[int, int, float, float]:
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video: {video_path}")
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = float(cap.get(cv2.CAP_PROP_FPS) or 30.0)
    frames = float(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0.0)
    duration = frames / fps if fps > 0 and frames > 0 else 0.0
    cap.release()
    return w, h, fps, duration


def resolve_grid(
    aspect: str, duration: float, cols: Optional[int], rows: Optional[int]
) -> Tuple[int, int, int, int, str]:
    if aspect == "16:9":
        c = cols or 6
        r = rows or 6
        tw, th = 320, 180
    elif aspect == "9:16":
        c = cols or (9 if duration > 65.0 else 6)
        r = rows or 4
        tw, th = 180, 320
    else:
        raise ValueError(f"Unsupported aspect '{aspect}'. Use '16:9', '9:16', or 'auto'.")
    return c, r, tw, th, aspect


def generate_video_contact_sheet(
    video_path: str,
    output_path: str,
    aspect: str = "auto",
    cols: Optional[int] = None,
    rows: Optional[int] = None,
    interval: Optional[float] = None,
    timestamps_arg: Optional[str] = None,
) -> dict:
    src_w, src_h, fps, duration = detect_video_spec(video_path)
    if aspect == "auto":
        aspect = "16:9" if src_w >= src_h else "9:16"

    c, r, tw, th, aspect = resolve_grid(aspect, duration, cols, rows)
    total_slots = c * r

    if timestamps_arg:
        timestamps = [float(x.strip()) for x in timestamps_arg.split(",") if x.strip()]
    elif interval and interval > 0:
        timestamps = []
        t = 0.0
        while t < duration and len(timestamps) < total_slots:
            timestamps.append(t)
            t += interval
    else:
        if duration <= 0.1:
            timestamps = [0.0]
        else:
            step = duration / total_slots
            timestamps = [min(duration - 0.04, i * step) for i in range(total_slots)]

    if len(timestamps) > total_slots:
        r = math.ceil(len(timestamps) / c)
        total_slots = c * r

    canvas_w = c * tw
    canvas_h = r * th
    sheet = Image.new("RGB", (canvas_w, canvas_h), (14, 14, 18))
    draw = ImageDraw.Draw(sheet, "RGBA")
    ts_font = load_font(15 if aspect == "16:9" else 14, bold=True)

    cap = cv2.VideoCapture(video_path)
    captured = 0
    for idx, t in enumerate(timestamps[:total_slots]):
        col_i = idx % c
        row_i = idx // c
        x0 = col_i * tw
        y0 = row_i * th
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000.0)
        ok, frame = cap.read()
        if ok and frame is not None:
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            tile_img = resize_fit(Image.fromarray(rgb), tw, th)
            sheet.paste(tile_img, (x0, y0))
            captured += 1
        # Keep the timestamp on every sampled tile, including a failed decode.
        draw_timestamp_badge(draw, x0, y0, format_timestamp(t), ts_font)

    cap.release()
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    sheet.save(output_path, quality=92, optimize=True)

    return {
        "mode": "ingest",
        "source_video": os.path.abspath(video_path),
        "source_resolution": f"{src_w}x{src_h}",
        "source_duration_sec": round(duration, 2),
        "aspect": aspect,
        "grid": f"{c}x{r}",
        "tile_size": f"{tw}x{th}",
        "sheet_resolution": f"{canvas_w}x{canvas_h}",
        "tiles_rendered": captured,
        "tile_fit_policy": "preserve-full-image-no-crop-no-stretch",
        "tile_layout": "edge-to-edge-no-gutters-or-borders",
        "timestamps_every_sampled_tile": True,
        "output_path": os.path.abspath(output_path),
    }


# ---------------------------------------------------------------------------
# Mode 2: Pre-Execution Storyboard Contact Sheet
# ---------------------------------------------------------------------------
def generate_storyboard_contact_sheet(spec_path: str, output_path: str) -> dict:
    with open(spec_path, "r", encoding="utf-8") as f:
        spec = json.load(f)

    aspect = spec.get("aspect", "9:16")
    beats: List[dict] = spec.get("beats", [])
    if not beats:
        raise ValueError("Storyboard JSON must contain a non-empty 'beats' list.")

    cols = spec.get("cols")
    rows = spec.get("rows")
    c, r, tw, th, aspect = resolve_grid(aspect, 60.0, cols, rows)
    if len(beats) > c * r:
        r = math.ceil(len(beats) / c)
    elif len(beats) <= c * (r - 1) and rows is None:
        r = max(1, math.ceil(len(beats) / c))

    canvas_w = c * tw
    canvas_h = r * th
    sheet = Image.new("RGB", (canvas_w, canvas_h), (20, 18, 16))
    draw = ImageDraw.Draw(sheet, "RGBA")

    ts_font = load_font(15 if aspect == "16:9" else 14, bold=True)
    title_font = load_font(12 if aspect == "16:9" else 11, bold=True)
    body_font = load_font(10, bold=False)
    cap_font = load_font(11 if aspect == "16:9" else 10, bold=True)

    for idx, beat in enumerate(beats):
        col_i = idx % c
        row_i = idx // c
        x0 = col_i * tw
        y0 = row_i * th

        img_path = beat.get("image")
        if img_path and os.path.exists(img_path):
            bg = resize_fit(Image.open(img_path).convert("RGB"), tw, th)
            sheet.paste(bg, (x0, y0))
            draw.rectangle([x0, y0, x0 + tw - 1, y0 + th - 1], fill=(14, 14, 18, 140))
        else:
            draw.rectangle(
                [x0, y0, x0 + tw - 1, y0 + th - 1],
                fill=(20, 18, 16, 255),
            )
            if aspect == "9:16":
                sx0 = x0 + int(tw * 0.20)
                sx1 = x0 + int(tw * 0.80)
                sy0 = y0 + int(th * 0.20)
                sy1 = y0 + int(th * 0.80)
                draw.rectangle([sx0, sy0, sx1, sy1], outline=(255, 149, 0, 55), width=1)

        t_label = str(beat.get("time", format_timestamp(idx * 2)))
        draw_timestamp_badge(draw, x0, y0, t_label, ts_font)

        title_txt = str(beat.get("title", f"BEAT {idx+1}")).upper()[:22]
        draw.text((x0 + 44, y0 + 5), title_txt, font=title_font, fill=(255, 149, 0, 255))

        pad = 10
        card_top = y0 + 28
        card_bot = y0 + th - (48 if aspect == "9:16" else 34)
        draw.rounded_rectangle(
            [x0 + pad, card_top, x0 + tw - pad, card_bot],
            radius=6,
            fill=(30, 44, 61, 215),
            outline=(255, 255, 255, 35),
            width=1,
        )

        wrap_w = 24 if aspect == "9:16" else 42
        visual_txt = str(beat.get("visual", ""))
        wrapped_vis = textwrap.wrap(visual_txt, width=wrap_w)[: (8 if aspect == "9:16" else 4)]
        vy = card_top + 7
        for line in wrapped_vis:
            draw.text((x0 + pad + 7, vy), line, font=body_font, fill=(250, 248, 245, 235))
            vy += 14

        caption_txt = str(beat.get("caption", "")).strip()
        sfx_txt = str(beat.get("sfx", "")).strip()
        footer_y = card_bot + 5
        if caption_txt:
            cap_lines = textwrap.wrap(f'"{caption_txt}"', width=wrap_w)[:2]
            for cl in cap_lines:
                draw.text((x0 + pad, footer_y), cl, font=cap_font, fill=(255, 255, 255, 255))
                footer_y += 13
        if sfx_txt:
            draw.text(
                (x0 + pad, y0 + th - 16),
                f"SFX: {sfx_txt}"[:wrap_w],
                font=body_font,
                fill=(148, 163, 184, 255),
            )

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    sheet.save(output_path, quality=92, optimize=True)

    return {
        "mode": "storyboard",
        "aspect": aspect,
        "grid": f"{c}x{r}",
        "tile_size": f"{tw}x{th}",
        "sheet_resolution": f"{canvas_w}x{canvas_h}",
        "beats_rendered": len(beats),
        "tile_fit_policy": "preserve-full-image-no-crop-no-stretch",
        "tile_layout": "edge-to-edge-no-gutters-or-borders",
        "timestamps_every_sampled_tile": True,
        "output_path": os.path.abspath(output_path),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Cyclops Dual-Aspect Contact Sheet & Storyboard Grid Generator"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_in = sub.add_parser("ingest", help="Generate video ingestion contact sheet")
    p_in.add_argument("--input", required=True, help="Path to source MP4/MOV video")
    p_in.add_argument("--output", required=True, help="Output contact sheet JPG/PNG path")
    p_in.add_argument("--aspect", default="auto", choices=["auto", "16:9", "9:16"])
    p_in.add_argument("--cols", type=int, default=None)
    p_in.add_argument("--rows", type=int, default=None)
    p_in.add_argument("--interval", type=float, default=None, help="Sample interval in seconds")
    p_in.add_argument("--timestamps", type=str, default=None, help="Comma-separated seconds")

    p_sb = sub.add_parser("storyboard", help="Generate pre-execution storyboard contact sheet")
    p_sb.add_argument("--spec", required=True, help="Path to storyboard JSON file")
    p_sb.add_argument("--output", required=True, help="Output storyboard contact sheet JPG/PNG")

    args = parser.parse_args()
    if args.command == "ingest":
        res = generate_video_contact_sheet(
            video_path=args.input,
            output_path=args.output,
            aspect=args.aspect,
            cols=args.cols,
            rows=args.rows,
            interval=args.interval,
            timestamps_arg=args.timestamps,
        )
    else:
        res = generate_storyboard_contact_sheet(spec_path=args.spec, output_path=args.output)

    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()

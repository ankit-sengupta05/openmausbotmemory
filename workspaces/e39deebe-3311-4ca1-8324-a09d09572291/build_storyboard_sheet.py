#!/usr/bin/env python3
"""
Cyclops Client Ingest & Media Lab — Pre-Execution Storyboard Contact Sheet Builder
Reference Format: C:\\AI Video Editor\\Refferences\\sa1.jpg
- Generates edge-to-edge timestamped grid contact sheets for storyboards BEFORE any full animation/video production
- Supports BOTH 16:9 Landscape (6x6 @ 320x180 = 1920x1080) and 9:16 Portrait (6x6 @ 180x320 = 1080x1920 or 9x4 @ 216x384 = 1944x1536)
- Accepts either rendered preview stills (image_path per beat) OR pure beat-spec JSON (schematic dark-editorial preview tiles)
- Zero cropping, zero stretching; emits JSON approval manifest gated on Ankit's sign-off
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import textwrap
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont, ImageOps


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


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        [
            r"C:\Windows\Fonts\segoeuib.ttf",
            r"C:\Windows\Fonts\arialbd.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
        if bold
        else [
            r"C:\Windows\Fonts\arial.ttf",
            r"C:\Windows\Fonts\segoeui.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    )
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def draw_top_left_timestamp(
    img: Image.Image,
    label: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
) -> Image.Image:
    rgba = img.convert("RGBA")
    draw = ImageDraw.Draw(rgba)
    pad_x = max(4, round(img.width * 0.016))
    pad_y = max(2, round(img.height * 0.014))
    stroke_w = max(1, round(font.size / 7)) if hasattr(font, "size") else 1
    draw.text(
        (pad_x, pad_y),
        label,
        font=font,
        fill=(255, 232, 138, 255),
        stroke_width=stroke_w,
        stroke_fill=(0, 0, 0, 235),
    )
    return rgba.convert("RGB")


def fit_image_no_crop_no_stretch(src: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """Resize inside target box preserving exact aspect ratio (pad only if mismatched, never crop/stretch)."""
    src_rgb = ImageOps.exif_transpose(src).convert("RGB")
    if src_rgb.size == (target_w, target_h):
        return src_rgb
    scale = min(target_w / src_rgb.width, target_h / src_rgb.height)
    new_w = max(1, round(src_rgb.width * scale))
    new_h = max(1, round(src_rgb.height * scale))
    resized = src_rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (target_w, target_h), (10, 12, 18))
    offset_x = (target_w - new_w) // 2
    offset_y = (target_h - new_h) // 2
    canvas.paste(resized, (offset_x, offset_y))
    return canvas


def render_schematic_tile(
    beat: dict[str, Any],
    tw: int,
    th: int,
    aspect_mode: str,
    ts_font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
) -> Image.Image:
    """Render a dark-editorial pre-execution storyboard schematic tile when no rendered frame exists yet."""
    img = Image.new("RGB", (tw, th), (13, 16, 24))
    draw = ImageDraw.Draw(img)

    # Subtle 1px inner hairline border to distinguish beat panels while keeping 0px outer tile gap
    draw.rectangle([0, 0, tw - 1, th - 1], outline=(32, 39, 56), width=1)

    # Safe-zone guide overlay
    if aspect_mode == "9:16_portrait":
        # Locked safe zone X:216..864 (20%..80%), Y:384..1536 (20%..80%)
        sx0, sy0 = round(tw * 0.20), round(th * 0.20)
        sx1, sy1 = round(tw * 0.80), round(th * 0.80)
        draw.rectangle([sx0, sy0, sx1, sy1], outline=(62, 130, 198), width=1)
    else:
        sx0, sy0 = round(tw * 0.10), round(th * 0.12)
        sx1, sy1 = round(tw * 0.90), round(th * 0.88)
        draw.rectangle([sx0, sy0, sx1, sy1], outline=(62, 130, 198), width=1)

    small_sz = max(9, min(12, round(min(tw, th) * 0.055)))
    body_sz = max(10, min(14, round(min(tw, th) * 0.065)))
    f_small = load_font(small_sz, bold=False)
    f_bold = load_font(small_sz, bold=True)
    f_body = load_font(body_sz, bold=True)

    # Top-right beat badge
    beat_tag = str(beat.get("beat_id") or beat.get("shot_type") or "BEAT")[:14].upper()
    bbox = draw.textbbox((0, 0), beat_tag, font=f_bold)
    tag_w = bbox[2] - bbox[0]
    draw.text((tw - tag_w - 6, 4), beat_tag, font=f_bold, fill=(138, 198, 255))

    # Center on-screen text / visual cue inside safe zone
    center_text = str(beat.get("on_screen_text") or beat.get("visual_summary") or "VISUAL BEAT")
    wrap_chars = max(14, round((sx1 - sx0) / max(5, body_sz * 0.56)))
    lines = textwrap.wrap(center_text, width=wrap_chars)[:3]
    y_cursor = sy0 + max(8, round((sy1 - sy0) * 0.18))
    for line in lines:
        lb = draw.textbbox((0, 0), line, font=f_body)
        lw = lb[2] - lb[0]
        lh = lb[3] - lb[1]
        draw.text((max(sx0 + 3, (tw - lw) // 2), y_cursor), line, font=f_body, fill=(242, 245, 250))
        y_cursor += lh + 3

    # Visual summary below on-screen text if both exist
    if beat.get("on_screen_text") and beat.get("visual_summary"):
        vis_lines = textwrap.wrap(str(beat["visual_summary"]), width=wrap_chars + 4)[:2]
        y_cursor += 4
        for vline in vis_lines:
            vb = draw.textbbox((0, 0), vline, font=f_small)
            vw = vb[2] - vb[0]
            vh = vb[3] - vb[1]
            draw.text((max(sx0 + 3, (tw - vw) // 2), y_cursor), vline, font=f_small, fill=(165, 178, 200))
            y_cursor += vh + 2

    # Bottom cue strip (motion + SFX)
    motion = str(beat.get("motion_spec") or "")
    sfx = str(beat.get("sfx_cue") or "")
    footer = " | ".join(p for p in (motion, sfx) if p)[:36]
    if footer:
        draw.rectangle([1, th - small_sz - 8, tw - 2, th - 2], fill=(20, 26, 38))
        draw.text((6, th - small_sz - 6), footer, font=f_small, fill=(180, 224, 196))

    ts_label = format_timestamp(float(beat.get("timestamp_sec", 0.0)))
    return draw_top_left_timestamp(img, ts_label, ts_font)


def resolve_geometry(
    aspect: str,
    beat_count: int,
    cols: int | None,
    rows: int | None,
    tile_width: int | None,
    portrait_layout: str,
) -> tuple[int, int, int, int, str]:
    norm = aspect.strip().lower()
    if norm in ("16:9", "landscape", "16:9_landscape"):
        aspect_mode = "16:9_landscape"
        c = cols or 6
        if rows:
            r = rows
        else:
            # Compact grid if <= 12/18/24/36 beats, or full 6x6 when >= 31
            r = max(1, min(6, math.ceil(beat_count / c))) if beat_count > 0 else 6
        tw = round_even(tile_width or 320)
        th = round_even(tw * 9.0 / 16.0)
    elif norm in ("9:16", "portrait", "9:16_portrait"):
        aspect_mode = "9:16_portrait"
        if portrait_layout == "wide9x4":
            c = cols or 9
            r = rows or max(1, min(4, math.ceil(beat_count / c)))
            tw = round_even(tile_width or 216)
        else:
            c = cols or 6
            r = rows or max(1, min(6, math.ceil(beat_count / c)))
            tw = round_even(tile_width or 180)
        th = round_even(tw * 16.0 / 9.0)
    else:
        raise ValueError(f"Unsupported aspect '{aspect}'. Use '16:9' or '9:16'.")
    return c, r, tw, th, aspect_mode


def build_storyboard_sheets(
    spec_path: Path,
    out_dir: Path,
    prefix: str | None = None,
    cols: int | None = None,
    rows: int | None = None,
    tile_width: int | None = None,
    portrait_layout: str = "grid6x6",
    jpeg_quality: int = 90,
) -> dict[str, Any]:
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    aspect = spec.get("aspect", "9:16")
    beats: list[dict[str, Any]] = spec.get("beats") or []
    if not beats:
        raise ValueError("Storyboard spec must contain at least one beat in 'beats'.")

    out_dir.mkdir(parents=True, exist_ok=True)
    stem = prefix or spec.get("project_id") or spec_path.stem
    c, r, tw, th, aspect_mode = resolve_geometry(
        aspect=aspect,
        beat_count=len(beats),
        cols=cols,
        rows=rows,
        tile_width=tile_width,
        portrait_layout=portrait_layout,
    )
    tiles_per_sheet = c * r
    num_sheets = math.ceil(len(beats) / tiles_per_sheet)
    sheet_w, sheet_h = c * tw, r * th
    font_size = max(10, min(16, round(min(tw, th) * 0.068)))
    ts_font = load_font(font_size, bold=False)

    sheets_meta: list[dict[str, Any]] = []
    for s_idx in range(1, num_sheets + 1):
        batch = beats[(s_idx - 1) * tiles_per_sheet : s_idx * tiles_per_sheet]
        canvas = Image.new("RGB", (sheet_w, sheet_h), (8, 10, 15))
        tiles_meta = []
        for t_idx, beat in enumerate(batch):
            row_i = t_idx // c
            col_i = t_idx % c
            x0, y0 = col_i * tw, row_i * th
            ts_sec = float(beat.get("timestamp_sec", 0.0))
            ts_label = format_timestamp(ts_sec)

            img_path_str = beat.get("image_path")
            if img_path_str:
                img_path = Path(img_path_str)
                if not img_path.is_absolute():
                    img_path = (spec_path.parent / img_path).resolve()
                with Image.open(img_path) as src_im:
                    fitted = fit_image_no_crop_no_stretch(src_im, tw, th)
                tile_img = draw_top_left_timestamp(fitted, ts_label, ts_font)
            else:
                tile_img = render_schematic_tile(beat, tw, th, aspect_mode, ts_font)

            canvas.paste(tile_img, (x0, y0))
            tiles_meta.append(
                {
                    "index": t_idx,
                    "beat_id": beat.get("beat_id", f"B{t_idx+1:02d}"),
                    "timestamp_sec": ts_sec,
                    "timestamp_label": ts_label,
                    "x": x0,
                    "y": y0,
                    "width": tw,
                    "height": th,
                    "source_mode": "preview_still" if img_path_str else "schematic_beat_card",
                }
            )

        sheet_name = (
            f"{stem}_storyboard_sheet.jpg"
            if num_sheets == 1
            else f"{stem}_storyboard_sheet_{s_idx:02d}.jpg"
        )
        sheet_path = out_dir / sheet_name
        canvas.save(sheet_path, format="JPEG", quality=jpeg_quality, optimize=True)
        sheets_meta.append(
            {
                "sheet_index": s_idx,
                "path": str(sheet_path.resolve()),
                "width": sheet_w,
                "height": sheet_h,
                "file_size_bytes": sheet_path.stat().st_size,
                "tile_count": len(tiles_meta),
                "tiles": tiles_meta,
            }
        )

    approval_manifest = {
        "schema": "cyclops_storyboard_gate_v1",
        "reference_spec": r"C:\AI Video Editor\Refferences\sa1.jpg",
        "project_id": spec.get("project_id", stem),
        "client_name": spec.get("client_name", "unspecified"),
        "aspect_mode": aspect_mode,
        "approval_status": "PENDING_ANKIT_APPROVAL",
        "production_blocked_until_approved": True,
        "approved_by_ankit": False,
        "approved_at_ist": None,
        "geometry": {
            "cols": c,
            "rows": r,
            "tile_width": tw,
            "tile_height": th,
            "padding_px": 0,
            "border_px": 0,
            "edge_to_edge": True,
            "sheet_width": sheet_w,
            "sheet_height": sheet_h,
            "crop_applied": False,
            "stretch_applied": False,
            "timestamp_format": "M:SS",
            "timestamp_position": "top-left",
        },
        "beat_count": len(beats),
        "sheet_count": len(sheets_meta),
        "sheets": sheets_meta,
    }

    manifest_path = out_dir / f"{stem}_storyboard_manifest.json"
    manifest_path.write_text(json.dumps(approval_manifest, indent=2), encoding="utf-8")
    approval_manifest["manifest_path"] = str(manifest_path.resolve())
    return approval_manifest


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build pre-execution storyboard contact sheets matching sa1.jpg for Ankit's approval."
    )
    parser.add_argument("spec", type=Path, help="Path to storyboard spec JSON")
    parser.add_argument("-o", "--out-dir", type=Path, default=Path("."), help="Output directory")
    parser.add_argument("--prefix", type=str, default=None, help="Output file prefix")
    parser.add_argument("--cols", type=int, default=None, help="Override columns")
    parser.add_argument("--rows", type=int, default=None, help="Override rows")
    parser.add_argument("--tile-width", type=int, default=None, help="Override tile width")
    parser.add_argument(
        "--portrait-layout",
        choices=["grid6x6", "wide9x4"],
        default="grid6x6",
        help="Portrait 9:16 preset",
    )
    parser.add_argument("--quality", type=int, default=90, help="JPEG quality")
    args = parser.parse_args()

    result = build_storyboard_sheets(
        spec_path=args.spec,
        out_dir=args.out_dir,
        prefix=args.prefix,
        cols=args.cols,
        rows=args.rows,
        tile_width=args.tile_width,
        portrait_layout=args.portrait_layout,
        jpeg_quality=args.quality,
    )
    print(json.dumps(
        {
            "status": "ok",
            "approval_status": result["approval_status"],
            "aspect_mode": result["aspect_mode"],
            "grid": f"{result['geometry']['cols']}x{result['geometry']['rows']}",
            "tile_size": f"{result['geometry']['tile_width']}x{result['geometry']['tile_height']}",
            "sheet_size": f"{result['geometry']['sheet_width']}x{result['geometry']['sheet_height']}",
            "sheets": [s["path"] for s in result["sheets"]],
            "manifest_path": result["manifest_path"],
        },
        indent=2,
    ))
    return 0


if __name__ == "__main__":
    sys.exit(main())

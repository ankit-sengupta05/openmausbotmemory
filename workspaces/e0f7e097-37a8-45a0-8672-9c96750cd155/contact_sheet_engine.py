r"""
Cyclops Style Lab — Contact Sheet Ingestion & Storyboard Gate Engine
====================================================================
Matches reference format: C:\AI Video Editor\Refferences\sa1.jpg
- Edge-to-edge zero-gap tiles
- Crisp top-left M:SS timestamp per tile (warm yellow #FACC15 with dark outline)
- Token-saving resized grid canvas for BOTH Landscape (16:9) & Portrait (9:16)
- Prohibits frame-by-frame ingestion; cleans up intermediate frame buffers
- Renders pre-execution visual Storyboard Contact Sheets for Ankit's approval
"""

import os
import sys
import json
import math
import glob
import tempfile
import argparse
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps


def get_font(size=14, bold=True):
    candidates = [
        "segoeuib.ttf" if bold else "segoeui.ttf",
        "arialbd.ttf" if bold else "arial.ttf",
        "calibrib.ttf" if bold else "calibri.ttf",
        "consolab.ttf" if bold else "consola.ttf",
    ]
    for name in candidates:
        p = os.path.join(r"C:\Windows\Fonts", name)
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def format_mss(seconds: float) -> str:
    sec = max(0, int(round(seconds)))
    m = sec // 60
    s = sec % 60
    return f"{m}:{s:02d}"


def probe_video(video_path: str) -> dict:
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,duration",
        "-show_entries", "format=duration",
        "-of", "json",
        video_path,
    ]
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(res.stdout)
        stream = (data.get("streams") or [{}])[0]
        fmt = data.get("format") or {}
        w = int(stream.get("width") or 1080)
        h = int(stream.get("height") or 1920)
        dur = float(stream.get("duration") or fmt.get("duration") or 0.0)
        fps_raw = stream.get("r_frame_rate", "30/1")
        if "/" in str(fps_raw):
            num, den = fps_raw.split("/")
            fps = float(num) / max(1.0, float(den))
        else:
            fps = float(fps_raw)
        aspect_mode = "portrait" if h > w else "landscape"
        return {
            "width": w,
            "height": h,
            "duration": dur,
            "fps": round(fps, 2),
            "aspect_mode": aspect_mode,
        }
    except Exception as exc:
        raise RuntimeError(
            f"Could not inspect video dimensions with ffprobe: {video_path}. "
            "Install/repair ffprobe or pass an explicit aspect mode."
        ) from exc


def resolve_grid_and_tile_size(aspect_mode: str, num_tiles: int = 0, cols: int = 0, rows: int = 0):
    """
    Computes token-efficient, readable, aspect-exact tile dimensions and grid layout.
    - Landscape (16:9): defaults to 6x6 (320x180 tiles -> 1920x1080, exact sa1.jpg match),
      6x4 (320x180 -> 1920x720), 5x4 (384x216 -> 1920x864), or 4x3 (420x236 -> 1680x708).
    - Portrait (9:16): defaults to 6x6 (180x320 -> 1080x1920), 6x4 (216x384 -> 1296x1536),
      5x4 (216x384 -> 1080x1536), 6x3 (216x384 -> 1296x1152), or 4x3 (270x480 -> 1080x1440).
    """
    if aspect_mode == "landscape":
        if cols <= 0 or rows <= 0:
            if 0 < num_tiles <= 12:
                cols, rows = 4, max(1, math.ceil(num_tiles / 4))
            elif 0 < num_tiles <= 20:
                cols, rows = 5, max(1, math.ceil(num_tiles / 5))
            elif 0 < num_tiles <= 24:
                cols, rows = 6, 4
            else:
                cols, rows = 6, 6
        tile_w = min(480, max(240, 1920 // cols))
        tile_w -= tile_w % 2
        tile_h = int(round(tile_w * 9 / 16))
        tile_h -= tile_h % 2
    else:
        if cols <= 0 or rows <= 0:
            if 0 < num_tiles <= 12:
                cols, rows = 4, max(1, math.ceil(num_tiles / 4))
            elif 0 < num_tiles <= 18:
                cols, rows = 6, max(1, math.ceil(num_tiles / 6))
            elif 0 < num_tiles <= 20:
                cols, rows = 5, 4
            elif 0 < num_tiles <= 24:
                cols, rows = 6, 4
            else:
                cols, rows = 6, 6
        if cols >= 6:
            tile_w = 180 if rows >= 5 else 216
        elif cols == 5:
            tile_w = 216
        else:
            tile_w = 270
        tile_w -= tile_w % 2
        tile_h = int(round(tile_w * 16 / 9))
        tile_h -= tile_h % 2
    # Keep the whole sheet within 1920px in either dimension, including custom grids.
    # Do not shrink tiles below a readable size: paginate with fewer columns/rows instead.
    ratio = 16 / 9 if aspect_mode == "landscape" else 9 / 16
    max_tile_w = min(1920 // cols, int((1920 * ratio) // rows))
    max_tile_w -= max_tile_w % 2
    if max_tile_w < 96:
        raise ValueError("Requested contact-sheet grid would make tiles too small to read; use fewer columns/rows.")
    tile_w = min(tile_w, max_tile_w)
    tile_w -= tile_w % 2
    tile_h = int(round(tile_w / ratio))
    tile_h -= tile_h % 2
    return cols, rows, tile_w, tile_h


def contain_tile(image: Image.Image, width: int, height: int) -> Image.Image:
    """Fit a tile without cropping or stretching, using neutral letterboxing if needed."""
    fitted = ImageOps.contain(image.convert("RGB"), (width, height), method=Image.Resampling.LANCZOS)
    tile = Image.new("RGB", (width, height), "#05070A")
    tile.paste(fitted, ((width - fitted.width) // 2, (height - fitted.height) // 2))
    return tile


def draw_timestamp_badge(draw: ImageDraw.ImageDraw, x: int, y: int, label: str, font):
    """Draws crisp top-left M:SS timestamp matching sa1.jpg (warm yellow with dark outline)."""
    tx, ty = x + 6, y + 4
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1), (0, 1), (1, 0)]:
        draw.text((tx + dx, ty + dy), label, font=font, fill="#000000")
    draw.text((tx, ty), label, font=font, fill="#FACC15")


def stitch_edge_to_edge_contact_sheet(
    tile_entries: list,
    out_path: str,
    aspect_mode: str = "landscape",
    cols: int = 0,
    rows: int = 0,
    quality: int = 90,
) -> str:
    """
    Stitches [(image_or_path, timestamp_sec_or_label), ...] into an edge-to-edge
    sa1.jpg-style contact sheet with zero gaps and crisp top-left M:SS timestamps.
    """
    cols, rows, tile_w, tile_h = resolve_grid_and_tile_size(
        aspect_mode, num_tiles=len(tile_entries), cols=cols, rows=rows
    )
    canvas_w = cols * tile_w
    canvas_h = rows * tile_h
    sheet = Image.new("RGB", (canvas_w, canvas_h), "#05070A")
    draw = ImageDraw.Draw(sheet)

    font_size = max(
        12,
        min(18, int(tile_h * 0.075) if aspect_mode == "landscape" else int(tile_w * 0.085)),
    )
    font = get_font(size=font_size, bold=True)

    max_slots = cols * rows
    for idx, entry in enumerate(tile_entries[:max_slots]):
        c = idx % cols
        r = idx // cols
        x = c * tile_w
        y = r * tile_h

        img_src, ts_val = entry
        try:
            if isinstance(img_src, Image.Image):
                tile = contain_tile(img_src, tile_w, tile_h)
            elif isinstance(img_src, str) and os.path.exists(img_src):
                with Image.open(img_src) as im:
                    tile = contain_tile(im, tile_w, tile_h)
            else:
                tile = Image.new("RGB", (tile_w, tile_h), "#0B0F17")
            sheet.paste(tile, (x, y))
        except Exception:
            draw.rectangle([x, y, x + tile_w, y + tile_h], fill="#0B0F17")

        label = ts_val if isinstance(ts_val, str) else format_mss(float(ts_val))
        draw_timestamp_badge(draw, x, y, label, font)

    os.makedirs(os.path.dirname(os.path.abspath(out_path)) or ".", exist_ok=True)
    sheet.save(out_path, quality=quality)
    return out_path


def generate_video_contact_sheets(
    video_path: str,
    out_dir: str,
    prefix: str = "",
    aspect: str = "auto",
    cols: int = 0,
    rows: int = 0,
    interval: float = 0.0,
    max_tiles_per_sheet: int = 36,
) -> dict:
    """
    Extracts frames directly into resized, edge-to-edge timestamped contact sheet(s)
    without leaving loose frame-by-frame images behind.
    """
    meta = probe_video(video_path)
    aspect_mode = (
        meta["aspect_mode"]
        if aspect == "auto"
        else ("portrait" if aspect in ("9:16", "portrait") else "landscape")
    )
    duration = max(1.0, meta["duration"])

    if interval <= 0:
        if duration <= 30:
            target_tiles = 18 if aspect_mode == "portrait" else 20
        elif duration <= 90:
            target_tiles = 24
        else:
            target_tiles = 36
        interval = max(0.5, duration / target_tiles)

    timestamps = []
    t = 0.0
    while t < duration - 0.05:
        timestamps.append(round(t, 2))
        t += interval
    if not timestamps:
        timestamps = [0.0]

    stem = prefix or Path(video_path).stem
    os.makedirs(out_dir, exist_ok=True)
    sheet_paths = []

    with tempfile.TemporaryDirectory(prefix="spectra_cs_") as tmp_dir:
        c_def, r_def, tile_w, tile_h = resolve_grid_and_tile_size(
            aspect_mode, num_tiles=min(len(timestamps), max_tiles_per_sheet), cols=cols, rows=rows
        )
        extracted = []
        for idx, ts in enumerate(timestamps):
            tmp_tile = os.path.join(tmp_dir, f"t_{idx:04d}.jpg")
            cmd = [
                "ffmpeg", "-y", "-ss", f"{ts:.2f}", "-i", video_path,
                "-frames:v", "1",
                "-vf", (
                    f"scale={tile_w}:{tile_h}:force_original_aspect_ratio=decrease,"
                    f"pad={tile_w}:{tile_h}:(ow-iw)/2:(oh-ih)/2:color=#05070A"
                ),
                "-q:v", "3", tmp_tile,
            ]
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if os.path.exists(tmp_tile):
                extracted.append((tmp_tile, ts))

        per_sheet = (cols or c_def) * (rows or r_def)
        for page_idx in range(0, max(1, len(extracted)), per_sheet):
            chunk = extracted[page_idx : page_idx + per_sheet]
            if len(extracted) > per_sheet:
                out_name = f"{stem}_contact_sheet_{page_idx // per_sheet + 1:02d}.jpg"
            else:
                out_name = f"{stem}_contact_sheet.jpg"
            out_path = os.path.join(out_dir, out_name)
            stitch_edge_to_edge_contact_sheet(
                chunk,
                out_path,
                aspect_mode=aspect_mode,
                cols=cols or c_def,
                rows=rows or r_def,
            )
            sheet_paths.append(out_path)

    return {
        "video": video_path,
        "meta": meta,
        "aspect_mode": aspect_mode,
        "interval_sec": round(interval, 2),
        "tile_count": len(timestamps),
        "sheets": sheet_paths,
    }


def render_storyboard_contact_sheet(
    storyboard_beats: list,
    out_path: str,
    aspect: str = "portrait",
    cols: int = 0,
    rows: int = 0,
    palette: dict = None,
) -> str:
    """
    Renders a visual Storyboard Contact Sheet Grid (sa1.jpg format) from planned beats
    for Ankit's mandatory pre-execution confirmation before full animation/edit runs.
    """
    aspect_mode = "portrait" if aspect in ("9:16", "portrait") else "landscape"
    cols, rows, tile_w, tile_h = resolve_grid_and_tile_size(
        aspect_mode, num_tiles=max(1, len(storyboard_beats)), cols=cols, rows=rows
    )

    rw, rh = tile_w * 2, tile_h * 2
    pal = palette or {
        "canvas": "#141210",
        "card": "#1E2C3D",
        "accent": "#FF9500",
        "text": "#FAF8F5",
        "muted": "#94A3B8",
    }

    f_tag = get_font(max(14, int(rw * 0.042)), bold=True)
    f_cap = get_font(max(16, int(rw * 0.052)), bold=True)
    f_body = get_font(max(12, int(rw * 0.036)), bold=False)

    tile_entries = []
    for idx, beat in enumerate(storyboard_beats):
        im = Image.new("RGB", (rw, rh), pal.get("canvas", "#141210"))
        d = ImageDraw.Draw(im)

        if aspect_mode == "portrait":
            sx0, sy0, sx1, sy1 = int(rw * 0.06), int(rh * 0.12), int(rw * 0.94), int(rh * 0.80)
        else:
            sx0, sy0, sx1, sy1 = int(rw * 0.05), int(rh * 0.08), int(rw * 0.95), int(rh * 0.92)
        d.rectangle([sx0, sy0, sx1, sy1], outline="#293548", width=2)

        accent = beat.get("accent") or pal.get("accent", "#FF9500")
        cx = rw // 2
        head_y = int(rh * 0.30) if aspect_mode == "portrait" else int(rh * 0.34)
        head_r = int(min(rw, rh) * 0.11)
        d.ellipse(
            [cx - head_r, head_y - head_r, cx + head_r, head_y + head_r],
            fill="#1B222D",
            outline="#334155",
            width=2,
        )

        card_top = int(rh * 0.48) if aspect_mode == "portrait" else int(rh * 0.50)
        card_bot = int(rh * 0.72) if aspect_mode == "portrait" else int(rh * 0.82)
        d.rounded_rectangle(
            [sx0 + 12, card_top, sx1 - 12, card_bot],
            radius=12,
            fill=pal.get("card", "#1E2C3D"),
            outline=accent,
            width=2,
        )

        beat_role = (beat.get("role") or beat.get("title") or f"BEAT {idx+1:02d}").upper()[:28]
        caption = (beat.get("caption") or beat.get("visual") or "Kinetic Callout & Caption").strip()
        motion = (beat.get("motion") or "Spring In 19f").strip()

        d.text((sx0 + 22, card_top + 12), beat_role, font=f_tag, fill=accent)

        words = caption.split()
        lines, cur = [], ""
        max_chars = 22 if aspect_mode == "portrait" else 34
        for w_tok in words:
            if len(cur) + len(w_tok) + 1 <= max_chars:
                cur = (cur + " " + w_tok).strip()
            else:
                if cur:
                    lines.append(cur)
                cur = w_tok
        if cur:
            lines.append(cur)
        for li, line_txt in enumerate(lines[:3]):
            d.text(
                (sx0 + 22, card_top + 42 + li * (f_cap.size + 6)),
                line_txt,
                font=f_cap,
                fill=pal.get("text", "#FAF8F5"),
            )

        d.text((sx0 + 22, card_bot - 26), motion[:36], font=f_body, fill=pal.get("muted", "#94A3B8"))

        ts_label = beat.get("timecode") or beat.get("time")
        if ts_label is None:
            ts_label = format_mss(idx * 3)
        tile_entries.append((im, ts_label))

    return stitch_edge_to_edge_contact_sheet(
        tile_entries, out_path, aspect_mode=aspect_mode, cols=cols, rows=rows
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Spectra Contact Sheet Ingestion & Storyboard Engine (sa1.jpg Spec)"
    )
    parser.add_argument("--mode", choices=["ingest", "storyboard"], default="ingest")
    parser.add_argument("--input", "-i", help="Video file, folder of videos, or storyboard JSON file")
    parser.add_argument("--output", "-o", default="contact_sheets", help="Output folder (ingest) or image path (storyboard)")
    parser.add_argument("--aspect", choices=["auto", "landscape", "portrait", "16:9", "9:16"], default="auto")
    parser.add_argument("--cols", type=int, default=0)
    parser.add_argument("--rows", type=int, default=0)
    parser.add_argument("--interval", type=float, default=0.0, help="Sampling interval in seconds (0=auto)")
    args = parser.parse_args()

    if args.mode == "ingest":
        if not args.input:
            sys.exit("ERROR: --input video or folder required for ingest mode")
        targets = []
        if os.path.isfile(args.input):
            targets = [args.input]
        elif os.path.isdir(args.input):
            for ext in ("*.mp4", "*.mov", "*.mkv", "*.webm"):
                targets.extend(glob.glob(os.path.join(args.input, "**", ext), recursive=True))
        results = []
        for vid in targets:
            res = generate_video_contact_sheets(
                vid,
                args.output,
                aspect=args.aspect,
                cols=args.cols,
                rows=args.rows,
                interval=args.interval,
            )
            results.append(res)
            print(f"[+] {Path(vid).name} ({res['aspect_mode']}) -> {res['sheets']}")
        if not results:
            print("[!] No video files found.")
    else:
        if not args.input or not os.path.exists(args.input):
            sys.exit("ERROR: --input storyboard JSON file required for storyboard mode")
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)
        beats = data.get("beats", data) if isinstance(data, dict) else data
        aspect = args.aspect
        if aspect == "auto":
            aspect = data.get("aspect") if isinstance(data, dict) else None
            if aspect not in ("landscape", "portrait", "16:9", "9:16"):
                sys.exit("ERROR: storyboard --aspect auto requires top-level JSON 'aspect' set to landscape/16:9 or portrait/9:16; otherwise pass --aspect explicitly")
        asp = "landscape" if aspect in ("landscape", "16:9") else "portrait"
        out_img = (
            args.output
            if args.output.lower().endswith((".jpg", ".png"))
            else os.path.join(args.output, "storyboard_contact_sheet.jpg")
        )
        res_path = render_storyboard_contact_sheet(
            beats, out_img, aspect=asp, cols=args.cols, rows=args.rows
        )
        print(f"[+] Storyboard Contact Sheet -> {res_path}")

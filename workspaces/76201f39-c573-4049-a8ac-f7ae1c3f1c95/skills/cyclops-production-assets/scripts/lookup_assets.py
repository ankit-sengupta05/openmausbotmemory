#!/usr/bin/env python3
r"""
Low-token query tool over the verified C:\Users\Lenovo\Documents\Projects\Assets catalog (2,232 files).
Usage examples:
  python lookup_assets.py --cat sfx --q click --max-dur 2.0
  python lookup_assets.py --cat overlays --alpha --limit 20
  python lookup_assets.py --joseph-picks
  python lookup_assets.py --folders --q sfx
"""
import argparse
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DATA_JSONL = Path(__file__).resolve().parent.parent / "data" / "inventory.jsonl"
ASSETS_ROOT = Path(r"C:\Users\Lenovo\Documents\Projects\Assets")

CAT_ALIASES = {
    "3d": "3D Objects & Models",
    "sfx": "Sound Effects (SFX)",
    "sound": "Sound Effects (SFX)",
    "music": "Music & Viral Audio Beds",
    "song": "Music & Viral Audio Beds",
    "bgm": "Music & Viral Audio Beds",
    "overlays": "Motion Graphics Overlays & Shapes",
    "overlay": "Motion Graphics Overlays & Shapes",
    "bg": "Animated Backgrounds & Textures",
    "backgrounds": "Animated Backgrounds & Textures",
    "textures": "Animated Backgrounds & Textures",
    "grain": "Film Grain, Texture & Light Leaks",
    "leaks": "Film Grain, Texture & Light Leaks",
    "green": "Green Screen & Stock Animations",
    "emojis": "Emojis & Reaction Graphics",
    "gifs": "Emojis & Reaction Graphics",
    "fonts": "Typography & Fonts",
    "luts": "Color Grading (LUTs)",
    "icons": "Icons & UI Elements",
    "presets": "Presets & Expressions",
    "archives": "Archives & Project Documentation",
    "docs": "Archives & Project Documentation",
}


def load_items():
    items = []
    with open(DATA_JSONL, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                items.append(json.loads(line))
    return items


def main():
    ap = argparse.ArgumentParser(description="Low-token lookup across Cyclops Production Assets (2,232 files)")
    ap.add_argument("--cat", help="Category alias or substring (sfx, music, overlays, bg, grain, green, emojis, fonts, luts, icons, presets, 3d, docs)")
    ap.add_argument("--folder", help="Subfolder substring filter")
    ap.add_argument("--q", help="Case-insensitive keyword in name/rel/subCategory/description")
    ap.add_argument("--ext", help="Extension filter e.g. .wav .mp3 .mov .png .otf .cube")
    ap.add_argument("--max-dur", type=float, help="Maximum media duration in seconds")
    ap.add_argument("--min-dur", type=float, help="Minimum media duration in seconds")
    ap.add_argument("--alpha", action="store_true", help="Only transparent RGBA/Alpha assets")
    ap.add_argument("--no-mirrors", action="store_true", default=True, help="Skip exact Nox Pack duplicate mirrors (default: True)")
    ap.add_argument("--include-mirrors", action="store_true", help="Include mirror duplicates")
    ap.add_argument("--joseph-picks", action="store_true", help="Curated clean minimal picks aligned to Joseph Eid style")
    ap.add_argument("--folders", action="store_true", help="List matching folders instead of files")
    ap.add_argument("--limit", type=int, default=25, help="Max rows printed (default 25)")
    args = ap.parse_args()

    items = load_items()

    if args.folders:
        folders = {}
        for r in items:
            fld = r["folder"]
            if args.q and args.q.lower() not in fld.lower():
                continue
            folders.setdefault(fld, [0, set()])
            folders[fld][0] += 1
            folders[fld][1].add(r["category"])
        print("| Folder | Count | Categories |")
        print("|---|---:|---|")
        for fld, (cnt, cats) in sorted(folders.items())[: args.limit]:
            print(f"| `{fld}` | {cnt} | {', '.join(sorted(cats))} |")
        return

    if args.joseph_picks:
        picks = []
        for r in items:
            if r.get("mirrorOf"):
                continue
            rl = r["rel"].lower()
            if (
                r["category"] == "Icons & UI Elements"
                or ("motionix" in rl and any(k in rl for k in ("whooshes", "clicks", "pop", "risers", "camera shutters")))
                or ("30+ ui sfx" in rl and any(k in rl for k in ("click", "pop", "toggle", "button", "notification")))
                or ("topography_" in rl or "paper" in rl or "dots" in rl or "chalk" in rl)
                or (r["category"] == "Motion Graphics Overlays & Shapes" and rl.startswith("assets/overlays/") and any(k in rl for k in ("circle", "arrow", "check", "x.")))
                or (r["category"] == "Typography & Fonts" and any(k in rl for k in ("sf-pro", "montserrat", "helvetica", "general-sans", "gotham")))
            ):
                picks.append(r)
        items = picks

    if args.cat:
        target = CAT_ALIASES.get(args.cat.lower(), args.cat).lower()
        items = [r for r in items if target in r["category"].lower()]

    if args.folder:
        items = [r for r in items if args.folder.lower() in r["folder"].lower()]

    if args.q:
        ql = args.q.lower()
        items = [r for r in items if ql in (r["rel"] + " " + r["subCategory"] + " " + r["description"]).lower()]

    if args.ext:
        ex = args.ext.lower() if args.ext.startswith(".") else "." + args.ext.lower()
        items = [r for r in items if r["ext"].lower() == ex]

    if args.max_dur is not None:
        items = [r for r in items if r.get("duration_s") is not None and r["duration_s"] <= args.max_dur]

    if args.min_dur is not None:
        items = [r for r in items if r.get("duration_s") is not None and r["duration_s"] >= args.min_dur]

    if args.alpha:
        items = [r for r in items if r.get("has_alpha") or r.get("has_alpha_stream") or "alpha" in str(r.get("bg_type", "")).lower()]

    if not args.include_mirrors and args.no_mirrors:
        items = [r for r in items if not r.get("mirrorOf")]

    total = len(items)
    shown = items[: args.limit]
    print(f"Matches: {total} (showing {len(shown)}) | Root: {ASSETS_ROOT}")
    print("| Rel Path | Dur / Peak / Hits | Specs | mtime | Pipeline & Usage |")
    print("|---|---|---|---|---|")
    for r in shown:
        ts_bits = []
        if r.get("dur_tc"):
            ts_bits.append(f"dur={r['dur_tc']}({r.get('frames_30fps','-')}f)")
        if r.get("peak_tc"):
            ts_bits.append(f"pk@{r['peak_tc']}({r.get('peak_dbfs')}dB)")
        if r.get("hits"):
            ts_bits.append(f"hits[{r.get('burst_count')}]: {'; '.join(r['hits'][:4])}")
        ts = " · ".join(ts_bits) or "-"
        sp = f"{r['width']}x{r['height']}" if r.get("width") and r.get("height") else r.get("font_family") or r.get("lut_grid") or r["ext"]
        if r.get("bg_type"):
            sp += f" ({r['bg_type']})"
        print(f"| `{r['rel']}` | {ts} | {sp} | {r['mtime']} | {r['description']} |")


if __name__ == "__main__":
    main()

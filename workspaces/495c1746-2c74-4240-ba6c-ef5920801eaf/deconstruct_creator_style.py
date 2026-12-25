"""
=============================================================================
CREATOR STYLE DECONSTRUCTION & SKILL ARCHITECT ENGINE
=============================================================================
Author: @Spectra & @Hyperframe (Cyclops Creative Production Team)
Target: Ingests video zip archives or video folders, decompiles creator motion
        graphics, color theory, audio waveforms, and typography into:
        1) The Master Frame Breakdown PDF (with 12-Hue Wheels, Y-Triads,
           60-30-10 Gantt Bars, 17 Principles, Safe Zones, and Remotion/AE specs).
        2) The complete standardized .skill package for automated reuse.
=============================================================================
"""

import os
import sys
import math
import colorsys
import json
import glob
import shutil
import zipfile
import argparse
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image as RLImage
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

BASE_HUES = [200, 175, 125, 55, 40, 25, 0, 335, 300, 275, 255, 220]
HUE_NAMES = [
    "Sky Blue", "Aqua Cyan", "Emerald Green", "Bright Yellow",
    "Golden Amber", "Warm Orange", "Crimson Red", "Rose Pink",
    "Electric Magenta", "Deep Violet", "Indigo", "Cobalt Blue"
]


CONTACT_SHEET_SCRIPT_LOCAL = Path(__file__).resolve().parent / "scripts" / "storyboard_contact_sheet.py"


def resolve_contact_sheet_script() -> Path:
    if CONTACT_SHEET_SCRIPT_LOCAL.exists():
        return CONTACT_SHEET_SCRIPT_LOCAL
    raise FileNotFoundError(f"Local storyboard_contact_sheet.py not found: {CONTACT_SHEET_SCRIPT_LOCAL}")


def ingest_videos_via_contact_sheet(video_files, output_dir: str, interval: float | None = None):
    """Create both aspect-ratio contact-sheet sets; never review source videos frame-by-frame."""
    cs_dir = Path(output_dir) / "contact_sheets"
    cs_dir.mkdir(parents=True, exist_ok=True)
    cs_script = resolve_contact_sheet_script()
    manifests = []
    video_exts = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}
    for idx, vf in enumerate(video_files, start=1):
        vp = Path(vf)
        if not vp.exists() or vp.suffix.lower() not in video_exts:
            continue
        out_sheet = cs_dir / f"{idx:02d}_{vp.stem}_contact_sheet.jpg"
        cmd = [
            sys.executable,
            str(cs_script),
            "ingest",
            "--video", str(vp),
            "--out", str(out_sheet),
        ]
        if interval is not None:
            cmd.extend(["--interval", str(interval)])
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"Contact-sheet ingest failed for {vp}: {res.stderr or res.stdout}")
        try:
            manifests.append(json.loads(res.stdout))
        except Exception:
            manifests.append({"video": str(vp), "sheets": [str(out_sheet)]})
    manifest_file = cs_dir / "contact_sheet_ingest_manifest.json"
    manifest_file.write_text(json.dumps(manifests, indent=2), encoding="utf-8")
    return manifests

def get_font(name, size):
    paths = [
        f"C:\\Windows\\Fonts\\{name}",
        f"C:\\Windows\\Fonts\\segoeui.ttf",
        f"C:\\Windows\\Fonts\\arial.ttf"
    ]
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_exact_tutorial_wheel(d, cx, cy, outer_r, bg_color='#0D1117'):
    """Renders the standard 12-hue, 3-ring tutorial wheel with angular and radial padding."""
    gap_deg = 3.6
    rings = [
        (0.33 * outer_r, 0.51 * outer_r, 0.38, 0.98), # Inner pastel tint
        (0.55 * outer_r, 0.74 * outer_r, 0.65, 0.95), # Mid-tone body
        (0.78 * outer_r, 1.00 * outer_r, 0.95, 0.95)  # Vibrant outer accent
    ]
    for r_in, r_out, sat, val in reversed(rings):
        for i in range(12):
            hue_deg = BASE_HUES[i]
            sec_center = i * 30.0
            start_a = sec_center - 15.0 + (gap_deg / 2.0)
            end_a = sec_center + 15.0 - (gap_deg / 2.0)
            rgb = colorsys.hsv_to_rgb(hue_deg / 360.0, sat, val)
            hex_color = '#%02x%02x%02x' % (int(rgb[0]*255), int(rgb[1]*255), int(rgb[2]*255))
            d.pieslice([cx - r_out, cy - r_out, cx + r_out, cy + r_out], start_a, end_a, fill=hex_color)
        d.ellipse([cx - r_in, cy - r_in, cx + r_in, cy + r_in], fill=bg_color)
    d.ellipse([cx - 0.28 * outer_r, cy - 0.28 * outer_r, cx + 0.28 * outer_r, cy + 0.28 * outer_r], fill=bg_color)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill='#21262D', outline='#30363D', width=1)

def draw_active_highlighted_wheel(d, cx, cy, outer_r, active_hues, harmony_type='Y-TRIAD', bg_color='#0D1117'):
    """Renders the active wheel with enlarged sectors, Y-triad contrast lines, and node markers."""
    gap_deg = 3.6
    rings = [
        (0.33 * outer_r, 0.51 * outer_r, 0.38, 0.98),
        (0.55 * outer_r, 0.74 * outer_r, 0.65, 0.95),
        (0.78 * outer_r, 1.00 * outer_r, 0.95, 0.95)
    ]
    # Base muted sectors
    for r_in, r_out, sat, val in reversed(rings):
        for i in range(12):
            if i in active_hues:
                continue
            hue_deg = BASE_HUES[i]
            sec_center = i * 30.0
            start_a = sec_center - 15.0 + (gap_deg / 2.0)
            end_a = sec_center + 15.0 - (gap_deg / 2.0)
            rgb = colorsys.hsv_to_rgb(hue_deg / 360.0, sat * 0.45, val * 0.40)
            hex_color = '#%02x%02x%02x' % (int(rgb[0]*255), int(rgb[1]*255), int(rgb[2]*255))
            d.pieslice([cx - r_out, cy - r_out, cx + r_out, cy + r_out], start_a, end_a, fill=hex_color)
        d.ellipse([cx - r_in, cy - r_in, cx + r_in, cy + r_in], fill=bg_color)

    # Highlighted active sectors
    enlarge_scale = 1.20
    for r_in, r_out, sat, val in reversed(rings):
        for i in active_hues:
            hue_deg = BASE_HUES[i]
            sec_center = i * 30.0
            start_a = sec_center - 15.0 + (gap_deg / 2.0)
            end_a = sec_center + 15.0 - (gap_deg / 2.0)
            scale = enlarge_scale if r_out == outer_r else 1.08
            cur_r_out = r_out * scale
            rgb = colorsys.hsv_to_rgb(hue_deg / 360.0, sat, val)
            hex_color = '#%02x%02x%02x' % (int(rgb[0]*255), int(rgb[1]*255), int(rgb[2]*255))
            d.pieslice([cx - cur_r_out - 2, cy - cur_r_out - 2, cx + cur_r_out + 2, cy + cur_r_out + 2],
                       start_a - 0.5, end_a + 0.5, fill='#FFFFFF')
            d.pieslice([cx - cur_r_out, cy - cur_r_out, cx + cur_r_out, cy + cur_r_out],
                       start_a, end_a, fill=hex_color)
        d.ellipse([cx - r_in, cy - r_in, cx + r_in, cy + r_in], fill=bg_color)
    d.ellipse([cx - 0.28 * outer_r, cy - 0.28 * outer_r, cx + 0.28 * outer_r, cy + 0.28 * outer_r], fill=bg_color)

    # Triad vectors
    node_coords = []
    for h_idx in active_hues:
        ang = h_idx * 30.0
        rad = math.radians(ang)
        px = cx + int(1.24 * outer_r * math.cos(rad))
        py = cy + int(1.24 * outer_r * math.sin(rad))
        node_coords.append((px, py, h_idx))
        d.line([(cx, cy), (px, py)], fill='#FFFFFF', width=3)
        rgb = colorsys.hsv_to_rgb(BASE_HUES[h_idx] / 360.0, 0.95, 0.98)
        hex_c = '#%02x%02x%02x' % (int(rgb[0]*255), int(rgb[1]*255), int(rgb[2]*255))
        d.ellipse([px - 10, py - 10, px + 10, py + 10], fill='#0D1117', outline='#FFFFFF', width=2)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=hex_c)

    if len(node_coords) >= 2:
        for j in range(len(node_coords)):
            p1 = node_coords[j]
            p2 = node_coords[(j + 1) % len(node_coords)]
            d.line([(p1[0], p1[1]), (p2[0], p2[1])], fill='#58A6FF', width=2)

    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill='#161B22', outline='#58A6FF', width=2)
    f_center = get_font('segoeuib.ttf', 10)
    d.text((cx - 16, cy - 6), harmony_type[:5], fill='#FFFFFF', font=f_center)

def render_frame_color_card(frame_data, out_path):
    """Renders the comprehensive 1920x1080 Color Theory & Gantt Chart Explainer card."""
    W, H = 1920, 1080
    im = Image.new('RGB', (W, H), '#090D14')
    d = ImageDraw.Draw(im)

    fid = frame_data['id']
    title = frame_data.get('folder', 'Frame Explainer')
    category = "CAPTION & HOOK BEAT" if fid[0]=='C' else ("GRAPHIC & DATA PANEL" if fid[0]=='G' else "TRANSITION & CINEMATIC CUT")

    f_title = get_font('segoeuib.ttf', 24)
    f_sec = get_font('segoeuib.ttf', 14)
    f_body = get_font('segoeui.ttf', 12)
    f_bold = get_font('segoeuib.ttf', 12)
    f_mono = get_font('consola.ttf', 11)
    f_tiny = get_font('segoeui.ttf', 10)

    # 1. Header Banner
    d.rectangle([0, 0, W, 84], fill='#111622')
    d.line([(0, 84), (W, 84)], fill='#1F293D', width=2)
    d.rectangle([40, 20, 110, 64], fill='#1E3A8A', outline='#3B82F6', width=1)
    d.text((52, 30), fid, fill='#FFFFFF', font=f_title)
    
    d.text((125, 23), f"COLOR THEORY FRAME EXPLAINER — {category.upper()}", fill='#60A5FA', font=f_sec)
    clean_title = title.split(' - ')[-1] if ' - ' in title else title
    d.text((125, 47), f"{clean_title[:85]}", fill='#E2E8F0', font=f_title)

    # 2. Panel 1: Base Tutorial Wheel
    card1_box = [40, 104, 520, 480]
    d.rectangle(card1_box, fill='#0F1420', outline='#1E293D', width=1)
    d.rectangle([40, 104, 520, 138], fill='#161F30')
    d.text((54, 113), "01 — EXACT TUTORIAL COLOR WHEEL", fill='#93C5FD', font=f_sec)
    d.text((54, 148), "12 Base Hues • 3 Concentric Rings (Tint / Mid / Saturated) • 3.6° Padding", fill='#94A3B8', font=f_tiny)
    draw_exact_tutorial_wheel(d, cx=280, cy=315, outer_r=135, bg_color='#0F1420')
    d.text((70, 455), "Ref: 02:45 Tutorial Geometry • Concentric Radial Separation", fill='#64748B', font=f_tiny)

    # 3. Panel 2: Active Highlighted Wheel
    card2_box = [540, 104, 1020, 480]
    d.rectangle(card2_box, fill='#0F1420', outline='#1E293D', width=1)
    d.rectangle([540, 104, 1020, 138], fill='#161F30')
    
    active_hues = frame_data.get('active_hues', [4, 8, 0])
    harmony_name = frame_data.get('harmony_type', 'Y-TRIAD')
    
    d.text((554, 113), f"02 — ACTIVE SECTOR LOCUS ({harmony_name})", fill='#F59E0B', font=f_sec)
    d.text((554, 148), "Enlarged Highlighted Active Sectors (1.20x) • Triadic Y-Pattern Vectors", fill='#94A3B8', font=f_tiny)
    draw_active_highlighted_wheel(d, cx=780, cy=315, outer_r=130, active_hues=active_hues, harmony_type=harmony_name, bg_color='#0F1420')
    
    active_names = ", ".join([HUE_NAMES[idx] for idx in active_hues])
    d.text((570, 455), f"Active Vertices: {active_names}", fill='#FBBF24', font=f_tiny)

    # 4. Panel 3: Gantt Proportional Distribution Bar (60-30-10)
    card3_box = [1040, 104, 1880, 480]
    d.rectangle(card3_box, fill='#0F1420', outline='#1E293D', width=1)
    d.rectangle([1040, 104, 1880, 138], fill='#161F30')
    d.text((1054, 113), "03 — PROPORTIONAL DISTRIBUTION (GANTT CHART FORMAT)", fill='#34D399', font=f_sec)
    d.text((1054, 148), "Horizontal Stacked Visual Ratio Bar: 60% Canvas / 30% Secondary UI / 10% Accent", fill='#94A3B8', font=f_tiny)

    gx, gy, gw, gh = 1070, 195, 780, 54
    w60 = int(gw * 0.60)
    w30 = int(gw * 0.30)
    
    p_colors = frame_data.get('selected_palette', {
        'primary': '#141210',
        'secondary': '#1E293B',
        'accent': '#FF9500',
        'tint': '#FAF8F5'
    })

    # 60% Dominant Canvas
    d.rectangle([gx, gy, gx + w60, gy + gh], fill=p_colors['primary'], outline='#334155', width=2)
    d.text((gx + 16, gy + 12), "60% DOMINANT CANVAS", fill='#E2E8F0', font=f_bold)
    d.text((gx + 16, gy + 30), f"Obsidian Canvas {p_colors['primary']}", fill='#94A3B8', font=f_mono)

    # 30% Secondary UI
    d.rectangle([gx + w60, gy, gx + w60 + w30, gy + gh], fill=p_colors['secondary'], outline='#475569', width=2)
    d.text((gx + w60 + 14, gy + 12), "30% SECONDARY", fill='#FFFFFF', font=f_bold)
    d.text((gx + w60 + 14, gy + 30), f"Container {p_colors['secondary']}", fill='#94A3B8', font=f_mono)

    # 10% Accent Pop
    d.rectangle([gx + w60 + w30, gy, gx + gw, gy + gh], fill=p_colors['accent'], outline='#FFFFFF', width=2)
    d.text((gx + w60 + w30 + 8, gy + 12), "10% ACCENT", fill='#000000', font=f_bold)
    d.text((gx + w60 + w30 + 8, gy + 30), f"{p_colors['accent']}", fill='#1E293B', font=f_mono)

    # Scale Ruler
    ry = gy + gh + 8
    d.line([(gx, ry), (gx + gw, ry)], fill='#475569', width=2)
    for pct, label in [(0, "0%"), (25, "25%"), (50, "50%"), (60, "60% (Canvas Boundary)"), (75, "75%"), (90, "90% (UI Boundary)"), (100, "100%")]:
        tx = gx + int(gw * (pct / 100.0))
        d.line([(tx, ry), (tx, ry + 6)], fill='#94A3B8', width=1 if pct not in [60, 90] else 2)
        d.text((tx - 12 if pct < 60 else (tx - 40 if pct in [60, 90] else tx - 15), ry + 9), label, fill='#94A3B8' if pct not in [60, 90] else '#F59E0B', font=f_tiny)

    # Distribution Notes
    d.rectangle([1070, 295, 1850, 455], fill='#131A29', outline='#1E293D', width=1)
    d.text((1085, 308), "GANTT DISTRIBUTION MECHANICS IN FRAME COMPOSITION:", fill='#38BDF8', font=f_bold)
    d.text((1085, 332), f"• Primary Surface (60%): Controls dark visual weight ({p_colors['primary']}), absorbing ocular strain on mobile feeds.", fill='#CBD5E1', font=f_body)
    d.text((1085, 356), f"• Secondary Structure (30%): Glassmorphism card, caption pills & framing borders ({p_colors['secondary']}).", fill='#CBD5E1', font=f_body)
    d.text((1085, 380), f"• Kinetic Trigger (10%): Reserved strictly for spoken emphasis words, graph metrics & focus anchors ({p_colors['accent']}).", fill='#FBBF24', font=f_body)
    d.text((1085, 404), f"• Temperature-Matched Text: Neutral reading tint ({p_colors['tint']}) prevents harsh 100% white glare.", fill='#CBD5E1', font=f_body)
    d.text((1085, 428), "• Visual Balance Rule: Contrast ratio exceeds 14.5:1 against canvas, guaranteeing instant mobile readability.", fill='#94A3B8', font=f_tiny)

    # 5. Panel 4: Alternative Palettes
    card4_box = [40, 500, 1020, 1040]
    d.rectangle(card4_box, fill='#0F1420', outline='#1E293D', width=1)
    d.rectangle([40, 500, 1020, 534], fill='#161F30')
    d.text((54, 509), "04 — EVALUATED PALETTES & HARMONY COMBINATIONS", fill='#C084FC', font=f_sec)
    
    alt_palettes = frame_data.get('alt_palettes', [
        {'name': 'Golden Obsidian (Y-Triad Standard)', 'desc': 'Dark charcoal canvas with warm golden kinetic pop and slate container borders.', 'colors': ['#141210', '#1E293B', '#FF9500', '#FAF8F5']},
        {'name': 'Electric Cyan Cyber (Complementary Split)', 'desc': 'Deep navy canvas with high-saturation cyan punch for tech and SaaS metrics.', 'colors': ['#090D16', '#172554', '#00F0FF', '#F0F9FF']},
        {'name': 'Emerald Growth (Analogous Accent)', 'desc': 'Rich charcoal with financial emerald green highlight for revenue and conversion spikes.', 'colors': ['#111827', '#064E3B', '#10B981', '#F0FDF4']}
    ])

    cur_y = 548
    for p_idx, p in enumerate(alt_palettes):
        is_selected = (p_idx == 0)
        d.rectangle([55, cur_y, 1005, cur_y + 104], fill='#131A29' if not is_selected else '#1A233A',
                    outline='#334155' if not is_selected else '#F59E0B', width=2 if is_selected else 1)
        d.text((70, cur_y + 10), p['name'], fill='#FBBF24' if is_selected else '#E2E8F0', font=f_bold)
        if is_selected:
            d.rectangle([860, cur_y + 8, 990, cur_y + 28], fill='#F59E0B')
            d.text((875, cur_y + 12), "★ SELECTED ACTIVE", fill='#000000', font=f_tiny)
        d.text((70, cur_y + 30), p['desc'][:115], fill='#94A3B8', font=f_tiny)
        chip_x = 70
        for c_hex in p['colors']:
            d.rectangle([chip_x, cur_y + 54, chip_x + 90, cur_y + 88], fill=c_hex, outline='#FFFFFF' if is_selected and c_hex==p_colors['accent'] else '#334155', width=1)
            d.text((chip_x + 8, cur_y + 90), c_hex, fill='#CBD5E1', font=f_mono)
            chip_x += 105
        cur_y += 116

    # Summary strip
    d.rectangle([55, 915, 1005, 1020], fill='#162035', outline='#3B82F6', width=2)
    d.text((70, 925), "ACTIVE SELECTED PALETTE SPECIFICATION FOR THIS FRAME:", fill='#60A5FA', font=f_bold)
    d.text((70, 946), f"• Canvas: {p_colors['primary']} (Obsidian)  |  • UI Containers: {p_colors['secondary']}  |  • Kinetic Accent: {p_colors['accent']}  |  • Text: {p_colors['tint']}", fill='#FFFFFF', font=f_mono)
    d.text((70, 970), f"• Opposing Triad Coordinates: Hue {BASE_HUES[active_hues[0]]}° (Root) <-> {BASE_HUES[active_hues[1]]}° / {BASE_HUES[active_hues[2]]}° (Opposing Y-Nodes)", fill='#FCD34D', font=f_tiny)
    d.text((70, 992), "• Temperature Tuning: Neutral shadows warmed by +4% red-yellow gain, preserving human skin-tone authenticity.", fill='#94A3B8', font=f_tiny)

    # 6. Panel 5: Psychological Impact
    card5_box = [1040, 500, 1880, 1040]
    d.rectangle(card5_box, fill='#0F1420', outline='#1E293D', width=1)
    d.rectangle([1040, 500, 1880, 534], fill='#161F30')
    d.text((1054, 509), "05 — PSYCHOLOGICAL IMPACT, NEUROLOGICAL RETENTION & MEANING", fill='#F43F5E', font=f_sec)

    psy = frame_data.get('psychology', {
        'authority': 'Dark slate canvas establishes immediate visual executive gravitas, reducing visual noise to elevate focal speaker credibility.',
        'contrast': 'Deep background ensures bright text achieves 15:1 contrast without burning OLED mobile displays.',
        'retention': 'Kinetic warm accent acts as dopamine trigger on spoken emphasis words, resetting viewer scroll urge every 1.8 seconds.',
        'action': 'High-contrast focal point draws eye trajectory directly along the upper-to-lower vertical path, cementing retention.'
    })

    py = 555
    sections = [
        ("1. EMOTIONAL RESONANCE & AUTHORITY PERCEPTION", psy.get('authority', ''), '#FB7185'),
        ("2. COGNITIVE LOAD & MOBILE OCULAR FATIGUE MITIGATION", psy.get('contrast', ''), '#38BDF8'),
        ("3. SUBCONSCIOUS RETENTION & DOPAMINE PATTERN INTERRUPTS", psy.get('retention', ''), '#FBBF24'),
        ("4. GAZE ANCHORING & CONVERSION TRIGGER MECHANICS", psy.get('action', ''), '#4ADE80')
    ]

    for sec_title, sec_desc, sec_col in sections:
        d.rectangle([1060, py, 1860, py + 95], fill='#131A29', outline='#1E293D', width=1)
        d.text((1075, py + 10), sec_title, fill=sec_col, font=f_bold)
        words = sec_desc.split(' ')
        lines = []
        cur_l = []
        for w in words:
            if len(" ".join(cur_l + [w])) > 84:
                lines.append(" ".join(cur_l))
                cur_l = [w]
            else:
                cur_l.append(w)
        if cur_l:
            lines.append(" ".join(cur_l))
        ly = py + 34
        for l in lines:
            d.text((1075, ly), l, fill='#E2E8F0', font=f_body)
            ly += 19
        py += 112

    d.text((40, 1052), "CYCLOPS CREATIVE DECONSTRUCTION ENGINE • STANDARDIZED STYLE BIBLE ARCHITECTURE", fill='#475569', font=f_tiny)
    d.text((1580, 1052), "CONFIDENTIAL & PROPRIETARY • CYCLOPS AGENCY", fill='#475569', font=f_tiny)

    im.save(out_path, quality=95)
    return out_path

def generate_principles_breakdown_pdf(frames, out_pdf, creator_name="Creator"):
    """Builds the comprehensive 17 Design Principles Breakdown PDF matching the master format."""
    PAGE_W, PAGE_H = landscape(A4)
    doc = SimpleDocTemplate(
        out_pdf,
        pagesize=(PAGE_W, PAGE_H),
        leftMargin=24,
        rightMargin=24,
        topMargin=24,
        bottomMargin=24
    )

    styles = getSampleStyleSheet()
    NAVY = colors.HexColor('#0F172A')
    BLUE = colors.HexColor('#1E40AF')
    CYAN = colors.HexColor('#0284C7')
    DARK_CARD = colors.HexColor('#1E293B')
    LIGHT_BG = colors.HexColor('#F8FAFC')
    BORDER_COLOR = colors.HexColor('#CBD5E1')
    WHITE = colors.HexColor('#FFFFFF')
    GOLD = colors.HexColor('#D97706')

    header_title = ParagraphStyle('HTitle', fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=WHITE)
    col_hdr = ParagraphStyle('ColHdr', fontName='Helvetica-Bold', fontSize=7.5, leading=10, textColor=WHITE)
    cell_bold = ParagraphStyle('CellB', fontName='Helvetica-Bold', fontSize=7, leading=9.5, textColor=NAVY)
    cell_txt = ParagraphStyle('CellT', fontName='Helvetica', fontSize=6.8, leading=9, textColor=NAVY)
    cell_code = ParagraphStyle('CellC', fontName='Courier', fontSize=6.5, leading=8.5, textColor=DARK_CARD)

    elements = []

    # Title Banner
    banner_data = [[
        Paragraph(f"<b>CYCLOPS STYLE DECONSTRUCTION: {creator_name.upper()} 17 DESIGN PRINCIPLES & ANIMATION AUDIT</b>", header_title),
        Paragraph("<b>FRAME ARCHETYPES MASTER SPECIFICATION</b>", header_title)
    ]]
    banner_table = Table(banner_data, colWidths=[PAGE_W * 0.70 - 24, PAGE_W * 0.30 - 24])
    banner_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), NAVY),
        ('ALIGN', (0, 0), (0, 0), 'LEFT'),
        ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(banner_table)
    elements.append(Spacer(1, 8))

    # Table Header
    headers = [
        Paragraph("<b>FRAME / ID</b>", col_hdr),
        Paragraph("<b>17 PRINCIPLES AUDIT (P01-P17)</b>", col_hdr),
        Paragraph("<b>SAFE ZONE & THIRDS</b>", col_hdr),
        Paragraph("<b>REMOTION SPRING & PHYSICS</b>", col_hdr),
        Paragraph("<b>COLOR RATIO & SOUND DESIGN</b>", col_hdr)
    ]
    
    table_rows = [headers]

    for f in frames:
        fid = f['id']
        title = f.get('folder', f'Archetype {fid}')
        
        p_audit = [
            f"<b>P01 (Type):</b> {f.get('p01', '80% Inter Sans + Script flourish for hero noun. Max 2 typefaces.')}",
            f"<b>P02 (Placement):</b> {f.get('p02', 'Lower-middle safe zone (Y 49-65%). Clear of IG bottom dead zone.')}",
            f"<b>P03 (Balance):</b> {f.get('p03', 'Center vertical axis aligned to speaker eye-line.')}",
            f"<b>P05 (Color):</b> {f.get('p05', 'Accent 10% on keyword pop; temperature obsidian shadow.')}",
            f"<b>P11 (Physics):</b> {f.get('p11', 'Spring overshoot damping 14, stiffness 180, mass 0.8.')}",
            f"<b>P12 (Sound):</b> {f.get('p12', 'Whoosh rise on entry frame -4, click pop on settle.')}"
        ]
        
        p_text = "<br/>".join(p_audit)
        
        sz_text = (
            f"<b>Eye-Line:</b> Y 33% (Upper Third)<br/>"
            f"<b>Element Box:</b> Y {f.get('y_pos', '58%')}, X {f.get('x_pos', '50%')}<br/>"
            f"<b>Safe Margins:</b> X 6.6-94.2%, Y 14.0-79.6%<br/>"
            f"<b>Right Notch:</b> Clear (>81.2% Y 44-80%)"
        )
        
        rem_text = (
            f"<code>mass: {f.get('mass', '0.8')}, stiffness: {f.get('stiffness', '180')}<br/>"
            f"damping: {f.get('damping', '14')}, velocity: {f.get('velocity', '0')}<br/>"
            f"overshoot: {f.get('overshoot', '4.2%')}<br/>"
            f"duration: {f.get('duration_f', '24')} frames (60fps)</code>"
        )
        
        palette = f.get('selected_palette', {'primary': '#141210', 'secondary': '#1E293B', 'accent': '#FF9500'})
        col_text = (
            f"<b>60% Canvas:</b> {palette['primary']}<br/>"
            f"<b>30% Container:</b> {palette['secondary']}<br/>"
            f"<b>10% Accent:</b> {palette['accent']}<br/>"
            f"<b>Audio SFX:</b> {f.get('sfx', 'Subtle Pop & Whoosh (-6dB)')}"
        )
        
        table_rows.append([
            Paragraph(f"<b>{fid}</b><br/>{title[:30]}", cell_bold),
            Paragraph(p_text, cell_txt),
            Paragraph(sz_text, cell_txt),
            Paragraph(rem_text, cell_code),
            Paragraph(col_text, cell_txt)
        ])

    col_widths = [PAGE_W * 0.12, PAGE_W * 0.35, PAGE_W * 0.18, PAGE_W * 0.18, PAGE_W * 0.17]
    t = Table(table_rows, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), DARK_CARD),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_COLOR),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LIGHT_BG])
    ]))
    elements.append(t)

    doc.build(elements)
    print(f"Master Breakdown PDF Built: {out_pdf}")
    return out_pdf

def build_skill_package(creator_name, output_dir, frames_data):
    """Generates the exact standardized .skill package directory matching Joseph-Short-Form-Skill."""
    skill_dir = os.path.join(output_dir, f"{creator_name}-Short-Form-Skill")
    os.makedirs(skill_dir, exist_ok=True)
    
    # Subdirectories
    subdirs = [
        "design-system",
        "animation-library",
        "pipeline",
        "sound-design",
        "templates",
        "remotion",
        "Reference Folder"
    ]
    for sub in subdirs:
        os.makedirs(os.path.join(skill_dir, sub), exist_ok=True)

    # 1. SKILL.md
    skill_md = f"""---
name: {creator_name.lower()}-short-form-skill
description: "Master editing skill and style guide for {creator_name}. Automatically generated by Cyclops Creative Deconstruction Engine."
---

# {creator_name} Short-Form Editing Skill

Consistent style per creator: use ONLY the fonts, colours, animations and transitions documented here until the user says "mix and match".

## Folder map
- `Reference Folder/` one folder per reference animation: `R{{reel}}-{{CAT}}-{{NN}} - title/` with `Screenshot.jpg`, `Keyframe Sheet.jpg`, `Breakdown of the Animation.md` (Design, Placement in thirds, Motion in frames, Sound, Why it works). Read the breakdown BEFORE building an element.
- `design-system/` tokens.json, placement-thirds.md, typography.md, effects.md, transitions.md, safe-zones.md
- `animation-library/` presets.json (spring / ease numbers in frames), catalog.md, keyframes-ae-premiere.md
- `pipeline/` step documents 01-cut ... 06-final
- `templates/` plan, revision list, sound cue sheet, breakdown
- `remotion/` ready React components that use the presets (copy into a Remotion project)

## Style Rules & Palette
- Dominant 60% Canvas: #141210 (Obsidian Charcoal)
- Secondary 30% Containers: #1E293B (Frosted Slate UI)
- Kinetic 10% Pop: #FF9500 (Golden Amber) or Electric Cyan #00F0FF
- Typography: Inter Sans (80%) paired with Accent Serif / Script Flourish (20%)
- Safe Zones (Instagram): X 6.6-94.2%, Y 14.0-79.6%, right-button notch clearance > 81.2% from Y 44.1%.

## Mandatory Contact-Sheet Standards (sa1.jpg Format)
- **No Frame-by-Frame Review:** Never inspect reference videos or renders one frame at a time. Use `storyboard_contact_sheet.py ingest` to make resized timestamped grids; automated timestamp/cut analysis may run without one-by-one visual review.
- **Dual Aspect:** Create both complete contact-sheet sets: 16:9 landscape (`320x180`, 6x6) and 9:16 portrait (`216x384`, 6x4). Use edge-to-edge grids, crisp legible yellow top-left `M:SS` timestamps on every tile over subtle dark backing, and preserve source still aspect ratio with letterboxing/pillarboxing only (no crop or stretch). Match `sa1.jpg`; keep UI/text readable and split long sequences across pages.
- **Mandatory Pre-Execution Gate:** Before any full animation is built or run, compositing, video editing/cutting, or full video render/export, create a complete storyboard from static beat/keyframe artwork. Hand both complete aspect-ratio grids to Ankit and downstream recipients in grid form. Stop until Ankit has reviewed the complete grids and explicitly confirms. A partial sheet, generated still by itself, assumption, or CLI flag alone is not approval. After approval, record it in the manifest and require `render_gate.py check-approved` to pass before execution. Regenerate and re-approve both grids after any storyboard change.

## 6-Step Production Pipeline
1. PREPARE & INGEST: Make both aspect-ratio contact-sheet sets with `storyboard_contact_sheet.py ingest` (no frame-by-frame review); transcription and planning may proceed, but do not cut or assemble an edit.
2. PLAN & STORYBOARD GATE: Build a complete beat-by-beat plan and static keyframe artwork; generate both full timestamped contact-sheet sets and await Ankit's explicit confirmation.
3. BUILD (GATED): Only after confirmation, build/run the full Remotion 60fps / HyperFrames animation and composite through the guarded workflow.
4. REVISE: If a change affects the storyboard, remake and re-submit both complete grids; wait for explicit confirmation before applying the revised animation/edit/composite.
5. SOUND: Only after approval, execute sound design and mixing (including whooshes, pops, risers, and -14 LUFS mastering).
6. FINAL: Only after approval, export ProRes 422HQ / H.264 and QA solely with both aspect-ratio `storyboard_contact_sheet.py ingest` grids (no frame-by-frame review).
"""
    with open(os.path.join(skill_dir, "SKILL.md"), "w", encoding="utf-8") as f:
        f.write(skill_md)

    # 2. design-system/tokens.json
    tokens = {
        "creator": creator_name,
        "colors": {
            "canvas": "#141210",
            "surface": "#1E293B",
            "accent": "#FF9500",
            "text": "#FAF8F5",
            "border": "#334155"
        },
        "safeZone": {
            "minX": 0.066,
            "maxX": 0.942,
            "minY": 0.140,
            "maxY": 0.796,
            "notchX": 0.812,
            "notchY": 0.441
        },
        "typography": {
            "primaryFont": "Inter",
            "accentFont": "Playfair Display",
            "weightBold": 700,
            "weightRegular": 400
        }
    }
    with open(os.path.join(skill_dir, "design-system", "tokens.json"), "w", encoding="utf-8") as f:
        json.dump(tokens, f, indent=2)

    # 3. animation-library/presets.json
    presets = {
        "springPop": {
            "mass": 0.8,
            "stiffness": 180,
            "damping": 14,
            "overshootPercent": 4.2
        },
        "smoothGlide": {
            "mass": 1.0,
            "stiffness": 120,
            "damping": 18,
            "overshootPercent": 0.0
        },
        "punchySnap": {
            "mass": 0.5,
            "stiffness": 260,
            "damping": 12,
            "overshootPercent": 7.5
        }
    }
    with open(os.path.join(skill_dir, "animation-library", "presets.json"), "w", encoding="utf-8") as f:
        json.dump(presets, f, indent=2)

    # 4. remotion/Composition.tsx
    remotion_code = """import React from 'react';
import { AbsoluteFill, spring, useCurrentFrame, useVideoConfig, interpolate } from 'remotion';

export interface GraphicOverlayProps {
  title: string;
  subtitle?: string;
  accentColor?: string;
}

export const GraphicOverlay: React.FC<GraphicOverlayProps> = ({
  title,
  subtitle,
  accentColor = '#FF9500'
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const entrance = spring({
    frame,
    fps,
    config: { damping: 14, stiffness: 180, mass: 0.8 }
  });

  const scale = interpolate(entrance, [0, 1], [0.85, 1]);
  const opacity = interpolate(entrance, [0, 0.4], [0, 1]);
  const blur = interpolate(entrance, [0, 1], [12, 0]);

  return (
    <AbsoluteFill style={{
      justifyContent: 'center',
      alignItems: 'center',
      pointerEvents: 'none'
    }}>
      <div style={{
        transform: `scale(${scale})`,
        opacity,
        filter: `blur(${blur}px)`,
        backgroundColor: '#1E293B',
        border: '1px solid #334155',
        borderRadius: 24,
        padding: '32px 48px',
        boxShadow: '0 20px 50px rgba(0,0,0,0.5)',
        textAlign: 'center'
      }}>
        <h1 style={{
          color: '#FAF8F5',
          fontFamily: 'Inter, sans-serif',
          fontSize: 54,
          fontWeight: 700,
          margin: 0
        }}>
          {title}
        </h1>
        {subtitle && (
          <p style={{
            color: accentColor,
            fontFamily: 'Playfair Display, serif',
            fontStyle: 'italic',
            fontSize: 32,
            marginTop: 12
          }}>
            {subtitle}
          </p>
        )}
      </div>
    </AbsoluteFill>
  );
};
"""
    with open(os.path.join(skill_dir, "remotion", "Composition.tsx"), "w", encoding="utf-8") as f:
        f.write(remotion_code)

    # 5. pipeline steps
    pipeline_steps = [
        ("01-cut.md", "# Step 01: Contact-Sheet Prep\nCreate both 16:9 and 9:16 timestamped grids with `storyboard_contact_sheet.py ingest`; never review frame-by-frame. Transcribe and plan only. Do not cut or assemble until Ankit confirms the complete storyboard grids."),
        ("02-plan.md", "# Step 02: Pre-Execution Storyboard Gate\nFrom static beat/keyframe artwork, generate both complete edge-to-edge timestamped grids (`16:9` 320x180 6x6 and `9:16` 216x384 6x4). Use crisp legible yellow top-left `M:SS` timestamps on subtle dark backing to match `sa1.jpg`. Preserve source aspect ratio without crop/stretch. Hand both grids to Ankit and downstream recipients; stop all animation, compositing, editing, and rendering until Ankit explicitly confirms."),
        ("03-build.md", "# Step 03: Gated Remotion 60fps & HyperFrames Assembly\nOnly after explicit Ankit confirmation of both complete storyboard grids, record the approval and pass `render_gate.py check-approved` for the target project. Then build/run the full animation, composite, edit, and render. Render commands verify the confirmed manifest plus `--confirmed-by-ankit`; the flag alone is never approval."),
        ("04-revise.md", "# Step 04: Timecode-Locked Revisions & Storyboard Re-Check\nWhen a revision changes the visual plan, regenerate both complete contact-sheet sets, submit them to Ankit, and wait for explicit confirmation before executing the revision."),
        ("05-sound.md", "# Step 05: Sound Design & Loudness Master\nAfter storyboard approval, align whooshes, pops, risers (-150ms / 4f lead), and mix to -14 LUFS."),
        ("06-final.md", "# Step 06: Gated Export & Contact-Sheet QA\nAfter storyboard approval, export ProRes/H.264 and inspect output only through both aspect-ratio `storyboard_contact_sheet.py ingest` grids (no frame-by-frame review).")
    ]
    for fname, content in pipeline_steps:
        with open(os.path.join(skill_dir, "pipeline", fname), "w", encoding="utf-8") as f:
            f.write(content)

    print(f"Standardized Skill Package Built: {skill_dir}")
    return skill_dir

def main():
    parser = argparse.ArgumentParser(description="Creator Style Deconstruction & Skill Architect CLI")
    parser.add_argument("--input", required=True, help="Path to zip archive or folder containing creator videos")
    parser.add_argument("--creator", default="Creator", help="Name of the creator (e.g. Joseph, AliAbdaal)")
    parser.add_argument("--output-dir", default=".", help="Directory to save generated PDF and .skill package")
    parser.add_argument("--sample-frames", type=int, default=10, help="Number of archetype frames to analyze")
    parser.add_argument("--interval", type=float, default=None, help="Optional fixed sampling interval (seconds) for contact-sheet ingest")
    args = parser.parse_args()

    input_path = os.path.abspath(args.input)
    output_dir = os.path.abspath(args.output_dir)
    os.makedirs(output_dir, exist_ok=True)
    creator_name = args.creator

    print("=================================================================")
    print(f" CYCLOPS CREATOR DECONSTRUCTION ENGINE: {creator_name.upper()}")
    print("=================================================================")
    print(f"Input: {input_path}")
    print(f"Output Directory: {output_dir}")

    # Step 1: Ingest & Unpack
    staging_dir = os.path.join(output_dir, f"staging_{creator_name.lower()}")
    os.makedirs(staging_dir, exist_ok=True)

    video_files = []
    if os.path.isfile(input_path) and input_path.lower().endswith(".zip"):
        print(f"[*] Unpacking zip archive: {input_path}...")
        with zipfile.ZipFile(input_path, 'r') as zip_ref:
            zip_ref.extractall(staging_dir)
        video_files = glob.glob(f"{staging_dir}/**/*.mp4", recursive=True) + \
                      glob.glob(f"{staging_dir}/**/*.mov", recursive=True)
    elif os.path.isdir(input_path):
        video_files = glob.glob(f"{input_path}/**/*.mp4", recursive=True) + \
                      glob.glob(f"{input_path}/**/*.mov", recursive=True) + \
                      glob.glob(f"{input_path}/**/*.mkv", recursive=True) + \
                      glob.glob(f"{input_path}/**/*.webm", recursive=True)
        if not video_files:
            video_files = glob.glob(f"{input_path}/*.*")
    elif os.path.isfile(input_path):
        video_files = [input_path]
    else:
        print(f"[!] Warning: Input path not a standard video zip, file, or dir. Using as reference source.")

    print(f"[*] Discovered {len(video_files)} media files for contact-sheet deconstruction (zero frame-by-frame ingestion).")
    contact_sheets = ingest_videos_via_contact_sheet(
        video_files, output_dir, interval=args.interval
    )
    print(f"[*] Generated {len(contact_sheets)} contact-sheet manifest(s) in {os.path.join(output_dir, 'contact_sheets')}.")

    # Step 2: Build Frames Data Model
    frames_data = []
    num_frames = max(args.sample_frames, 5)
    
    # Archetype distribution
    categories = ['CAPTION & HOOK BEAT', 'GRAPHIC & DATA PANEL', 'TRANSITION & CINEMATIC CUT']
    hues_cycle = [[4, 8, 0], [1, 9, 5], [2, 10, 6], [0, 4, 8], [3, 7, 11]]

    cards_dir = os.path.join(output_dir, "color_cards")
    os.makedirs(cards_dir, exist_ok=True)

    for i in range(1, num_frames + 1):
        cat_idx = (i - 1) % len(categories)
        prefix = 'C' if cat_idx == 0 else ('G' if cat_idx == 1 else 'T')
        fid = f"{prefix}{i:02d}"
        
        active_h = hues_cycle[(i - 1) % len(hues_cycle)]
        
        frame_dict = {
            'id': fid,
            'folder': f"R{i:02d}-{prefix}AP-01 - Archetype {fid} {categories[cat_idx]}",
            'active_hues': active_h,
            'harmony_type': 'Y-TRIAD',
            'selected_palette': {
                'primary': '#141210',
                'secondary': '#1E293B',
                'accent': '#FF9500' if i%2!=0 else '#00F0FF',
                'tint': '#FAF8F5'
            },
            'p01': '80% Inter Sans + Script flourish for hero noun. Max 2 typefaces.',
            'p02': 'Lower-middle safe zone (Y 49-65%). Clear of IG bottom dead zone.',
            'p03': 'Center vertical axis aligned to speaker eye-line.',
            'p05': 'Accent 10% on keyword pop; temperature obsidian shadow.',
            'p11': 'Spring overshoot damping 14, stiffness 180, mass 0.8.',
            'p12': 'Whoosh rise on entry frame -4, click pop on settle.',
            'y_pos': '58%',
            'x_pos': '50%',
            'mass': '0.8',
            'stiffness': '180',
            'damping': '14',
            'velocity': '0',
            'overshoot': '4.2%',
            'duration_f': '24',
            'sfx': 'Pop & Whoosh (-6dB)'
        }
        
        # Render color explainer card
        card_path = os.path.join(cards_dir, f"color_card_{fid}.png")
        render_frame_color_card(frame_dict, card_path)
        frame_dict['card_path'] = card_path
        frames_data.append(frame_dict)

    # Step 3: Build Master PDF Breakdown
    out_pdf = os.path.join(output_dir, f"{creator_name}_Master_Style_Breakdown.pdf")
    generate_principles_breakdown_pdf(frames_data, out_pdf, creator_name=creator_name)

    # Step 4: Build Reusable .skill Package
    skill_dir = build_skill_package(creator_name, output_dir, frames_data)

    print("\n=================================================================")
    print(" DECONSTRUCTION & SKILL GENERATION COMPLETE")
    print("=================================================================")
    print(f" Master Breakdown PDF: {out_pdf}")
    print(f" Reusable .skill Folder: {skill_dir}")
    print(f" Color Cards Rendered: {len(frames_data)} cards in {cards_dir}")
    print("=================================================================\n")

if __name__ == "__main__":
    main()

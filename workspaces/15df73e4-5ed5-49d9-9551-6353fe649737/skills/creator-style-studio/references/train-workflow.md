# TRAIN WORKFLOW · CREATOR STYLE STUDIO

## 0. Setup & Prerequisites
- Python 3.10+ with `faster-whisper`, `pillow`, `numpy`, `matplotlib`, `pytesseract`.
- System tools: `ffmpeg` and `tesseract` on PATH.
- Primary Model: `medium.en` (or `large-v3` for multi-lingual content).

---

## 1. Multi-Video Ingest & Inspiration Board
1. Ingest raw creator files into `creators/<slug>/raw/Videos`.
2. Extract metadata (titles, likes, view counts, publish dates).
3. **Build the 1,000 Inspiration Board (Principle 12 & 11 - Steal Like an Artist):**
   - Curate frames into visual categories:
     - Single Object / Subject Focus
     - Dual Object / Comparison & Conflict
     - Kinetic Data & Full-Screen UI Breakdown
     - Kinetic Subtitle & Hook Badges
     - Diagonal Dynamic Tension Layouts
     - Half-and-Half Split Screen Layouts
   - Categorize inspiration frames by layout, typography, and palette so any script beat can immediately reference a proven viral pattern.

---

## 2. Automated Multi-Frame Video Analysis
Run the ingestion pipeline across every reference video:
```bash
python scripts/analyze_video.py <video.mp4> creators/<slug>/analysis/<code>
# Or batch mode across entire catalog:
python scripts/analyze_video.py --batch creators/<slug>/raw/Videos creators/<slug>/analysis
```
Outputs produced per video:
- `analysis.json`: Millisecond-level word timestamps, hard cuts, OCR text events, motion curves, and raw color palette.
- `breakdown.md`: Timeline-aligned script vs on-screen visual event audit.
- `frames/`: Uniformly sampled video frames (5 fps default).
- `sheet_XX.jpg`: Timestamped 24-frame (6x4 grid) visual contact sheets for rapid keyframe review.

---

## 3. The 17 Design Principles Deconstruction (Principle 13 Formula)
When analyzing each scene or animation event, apply the **3-Part Deconstruction Formula**:
1. **Assets:** Background canvas, primary subject, secondary UI cards, vectors, text layers, shapes.
2. **Effects:** Background blur, desaturation, halftone textures, glassmorphism, directional shadows, edge vignettes.
3. **Animation:** Entry physics (spring pop-up, fade-in, scale bounce), hold motion (subtle rotation, pulsing highlight), exit transitions (whip blur, slide out, letter-by-letter wipe).

Audit all 17 fundamental design principles across the footage:
- **P01 Typography:** Modern clean Sans-Serif for 80% body/subtitles paired with Script or Serif for high-emphasis words.
- **P02 Placement (Rule of Thirds):** Center focal zone for subject/speaker; secondary focal zones for UI badges, subtitles, and supporting graphics.
- **P03 Balance:** Strict horizontal, vertical, and diagonal equilibrium. Never cluster opposing objects in the same half.
- **P04 Contrast:** Hierarchy through scale differential, weight variations, texture contrast, and color separation.
- **P05 Color Theory:** 60-30-10 balance, 12-segment color wheel, opposing Y-pattern triad contrast, and temperature-matched white/black tinting.
- **P06 Branding Rules:** Five-point brand profile (proportional colors, font pairing, placement mode, corner radius, animation physics).
- **P07 Script Extraction:** Translating narrative beats (single object, dual comparison, abstract mechanism) into visual hierarchy.
- **P08 Horizontal Layouts:** Left-right balanced division, subject vs text alignment, half-screen detail scaling.
- **P09 Vertical Layouts:** Mobile 9:16 vertical stacking, lower-third caption anchoring, top-third speaker framing.
- **P10 Diagonal Layouts:** Dynamic corner-to-corner tension, scale differential, desaturated background element.
- **P11 Steal Like an Artist:** Deconstructing competitor patterns and cataloging viral motifs.
- **P12 1,000 Inspiration Board:** Structured Figma/database curation of scene mechanics.
- **P13 Deconstruction Formula:** Assets $\rightarrow$ Effects $\rightarrow$ Animation.
- **P14 Storyboard Edit Planning:** Script on left, visual scene plan on right before starting edit.
- **P15 Short-Form Kinetic Design:** Gridlines, halftone texture, accent pop on focal subject, edge blur garnishes.
- **P16 Long-Form Narrative Design:** Clean thirds spacing, light backgrounds, center-aligned website/UI click focus.
- **P17 Vertical On-Screen Animations:** Captions at lower third, matched-width UI badges below, overlapping corner icons, faded bottom cards.
- **P18 Horizontal On-Screen Animations:** Side-by-side blur-darkened backdrops, icon above text at double line-spacing, compact text scale.

---

## 4. Color Theory Engine & Palette Derivation
1. **Scene Accent Extraction:** Analyze dominant scene lighting, subject clothing, and background ambient colors.
2. **Color Wheel Geometry:**
   - 12-segment standard hue wheel.
   - **Monochromatic / Tonal:** Root hue + derived dark rich shade and vibrant highlight.
   - **Harmonious / Analogous:** Root hue + two adjacent hues (+/- 30°).
   - **Opposing / Triadic Y-Pattern:** Root hue + split-opposing hues at 150° and 210° forming a geometric "Y".
3. **Proportional Distribution:**
   - 60% Primary (Background / Dominant Canvas)
   - 30% Secondary (Cards, UI Containers, Supporting Objects)
   - 10% Accent (High-retention highlights, arrows, selector boxes, emphasis words)
4. **Temperature-Matched Tinting:**
   - Replace harsh `#000000` with warm obsidian (`#141210`) or cool slate (`#0F1215`).
   - Replace blinding `#FFFFFF` with warm ivory (`#FAF8F5`) or cool mist (`#F5F8FA`).

---

## 5. Master Style Specification & Style Bible PDF
1. Generate `creators/<slug>/STYLE.md` and `tokens.json`.
2. Compile the full design guidelines and visual contact sheets into `Joseph_Unified_Style_Bible.pdf` via `python scripts/build_style_pdf.py <slug>`.

---
name: manim-explainer
description: Programmatic explainer diagrams, system architectures, process flows, and animated mathematical charts using Manim Community Edition (https://github.com/ManimCommunity/manim). Generates frame-accurate 1080p/4K motion graphics timed to voiceover cues with custom agency color palettes on dark backgrounds, enforcing the pre-execution storyboard contact-sheet gate.
---

# Manim: Programmatic Diagram & Chart Animation

Render vector-clean animated diagrams, arrows, network nodes, and kinetic graphs from concise Python code.

## Non-Negotiable Contact-Sheet Gate & Ingestion Rules
- **Zero Frame-by-Frame Ingestion:** Never inspect individual frames or frame sequences. Sample representative timestamps and inspect only resized, timestamped contact-sheet grids from `scripts/storyboard_contact_sheet.py ingest`.
- **Mandatory Pre-Execution Storyboard Gate:** Before any full animation, compositing, editing, or production `manim -qh --format=mp4`, prepare complete native-layout storyboards for both aspects and pack them into edge-to-edge timestamped grids (`16:9` `320x180` or `9:16` `216x384`) with crisp top-left `M:SS` labels matching `sa1.jpg`:
  ```bash
  python "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\storyboard_contact_sheet.py" storyboard --frames-dir "<native_aspect_stills_dir>" --manifest "<storyboard_beats.json>" --aspect <native_aspect> --out "<out_dir>\storyboard_native.jpg"
  ```
- Preserve each layout's aspect ratio without crop/stretch. Every visual plan sent to Ankit or downstream is the complete two-format contact-sheet grid set, including all pages. Deliver the complete set to Ankit and STOP until he reviews it and explicitly confirms; no full animation, compositing, rendering, or editing may begin before then.

## Core Capabilities
- Explainer graphics: step-by-step node reveals, animated connecting arrows, morphing shapes (`Transform`, `ReplacementTransform`).
- Kinetic charts: animated line charts, bar graphs, percentage tickers, pie reveals.
- Frame-accurate timing: synchronize animation run times exactly with word timestamps in the spoken script.
- Style overrides: customize background color (e.g. `#0f1117`), brand accents (electric amber, cyan, vibrant purple), typography, and stroke weights to eliminate default classroom math aesthetic.

## Execution Rules
1. Environment:
   - Run inside local virtual environment (`.venv-manim`).
   - For pure geometric, architectural, and text animations, no LaTeX install is required (`Text` / `SVGMobject` / `VGroup`).
   - If mathematical formulas are required, leverage pre-rendered SVG symbols or LaTeX engine.
2. Storyboard & Render Commands:
   - Capture native landscape and portrait beat stills separately -> compile each complete contact-sheet grid via `storyboard_contact_sheet.py storyboard` -> hand off both sets and await Ankit's explicit approval before any full animation, compositing, editing, or render.
   - Post-approval production render: `manim -qh --format=mp4 scene.py SceneName`
3. Pipeline Integration:
   - Hand off rendered explainer clips to `@Aura` (Kinetic Explainer Specialist) and `@Apex` for multi-layer compositing.

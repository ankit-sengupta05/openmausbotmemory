---
name: manim-explainer
description: Programmatic explainer diagrams, system architectures, process flows, and animated mathematical charts using Manim Community Edition (https://github.com/ManimCommunity/manim). Generates frame-accurate 1080p/4K motion graphics timed to voiceover cues with custom agency color palettes on dark backgrounds.
---

# Manim: Programmatic Diagram & Chart Animation

Render vector-clean animated diagrams, arrows, network nodes, and kinetic graphs from concise Python code.

## Mandatory Storyboard and Contact-Sheet Gate
- Before full animation or rendering, create a storyboard and a resized, timestamped, edge-to-edge N×M contact sheet. Never visually ingest or review source video frame-by-frame.
- Keep UI/text legible, tiles at the intended 16:9 landscape or 9:16 portrait ratio without crop or stretch, and add a crisp `M:SS` timestamp at each tile's top-left. Match the supplied `sa1.jpg` layout.
- Fit the complete sampled frame/still inside its tile (`contain`); never crop or stretch it. If the source and project aspect ratios differ, use internal letterbox/pillarbox padding so the full image remains visible.
- Keep tile edges touching with no gutters or border lines; choose a compact sampling/grid density that still makes on-screen UI and text readable.
- Send the sheet and storyboard to Ankit and wait for his explicit visual confirmation before any full editing, compositing, rendering, or animation.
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
2. Render Command:
   - Low quality preview: `manim -ql scene.py SceneName`
   - Production render: `manim -qh --format=mp4 scene.py SceneName`
3. Pipeline Integration:
   - Hand off rendered explainer clips to @Aura (Kinetic Explainer Specialist) and @Apex for multi-layer compositing.

---
name: manim-explainer
description: Programmatic explainer diagrams, system architectures, process flows, and animated mathematical charts using Manim Community Edition (https://github.com/ManimCommunity/manim). Generates frame-accurate 1080p/4K motion graphics timed to voiceover cues with custom agency color palettes on dark backgrounds.
---

# Manim: Programmatic Diagram & Chart Animation

Render vector-clean animated diagrams, arrows, network nodes, and kinetic graphs from concise Python code.

## Mandatory storyboard approval gate
Before building/running a full animation, compositing, editing footage, or rendering/exporting a video, create the complete storyboard from static beat/keyframe artwork. Produce both complete contact-sheet sets: 16:9 landscape (`320×180` tiles, up to 6×6) and 9:16 portrait (`216×384` tiles, up to 6×4), matching `C:\AI Video Editor\Refferences\sa1.jpg`. Use edge-to-edge grids, crisp legible top-left yellow `M:SS` on every tile over a subtle dark backing, readable UI/text, and preserve source still aspect ratio without crop/stretch. Deliver both full sets to Ankit and downstream recipients in grid form; stop until Ankit has reviewed all pages and explicitly confirmed. Regenerate and re-approve both sets after any storyboard change. Never review video frame-by-frame; use contact-sheet grids.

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
2. Render Command (only after storyboard approval):
   - Low quality preview: `manim -ql scene.py SceneName`
   - Production render: `manim -qh --format=mp4 scene.py SceneName`
3. Pipeline Integration:
   - Hand off rendered explainer clips to @Aura (Kinetic Explainer Specialist) and @Apex for multi-layer compositing.

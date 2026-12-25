---
name: rea-video
description: Video deconstruction, beat-sheet shot breakdown, visual forensics, and voice/music audio splitting using rea-video (https://github.com/JuneYaooo/rea-video). Analyzes viral competitor videos and reference edits via resized landscape and portrait timestamped contact sheets (never frame-by-frame image ingestion) to extract cut timestamps, story-role beat sheets, pacing rhythms, and stem separations.
---

# rea-video: Video Forensics & Structural Deconstruction

Analyze reference videos via **resized, edge-to-edge landscape and portrait timestamped contact sheets** (matching `C:\AI Video Editor\Refferences\sa1.jpg`) to extract editing formulas, shot functions, and structural pacing beats.

## Mandatory Contact Sheet & Pre-Execution Storyboard Rules
- **CONTACT-SHEET-ONLY VISUAL REVIEW:** Never extract or ingest individual frame files (`frame_01.jpg`, `frame_02.jpg`, etc.) for visual inspection. Generate both landscape and portrait resized contact sheets using `vector_contact_sheet.py ingest` (or `generate_contact_sheet.py ingest`), matching `sa1.jpg`: landscape `16:9`, `6 cols x 6 rows` (36 tiles at `320x180 px`, sheet `1920x1080 px`); portrait `9:16`, `6 cols x 4 rows` (24 tiles at `180x320 px`, sheet `1080x1280 px` for `<=65s`) or `9 cols x 4 rows` (36 tiles at `180x320 px`, sheet `1620x1280 px` for `>65s`). Use an edge-to-edge grid with flush tiles and no gutters or divider lines. Preserve each full sampled frame/still by fitting it inside its tile without cropping or stretching; use in-tile bars only if necessary for an unexpected source aspect ratio. Keep the sheet compact while UI and text remain readable. Put a crisp, legible `M:SS` timestamp at the top-left of every tile, in amber `#F8C83C` with a dark outline.
- **PRE-EXECUTION STORYBOARD APPROVAL GATE:** Before any full edit, compositing, render, or animation that applies the deconstructed retention mechanics, render and deliver the planned beat sheet as a timestamped storyboard contact sheet (`storyboard` subcommand) and wait for Ankit to confirm it. Analysis and planning may continue before approval; do not begin full production work until confirmation.

## Core Capabilities
- Shot boundary detection: reads audio/timecode metadata and contact-sheet grids to map cut points, transition types (hard cut, whip, match cut, zoom), and shot durations.
- Beat sheet generation: outputs a timestamped table and storyboard JSON with:
  - Exact timecode `[M:SS]` / `[MM:SS.ms]`
  - On-screen visual content & framing (CU, MCU, Wide, UI capture)
  - Spoken dialogue / voice transcript
  - Narrative function / story job (Hook, Agitation, Authority, Proof, Turn, Call-to-Action)
- Audio stem separation: splits mixed video audio into voice dialogue, sound effects, and background music tracks using local free models (~1GB footprint).
- Split-screen handling: flags multi-panel / split-screen compositions from the contact sheet for manual verification.

## Setup & Execution Rules
1. Environment:
   - Install inside an isolated virtual environment (`.venv-rea-video`) in the workspace.
   - Do NOT run global installation scripts that pollute system Python.
2. Reporting:
   - Attach/deliver both resized timestamped contact sheets alongside beat sheets in clean Markdown tables.
   - Deliver deconstruction data directly to @Spectra (Style Lab) and @Apex without ever dumping individual frames.

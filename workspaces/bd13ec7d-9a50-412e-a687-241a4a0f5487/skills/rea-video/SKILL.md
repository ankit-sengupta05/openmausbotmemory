---
name: rea-video
description: Video deconstruction, beat-sheet shot breakdown, visual forensics, and voice/music audio splitting using rea-video (https://github.com/JuneYaooo/rea-video). Analyzes viral competitor videos and reference edits to extract cut timestamps, story-role beat sheets, pacing rhythms, and stem separations.
---

# rea-video: Video Forensics & Structural Deconstruction

Analyze reference videos via resized, timestamped contact sheets (never frame-by-frame) to extract editing formulas, shot functions, and structural pacing beats.

## Core Capabilities
- Shot boundary detection: finds every cut point, transition type (hard cut, whip, match cut, zoom), and shot duration.
- Beat sheet generation: outputs a timestamped table with:
  - Exact timecode `[MM:SS.ms]`
  - On-screen visual content & framing (CU, MCU, Wide, UI capture)
  - Spoken dialogue / voice transcript
  - Narrative function / story job (Hook, Agitation, Authority, Proof, Turn, Call-to-Action)
- Audio stem separation: splits mixed video audio into voice dialogue, sound effects, and background music tracks using local free models (~1GB footprint).
- Split-screen handling: flags multi-panel / split-screen compositions for manual verification.

## Setup & Execution Rules
1. Environment:
   - Install inside an isolated virtual environment (`.venv-rea-video`) in the workspace.
   - Do NOT run global installation scripts that pollute system Python.
2. Reporting:
   - Always output beat sheets in clean Markdown tables.
   - Deliver deconstruction data directly to @Spectra (Style Lab) and @Archetype to clone retention mechanics into ongoing productions.

3. Visual Ingestion Mandate:
   - NEVER read or ingest reference videos frame-by-frame.
   - First generate a resized, edge-to-edge timestamped grid contact sheet (16:9 `320x180` `6x6` or 9:16 `216x384` `6x4`, matching `sa1.jpg`) via `C:\Users\Lenovo\.openmausbot\workspaces\bd13ec7d-9a50-412e-a687-241a4a0f5487\scripts\storyboard_contact_sheet.py ingest`.


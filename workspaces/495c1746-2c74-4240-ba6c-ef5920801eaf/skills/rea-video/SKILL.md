---
name: rea-video
description: Video deconstruction, beat-sheet shot breakdown, visual forensics, and voice/music audio splitting using rea-video (https://github.com/JuneYaooo/rea-video). Analyzes viral competitor videos and reference edits to extract cut timestamps, story-role beat sheets, pacing rhythms, and stem separations.
---

# rea-video: Video Forensics & Structural Deconstruction

Analyze reference videos through resized, timestamped contact-sheet grids and automated cut/timestamp metadata to extract editing formulas, shot functions, and structural pacing beats. Never perform human frame-by-frame ingestion or review.

## Contact-sheet and handoff requirements
- Before visually reviewing a source video, create a resized, timestamped grid with `storyboard_contact_sheet.py ingest`; do not inspect the source frame-by-frame.
- Produce both 16:9 landscape (`320×180`, 6×6) and 9:16 portrait (`216×384`, 6×4) sheet sets. Preserve each still's aspect ratio without crop/stretch, use edge-to-edge tiles, and include crisp legible top-left `M:SS` timestamps on every tile.
- Hand every visual breakdown or storyboard to Ankit and downstream recipients as the complete contact-sheet grid set, including all pages. Keep UI/on-screen text readable at the resized tile size.
- Reference analysis alone does not authorize building or editing a new video. Any production work must follow the storyboard approval gate in the Kinetic Code & Animation SOP.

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

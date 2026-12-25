---
name: rea-video
description: Video deconstruction, beat-sheet shot breakdown, visual forensics, and voice/music audio splitting using rea-video (https://github.com/JuneYaooo/rea-video). Analyzes viral competitor videos and reference edits to extract cut timestamps, story-role beat sheets, pacing rhythms, and stem separations.
---

# rea-video: Video Forensics & Structural Deconstruction

Analyze reference videos using contact-sheet review, timecode/transcript data, and automated cut detection to extract editing formulas, shot functions, and structural pacing beats. Never visually ingest or inspect a video frame-by-frame.

## Mandatory Storyboard and Contact-Sheet Gate
- For visual review, create a resized, timestamped, edge-to-edge N×M contact sheet; never review the video frame-by-frame. Keep UI/text legible and tiles at the intended 16:9 landscape or 9:16 portrait ratio without cropping or stretching.
- Fit the complete sampled frame/still inside its tile (`contain`); never crop or stretch it. If the source and project aspect ratios differ, use internal letterbox/pillarbox padding so the full image remains visible.
- Keep tile edges touching with no gutters or border lines; choose a compact sampling/grid density that still makes on-screen UI and text readable.
- Put a crisp `M:SS` timestamp at the top-left of every tile, matching the supplied `sa1.jpg` layout. Send the contact sheet and storyboard to Ankit and wait for explicit visual confirmation before any full editing, compositing, rendering, or animation.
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

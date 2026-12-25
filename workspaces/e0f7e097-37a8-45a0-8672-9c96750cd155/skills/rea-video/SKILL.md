---
name: rea-video
description: Video deconstruction, beat-sheet shot breakdown, visual forensics, and voice/music audio splitting using rea-video (https://github.com/JuneYaooo/rea-video) paired with mandatory resized timestamped contact-sheet ingestion (sa1.jpg format) for 16:9 and 9:16 videos.
---

# rea-video: Video Forensics & Structural Deconstruction

Analyze reference videos via resized timestamped contact sheets and beat-sheet forensics to extract editing formulas, shot functions, and structural pacing beats.

## Mandatory Visual Ingestion & Storyboard Rules
- **NEVER perform frame-by-frame visual ingestion.** Before analyzing visuals with an LLM, generate resized edge-to-edge `M:SS` timestamped contact sheets (`sa1.jpg` format) using `contact_sheet_engine.py --mode ingest --aspect auto` for both **16:9 landscape** and **9:16 portrait** footage.
- **Storyboard Contact Sheet Gate:** Any visual storyboard or layout plan produced from deconstruction must be rendered in timestamped contact-sheet grid format (`contact_sheet_engine.py --mode storyboard`) for Ankit's confirmation prior to full animation or edit execution.

## Core Capabilities
- Shot boundary detection: finds every cut point, transition type (hard cut, whip, match cut, zoom), and shot duration.
- Beat sheet generation: outputs a timestamped table with:
  - Exact timecode `[M:SS]` / `[MM:SS.ms]`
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
   - Always output beat sheets in clean Markdown tables alongside the resized timestamped contact sheet.
   - Deliver deconstruction data directly to @Spectra (Style Lab) and @Archetype to clone retention mechanics into ongoing productions.

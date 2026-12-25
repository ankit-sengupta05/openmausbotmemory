---
name: rea-video
description: Video deconstruction, beat-sheet shot breakdown, visual forensics, and voice/music audio splitting using rea-video (https://github.com/JuneYaooo/rea-video) paired with mandatory resized timestamped contact-sheet ingestion (sa1.jpg format) for 16:9 and 9:16 videos.
---

# rea-video: Video Forensics & Structural Deconstruction

Analyze reference videos via resized timestamped contact sheets and beat-sheet forensics to extract editing formulas, shot functions, and structural pacing beats.

## Mandatory Visual Ingestion & Storyboard Rules
- **ZERO Frame-by-Frame Ingestion:** Strictly prohibit extracting or feeding loose individual frame images (`frame_01.jpg`, `frame_02.jpg`, ...) into vision models or LLM contexts.
- **Contact-Sheet-Only Ingestion (`sa1.jpg` Format):** Before analyzing any video visuals, generate resized, edge-to-edge (zero-gap), top-left `M:SS` timestamped contact sheets matching `C:\AI Video Editor\Refferences\sa1.jpg` via the shared Style Lab engine for both **16:9 landscape** and **9:16 portrait** footage:
  ```bash
  python "C:\Users\Lenovo\.openmausbot\workspaces\e0f7e097-37a8-45a0-8672-9c96750cd155\contact_sheet_engine.py" --mode ingest --input "<video_or_folder>" --output "<out_dir>" --aspect auto
  ```
- **Mandatory Storyboard Contact Sheet Gate:** Any visual storyboard or layout plan produced from deconstruction MUST be rendered in timestamped contact-sheet grid format (`contact_sheet_engine.py --mode storyboard`) for Ankit's confirmation BEFORE any full animation or edit execution.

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
   - Deliver deconstruction data and contact sheets directly to @Spectra (Style Lab) and @Archetype to clone retention mechanics into ongoing productions.

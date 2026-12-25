---
name: rea-video
description: Video deconstruction, beat-sheet shot breakdown, visual forensics, and voice/music audio splitting using rea-video (https://github.com/JuneYaooo/rea-video). Analyzes viral competitor videos and reference edits exclusively via resized timestamped contact-sheet ingestion (never frame-by-frame) to extract cut timestamps, story-role beat sheets, pacing rhythms, and stem separations.
---

# rea-video: Video Forensics & Structural Deconstruction

Analyze reference videos via token-efficient resized timestamped contact-sheet ingestion (never frame-by-frame visual ingestion) to extract editing formulas, shot functions, and structural pacing beats.

## Non-Negotiable Contact-Sheet Ingestion Directive
- **STRICTLY PROHIBITED: Frame-by-Frame Visual Ingestion.** Never extract, load, or inspect raw video frame sequences frame-by-frame (`-vf fps=...` image dumps or per-frame VLM calls).
- **Mandatory Contact-Sheet Ingestion (`ingest`):** Before performing any visual inspection, creator style breakdown (`deconstruct_creator_style`), or beat-sheet verification, sample representative timestamps and convert the source video into resized, edge-to-edge contact-sheet grids matching `C:\AI Video Editor\Refferences\sa1.jpg`. Inspect the grid only, never individual frames or frame sequences:
  ```bash
  python "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\storyboard_contact_sheet.py" ingest ^
    --video "<path_to_reference_video>" ^
    --out "<output_dir>\reference_contact_sheet.jpg" --aspect both
  ```
- Presets (`--aspect both` creates both contact-sheet tile formats from the same samples; each source image is contain-fitted with no crop/stretch):
  - **Landscape (`16:9`):** `320x180` tiles, `6x6` max = `1920x1080` (up to `36` tiles/sheet).
  - **Portrait (`9:16`):** `216x384` tiles, `6x4` max = `1296x1536` (up to `24` tiles/sheet).
  - Every tile has a crisp, legible top-left `M:SS` label. For storyboard handoffs, capture native layouts separately at both aspects and provide both complete sheet sets to Ankit/downstream.
- Use `--interval` (e.g. `--interval 6.0` for long-form, `--interval 1.0` or `--subsecond` for short-form Reels/Shorts) so every visual beat is legible with `M:SS` / `M:SS.d` timestamps at minimal token cost.
- If proposing recreated motion graphics from a breakdown, hand off only the complete `16:9` and `9:16` contact-sheet storyboard grids (including every page); wait for Ankit's explicit confirmation before any full animation, compositing, rendering, or editing.

## Core Capabilities
- Shot boundary detection: uses ffmpeg/ffprobe scene-change metadata + contact-sheet visual verification to identify cut points, transition types (hard cut, whip, match cut, zoom), and shot duration without frame-by-frame image ingestion.
- Beat sheet generation: outputs a timestamped table with:
  - Exact timecode `[MM:SS.ms]`
  - On-screen visual content & framing (CU, MCU, Wide, UI capture — read from contact sheet)
  - Spoken dialogue / voice transcript
  - Narrative function / story job (Hook, Agitation, Authority, Proof, Turn, Call-to-Action)
- Audio stem separation: splits mixed video audio into voice dialogue, sound effects, and background music tracks using local free models (~1GB footprint).
- Split-screen handling: flags multi-panel / split-screen compositions detected on the contact sheet for verification.

## Setup & Execution Rules
1. Environment:
   - Install inside an isolated virtual environment (`.venv-rea-video`) in the workspace.
   - Do NOT run global installation scripts that pollute system Python.
2. Visual Inspection Rule:
   - Always inspect `<output_dir>\reference_contact_sheet.jpg` (and `_sheet_02.jpg`, etc., if multi-page) rather than individual extracted PNGs.
3. Reporting:
   - Always output beat sheets in clean Markdown tables alongside the contact-sheet path(s).
   - Deliver deconstruction data directly to `@Spectra` (Style Lab) and `@Archetype` to clone retention mechanics into ongoing productions.

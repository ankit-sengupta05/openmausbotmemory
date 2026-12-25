---
name: video-use
description: Transcript-driven rough cutting, multi-take selection, and automated timeline assembly using video-use (https://github.com/browser-use/video-use). Uses word-level timestamped transcripts plus resized landscape and portrait contact sheets (never frame-by-frame visual ingestion) and enforces the Pre-Execution Storyboard Contact Sheet Approval Gate before full production work.
---

# video-use: Autonomous Transcript-to-Cut Engine

Transform raw multi-take footage into a tightly edited A-roll assembly using word-level transcript alignment and **Contact-Sheet-Only** visual inspection.

## Mandatory Visual Ingestion & Pre-Execution Approval Gates
- **CONTACT-SHEET-ONLY VISUAL REVIEW:** Never extract or inspect raw takes frame-by-frame (`frame_01.jpg`, etc.). For visual review, generate both landscape and portrait resized contact sheets with `vector_contact_sheet.py ingest` / `generate_contact_sheet.py ingest`, matching `C:\AI Video Editor\Refferences\sa1.jpg`: landscape `16:9`, `6x6` tiles (`1920x1080`); portrait `9:16`, `6x4` (`1080x1280`) for `<=65s` or `9x4` (`1620x1280`) for `>65s`. Use an edge-to-edge grid with flush tiles and no gutters or divider lines. Preserve every sampled frame in full: fit to the tile without cropping or stretching (use in-tile bars only if needed to preserve an unexpected source aspect ratio). Keep the sheet compact while sampled UI and text remain readable. Put a crisp, legible `M:SS` timestamp at the top-left of every tile, using amber `#F8C83C` with a dark outline.
- **PRE-EXECUTION STORYBOARD APPROVAL GATE:** Before any full edit, compositing, render, animation, rough-cut assembly, or timeline export, deliver the proposed hook/pacing beat plan as a timestamped storyboard contact sheet (`storyboard` subcommand) and wait for Ankit to confirm it. Analysis and planning may continue before approval; do not begin full production work until confirmation.

## Core Capabilities
- Raw take ingestion: scans footage directory, generates word-level timestamps (via local Whisper or ElevenLabs API), and renders both aspect-ratio contact sheets for visual framing verification.
- Multi-take evaluation: detects repeated lines, false starts, filler words, and selects the strongest take based on pacing and clarity.
- Automated cutlist: outputs edit decision lists (EDL / JSON / FCPXML) and renders the assembled rough cut only after storyboard contact sheet approval.
- Pacing control: apply tightening rules (e.g. cut gaps > 150ms, remove breaths, trim pre-roll/post-roll, `0ms` Frame-0 dead air).

## Workflow Instructions
1. Ingest raw footage in the project workspace via transcript + both aspect-ratio contact sheets (`ingest`).
2. Transcription:
   - Prefer free local Whisper models (`faster-whisper` or `whisper-timestamped` on CPU/GPU) to avoid external API costs.
   - If an ElevenLabs API key is configured in the environment, high-accuracy word-level alignment can be invoked.
3. Take selection & Storyboard Gate:
   - Match script lines across all takes and retain the cleanest delivery.
   - Enforce pacing: ensure cut-points snap cleanly between word boundaries without truncating plosives or sibilants.
   - Generate and deliver the pre-execution storyboard contact sheet (`storyboard` subcommand); wait for Ankit's confirmation before starting the full edit or any compositing, rendering, or animation.
4. Output:
   - After storyboard confirmation, generate the assembled rough-cut `.mp4` and verify it via landscape and portrait post-render contact sheets before passing the file path to @Apex and @Vector for motion graphic layering.

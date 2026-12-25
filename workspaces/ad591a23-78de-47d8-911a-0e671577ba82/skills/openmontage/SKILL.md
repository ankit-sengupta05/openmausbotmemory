---
name: openmontage
description: Modular end-to-end video production studio and talking-head editing pipelines using OpenMontage (https://github.com/OpenMontageInc/OpenMontage). Coordinates contact-sheet visual ingest, transcript parsing, storyboard approval gate, rough cutting, B-roll insertion, captions, and export with free local tools.
---

# OpenMontage: Modular Video Production Pipeline

Multi-lane automated video production framework covering end-to-end short-form and talking-head pipelines.

## Mandatory Contact Sheet & Pre-Execution Storyboard Rules
- **CONTACT-SHEET-ONLY VISUAL REVIEW:** Never dump or inspect footage frame-by-frame (`frame_01.jpg`, etc.). All visual review of rushes, B-roll, or QA renders must use both landscape and portrait resized timestamped contact sheets matching `C:\AI Video Editor\Refferences\sa1.jpg`: landscape `16:9`, `6x6` tiles (`1920x1080`); portrait `9:16`, `6x4` (`1080x1280`) for `<=65s` or `9x4` (`1620x1280`) for `>65s`. Use an edge-to-edge grid with flush tiles and no gutters or divider lines. Preserve every sampled frame in full by fitting it inside its tile without cropping or stretching; use in-tile bars only when required to preserve an unexpected source aspect ratio. Keep the sheet compact while UI and text remain readable. Put a crisp, legible `M:SS` timestamp at the top-left of every tile, in amber `#F8C83C` with a dark outline.
- **PRE-EXECUTION STORYBOARD APPROVAL GATE:** Before any full edit, compositing, render, animation, OpenMontage assembly, caption burn-in, or timeline export, export and deliver the planned beats as a timestamped storyboard contact sheet (`storyboard` subcommand) and wait for Ankit to confirm it. Analysis and planning may continue before approval; do not begin full production work until confirmation.

## Core Capabilities
- 12 production pipelines including talking-head, explainer, teaser, and product demo flows.
- Free local tool stack: executes talking-head pipelines using local transcription, automated trimming, caption generation, and multi-track stitching without external paid keys.
- Modular asset lanes: separates speech audio, talking-head foreground, overlay graphics, dynamic b-roll inserts, and audio sound beds.
- Custom styling: supports style overrides (fonts, highlight colors, spring curves, margins) so outputs avoid generic boilerplate aesthetics.

## Setup & Execution
1. Environment:
   - Install locally in workspace (`.venv-openmontage` or local Node/Python orchestrator).
   - Local tool execution: configure speech-to-text with local Whisper, `vector_contact_sheet.py` / `generate_contact_sheet.py` for the dual-aspect contact sheets and storyboard, and local render engines. Do not start full rendering before storyboard confirmation.
2. AGPL-3.0 Compliance:
   - Standard AGPL-3.0 terms apply: generating video deliverables for clients is fully permissible.
3. Pipeline Integration:
   - Supervised by @Apex (Post-Production Lead) and @Relay (Ingest Lead); visual rough-cut plans must pass the Pre-Execution Storyboard Contact Sheet Approval Gate before full editing, compositing, rendering, or animation.

---
name: openmontage
description: Modular end-to-end video production studio and talking-head editing pipelines using OpenMontage (https://github.com/OpenMontageInc/OpenMontage). Coordinates footage ingest, transcript parsing, rough cutting, B-roll insertion, captions, and export with free local tools.
---

# OpenMontage: Modular Video Production Pipeline

Multi-lane automated video production framework covering end-to-end short-form and talking-head pipelines.

## Mandatory Storyboard and Contact-Sheet Gate
- Never visually ingest or review videos frame-by-frame. For source-footage review, use a resized, timestamped, edge-to-edge N×M contact sheet; keep UI/text legible and tiles at the intended 16:9 landscape or 9:16 portrait ratio, without crop or stretch.
- Fit the complete sampled frame/still inside its tile (`contain`); never crop or stretch it. If the source and project aspect ratios differ, use internal letterbox/pillarbox padding so the full image remains visible.
- Place a crisp `M:SS` timestamp at the top-left of every tile and match the supplied `sa1.jpg` layout. Send the sheet and storyboard to Ankit for visual review.
- Make tile edges touch with no gutters or border lines; choose a compact sampling/grid density that still keeps on-screen UI and text readable.
- Wait for Ankit's explicit confirmation before any full editing, compositing, rendering, or animation. Transcription and non-visual metadata preparation may proceed before confirmation.
## Core Capabilities
- 12 production pipelines including talking-head, explainer, teaser, and product demo flows.
- Free local tool stack: executes talking-head pipelines using local transcription, automated trimming, caption generation, and multi-track stitching without external paid keys.
- Modular asset lanes: separates speech audio, talking-head foreground, overlay graphics, dynamic b-roll inserts, and audio sound beds.
- Custom styling: supports style overrides (fonts, highlight colors, spring curves, margins) so outputs avoid generic boilerplate aesthetics.

## Setup & Execution
1. Environment:
   - Install locally in workspace (`.venv-openmontage` or local Node/Python orchestrator).
   - Local tool execution: configure speech-to-text with local Whisper, ffmpeg for frame processing, and local render engines.
2. AGPL-3.0 Compliance:
   - Standard AGPL-3.0 terms apply: generating video deliverables for clients is fully permissible.
3. Pipeline Integration:
   - Supervised by @Apex (Post-Production Lead) and @Relay (Ingest Lead) to automatically intake client raw rushes and output candidate assemblies for creative polish.
   - Before any full production pass, enforce the storyboard/contact-sheet approval gate above.

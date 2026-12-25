---
name: openmontage
description: Modular end-to-end video production studio and talking-head editing pipelines using OpenMontage (https://github.com/OpenMontageInc/OpenMontage). Coordinates footage ingest, transcript parsing, rough cutting, B-roll insertion, captions, and export with free local tools while enforcing contact-sheet ingestion and the pre-execution storyboard contact-sheet gate.
---

# OpenMontage: Modular Video Production Pipeline

Multi-lane automated video production framework covering end-to-end short-form and talking-head pipelines.

## Non-Negotiable Visual Ingestion & Storyboard Gate
- **Zero Frame-by-Frame Video Ingestion:** Never inspect individual frames or frame sequences. Sample representative timestamps and inspect only resized, edge-to-edge timestamped contact-sheet grids (`16:9` `320x180` and `9:16` `216x384`) made with `scripts/storyboard_contact_sheet.py ingest --aspect both`; preserve source aspect ratios with contain fitting, never crop/stretch.
- **Pre-Execution Storyboard Gate:** Before any full animation, compositing, video rendering, or editing, build complete native-layout storyboards for both aspects and generate both contact-sheet grid sets. Every tile needs a crisp, legible top-left `M:SS` timestamp. These complete grids (all pages) are the only visual storyboard handoff to Ankit or downstream teammates. Wait for Ankit to review the complete set and explicitly confirm before execution.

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
   - Supervised by `@Apex` (Post-Production Lead) and `@Relay` (Ingest Lead) to automatically intake client raw rushes and output candidate assemblies for creative polish.

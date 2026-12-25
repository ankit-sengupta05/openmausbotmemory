---
name: openmontage
description: Modular end-to-end video production studio and talking-head editing pipelines using OpenMontage (https://github.com/OpenMontageInc/OpenMontage). Coordinates footage ingest, transcript parsing, rough cutting, B-roll insertion, captions, and export with free local tools.
---

# OpenMontage: Modular Video Production Pipeline

Multi-lane automated video production framework covering end-to-end short-form and talking-head pipelines.

## Mandatory pre-edit storyboard gate
Before any cutting/rough edit, compositing, animation, or video render/export, prepare the complete storyboard from static beat/keyframe artwork and deliver both complete contact-sheet sets to Ankit and downstream recipients. Use edge-to-edge `N×M` tiles matching `C:\AI Video Editor\Refferences\sa1.jpg`: 16:9 landscape (`320×180`, up to 6×6) and 9:16 portrait (`216×384`, up to 6×4), with crisp legible top-left yellow `M:SS` on every tile over subtle dark backing. Preserve source still aspect ratio without cropping or stretching; letterbox/pillarbox as needed, and keep UI/text readable. Split long sequences across pages. Stop until Ankit has reviewed the complete grids and explicitly confirmed. Regenerate and re-approve both grids after any storyboard change. Ingestion, transcription and planning can happen before approval; edit assembly cannot.

Never perform frame-by-frame visual ingestion or QA. Present sampled visual evidence only as resized timestamped contact-sheet grids.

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

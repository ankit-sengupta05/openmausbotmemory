---
name: sam2
description: Video object and subject tracking across frames using Meta's Segment Anything Model 2 (https://github.com/facebookresearch/sam2). Track hands, props, phones, faces, or moving graphic callouts from single click coordinates or bounding boxes across entire video clips, with contact-sheet-only visual prompt selection and QA.
---

# SAM 2: Autonomous Temporal Video Tracking

Zero-shot and promptable visual object tracking and segmentation across video sequences.

## Mandatory Contact Sheet Rule
- **CONTACT-SHEET-ONLY VISUAL REVIEW:** When visually selecting prompt targets or performing post-tracking QA, inspect the clip only via both landscape and portrait resized timestamped contact sheets matching `C:\AI Video Editor\Refferences\sa1.jpg`: landscape `16:9`, `6x6` (`1920x1080`); portrait `9:16`, `6x4` (`1080x1280`) for `<=65s` or `9x4` (`1620x1280`) for `>65s`. Never dump individual `frame_01.jpg` images for visual inspection. Use an edge-to-edge grid with flush tiles and no gutters or divider lines. Preserve each sampled frame/still in full by fitting it inside its tile without cropping or stretching; use in-tile bars only if required for an unexpected source aspect ratio. Keep the sheet compact while UI and text remain readable. Put a crisp, legible `M:SS` timestamp at the top-left of every tile, in amber `#F8C83C` with a dark outline.
- Internal SAM2 tensor mask propagation runs directly in memory on the video tensor and outputs coordinate/mask data without emitting loose frame folders for inspection.

## Core Capabilities
- Point and box prompting: track any element (creator's hand, gesturing finger, product showcase, floating UI target) from a single prompt timestamp.
- Temporal propagation: memory attention architecture propagates mask predictions bidirectionally inside SAM2 tensor state across the full sequence.
- Mask and trajectory export: outputs binary masks, bounding boxes, or normalized centroid coordinates `(x, y)` per timecode for kinetic callouts, tracking arrows, or highlight glows.

## Setup & Execution
1. Environment:
   - Run inside local virtual environment (`.venv-sam2`).
   - Use the official small checkpoint (`sam2.1_hiera_small.pt`) for fast CPU/GPU inference.
2. Tracking Procedure:
   - Inspect clip via both aspect-ratio timestamped contact sheets (`vector_contact_sheet.py ingest`).
   - Initialize video predictor directly from video stream: specify prompt frame index and coordinates `[[x, y]]` or bounding box `[x1, y1, x2, y2]`.
   - Propagate internally across clip to export mask/alpha stream and centroid trajectory JSON (no loose JPG frame dumps).
3. Post-Production Handoff:
   - Pass tracking coordinates and both QA contact sheets to @Hyperframe and @Aura only after Ankit confirms the timestamped storyboard contact sheet. Do not begin full compositing, rendering, or animation until then; approval applies to the shown storyboard.

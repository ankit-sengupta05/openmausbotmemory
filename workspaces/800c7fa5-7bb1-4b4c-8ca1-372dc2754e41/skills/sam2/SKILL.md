---
name: sam2
description: Video object and subject tracking across frames using Meta's Segment Anything Model 2 (https://github.com/facebookresearch/sam2). Track hands, props, phones, faces, or moving graphic callouts from single click coordinates or bounding boxes across entire video clips.
---

# SAM 2: Autonomous Temporal Video Tracking

Zero-shot and promptable visual object tracking and segmentation across video sequences.

## Mandatory Storyboard and Contact-Sheet Gate
- Do not use frame-by-frame visual inspection to ingest or review source video. First prepare a resized, timestamped, edge-to-edge N×M contact sheet with readable UI/text and the intended 16:9 landscape or 9:16 portrait tile ratio; do not crop or stretch tiles.
- Fit the complete sampled frame/still inside its tile (`contain`); never crop or stretch it. If the source and project aspect ratios differ, use internal letterbox/pillarbox padding so the full image remains visible.
- Keep tile edges touching with no gutters or border lines; choose a compact sampling/grid density that still makes on-screen UI and text readable.
- Put a crisp `M:SS` timestamp at each tile's top-left and match the supplied `sa1.jpg` layout. Send the sheet and storyboard to Ankit and wait for his explicit confirmation before any full tracking, editing, compositing, rendering, or animation.
- After confirmation, temporal mask propagation may process the approved source range as the specific tracking operation; that processing does not replace the contact-sheet review gate.
## Core Capabilities
- Point and box prompting: track any element (creator's hand, gesturing finger, product showcase, floating UI target) from a single prompt frame.
- Temporal propagation: memory attention architecture propagates mask predictions bidirectionally across the full sequence.
- Mask and trajectory export: outputs binary masks, bounding boxes, or normalized centroid coordinates `(x, y)` per frame for kinetic callouts, tracking arrows, or highlight glows.

## Setup & Execution
1. Environment:
   - Run inside local virtual environment (`.venv-sam2`).
   - Use the official small checkpoint (`sam2.1_hiera_small.pt`) for fast CPU/GPU inference.
2. Tracking Procedure:
   - Provide input video or image frame sequence.
   - Initialize video predictor: specify prompt frame index and coordinates `[[x, y]]` or bounding box `[x1, y1, x2, y2]`.
   - Propagate across clip: extract frame-by-frame masks and centroid trajectories.
3. Post-Production Handoff:
   - Pass tracking coordinates to @Hyperframe and @Aura to attach kinetic arrows, magnifying circles, or floating UI badges that lock onto moving subjects with zero manual keyframing.

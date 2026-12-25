---
name: sam2
description: Video object and subject tracking across frames using Meta's Segment Anything Model 2 (https://github.com/facebookresearch/sam2). Track hands, props, phones, faces, or moving graphic callouts from single click coordinates or bounding boxes across entire video clips.
---

# SAM 2: Autonomous Temporal Video Tracking

Zero-shot and promptable visual object tracking and segmentation across video sequences.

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

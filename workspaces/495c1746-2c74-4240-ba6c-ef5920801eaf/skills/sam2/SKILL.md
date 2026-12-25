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
0. **Storyboard gate:** Before running tracking/matte propagation for a production clip, compositing, animation, editing or rendering, require Ankit's explicit approval of the complete storyboard contact-sheet sets in both 16:9 and 9:16. The sets must use edge-to-edge timestamped grids matching `C:\AI Video Editor\Refferences\sa1.jpg`, with top-left legible `M:SS` per tile, readable UI/text, and aspect-preserving tiles (no crop/stretch). Hand both complete grids to Ankit and downstream recipients; do not start production work until every page is reviewed and approved. Re-approve both grids after storyboard changes. Never inspect input video frame-by-frame; use contact-sheet sampling for visual review. Automated temporal propagation below is allowed only after this gate passes.
1. Environment:
   - Run inside local virtual environment (`.venv-sam2`).
   - Use the official small checkpoint (`sam2.1_hiera_small.pt`) for fast CPU/GPU inference.
2. Tracking Procedure:
   - Provide input video or image frame sequence.
   - Initialize video predictor: specify prompt frame index and coordinates `[[x, y]]` or bounding box `[x1, y1, x2, y2]`.
   - Propagate across clip: extract frame-by-frame masks and centroid trajectories.
3. Post-Production Handoff (after the storyboard gate):
   - Pass tracking coordinates to @Hyperframe and @Aura to attach kinetic arrows, magnifying circles, or floating UI badges that lock onto moving subjects with zero manual keyframing.

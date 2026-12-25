---
name: birefnet
description: High-resolution subject cutout, background matting, and rotoscoping using BiRefNet (https://github.com/ZhengPeng7/BiRefNet). Generates crisp alpha mattes down to hair strands, ears, and fingers to place talking-head subjects in front of dynamic 3D or motion graphic backgrounds without green screens.
---

# BiRefNet: High-Resolution Matting & Rotoscoping

Automated foreground segmentation and alpha matte extraction for talking head videos and product overlays.

## Mandatory Storyboard and Contact-Sheet Gate
- Never visually ingest or review source videos frame-by-frame. Make a resized, timestamped, edge-to-edge N×M contact sheet for visual review, with legible UI/text, tiles in the project's 16:9 landscape or 9:16 portrait ratio, and no crop or stretch.
- Fit the complete sampled frame/still inside its tile (`contain`); never crop or stretch it. If the source and project aspect ratios differ, use internal letterbox/pillarbox padding so the full image remains visible.
- Keep tile edges touching with no gutters or border lines; choose a compact sampling/grid density that still makes on-screen UI and text readable.
- Put a crisp `M:SS` timestamp at each tile's top-left, matching the supplied `sa1.jpg` layout. Send it with the storyboard to Ankit and wait for his explicit confirmation before any full video matting, editing, compositing, rendering, or animation.
- After approval, run only the scoped batch matte pass needed for the confirmed edit; frame-sequence processing for matte generation is an effect operation, not a substitute for visual review or approval.
## Core Capabilities
- Bilateral Reference Network architecture designed for high-resolution dichotomous image segmentation.
- Clean boundary preservation: hair, fingers, glass, intricate clothing borders.
- Matte outputs: generates grayscale alpha masks (white = foreground, black = background) or transparent PNG/ProRes 4444 video.

## Operating Rules & Workflow
1. Environment:
   - Run in an isolated local Python virtual environment (`.venv-birefnet`).
   - Inference-only mode.
   - Load the model directly using repo code (`BiRefNet-general` checkpoint); do NOT use untrusted remote code execution flags.
2. Frame Processing:
   - After the storyboard/contact-sheet gate is cleared, process only the approved source range and target frame rate; do not use frame-by-frame visual inspection as the ingest or review method.
   - Batch process frames through BiRefNet to produce alpha matte sequences.
   - Apply slight temporal smoothing across sequential mattes to eliminate edge flicker or jitter.
3. Compositing Guideline:
   - Always apply a subtle edge color spill suppression and light wrap (rim lighting matching the background environment) so the subject does not look like a flat cutout sticker.
   - Feed matte sequences to @Compositor for multi-layer Remotion/AfterEffects/FFmpeg compositing.

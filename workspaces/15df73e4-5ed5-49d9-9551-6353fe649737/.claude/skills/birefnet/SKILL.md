---
name: birefnet
description: High-resolution subject cutout, background matting, and rotoscoping using BiRefNet (https://github.com/ZhengPeng7/BiRefNet). Generates crisp alpha mattes down to hair strands, ears, and fingers to place talking-head subjects in front of dynamic 3D or motion graphic backgrounds without green screens.
---

# BiRefNet: High-Resolution Matting & Rotoscoping

Automated foreground segmentation and alpha matte extraction for talking head videos and product overlays.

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
   - Extract frames from input video at native or target FPS.
   - Batch process frames through BiRefNet to produce alpha matte sequences.
   - Apply slight temporal smoothing across sequential mattes to eliminate edge flicker or jitter.
3. Compositing Guideline:
   - Always apply a subtle edge color spill suppression and light wrap (rim lighting matching the background environment) so the subject does not look like a flat cutout sticker.
   - Feed matte sequences to @Compositor for multi-layer Remotion/AfterEffects/FFmpeg compositing.

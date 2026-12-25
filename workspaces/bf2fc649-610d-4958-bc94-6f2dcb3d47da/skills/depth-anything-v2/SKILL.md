---
name: depth-anything-v2
description: Monocular depth estimation and 2.5D parallax camera motion using Depth Anything V2 (https://github.com/DepthAnything/Depth-Anything-V2). Generates metric/relative depth maps from single 2D images or video frames to create dynamic 3D camera push-ins, focal rack blurs, rolling atmospheric fog, and spatial particle passes.
---

# Depth Anything V2: 2.5D Spatial Parallax Engine

Turn flat 2D photography, screenshots, and footage frames into layered 3D spatial scenes.

## Storyboard & Handoff Gate
- Never visually inspect video frame-by-frame. For human review, use only resized, timestamped, edge-to-edge contact-sheet grids in both native formats (`16:9` and `9:16`); preserve aspect ratio without crop/stretch and put a crisp legible `M:SS` at each tile's top-left.
- Hand every storyboard or visual plan to Ankit or downstream only as the complete two-format contact-sheet grid set, including all pages.
- Do not begin full animation, compositing, rendering, or editing from depth maps until Ankit has reviewed the complete storyboard set and explicitly confirmed.

## Core Capabilities
- Monocular depth prediction: works on arbitrary in-the-wild images with clean boundary definition and depth gradients.
- Model selection: strictly use the Small model checkpoint (`Depth-Anything-V2-Small` / `vits`) for commercial safety and real-time execution speeds. (Base and Large checkpoints carry non-commercial restrictions).
- 2.5D displacement: generates displacement maps used in Remotion/WebGL/Blender shaders to drive slow push-ins, zooms, tilts, and camera dollies.
- Edge inpainting: fills occlusion gaps uncovered during camera displacement to prevent pixel tearing or edge stretching.

## Practical Video Editing Applications
1. Hero image zoom: take a static creator photo or article screenshot, compute depth, and animate a 4–5 second slow parallax push-in where the subject stays anchored while the background recedes.
2. Atmospheric depth layering: insert graphic text, subtitles, or Manim diagrams physically behind foreground subjects at defined depth planes.
3. Tilt-shift & rack focus: apply depth-aware bokeh blurs to simulate high-end cinema lenses.

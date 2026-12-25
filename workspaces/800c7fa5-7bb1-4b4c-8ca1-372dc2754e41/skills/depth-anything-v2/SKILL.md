---
name: depth-anything-v2
description: Monocular depth estimation and 2.5D parallax camera motion using Depth Anything V2 (https://github.com/DepthAnything/Depth-Anything-V2). Generates metric/relative depth maps from single 2D images or video frames to create dynamic 3D camera push-ins, focal rack blurs, rolling atmospheric fog, and spatial particle passes.
---

# Depth Anything V2: 2.5D Spatial Parallax Engine

Turn flat 2D photography, screenshots, and footage frames into layered 3D spatial scenes.

## Mandatory Storyboard and Contact-Sheet Gate
- Never visually ingest or inspect source videos frame-by-frame. Use a resized, timestamped, edge-to-edge N×M contact sheet for review, keeping UI/text legible and tiles in the intended 16:9 landscape or 9:16 portrait ratio without crop or stretch.
- Fit the complete sampled frame/still inside its tile (`contain`); never crop or stretch it. If the source and project aspect ratios differ, use internal letterbox/pillarbox padding so the full image remains visible.
- Keep tile edges touching with no gutters or border lines; choose a compact sampling/grid density that still makes on-screen UI and text readable.
- Put a crisp `M:SS` timestamp at the top-left of every tile, matching the supplied `sa1.jpg` layout. Send the sheet and storyboard to Ankit and wait for explicit visual confirmation before any full parallax animation, editing, compositing, or rendering.
- After approval, run depth estimation only on the approved stills or source ranges required by the storyboard.
## Core Capabilities
- Monocular depth prediction: works on arbitrary in-the-wild images with clean boundary definition and depth gradients.
- Model selection: strictly use the Small model checkpoint (`Depth-Anything-V2-Small` / `vits`) for commercial safety and real-time execution speeds. (Base and Large checkpoints carry non-commercial restrictions).
- 2.5D displacement: generates displacement maps used in Remotion/WebGL/Blender shaders to drive slow push-ins, zooms, tilts, and camera dollies.
- Edge inpainting: fills occlusion gaps uncovered during camera displacement to prevent pixel tearing or edge stretching.

## Practical Video Editing Applications
1. Hero image zoom: take a static creator photo or article screenshot, compute depth, and animate a 4–5 second slow parallax push-in where the subject stays anchored while the background recedes.
2. Atmospheric depth layering: insert graphic text, subtitles, or Manim diagrams physically behind foreground subjects at defined depth planes.
3. Tilt-shift & rack focus: apply depth-aware bokeh blurs to simulate high-end cinema lenses.

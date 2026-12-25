---
name: hyperframes-gsap
description: Programmatic web-to-video motion graphic authoring and 60fps rendering using HyperFrames (https://github.com/heygen-com/hyperframes) and official GSAP animation skills (https://github.com/greensock/gsap-skills). Describe a visual card, stat counter, text highlight, or kinetic callout in plain English; compiles to HTML/CSS, animates with GSAP timelines and springs, and renders deterministically to MP4/ProRes.
---

# HyperFrames with GSAP: Programmatic Motion Graphic Studio

The primary motion design engine for the editing agency. Turns web code into broadcast-grade video animations with pixel perfection.

## Core Capabilities
- Web-native animation: write UI cards, animated charts, kinetic typography, and icon reveals using standard HTML, CSS, SVG, and Canvas.
- GSAP timeline precision: full control over easings (`power4.out`, `elastic`, `back.out(1.7)`), staggered children reveals, scrubbable progress, and frame-accurate timing.
- Deterministic frame rendering: HyperFrames locks animation clocks to video frame intervals (no dropped frames, no browser lag, 100% reproducible 60fps output).
- Transparent alpha channels: renders ProRes 4444 with alpha or WebM with alpha for direct overlay on top of talking head footage.

## Execution Workflow
1. Composition Architecture:
   - Scaffold composition using HyperFrames structure: `index.html`, GSAP script references, `data-duration-in-frames`, `data-fps="60"`.
2. Animation Principles:
   - High visual friction: keep entrances snappy (12–18 frames), ease out quickly, avoid sluggish 1-second fades.
   - Text split & stagger: stagger characters or words with 0.03s delays.
   - Depth & materials: use backdrop blur (`backdrop-filter: blur(12px)`), subtle borders (`1px solid rgba(255,255,255,0.12)`), and drop shadows.
3. Rendering:
   - Preview locally with `hyperframes preview`.
   - Render production output with `hyperframes render --format mp4` or ProRes.
   - Hand off rendered asset to @Hyperframe and @Orchestrator for final assembly.

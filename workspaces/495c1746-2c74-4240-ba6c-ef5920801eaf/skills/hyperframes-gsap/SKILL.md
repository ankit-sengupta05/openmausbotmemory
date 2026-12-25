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
0. **Storyboard approval gate (required):** Before building/running a full animation, compositing, editing/cutting footage, or rendering/exporting video, create the complete storyboard from static beat/keyframe artwork. Use `storyboard_contact_sheet.py storyboard` to produce both complete edge-to-edge sets: 16:9 landscape (`320×180`, up to 6×6) and 9:16 portrait (`216×384`, up to 6×4). Put a crisp, legible yellow `M:SS` timestamp at top-left of every tile on a subtle dark backing, matching `C:\AI Video Editor\Refferences\sa1.jpg`; keep UI/text readable and preserve source-image aspect ratio without crop or stretch (letterbox/pillarbox as needed). Split long sequences into pages. Deliver both grids to Ankit and downstream recipients in grid form, then stop until Ankit reviews every page and explicitly confirms. After any storyboard revision, regenerate and re-approve both sets before executing that revision. A static storyboard still is not a rendered animation. After approval, record it in the manifest and require `render_gate.py check-approved` to pass before execution; render commands verify the approval again.
1. Composition Architecture (after approval):
   - Scaffold composition using HyperFrames structure: `index.html`, GSAP script references, `data-duration-in-frames`, `data-fps="60"`.
2. Animation Principles (after approval):
   - High visual friction: keep entrances snappy (12–18 frames), ease out quickly, avoid sluggish 1-second fades.
   - Text split & stagger: stagger characters or words with 0.03s delays.
   - Depth & materials: use backdrop blur (`backdrop-filter: blur(12px)`), subtle borders (`1px solid rgba(255,255,255,0.12)`), and drop shadows.
3. Compositing, editing and rendering (after approval):
   - Do not composite, cut/edit footage, or build/run the full animation before the storyboard gate is confirmed.
   - Preview locally with `hyperframes preview`.
   - Render production output with `hyperframes render --format mp4` or ProRes.
   - Hand off rendered asset to @Hyperframe and @Orchestrator for final assembly.

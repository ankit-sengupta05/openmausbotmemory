---
name: hyperframes-gsap
description: Programmatic web-to-video motion graphic authoring and 60fps rendering using HyperFrames (https://github.com/heygen-com/hyperframes) and official GSAP animation skills (https://github.com/greensock/gsap-skills). Describe a visual card, stat counter, text highlight, or kinetic callout in plain English; compiles to HTML/CSS, animates with GSAP timelines and springs, enforces the pre-execution timestamped storyboard contact-sheet gate (16:9 and 9:16), and renders deterministically to MP4/ProRes after owner approval.
---

# HyperFrames with GSAP: Programmatic Motion Graphic Studio

The primary motion design engine for the editing agency. Turns web code into broadcast-grade video animations with pixel perfection.

## Non-Negotiable Visual & Token Directives
- **Zero Frame-by-Frame Video Ingestion:** Never inspect reference reels or rendered videos frame-by-frame. Always ingest reference or post-render videos via `scripts/storyboard_contact_sheet.py ingest`.
- **Mandatory Pre-Execution Storyboard Contact-Sheet Gate:** Before any full animation, compositing, editing, `hyperframes render`, or full-length `.mp4` / ProRes export, create complete keyframe storyboards in both native formats and compile the full edge-to-edge N×M grid sets (`0px` margin, `0px` gap; every tile has a crisp, legible top-left `M:SS` timestamp matching `C:\AI Video Editor\Refferences\sa1.jpg`):
  - **Landscape (`16:9`):** `320x180` tiles, `6 cols x up to 6 rows` (max `36` tiles/sheet = `1920x1080`).
  - **Portrait (`9:16`):** `216x384` tiles, `6 cols x up to 4 rows` (max `24` tiles/sheet = `1296x1536`).
- **Aspect integrity:** Preserve each composition's aspect ratio. Prepare a native layout for each format; never crop or stretch a single layout to fake the other. Contact-sheet tiles use contain/letterbox fitting when the source and tile ratios differ.
- **HARD STOP:** The complete two-format contact-sheet grids, including every continuation page, are the only visual storyboard handoff to Ankit or downstream teammates. Deliver the complete set to Ankit and wait for his review and explicit confirmation before full animation, compositing, editing, or rendering.

## Core Capabilities
- Web-native animation: write UI cards, animated charts, kinetic typography, and icon reveals using standard HTML, CSS, SVG, and Canvas.
- GSAP timeline precision: full control over easings (`power4.out`, `elastic`, `back.out(1.7)`), staggered children reveals, scrubbable progress, and frame-accurate timing.
- Deterministic frame rendering: HyperFrames locks animation clocks to video frame intervals (no dropped frames, no browser lag, 100% reproducible 60fps output).
- Transparent alpha channels: renders ProRes 4444 with alpha or WebM with alpha for direct overlay on top of talking head footage.

## Execution Workflow
1. **Reference Ingestion (If Applicable):**
   - Convert any reference video to a contact sheet first:
     ```bash
     python "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\storyboard_contact_sheet.py" ingest --video "<reference.mp4>" --out "<out_dir>\reference_contact_sheet.jpg" --aspect both
     ```
2. **Composition Architecture (Scrubbable):**
   - Scaffold composition using HyperFrames structure: `index.html`, GSAP script references, `data-width` / `data-height` (`1920x1080` for `16:9` or `1080x1920` for `9:16`), `data-duration-in-frames`, `data-fps="60"`.
   - Attach main timeline to `window.tl = gsap.timeline({ paused: true })` (or expose `window.__hfSeek(tSeconds)`) so beat keyframes can be scrubbed deterministically without rendering video.
3. **Animation Principles:**
   - High visual friction: keep entrances snappy (12-18 frames), ease out quickly, avoid sluggish 1-second fades.
   - Text split & stagger: stagger characters or words with 0.03s delays.
   - Depth & materials: use backdrop blur (`backdrop-filter: blur(12px)`), subtle borders (`1px solid rgba(255,255,255,0.12)`), and drop shadows.
4. **Pre-Execution Storyboard Keyframe Capture Gate (MANDATORY):**
   - Capture beat stills directly from HTML/GSAP and pack the timestamped contact sheet:
     ```bash
     node "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\capture_gsap_storyboard.mjs" --html "<native_aspect_comp_dir>\index.html" --beats "0,0.5,1.0,1.5,2.0,2.5,3.0" --aspect auto --out "<out_dir>\storyboard_native.jpg"
     ```
   - Or pack pre-captured beat stills + `storyboard_beats.json` manually:
     ```bash
     python "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\storyboard_contact_sheet.py" storyboard --frames-dir "<native_aspect_stills_dir>" --manifest "<storyboard_beats.json>" --aspect <native_aspect> --out "<out_dir>\storyboard_native.jpg"
     ```
   - Verify typography hierarchy, 60/30/10 OLED contrast (`>= 14.5:1`), `9:16` safe zones (`x: 5.5%-95.1%`, `y: 11.6%-79.6%`, right action notch `x <= 81.9%` below `y 44.1%`) or `16:9` margins.
   - Capture and pack each native aspect separately (`16:9` and `9:16`); `--aspect both` is reserved for ingestion and only repacks the same stills into two tile sizes. Present both complete contact-sheet sets to Ankit and **STOP until Ankit reviews the complete storyboard and explicitly approves**.
5. **Production Rendering (Post-Approval Only):**
   - Preview locally with `hyperframes preview` if needed.
   - Render production output with `hyperframes render --format mp4` or ProRes after owner confirmation.
   - Hand off rendered asset to `@Hyperframe` and `@Orchestrator` for final assembly.

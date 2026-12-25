---
name: null-motion
description: Rapid motion graphics drafting, scene cut planning, and 20-beat HyperFrames visual prototyping engine. Deconstructs reference films into synchronized draft beats and exports frame-accurate MP4 breakdowns.
metadata:
  tags: motion-graphics, nullmotion, hyperframes, video-breakdown, scene-detection, gsap, drafts, rapid-prototyping
---

# NullMotion — Rapid Motion Graphics Beat Drafting & Breakdown Engine

## Overview & Philosophy

**NullMotion** (`https://github.com/blixvip/NullMotion`) is a zero-dependency motion graphics drafting and breakdown engine. Every viral motion design ad or high-retention video starts as a structural visual blueprint: **which beat appears in which section, how elements enter, and the precise moment cuts land**.

NullMotion solves the critical prototyping bottleneck:
1. **Never jump into full After Effects or complex Remotion code blindly without a draft beat structure.**
2. Build rough, lightweight, high-contrast visual drafts using **20 standard primitive beats** (`text`, `logo`, `input`, `chat`, `window`, `phone`, `cards`, `list`, `chart`, `notify`, `icons`, `hub`, `cloud`, `collage`, `logos`, `shape`, `burst`, `grid`, `split`, `face`).
3. Align every beat with master scene detection cuts (`select='gt(scene,0.18)'`).
4. Once the structural cadence, typography scale, negative space, and focal paths are locked in the draft phase, promote the beats into production Remotion components or After Effects composition layers.

---

## The 20 Primitive Visual Beats in NullMotion

Each section is driven by 1 to 2 visual beats. Every beat adheres to strict layout rules: flat shapes, high typographic contrast, one clear entrance ease (`back.out`, `power3.out`, `power2.out`), and a continuous subtle drift (`scale: 1 + 0.04`).

| Beat Kind | Primary Visual Elements | Animation Behavior & Easing | Remotion / AE Production Equivalent |
|---|---|---|---|
| `text` | Headline / kinetic typography, size-adaptive (`fontFor`), line-height: 1.1 | Staggered word entrance (`y: 24, opacity: 0`, ease `power3.out`) + continuous scale drift | Kinetic Text layer / Text Animator with per-word stagger |
| `logo` | Brand icon mark (48x48 rounded 12px) + typographic logotype + optional sub-label | Mark spins & scales (`scale: 0, rotation: -40`, ease `back.out(1.8)`); logotype reveals via `clipPath: inset(0 100% 0 0)` wipe | Mask reveal + Shape layer scale bounce |
| `input` | Search / AI prompt pill bar (440x100px) with `+` action and circular submit button | Box slides up (`y: 20`); text types letter-by-letter (`steps(n)`); submit button pulses (`scale: 1.25`) | Typed text animator + button spring pop |
| `chat` | Speech bubble with asymmetric border radius (18px 18px 4px 18px) + reply skeleton bars | Message slides in (`y: 16, scale: 0.95`); responder avatar fades in; 3 content skeleton bars wipe width | Chat bubble notification sequence |
| `window` | macOS/Browser app window with 3 traffic lights, sidebar navigation bars, content tiles, and mouse pointer | Window scales up (`y: 30, scale: 0.95`); interior tiles stagger in; animated vector pointer swoops across window | App UI Mockup / Browser Frame layer |
| `phone` | Mobile viewport (150x292px, 28px border radius, top speaker pill) + 5 feed rows + headline | Phone rises from bottom (`y: 80, ease power3.out`); internal feed rows slide in from left (`x: -10`) | Mobile Device Mockup / 3D phone tilt |
| `cards` | 2x3 grid of 6 rounded cards (142x98px) with alternating background fills | Cards pop sequentially from center (`scale: 0, stagger: 0.07, ease back.out(1.6)`) + continuous drift | Feature Grid / Bento Box cards |
| `list` | Vertical bullet checklist with circular status badges | Items slide in from left (`x: -16`); status circles fill with accent color sequentially (`borderColor & backgroundColor`) | Checkmark list reveal |
| `chart` | Coordinate axes + smooth SVG cubic bezier trend line (`stroke-dashoffset`) + callout stat badge | Trend line draws on (`stroke-dashoffset: 0`); callout badge pops in with scale bounce | Animated SVG chart / After Effects Stroke trim paths |
| `notify` | Floating pill banner (420x84px) with accent app icon + headline text | Drops down from top with bouncy settle (`y: -160, ease back.out(1.3)`) + subtle drift | iOS/macOS push notification banner |
| `icons` | 3x5 matrix of 15 alternating square and circular brand/feature badges | Radial stagger pop from center outward (`scale: 0, stagger { from: 'center' }`) + subtle rotation | Ecosystem grid / Partner integrations |
| `hub` | Central core node (96x96px) surrounded by 4 orbital connector pills | Core explodes open with spring bounce; 4 satellite pills slide inward from alternating sides (`x: ±60`) | Central engine architecture diagram |
| `cloud` | Central hero headline word enveloped by floating satellite keyword tags | Hero headline scales up (`scale: 0.9`); satellite keywords fade and float upward/downward on sine waves | Semantic keyword cloud |
| `collage` | 5 scattered photo/media cards at varied offsets and angles + headline | Photo cards fling in with alternating rotational tilt (`rotation: ±12°, ease back.out(1.6)`); headline rises | Creative moodboard / UGC photo stack |
| `logos` | Multi-row infinite marquee ticker strips | Strips enter staggered; rows slide continuously in opposing directions (`x: -120` vs `x: 90`) | Client logo marquee carousel |
| `shape` | 3D isometric tile (140x140px, perspective 600px) with drop shadow and glossy sweep | Drops in tilted (`rotationX: 50, rotationZ: -12`), settles to 0, rotates slowly in 3D (`rotationY: 28`), light sheen wipes across | 3D product token / Abstract glass tile |
| `burst` | Central horizontal blast line + 8-point rotating starburst emblem + label | Line expands horizontally (`scaleX: 1`); starburst pops with spin (`rotation: -90 -> 90`); label settles below | Big announcement / Major feature drop |
| `grid` | 4 large quadrant cards (304x164px) filling the viewport | Cards stagger scale in from 0.9 with soft opacity fade | 4-Pillar product architecture overview |
| `split` | Half-screen high-contrast split: colored hero panel on left + skeleton bars on right | Left panel wipes in from left edge (`xPercent: -100`); right side text bars wipe across | Before/After or Feature/Benefit split |
| `face` | Minimalist circular mascot/avatar with animated blinking eyes | Mascot scales in with bounce; eyes blink (`scaleY: 0.1` repeat); body bobs gently | AI Avatar / Conversational companion |

---

## Scene Planning & Beat Breakdown Workflow

NullMotion breaks down any reference video using two core CLI commands:

### 1. Plan Sections and Detect Scene Cuts
```bash
# From repository root or within .agents/skills/NullMotion
node scripts/plan-sections.mjs
```
- Uses FFmpeg scene detection filter: `select='gt(scene,0.18)'`.
- Identifies exact frame timestamps of scene cuts.
- Splits the timeline into 3 to 8 logical sections (Hook, Problem, Solution Reveal, Core Demo, Proof/Metrics, Call To Action).
- Generates contact sheets (thumbnail mosaics) for every section.

### 2. Define Section Beats (`drafts.json`)
Sections are structured in `public/references/drafts.json` using the 20 beat primitives:
```json
{
  "sections": [
    {
      "name": "Hook",
      "start": 0.0,
      "end": 2.4,
      "beats": [
        ["burst", "STOP WASTING TIME"],
        ["notify", "New Update Live"]
      ]
    },
    {
      "name": "Problem",
      "start": 2.4,
      "end": 5.8,
      "beats": [
        ["chat", "Manual edits take 4 hours."],
        ["list", "Endless revisions|Lost keyframes|Render crashes"]
      ]
    },
    {
      "name": "Solution",
      "start": 5.8,
      "end": 9.2,
      "beats": [
        ["window", "NullMotion AI Prototyping"],
        ["shape", "Instant Draft Engine"]
      ]
    },
    {
      "name": "Metrics",
      "start": 9.2,
      "end": 12.0,
      "beats": [
        ["chart", "+340% RETENTION"],
        ["cards", "Key Features"]
      ]
    }
  ]
}
```

### 3. Launch Draft Preview & Frame-Accurate Export
```bash
npm start
# Opens http://127.0.0.1:4343
```
- **Top Viewport**: Full finished video / reference playback.
- **Bottom Draft Rack**: Synchronized black-and-white HyperFrames drafts with live active outline following the playhead.
- **Export**: Generates a 1920x1080 MP4 at 24 Mbps using WebCodecs frame-by-frame rendering with audio muxing.

---

## Agent Prompt Integration Directives

When writing motion design plans, Remotion code, or After Effects replication scripts, the agent **MUST enforce the NullMotion Prototyping Phase**:

1. **Phase 1: Draft Beat Mapping (Mandatory First Step)**
   - Prior to coding any React components or setting AE keyframes, map every second of the script to 1 or 2 NullMotion beat primitives.
   - Specify: `[Timestamp] -> Section Name -> Beat Kind -> Visual Headline/Content -> Focal Target`.

2. **Phase 2: Cadence & Drift Synchronization**
   - Ensure every beat implements the **NullMotion Drift Rule**: Static elements are forbidden. Every element must have an active primary entrance easing, followed by a continuous subtle scale or positional drift (`scale 1.0 -> 1.04` or slow sine drift) across its entire duration.

3. **Phase 3: Production Promotion**
   - Map each beat primitive directly to its production Remotion / AE implementation:
     - `beat: "text"` -> `<KineticText>` Remotion component with `spring()` physics or AE `Text Animator` with `Per-Character Ramp Down`.
     - `beat: "window"` -> `<MockWindow>` with glassmorphic backdrop, SVG traffic lights, and animated Bezier cursor.
     - `beat: "shape"` -> 3D isometric extruded card with specular light sweep and Deep Glow 2.
     - `beat: "chart"` -> SVG cubic bezier path with animated `strokeDashoffset` + `<Counter>` spring number badge.

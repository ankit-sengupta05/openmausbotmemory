---
name: ae-motion-design
description: >
  Master autonomous motion design and video editing skill for Adobe After Effects & Premiere Pro.
  Codifies all knowledge from the 75 masterclasses, courses, tutorials, and case studies in data/
  including the Elyxir 2026 SaaS standard, the Claude autonomous YouTube editing pipeline,
  Proximity Expressions V2, Dynamic 3D Camera mastery, and kinetic typography.
  Use this skill whenever creating, animating, reviewing, or refining motion graphics, SaaS explainer
  scenes, UI cards, 3D camera sweeps, proximity rigs, and sound-synchronized animations.
metadata:
  version: "2.0.0"
  author: "MotionForge AE & Antigravity"
  standards: "After Effects 2026 Native + Elyxir 2026 + Claude Autonomous Pipeline"
---

# Master Motion Design & Autonomous Video Editing Codex (`ae-motion-design`)

This skill codifies the complete intelligence extracted from the 75 masterclasses, course libraries, and case studies in `data/`, establishing an authoritative standard for autonomous, high-end motion design and video editing in Adobe After Effects.

---

## 1. The 7-Stage Autonomous Editing Pipeline
*Codified from: `How to Edit Premium YouTube Videos Using ONLY Claude Full Breakdown.mp4`*

Every automated video editing and motion graphics task follows a strict 7-stage lifecycle to guarantee structural integrity, word-accurate timing, and visual excellence without burning unnecessary AI credits.

```mermaid
graph TD
    S1[1. Rules & Constraints] --> S2[2. Cutting & Audio Sync]
    S2 --> S3[3. Planning & Scene Blueprint]
    S3 --> S4[4. Design References & Asset Ingestion]
    S4 --> S5[5. Animating the Intro / Hook]
    S5 --> S6[6. Animating the Explainer Body]
    S6 --> S7[7. Sound Design & Audio Sync]
    S7 --> QA[8. Autonomous Verification & QA Loop]
```

### 1.1 Stage 1 — Rules & Architectural Constraints
- Always inspect the open AE project, composition size, and frame rate before creating layers.
- Lock frame rate to 30 fps or 60 fps (avoid fractional drift unless explicitly matching imported footage).
- Enforce the **Elyxir SaaS Color System** and typography hierarchy from the first frame.

### 1.2 Stage 2 — Cutting & Speech-Cadence Synchronization
- Visual changes trigger on spoken emphasis words, not on silence.
- Transition cuts must occur exactly on beat or syllable stress.
- Punch-in camera framing: dynamic focal zoom shifts (110% - 118% scale) centered on the speaker's eye line or focal graphic point.

### 1.3 Stage 3 — Planning & Scene Blueprint
- Decompose complex narratives into modular compositions:
  - `Scene_01_Hook`: High-energy multi-element entrance (0:00 - 0:03).
  - `Scene_02_Problem`: Visual friction, desaturated palette or red/orange accents.
  - `Scene_03_Architecture`: 3D network topology, floating UI glass cards, core nodes.
  - `Scene_04_FeatureDemo`: Proximity-reactive cursor interaction, click ripple, metric counters.
  - `Scene_05_CTA`: Settling camera, glowing pill badge, subtle breathing loop.

### 1.4 Stage 4 — Design References & Asset Ingestion
- Pre-structure the AE Project panel:
  - `_Projects`: Master sequences and chapter comps.
  - `Compositions`: Scene pre-comps.
  - `Footage`: External graphics, logos, vector icons, UI assets.
  - `Solids`: Backgrounds, adjustment layers, nulls.
  - `Audio`: Voiceover stems, music beds, keyframe SFX.

### 1.5 Stage 5 — Animating the Intro / Hook
- Instant visual engagement within the first 15 frames:
  - Background radial ambient ramp sweeps upward.
  - 3D Glass Card pops with snappy UI ease (`inEase: 85%`, `outEase: 40%`).
  - Text animator cascades by character (`smoothness: 0` for punchy kinetic energy).
  - 3D Camera drifts forward with subtle organic wiggle.

### 1.6 Stage 6 — Animating the Body & Interactive UI
- Proximity-reactive rigs drive layer displacement, scaling, and 3D Y-rotation based on cursor distance.
- Metric counters use Math.round expressions linked to a Slider Control.
- Interactive click animation: scale squashes to 92% on click frame, springs back to 104%, then settles to 100% via exponential overshoot.

### 1.7 Stage 7 — Integrated Sound Design
- Synchronize audio cues directly to visual keyframe events:
  - **Sub-Bass Whoosh**: On heavy 3D camera pans and scene transitions.
  - **Glass Click / Tick**: On character text reveals and button activation.
  - **Digital Risers**: Preceding major UI reveals by 8 - 12 frames.
  - **Ambient Drone Bed**: High-pass filtered background bed creating depth.

### 1.8 Stage 8 — Autonomous Verification & Self-Correction
- Render preview frames at 15-frame increments (`0.5s`, `1.5s`, `3.0s`, `4.5s`).
- Inspect rendered images for:
  - Text clipping or contrast clashes against background.
  - Blank frames during transition handoffs.
  - Unintended motion spikes or expression compilation errors.
- Correct specifically the affected properties and verify again before final delivery.

---

## 2. The Elyxir 2026 SaaS Visual Aesthetic Contract
*Codified from: `vidssave.com Best Explainer SaaS Video of 2026 _ Elyxir 720P.mp4`*

To achieve visual parity or superiority over the Elyxir 2026 standard, every motion asset must adhere to these design tokens:

### 2.1 Color Palette & Light Tokens
| Token Name | Hex Code | Normalized RGB | Usage |
|---|---|---|---|
| **Deep Canvas** | `#080b11` | `[0.03, 0.04, 0.07]` | Main space backdrop |
| **Card Surface** | `#0d141e` | `[0.05, 0.08, 0.12]` | Translucent glass fill (65-75% opacity) |
| **Bevel Border** | `#4785f5` / `#ffffff` | `[0.28, 0.52, 0.95]` | Hairline 1.5px bevel stroke (30-40% opacity) |
| **Accent Emerald** | `#1fe08c` | `[0.12, 0.88, 0.55]` | Core glow, botanical badge, success pills |
| **Accent Cyan** | `#00e0ff` | `[0.00, 0.88, 1.00]` | Secondary highlights, network satellite strokes |
| **Text Primary** | `#ffffff` | `[1.00, 1.00, 1.00]` | Headings, active values, crisp icons |
| **Text Muted** | `#a3b3cc` | `[0.64, 0.70, 0.80]` | Subtitles, labels, descriptions |

### 2.2 3D Frosted Glass Card Architecture
1. **Geometry**: Rounded rectangle shape layer with corner radius `24px` to `32px`.
2. **Fill**: Semi-transparent dark slate `[0.05, 0.08, 0.12]` at `65%` opacity.
3. **Stroke**: 1.5px stroke with soft gradient or white/cyan tint at `35%` opacity (simulating polished acrylic bevel).
4. **Effect Stack**:
   - `Drop Shadow`: Distance `25px`, Softness `50px`, Opacity `65%`, Direction `180°`.
   - `Bevel Alpha`: Edge Thickness `2.0`, Light Angle `315°`, Light Intensity `0.7`.
   - Optional: `Fast Box Blur` (radius `12px` on adjustment layer behind card) for true frosted glass refraction.

### 2.3 Radial Network Topology & Orbital Layouts
- **Central Node**: Symmetrical rounded badge (140px-180px) with botanical/AI flask icon, outer emerald glow, and inner glow shadow.
- **Orbital Satellites**: Circular nodes (56px-72px) distributed at radius `220px - 320px` from center.
- **Orbit Expression**:
  ```javascript
  center = thisComp.layer("Core Glow Node").transform.position;
  angle = (initialAngle + time * speedDegPerSec) * Math.PI / 180;
  x = center[0] + Math.cos(angle) * orbitRadius;
  y = center[1] + Math.sin(angle) * orbitRadius;
  [x, y, center[2]];
  ```

### 2.4 Camera Choreography & Depth Staging
- **Null-Parented 3D Camera**: Create a 3D Null (`Camera Orbit Null`) at center `[960, 540, 0]` and parent the Camera to it.
- **Organic Drift**:
  ```javascript
  wiggle(0.4, 8); // Natural floating breathing movement preventing static shots
  ```
- **Depth Separation**:
  - Background Solid: `Z = +1000`
  - Subtle Grid / Particles: `Z = +500`
  - UI Cards & Network Nodes: `Z = 0`
  - Floating Cursor / Effector: `Z = -200`
  - Camera: `Z = -1500`

---

## 3. The Proximity Expressions V2 Engine
*Codified from: `Motion Graphics Expressions - Proximity Expressions V2.pdf`*

Use these production-tested expressions to create dynamic, living UI interactions where layers react smoothly to an Effector or Cursor layer.

### 3.1 Proximity Position Displacement (3D / 2D)
```javascript
var p1 = thisLayer.transform.position;
var p2 = thisComp.layer("Effector").transform.position;
var RadiusStrength = thisComp.layer("Effector").effect("Radius Strength")(1);
var Radius = thisComp.layer("Effector").effect("Radius")(1);
var MoveX = thisComp.layer("Effector").effect("Position XYZ")(1)[0];
var MoveY = thisComp.layer("Effector").effect("Position XYZ")(1)[1];
var MoveZ = thisComp.layer("Effector").effect("Position XYZ")(1)[2];
var d = length(p1, p2);
var x = linear(d, Radius, RadiusStrength, MoveX, 0);
var y = linear(d, Radius, RadiusStrength, MoveY, 0);
var z = linear(d, Radius, RadiusStrength, MoveZ, 0);
[p1[0] + x, p1[1] + y, p1[2] + z];
```

### 3.2 Proximity Scale Adjustment
```javascript
var pos1 = thisLayer.transform.position;
var pos2 = thisComp.layer("Effector").transform.position;
var ValueFrom = transform.scale[0];
var ValueTo = thisComp.layer("Effector").effect("Scale To")(1);
var RadiusStrength = thisComp.layer("Effector").effect("Radius Strength")(1);
var Radius = thisComp.layer("Effector").effect("Radius")(1);
var d = length(pos1, pos2);
var finalValue = linear(d, Radius, RadiusStrength, ValueTo, ValueFrom);
[finalValue, finalValue, finalValue];
```

### 3.3 Proximity 3D Rotation (Y-Rotation / 3D Tilt)
```javascript
var p1 = thisLayer.transform.position;
var p2 = thisComp.layer("Effector").transform.position;
var ValueTo = thisComp.layer("Effector").effect("Rotation XYZ")(1)[1];
var ValueFrom = transform.yRotation;
var RadiusStrength = thisComp.layer("Effector").effect("Radius Strength")(1);
var Radius = thisComp.layer("Effector").effect("Radius")(1);
var d = length(p1, p2);
var t = linear(d, Radius, RadiusStrength, 0, 1);
var r = linear(t, 0, 1, ValueFrom + ValueTo, ValueFrom);
r;
```

### 3.4 Proximity Opacity & Color Blending
```javascript
// Opacity Falloff
var d = length(thisLayer.transform.position, thisComp.layer("Effector").transform.position);
linear(d, 150, 400, 100, 20);

// Screen Space Coordinate Mapping (3D to 2D)
thisComp.layer("Effector").toComp([0, 0, 0]);
```

---

## 4. Typography & Text Animator Rules
*Codified from: `03_viral_talking_head_masterclass/Everything Talking Head Text` and `Interactive-UI-Text`*

### 4.1 Kinetic Character Cascade Reveal
- Use native text animators (`operation: text, action: animator, animatorAction: add`).
- Pass `properties: [{property: 'opacity', value: 0}, {property: 'position', value: [0, 40, 0]}]`.
- Set selector: `basedOn: 'characters'`, `smoothness: 0` (for stepped typewriter punch) or `100` (for liquid cascade).
- Keyframe `start: 0` to `100%` over 0.6s to 1.0s.

### 4.2 Tracking Expansion on Hook Headlines
- Add Tracking property (`trackingType: 'beforeAndAfter'`).
- Keyframe tracking from `-15` to `0` or `0` to `+25` with Snappy UI easing (`influence: 85%`).

---

## 5. Master Animation Easing Standards

| Easing Style | Speed In | Influence In | Speed Out | Influence Out | Best Used For |
|---|---|---|---|---|---|
| **Snappy UI** | `0` | `85.0%` | `0` | `40.0%` | UI cards, buttons, badges, pop-ins |
| **Dramatic Ease**| `0` | `95.0%` | `0` | `15.0%` | Hero reveals, camera zooms |
| **Easy Ease** | `0` | `33.3%` | `0` | `33.3%` | Gentle secondary motion |
| **Smooth Decel** | `0` | `75.0%` | `0` | `25.0%` | Sliding lists, panel docking |

---

## 6. Execution via AfterEffectsMCP

1. **Always inspect before creating**: `operation: inspect, action: get, parameters: {scope: 'capabilities'}`.
2. **Batch operations cleanly**: Keep composition settings consistent (`1920x1080`, `30fps` or `60fps`).
3. **Always verify rendered output**: Use `operation: frame, action: capture` to verify frames visually before confirming task completion.

---

## 7. SnapYT SaaS Explainer Master Blueprint (Object Placement & Effects)
*Codified from: `data/tutorials/saas_explainer/` (`How-to-Master-SnapYT.App.mp4` & `How-to-Create-SnapYT.App.mp4`)*

### 7.1 Visual Hierarchy & Canvas Staging
- **Canvas**: Centered 16:9 (1920x1080 @ 30/60fps) with deep radial background ramp (`ADBE Ramp`, `#0B0F17` -> `#1E293B`).
- **Hero Frame / App Window**: Rounded rectangle container (corner radius 24-32px), 1.5px hairline stroke (18% white), and soft ambient shadow (distance 30px, softness 60px).
- **Dual Product Sub-Cards**:
  - Horizontal width 520-560px, height 90-110px, corner radius 16-18px.
  - Left: Rounded 64x64px thumbnail container with subtle accent border (`#10B981` emerald or `#06B6D4` cyan).
  - Center: Bold headline (18-20pt, Arial-BoldMT) + muted metadata subtitle (12-14pt, `#94A3B8`).
  - Right: Metric badge pill (`16.75 ★ 83%` or `★ 4.9`) + action button (`+` or chevron).

### 7.2 Specular `CC Light Sweep` Recipe
- **MatchName**: `"CC Light Sweep"`
- **Parameters**: `Direction: -35°`, `Sweep Intensity: 70`, `Edge Intensity: 40`, `Edge Thickness: 4`, `Light Width: 45`, `Light Reception: Add`, `Light Color: [1, 1, 1]`.
- **Center Sweep Keyframing**: Sweep Center diagonally across layer from `[-120, -60]` to `[400, 200]` with SnappyUI easing (`influence: 85%`).

### 7.3 Feathered `Linear Wipe` Reveal Recipe
- **MatchName**: `"ADBE Linear Wipe"`
- **Parameters**: `Wipe Angle: -90°` (left to right reveal), `Feather: 50px` to `65px`.
- **Completion Keyframing**: Animate `Transition Completion` from `100%` down to `0%` over 0.5s - 0.7s with 85% ease influence for an ultra-smooth, organic reveal.

---

## 8. Phase 6: Render Previews, Contact Sheet Generation & Targeted Visual QA Loop

### 8.1 Automated Multi-Timestamp Frame Sampling
Sample `N` frames evenly across composition duration:
```typescript
const timestamps = ContactSheetGenerator.sampleTimestamps(duration, 6);
// For 6s comp: [0.86s, 1.71s, 2.57s, 3.43s, 4.29s, 5.14s]
```

### 8.2 Contact Sheet Grid Assembly via FFmpeg
Stitch sampled frames into a 3x2 grid with tile scaling:
```bash
ffmpeg -y -i frame_01.png ... -i frame_06.png -filter_complex "[0:v]scale=640:360[v0]; ... ;[v0][v1][v2][v3][v4][v5]xstack=inputs=6:layout=0_0|w0_0|w0+w1_0|0_h0|w0_h0|w0+w1_h0[out]" -map "[out]" contact_sheet.png
```

### 8.3 Targeted Visual QA Verification
- **Structural QA**: Verifies 16:9 canvas, >= 30fps, >= 5 layers, presence of background, hero container, typography, and controller null.
- **Easing QA**: Verifies keyframe influence >= 70% (no linear motion curves).
- **Frame QA**: Verifies output image existence, non-zero file size (> 10KB), and image completeness.

---

## 9. Competitor Research (100k+ Outliers), Raw Clip Ingestion, 4K 30fps 10-Bit Mastering (50,000+ kbps), & YT/IG Agent Pre-Planning

When working with presenter footage, talking heads, screencasts, or B-roll plates in After Effects / Premiere Pro:

### 9.1 Native Clip Placement & Track Matte Compositing
- Place raw user footage on dedicated base video tracks.
- Apply high-contrast track mattes, rotoscoped subject isolation, and 3D camera tracker nulls to anchor motion cards in the presenter's physical space.

### 9.2 4K 30FPS 10-Bit Broadcast Export Standard (50,000+ kbps)
- **Composition Settings**: 3840x2160 (16:9) or 2160x3840 (9:16) @ 30 FPS.
- **Color Working Space**: Rec.709 or ACEScg 32-bit float / 16-bit depth (eliminating color quantization).
- **Export Bitrate**: High bitrate 50,000+ kbps (50–80 Mbps) H.265 Main 10 or Apple ProRes 422 HQ 10-bit.

```bash
# FFmpeg 4K 30fps 10-Bit Broadcast Transcode (60 Mbps)
ffmpeg -i ae_master.mov \
  -c:v libx265 -preset slow -crf 14 \
  -b:v 60M -maxrate 80M -bufsize 120M \
  -pix_fmt yuv420p10le \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 320k \
  output_4k_30fps_10bit_master.mp4
```

### 9.3 4K Asset Generation Standards
- Continually vectorize all shape layers (`Collapse Transformations` / `Continuously Rasterize` enabled).
- Ensure textures, bevel alphas, and CC Light Sweep effects are rendered with native 4K buffers.

### 9.4 Competitor Research & Pre-Motion Planning (agent-reach + yt-viral + yt-script)
See detailed intel: [COMPETITOR_VIRAL_MOTION_STRATEGY_DECONSTRUCTION.md](file:///c:/SDE%20Projects/Repos%20test/COMPETITOR_VIRAL_MOTION_STRATEGY_DECONSTRUCTION.md).
- Benchmark against 100k+ creators (Charlie Hills, Nick Saraev, suraj.dsgn, Linear/Apple).
- Utilize the YouTube Agent (`yt-script`, `yt-retention`) to score transcript hooks and map retention drop-offs.
- Utilize the Instagram Agent (`short-form-edit`) to constrain motion graphics within mobile UI safe boundaries.


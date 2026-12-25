> **MANDATORY CONTACT-SHEET APPROVAL GATE:** Never inspect video frame-by-frame. Before any full animation, compositing, video rendering, or editing, deliver a complete timestamped edge-to-edge contact-sheet storyboard to Ankit and wait for explicit confirmation. Match `C:\AI Video Editor\Refferences\sa1.jpg`: resized for token efficiency, crisp yellow top-left `M:SS` per tile, readable UI/text, preserved aspect ratio with letterboxing (no crop or stretch). Support 16:9 landscape (`320x180`, up to 6x6) and 9:16 portrait (`216x384`, up to 6x4). Every downstream visual plan is this grid. Re-review after substantive storyboard changes. See `Storyboard_Contact_Sheet_SOP.md`.
# Adobe Premiere Pro, After Effects & Remotion Master Compositing & Motion FX Guide

**Target Environment:** Cyclops Short-Form Creative Production Pipeline  
**Supervising Specialists:**  
- **@Spectra** — Creator Style Deconstruction & Skill Architect (`e0f7e097-37a8-45a0-8672-9c96750cd155`)  
- **@Orchestrator** — Remotion & Hyperframes Animation Designer Orchestrator (`bd13ec7d-9a50-412e-a687-241a4a0f5487`)  
- **@Hyperframe** — Remotion & Hyperframes Engine Specialist (`495c1746-2c74-4240-ba6c-ef5920801eaf`)  
- **@Compositor** — Premiere Pro & After Effects Master Compositor (`800c7fa5-7bb1-4b4c-8ca1-372dc2754e41`)  
- **@Apex** — Creative Director & Production Lead (`63f3f433-7165-48a6-b897-0b10670f14ae`)  

---

## 1. Executive Workflow & Orchestrated Pipelining

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 CYCLOPS REAL-TIME ANIMATION PIPELINE                            │
├────────────────────────┬─────────────────────────────────────────────────┬──────────────────────┤
│ 1. STYLE DECONSTRUCT   │ 2. PIPELINED ANIMATION ORCHESTRATION            │ 3. MASTER COMPOSITE  │
│ Specialist: @Spectra   │ Specialists: @Orchestrator & @Hyperframe        │ Specialist: @Compositor
│ • Ingest creator zip   │ • Pipelined Lookahead Protocol:                 │ • Recreate in AE/PR  │
│ • 8-page per-frame spec│   - @Orchestrator issues Scene N plan           │ • Full plugin suite  │
│ • 17 design principles │   - While @Hyperframe animates Scene N:         │ • Expression rigging │
│ • Auto-generate .skill │     @Orchestrator pre-plans & interrogates      │ • Speed graph curve  │
│                        │     Scene N+1 (fonts, weights, safe-zones,      │ • Dynamic Link into  │
│                        │     60-30-10 colors, -150ms lead, smooth pacing)│   Premiere Pro       │
└────────────────────────┴─────────────────────────────────────────────────┴──────────────────────┘
```

### The Lookahead Protocol (Orchestrator ↔ Hyperframe)
To guarantee retention-calibrated velocity (never too fast, never sluggish, exactly timed):
1. **Scene-at-a-Time Execution:** @Orchestrator issues a complete, self-contained blueprint for Scene $N$ (Remotion code skeleton, spring physics, font weights, thirds placement, layer timing).
2. **Pipelined Pre-Planning:** While @Hyperframe writes and compiles Scene $N$, @Orchestrator interrogates Scene $N+1$:
   - **Typography Check:** Is the weight hierarchy distinct? Does the font pairing align with creator style tokens?
   - **Color & Gantt Check:** Is the 60-30-10 ratio preserved? Is luminance contrast $>14.5:1$ against the canvas?
   - **Safe-Zone & Thirds Check:** Are text or icons colliding with TikTok/Reels UI boundaries?
   - **Pacing & Timing Calibration:** Is the visual pop starting exactly $-150\text{ ms}$ (5 frames) ahead of spoken phonemes? Does the motion settle organically over 12–16 frames without stutter?
3. **Continuous Hand-off:** The moment Scene $N$ is rendered, Scene $N+1$'s plan is already verified, vetted, and immediately handed to @Hyperframe, while @Compositor receives Scene $N$ for After Effects and Premiere Pro recreation.

---

## 2. Complete Plugin Encyclopedia (Local & Installed)

All plugins located in `C:\Users\Lenovo\Documents\Projects\Video Editing\Plugins` and installed in `C:\Program Files\Adobe\Common\Plug-ins\7.0\MediaCore` and `C:\Program Files\Adobe\Adobe After Effects 2026\Support Files\Plug-ins`:

### A. Deep Glow Suite (`Deep Glow v1.4.2`, `v1.6.6`, `Deep Glow 2 v1.1.0/v1.1.1`)
- **Architecture:** Physically accurate inverse-square optical glow generator with native chromatic aberration, gamma correction, and anamorphic aspect ratio emulation.
- **Key Parameters:**
  - `Radius`: Controls optical dispersion ($300\to 600\text{ px}$ for ambient atmosphere; $40\to 80\text{ px}$ for punchy text outlines).
  - `Brightness / Exposure`: Set to $1.2\to 1.8$ for accent elements.
  - `Threshold`: Clamps glow to bright peaks ($75\%\to 92\%$) to prevent blowing out skin tones.
  - `Chromatic Aberration`: $0.8\%\to 1.5\%$ red/cyan lateral split on moving kinetic typography.
  - `Tint Mode`: Maps glow highlights to custom hex palettes (e.g. Golden Amber `#FF9500` or Electric Cyan `#00F0FF`).
- **Compositing Stack:** Placed directly on shape layers, or on an adjustment layer with a masked Luma Matte.

### B. VideoCopilot Saber (`v1.0.40`) & FXConsole (`v1.0.6`)
- **Architecture:** Procedural energy glow, laser, neon, and contour trace generator with integrated motion blur.
- **Key Parameters:**
  - `Customize Core`: Switch `Core Type` to **Layer Masks** or **Text Layer** to wrap light contours around UI cards or cutout talking heads.
  - `Glow Intensity`: $35\%\to 65\%$ (avoid clipped hot spots).
  - `Glow Spread`: $0.15\to 0.25$.
  - `Composite Settings`: Set `Composite Mode` to **Transparent** to overlay onto live footage without black solid occlusion.
- **FXConsole:** Shortcut utility for instant effect searching, screenshot comparison buffering, and preset tagging.

### C. RevisionFX Twixtor Pro (`v8.1.1`)
- **Architecture:** Optical flow pixel motion tracking engine for ultra-smooth re-timing, speed ramps, and frame interpolation up to $1000\text{ fps}$.
- **Usage:**
  - Apply to precomps of raw $30\text{ fps}$ or $60\text{ fps}$ B-roll.
  - Set `Color Source` to native footage and enable `Motion Vectors`.
  - Animate `Speed %` with cubic ease keyframes ($100\% \to 12\% \to 250\%$) for viral visual drop hooks.

### D. Boris FX Mocha Pro 2026 & Boris FX Sapphire 2026
- **Mocha Pro:** Planar tracking, screen replacement for mobile device bezels, perspective corner pins, and automated mesh warping.
- **Sapphire Suite:**
  - `S_Glow`: Multi-band organic frequency glow.
  - `S_Shake`: Organic camera handheld shake (amplitude: $0.8$, frequency: $2.5$) for impact moments.
  - `S_Flicker`: Psycho-visual strobe and film projector simulation.
  - `S_WhipPan / S_BlurMoCurves`: Whip-pan transitions between disparate thematic points.

### E. QuickToolsPro Ver1.1 & Motion Tools Pro v2.1.2
- **QuickToolsPro Effectors:**
  - `Bounce Controls.ffx`: Inertial decay bounce generator for anchor and scale transforms.
  - `Overshoot Controls.ffx`: Asymmetric spring overshoot with adjustable stiffness and dampening.
  - `Effector_Color.ffx`, `Effector_Scale.ffx`, `Effector_Position.ffx`: Controller nulls driving multiple layer properties simultaneously through distance proximity.
- **Motion Tools Pro:**
  - One-click anchor point alignment (Top-Left, Center, Bottom-Right).
  - Clone keyframes, zero out spatial curves, and convert expressions to baked keyframes.

### F. Specialized Aesthetic Plugins
- **PixelFlow (`0.5.0-beta.1`):** Fluid grid pixelation and modular 8-bit digital transition effects.
- **AK Kuwahara (`AK_Kuwahara.aex`):** Edge-preserving non-photorealistic oil/anime painting filter for stylized backdrops.
- **LiquidGlass (`LiquidGlass.aex`):** Physical glass refraction, dispersion index, and frosted acrylic UI containers.
- **Super Morphings v1.0.7:** Vector shape morphing between distinct SVG icon silhouettes.
- **ZaHando:** Procedural human hand gesture presets (pointing, tapping, swiping UI phone elements).
- **MisterHorse Animation Composer 4 & Premiere Composer:**
  - Reusable transition presets, text bounce-ins, audio sync markers, and pre-rigged SFX overlays.

---

## 3. Layering, Track Mattes, Masks & Blend Modes

### Vertical Layer Stacking Hierarchy (Top to Bottom)
1. **Layer 1: Global Master Adjustment Layer**
   - Subtle 35mm grain ($1.5\%\to 2.5\%$), master unsharp mask (`Amount: 40`, `Radius: 0.8`), and aspect-ratio letterboxing safe guides.
2. **Layer 2: Kinetic Accent Typography & Pop Elements**
   - High-contrast text layers (`Luminance > 14.5:1`), Deep Glow 2, drop shadows (`Opacity: 45%`, `Distance: 8`, `Softness: 24`).
3. **Layer 3: UI Cards, Glass Containers & Badges**
   - Rounded rectangles, LiquidGlass refraction, inner stroke `#FFFFFF15`, Effector scale drivers.
4. **Layer 4: Track Matte Stencils (Alpha / Luma)**
   - Mask shapes revealing text or imagery from behind physical scene barriers (e.g. microphone arm, host shoulders).
5. **Layer 5: Speaker Cutout / Subject Layer**
   - Rotoscoped host layer with edge feathering ($2.5\text{ px}$) and subtle rim light wrap.
6. **Layer 6: Midground Graphic Vector Elements & Charts**
   - Motion paths, 3D toolkit objects, data bars, Gantt charts.
7. **Layer 7: Background Canvas & Environment B-Roll**
   - Dark Slate/Onyx surface (`#141210`), Kuwahara painterly blur, directional vignette (`Darkness: 65%`).

### Track Matte Rules
- **Alpha Matte (`TrkMat: Alpha`):** Uses pixel opacity of the matte layer directly above. Used for box-reveal text transitions.
- **Alpha Inverted Matte:** Inverts opacity. Used to punch holes in UI containers or mask text behind foreground speakers.
- **Luma Matte (`TrkMat: Luma`):** Uses brightness values ($0\text{ (Black)} \to 100\text{ (White)}$). Ideal for optical light leaks, smoke textures, and liquid ink reveals.

---

## 4. Production-Ready After Effects Expression Library

### Expression 1: Dynamic Proximity Scale
*Expands the scale of an icon or text layer when a master controller null (e.g. mouse cursor, finger tap, or target marker) approaches.*

```javascript
// Proximity Scale Expression (Apply to Scale property)
target = thisComp.layer("CONTROLLER_NULL");
minDist = 80;   // Distance at which max scale is reached (pixels)
maxDist = 450;  // Distance at which scaling begins
minScale = [100, 100]; // Base rest scale
maxScale = [135, 135]; // Maximum enlarged scale

dist = length(toWorld(anchorPoint), target.toWorld(target.anchorPoint));
easeFactor = ease(dist, minDist, maxDist, 1, 0);
interpolatedScale = linear(easeFactor, 0, 1, minScale, maxScale);
interpolatedScale;
```

---

### Expression 2: Dynamic Proximity Color Lerp
*Interpolates layer color smoothly between two palette hex codes based on proximity to a controller null.*

```javascript
// Proximity Color Expression (Apply to Fill / Color property)
target = thisComp.layer("CONTROLLER_NULL");
minDist = 100;
maxDist = 500;

// Hex conversions to RGBA array [0-1]
colorBase = hexToRgb("1E293B");    // Dark Slate Container
colorActive = hexToRgb("FF9500");  // Kinetic Amber Pop

dist = length(toWorld(anchorPoint), target.toWorld(target.anchorPoint));
t = ease(dist, minDist, maxDist, 1, 0);

r = linear(t, 0, 1, colorBase[0], colorActive[0]);
g = linear(t, 0, 1, colorBase[1], colorActive[1]);
b = linear(t, 0, 1, colorBase[2], colorActive[2]);
[r, g, b, 1];
```

---

### Expression 3: Proximity Time-Remapping of Precomp Animation
*Drives the playback head of an animated precomp based on the distance of a trigger.*

```javascript
// Proximity Time-Remap (Apply to Time Remap property of Precomp)
trigger = thisComp.layer("TRIGGER_CURSOR");
minDist = 50;
maxDist = 600;
animDuration = key(numKeys).time; // Precomp total duration

dist = length(toWorld(anchorPoint), trigger.toWorld(trigger.anchorPoint));
progress = ease(dist, maxDist, minDist, 0, 1);
progress * animDuration;
```

---

### Expression 4: Smooth Inertial Bounce & Spring Overshoot
*Creates organic elasticity on position, rotation, or scale without manual graph keyframing.*

```javascript
// Natural Spring Overshoot (Apply to Position, Scale, or Rotation)
amp = 0.08;   // Amplitude (overshoot intensity)
freq = 3.5;   // Frequency (bounces per second)
decay = 6.0;  // Decay (speed of settling)

n = 0;
if (numKeys > 0) {
    n = nearestKey(time).index;
    if (key(n).time > time) {
        n--;
    }
}

if (n == 0) {
    t = 0;
} else {
    t = time - key(n).time;
}

if (n > 0 && t < 1.5) {
    v = velocityAtTime(key(n).time - thisComp.frameDuration / 10);
    value + v * (amp * Math.sin(freq * t * 2 * Math.PI) / Math.exp(decay * t));
} else {
    value;
}
```

---

### Expression 5: Seamless Looping Wiggle
*Continuous subtle movement for floating background cards without cycle seams.*

```javascript
// Seamless Looping Wiggle (Apply to Position)
freq = 1.5;         // Wiggles per second
amp = 25;           // Pixel displacement
loopDuration = 3.0; // Seconds before perfect loop repeat

t = time % loopDuration;
w1 = wiggle(freq, amp, 1, 0.5, t);
w2 = wiggle(freq, amp, 1, 0.5, t - loopDuration);
linear(t, 0, loopDuration, w1, w2);
```

---

### Expression 6: Auto-Calculated Fade In & Fade Out
*Guarantees clean opacity transitions linked to layer inPoint and outPoint.*

```javascript
// In/Out Opacity Fade (Apply to Opacity)
fadeInSec = 0.25;  // 150ms to 250ms optical lead
fadeOutSec = 0.20;

if (time < inPoint + fadeInSec) {
    ease(time, inPoint, inPoint + fadeInSec, 0, 100);
} else if (time > outPoint - fadeOutSec) {
    ease(time, outPoint - fadeOutSec, outPoint, 100, 0);
} else {
    100;
}
```

---

## 5. 3D Elements, Camera Placement & Parallax Architecture

1. **Camera Specifications:**
   - **Type:** Two-Node 3D Camera.
   - **Focal Length:** $50\text{ mm}$ (natural vertical perspective, zero optical distortion).
   - **Depth of Field:** Enabled. `Aperture`: $18\text{ px}$, `Blur Level`: $120\%$, `Focus Distance`: parented to host subject layer.
2. **Camera Rigging Hierarchy:**
   - Create 3D Null `CAMERA_ORBIT` $\to$ parent to 3D Null `CAMERA_POSITION`.
   - Parent Camera to `CAMERA_ORBIT`.
   - Subtle continuous floating: apply Looping Wiggle to `CAMERA_ORBIT` rotation ($X: 1.0^\circ, Y: 1.5^\circ$).
3. **Parallax Z-Depth Distribution:**
   - Foreground overlays (particles/light leaks): $Z = -400\text{ px}$.
   - Speaker / Core Text: $Z = 0\text{ px}$ (Focal Plane).
   - UI Cards & Graphic Panels: $Z = +350\text{ px}$.
   - Blurred Backdrop Canvas: $Z = +1200\text{ px}$ (Scaled $1.8\times$ to fill frame).

---

## 6. Speed Graphs & Bézier Easing Standards

To match Remotion code spring easing (`damping: 14, stiffness: 180, mass: 0.8`), keyframe velocity in After Effects must adhere to asymmetric cubic bézier curves:
- **Frame 0 (Onset):** Speed $0\text{ px/sec}$, Influence $85\%$.
- **Frame 4 (Peak Velocity):** Kinetic velocity spikes to maximum, crossing $80\%$ of total travel.
- **Frame 12–16 (Settling):** Asymmetric decay into final position with Speed $0\text{ px/sec}$, Influence $80\%$.
- **Zero Spatial Drift:** Always toggle spatial interpolation to **Linear** to prevent unwanted overshoot loops or "rubber banding" on position paths.

---

## 7. Sound Design & Acoustic Synchronization

- **Leading Acoustic Accent (-150ms Rule):**
  - Sound effects (whooshes, risers, mechanical clicks) MUST trigger **$-150\text{ ms}$ (3 to 5 frames at 30fps)** before the visual text pop or UI reveal.
  - This primes the viewer's auditory pathway, eliminating reaction lag and maximizing retention.
- **Audio Fades:**
  - SFX entry: Fast logarithmic attack ($15\to 30\text{ ms}$).
  - SFX tail: Smooth exponential decay ($250\to 450\text{ ms}$) to prevent audio clipping.
- **Speech Ducking:**
  - Dialogue tracks remain normalized at $-14\text{ LUFS}$ to $-16\text{ LUFS}$.
  - Sidechain compressor automatically ducks background music and heavy SFX by $-18\text{ dB}$ whenever dialogue is present.

---

## 8. Adobe Dynamic Link: AE to Premiere Pro Integration

To ensure a seamless, non-destructive editing pipeline:
1. **AE Composition Structuring:** Every beat or scene is saved as a discrete precomp (e.g. `SC01_Hook_AE`, `SC02_DataPanel_AE`) sized at $1080\times 1920$ @ $30\text{ fps}$ (or $60\text{ fps}$).
2. **Dynamic Link Placement in Premiere Pro:**
   - Drag `.aep` compositions directly from the Premiere Pro Project panel onto Video Track 2 or 3 (leaving Video Track 1 for primary dialogue footage).
   - Video track blend modes in PR remain set to **Normal** (the AE comp renders transparent alpha natively).
3. **Audio Routing:** SFX designed inside AE are exported as mixed WAV stems or triggered directly on Premiere Pro Audio Tracks 3–5 to allow independent mastering.
4. **Render & Replace Protocol:** If complex 3D or Twixtor optical flow layers cause timeline stutter in Premiere Pro, execute **Render and Replace** using ProRes 422 HQ (with Alpha) for zero playback lag.

---

## 9. Production Handoff & Lookahead Orchestration Blueprints

**Active Master Blueprint:** Remotion_Hyperframes_Scene_By_Scene_Master_Orchestration_Blueprint.md

### Production Scene Queue
| Scene ID | Beat Range | Vocal Punch-in | Visual Trigger (-150ms Lead) | Assigned Specialist | Pipeline Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Scene 01** |  .0s - 5.0s (F0-F150) |  .30s (F9) |  .15s (F4) | @Hyperframe | **Active Render & Compilation** |
| **Scene 02** | 4.85s - 10.0s (F145-F300) | 5.00s (F150) | 4.85s (F145) | @Orchestrator | **Vetted & Interrogated (Ready)** |
| **Scene 03** | 9.85s - 15.0s (F295-F450) | 10.00s (F300) | 9.85s (F295) | @Orchestrator | **Lookahead Pre-Planning Buffer** |

### Quality Assurance Verification Protocol (Done-When Acceptance)
Before @Hyperframe hands rendered Scene $ to @Compositor:
1. **Frame Accuracy:** Visual onset verified at exactly $-150\text{ ms}$ (5 frames) ahead of vocal waveform.
2. **Spring Physics Integrity:** No sudden cuts or clipping; spring settling completes organically within 14�16 frames.
3. **Safe Zone Clearance:** Element boundaries do not violate platform overlays (TikTok right rail  > 930\text{px}$, bottom  > 1540\text{px}$).
4. **Color Balance:** 60-30-10 distribution confirmed with $>14.5:1$ contrast against dark canvas.

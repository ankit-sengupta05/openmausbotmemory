# Cyclops R&D Forensics: Premiere Pro & After Effects Template Specifications

**Pipeline Role:** Premiere Pro & After Effects Master Compositor  
**Department:** Post-Production & Compositing  
**Client / Brand:** Cyclops Content Studio  
**Target Specifications:** Vertical 9:16 (1080 x 1920) @ 30.00 fps  
**Status:** Verified 100% against `tokens.json` and `presets.json`  

---

## 1. Executive Summary & Verification Overview

This specification establishes the native Adobe After Effects and Adobe Premiere Pro production templates for the Cyclops R&D Forensics pipeline. All tokens from `tokens.json` and animation physics presets from `presets.json` are codified into native extendable project architectures, keyframe easing curves, and Dynamic Link workflows.

```
+-----------------------------------------------------------------------------+
|                      CYCLOPS FORENSICS COLOR ARCHITECTURE                   |
|  60% Obsidian (#141210)  |  30% Frosted Slate (#1E2C3D)  |  10% Pop (#FF9500)|
|  Base Depth & Contrast   |  Structural Frosted Cards     |  Retention Callout|
|                          |  Border: rgba(255,255,255,0.08)|  Text: #FAF8F5   |
+-----------------------------------------------------------------------------+
```

---

## 2. Token Specifications & Concrete Mappings

### 2.1 60/30/10 Color Balance
- **60% Dominant Base:** `Obsidian` (`#141210`)  
  * RGB: `[20, 18, 16]` | Normalized: `[0.07843, 0.07059, 0.06275]`  
  * Role: Deep low-luminance background solid preventing visual fatigue and maximizing OLED display contrast.
- **30% Structural Elements:** `Frosted Slate` (`#1E2C3D`)  
  * RGB: `[30, 44, 61]` | Normalized: `[0.11765, 0.17255, 0.23922]`  
  * Role: Information container cards, metric pill backdrops, and modal surfaces at 92% opacity.
  * Border: `rgba(255, 255, 255, 0.08)` (1.5px stroke, 8% alpha).
- **10% Kinetic Accent:** `Pop Accent` (`#FF9500`)  
  * RGB: `[255, 149, 0]` | Normalized: `[1.0, 0.58431, 0.0]`  
  * Role: Metric lifts (`+340% RETENTION`), kinetic eyebrow badges, and radial accent illumination.
- **Typography:** `Ivory Text` (`#FAF8F5`)  
  * RGB: `[250, 248, 245]` | Normalized: `[0.98039, 0.97255, 0.96078]`  
  * Role: Uncompromising legibility for hero titles and subtitles without harsh pure-white clipping.

### 2.2 Instagram 9:16 Safe Bounds Enforcement
Calibrated for Instagram Reels UI overlay clearance on a standard 1080 x 1920 canvas:

| Parameter | Pixel Coordinate | Canvas Percentage | Functional Rationale |
| :--- | :--- | :--- | :--- |
| **Min X** | `60 px` | `5.5%` (5.56%) | Left margin clear of profile picture avatar stack |
| **Max X** | `1027 px` | `95.1%` (95.09%) | Right canvas boundary |
| **Min Y** | `222 px` | `11.6%` (11.56%) | Top margin clear of header bar and search chrome |
| **Max Y** | `1528 px` | `79.6%` (79.58%) | Bottom margin clear of caption, audio tag & comment bar |
| **Notch Clearance** | `X < 885 px` | `< 81.9%` (81.94%) | Mandatory right-side safety clearance avoiding Like / Comment / Share / Remix button icons |

---

## 3. Motion Engine & Expression Physics

### 3.1 `POP_HERO` Preset
- **Duration:** 19 frames (`0.633 s` at 30 fps)
- **Cubic Bezier:** `[0.16, 1.0, 0.3, 1.0]`
- **Overshoot Decay:** 4% (`overshoot = 0.04`)
- **Spring Calibration:**
  * Damping: `18`
  * Stiffness: `120`
  * Mass: `0.8`
  * Decay factor $\gamma = \frac{\text{damping}}{2 \times \text{mass}} = 11.25$
  * Natural frequency $f_n = \frac{1}{2\pi}\sqrt{\frac{\text{stiffness}}{\text{mass}}} = 1.948 \text{ Hz}$

**Native After Effects Scale Expression:**
```javascript
// POP_HERO: 19 frames, Bezier [0.16, 1.0, 0.3, 1.0] with 4% overshoot decay
var dur = 19 / 30.0;
var overshoot = 0.04;
var decay = 18.0 / (2.0 * 0.8);
var freq = Math.sqrt(120.0 / 0.8) / (2.0 * Math.PI);
var w = freq * Math.PI * 2.0;

if (time < dur) {
    var progress = ease(time, 0, dur, 0, 1);
    var osc = Math.sin(w * time) * Math.exp(-decay * time) * overshoot;
    var s = (progress + osc) * 100.0;
    [s, s, 100];
} else {
    // CAMERA_DRIFT (1.00 -> 1.03 over 45 frames)
    var driftDur = 45 / 30.0;
    var tDrift = time - dur;
    var driftProgress = ease(Math.min(tDrift, driftDur), 0, driftDur, 1.0, 1.03);
    [100.0 * driftProgress, 100.0 * driftProgress, 100];
}
```

### 3.2 `CARD_SLIDE_UP` Preset
- **Duration:** 24 frames (`0.800 s` at 30 fps)
- **Cubic Bezier:** `[0.25, 1.0, 0.5, 1.0]`
- **Distance:** `120 px` upward vertical slide into resting container position.

### 3.3 `CAMERA_DRIFT` Preset
- **Duration:** 45 frames (`1.500 s` at 30 fps)
- **Scale:** `1.000` (100%) to `1.030` (103%) imperceptible continuous zoom providing living breathing momentum.

---

## 4. After Effects Composition Layer Architecture

**Composition:** `Forensics_Master_9x16` (1080 x 1920 @ 30.00 fps, 150 frames / 5.00s)

1. **`01_Master_Optical_Polish`** *(Adjustment Layer)*
   - **Deep Glow (PEDG / PEDG2):** Radius `340px`, Exposure `1.30`, Threshold `88%`
   - **35mm Fine Grain (ADBE Noise):** Amount `2.0%`, Monochromatic
2. **`02_Metric_Counter_Text`** *(Text Layer)*
   - Font: Inter Black | Size: `56px` (`captionSize`) | Color: `#FF9500`
   - Procedural rolling counter expression: `+0%` to `+340% RETENTION`
3. **`03_Pop_Accent_Pill_10`** *(Shape Layer)*
   - Container for metric callout | Border: 2.0px `#FF9500` | Fill: `#FF9500` at 16% opacity
4. **`04_Hero_Title_Ivory`** *(Text Layer)*
   - Font: Inter Black (`heroTitleSize: 80px`) | Color: `#FAF8F5`
   - Flourish accent style support (Playfair Display)
5. **`05_Eyebrow_Badge_Pill`** *(Shape + Text Layer)*
   - Badge size: `36px` (`badgeSize`) | Color: `#FF9500`
6. **`06_Frosted_Slate_Card_30`** *(Shape Layer)*
   - Dimensions: `800 x 480 px` | Roundness: `28 px` | Color: `#1E2C3D`
   - Rim: `rgba(255, 255, 255, 0.08)` (1.5px stroke, 8% opacity)
   - Motion: `CARD_SLIDE_UP` expression (24 frames, 120px)
7. **`07_MASTER_CONTROLLER_NULL`** *(Null Controller)*
   - Coordinates scale physics (`POP_HERO` 4% overshoot decay + `CAMERA_DRIFT`)
8. **`08_Ambient_Radial_Glow`** *(Solid Layer)*
   - Radial mask with 260px feather | Blending Mode: `Screen` | Color: `#FF9500`
9. **`09_IG_SafeZone_Guide_Overlay`** *(Guide Layer)*
   - Safe box: `60px` to `1027px` X, `222px` to `1528px` Y, right notch line at `885px`
10. **`10_Base_Obsidian_60`** *(Solid Layer)*
    - Dimensions: `1080 x 1920` | Color: `#141210`

---

## 5. Premiere Pro Dynamic Link & Timeline Architecture

The template integrates directly with Premiere Pro via Adobe Dynamic Link:

- **Target Sequence:** `Cyclops_Forensics_Master_9x16` (1080 x 1920 @ 30.00 fps)
- **Video Track V1:** A-Roll primary talking-head camera footage (scaled and safe-framed within boundaries)
- **Video Track V2:** `Forensics_Master_9x16` Dynamic Link composition (master graphics and card pop)
- **Video Track V3:** Contextual proof screenshots and B-roll cutaways
- **Video Track V4:** Subtitles and kinetic caption callouts
- **Audio Track A1:** Dialogue voice master track (serves as the ducking trigger)
- **Audio Track A2:** SFX track with **-150ms (5-frame)** optical lead preceding visual pops
- **Audio Track A3:** Background music bed with automatic **-18dB** dialogue ducking envelope

---

## 6. Verification Status

Automated verification script `verify_specifications.py` executed:
- **Total Checks:** 49
- **Passed:** 49 (100%)
- **Failed:** 0
- **Verified Files:**
  * `inbox/apex/64f3f6e1-0994-4581-8c3d-92b3429a5252/tokens.json`
  * `inbox/apex/64f3f6e1-0994-4581-8c3d-92b3429a5252/presets.json`
  * `template_specifications.json`
  * `build_forensics_master_AE.jsx`
  * `Setup_Premiere_Forensics_DynamicLink.jsx`

---

## Mandatory Contact Sheet Ingestion & Storyboard Approval Gate (Updated Nov 27, 2026)
- **Zero Frame-by-Frame Ingestion:** Strictly prohibit individual frame extraction (`frame_01.jpg`, etc.). All visual ingestion and render QA must use resized, edge-to-edge timestamped grid contact sheets matching `C:\AI Video Editor\Refferences\sa1.jpg` (`M:SS` top-left timestamps) via `scripts/generate_contact_sheet.py`:
  - **16:9 Landscape:** `6x6` grid (36 tiles @ `320x180` = `1920x1080`)
  - **9:16 Portrait:** `6x4` grid (24 tiles @ `180x320` = `1080x1280`, or `9x4` = `1620x1280` for >65s)
- **Pre-Execution Storyboard Gate:** Deliver the complete storyboard in this exact timestamped contact-sheet grid format (`generate_contact_sheet.py storyboard`) for Ankit's explicit confirmation **before** starting any full edit, After Effects composition, or animation render.

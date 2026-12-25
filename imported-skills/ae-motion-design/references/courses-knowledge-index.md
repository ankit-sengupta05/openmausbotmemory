# Master Knowledge Index — 75 Masterclasses & Video Tutorials

This catalog distills the core motion design, 3D compositing, storytelling, and editing techniques across the 75 files in `c:/SDE Projects/ae plugin/data/`.

---

## 1. Dynamic 3D Editing Masterclass (`01_dynamic_3d_editing_masterclass`)
- **3D Dynamic Principles**: Spatial depth staging. Separating foreground, midground, and background layers by minimum 300px in Z-space.
- **Modern 3D UI Animations**: Tilting 2D UI cards on X and Y axes (`-15°` to `+15°`) to create isometric perspective while maintaining readability.
- **3D Camera Mastery**:
  - Two-node camera with Point of Interest locked to the active card or null.
  - Smooth camera sweeps using cubic bezier interpolation with 85% influence.
  - Organic drift: adding subtle perlin noise or harmonic expressions on camera position.
- **Advanced Cinematic Lighting**:
  - Key Light: Point or Spot light at 45° angle, warm white `[1.0, 0.98, 0.92]`.
  - Fill/Ambient Light: Broad low-intensity light `[0.2, 0.4, 0.6]` preserving shadow detail.
  - Rim/Back Light: High-intensity cyan/emerald light catching acrylic card bevels.
- **Post Production & Realism**:
  - Subtle chromatic aberration on outer edges (split RGB via Set Channels).
  - 35mm film grain at 3-5% intensity to blend digital vectors into cinematic footage.

---

## 2. SaaS Trailers Masterclass (`02_saas_trailers_masterclass`)
- **Workflow & Ideation**: Storyboarding around the "Aha!" moment. Pacing: Hook (0-3s) -> Problem (3-8s) -> Product Solution (8-20s) -> Value Metric (20-25s) -> CTA (25-30s).
- **Background & Scene Setup**:
  - Atmospheric dark canvases with radial gradient ramps.
  - Ambient particle dust or isometric grid lines at 15% opacity.
- **UI Layout & Compositing**:
  - Glassmorphic panels with 24px-32px rounded corners and hairline light-catching bevel borders.
  - Top capsule pill badges (`Alvin [lock]`, `Research`, `v2.4 Live`).
  - Interactive suggestion chips and status badges.
- **Interactive Animations**:
  - Custom vector cursors with dynamic proximity response.
  - Button squish (`scale: 92%` on press, `104%` on release, settling to `100%`).
  - Expanding click ripple waves using shape layer ellipses with animated stroke width and opacity fade.
- **Feedback Systems**:
  - Success notifications sliding from top-right with elastic overshoot.
  - Dynamic progress bars filling with glowing emerald gradients.

---

## 3. Viral Talking Head Masterclass (`03_viral_talking_head_masterclass`)
- **Kinetic Text Systems**:
  - Character cascade reveals: Native text animators keyframing opacity and position with `smoothness: 0` for punchy typography.
  - Active word highlighting: Dynamically coloring the spoken word in bright cyan or emerald while keeping other words muted gray.
  - Headline tracking expansion: Animating letter spacing from compressed `-15` to wide `+20`.
- **B-Roll & Visual Accents**:
  - Contextual cutaways: Inserting clean 3D mockups of hardware (iPhones, laptops) and software dashboards.
  - Environmental textures: Soft noise, vignette, and ambient light leaks.
- **Metric Animations**:
  - Animated number counters using `Math.round(effect("Slider Control")(1))` formatted with commas or currency symbols.
  - Staggered bar charts and metric gauges.
- **Complete Sound Design Workflow**:
  - Audio hierarchy: Dialogue (0 dB normalized) > Music bed (-18 dB to -24 dB with auto-ducking) > Keyframe SFX (-10 dB to -14 dB).
  - Signature SFX: High-frequency glass ticks on UI interaction, deep sub bass drops on scene changes, whoosh sweeps on camera pans.

---

## 4. Effects & Interaction Tutorials (`tutorials/effects_interaction_tutorials`)
- **Proximity Expressions V2**:
  - Distance formula: `length(pos1, pos2)`.
  - Linear range interpolation between `Radius` and `RadiusStrength`.
  - Dynamic scale, 3D rotation, opacity falloff, and color blending.
- **Stunning 3D Glass**:
  - Bevel Alpha + Drop Shadow + Fast Box Blur formula.
- **Deep Glow / Atmospheric Glow**:
  - Inverse square falloff, high radius (60-120px), thresholding highlights, chromatic aberration.
- **Gradient Wipe & Transitions**:
  - Using high-contrast luminance maps to dissolve or wipe scenes organically.
- **After Effects 2026 Features**:
  - Native Advanced 3D Engine.
  - Direct GLB / GLTF 3D model import without third-party plugins.
  - Environmental HDR lighting and shadow catcher planes.

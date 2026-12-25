# Elyxir 2026 — Master SaaS Visual Design Contract

This document specifies the exact visual guidelines, tokens, and After Effects procedural constructions required to match or exceed the production quality of the 2026 flagship explainer video:
**`vidssave.com Best Explainer SaaS Video of 2026 _ Elyxir 720P.mp4`**

---

## 1. Visual Hierarchy & Atmosphere

### 1.1 Canvas & Lighting
- **Dark Void Canvas**: Base solid with `#05070b` / `[0.02, 0.03, 0.05]`.
- **Radial Ambient Underglow**:
  - Gradient Ramp placed at bottom center `[960, 950]`.
  - Start Color: Emerald Green `#10b981` / `[0.06, 0.72, 0.50]`.
  - End Color: Deep Void `#05070b` / `[0.02, 0.03, 0.05]`.
  - Shape: Radial.
  - Opacity: 40% - 60% with subtle breathing expression `linear(Math.sin(time*0.5), -1, 1, 45, 65)`.
- **Secondary Atmospheric Highlights**:
  - Soft Cyan `#00e0ff` vignette or corner light accents giving depth and separation.

### 1.2 3D Translucent Glassmorphism
- **Corner Radius**: 24px - 32px (rounded rectangles).
- **Body Material**:
  - Solid color: `#0e1624` at 65% opacity.
  - Blending mode: Normal or Screen.
- **Acrylic Bevel Border**:
  - Stroke: 1.5px with `#ffffff` or `#4785f5` at 35% opacity.
  - Generates the signature crisp light-catching rim around the card edges.
- **Depth & Shadows**:
  - Primary Drop Shadow: Opacity 65%, Distance 28px, Softness 60px, Angle 180° (downward).
  - Ambient Inner Glow / Bevel Alpha: Edge Thickness 2.0, Light Angle 315° (top-left key light).

---

## 2. Dynamic Radial Network Topology

In Elyxir, multi-model AI routing is visually represented through a central glowing core node surrounded by orbiting satellite nodes.

### 2.1 Central Core Badge
- **Dimensions**: 160 × 160 px square with 36px rounded corners.
- **Centerpiece**: Glowing botanical/flask or AI chip vector graphic.
- **Glow Stack**:
  - Inner soft shadow (radial depth).
  - Outer atmospheric glow (Deep Glow or native ADBE Glow2 with radius 80px, intensity 1.2).
  - Continuous subtle breathing scale: `100 + Math.sin(time * 2) * 2`.

### 2.2 Orbiting Satellite Nodes
- Circular nodes (size 64px) with hairline cyan borders.
- Distributed on orbital ring (`radius = 260px`).
- Connected to center via hairline dotted or low-opacity lines (`opacity: 25%`).
- Continuous orbital revolution:
  ```javascript
  center = thisComp.layer("Core Node").transform.position;
  angle = (initialDeg + time * 12) * Math.PI / 180;
  [center[0] + Math.cos(angle)*260, center[1] + Math.sin(angle)*260, center[2]];
  ```

---

## 3. Camera Choreography

1. **Two-Node 3D Camera** (50mm preset).
2. **Parented to 3D Null** (`Camera Orbit Controller`).
3. **Organic Drift**:
   ```javascript
   wiggle(0.4, 8);
   ```
4. **Focal Distance Tracking**:
   ```javascript
   target = thisComp.layer("Glass Card");
   length(transform.position, target.transform.position);
   ```
5. **Depth of Field**:
   - Aperture: 35px - 50px.
   - Blur Level: 100%.
   - Creates cinematic separation between the in-focus card and blurred background satellites.

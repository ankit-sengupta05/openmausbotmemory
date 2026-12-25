# Claude-Style Autonomous Video Editing & Motion Graphics Pipeline

This reference details the full 7-stage architecture codified from:
**`How to Edit Premium YouTube Videos Using ONLY Claude Full Breakdown.mp4`**

---

## Architecture Overview

The system operates as an autonomous agent interacting with Adobe After Effects via the Model Context Protocol (MCP). It executes editing tasks end-to-end: from initial creative prompt and transcript ingestion down to verified, rendered video output.

```
Creative Brief / Transcript
      │
      ▼
┌───────────────────────────┐
│ 1. Rules & Constraints    │  <- Establishes fps, palette, fonts, easing standards
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│ 2. Cutting & Speech Sync  │  <- Word-level cadence, emphasis markers, camera punch-in origins
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│ 3. Planning & Blueprint   │  <- Scene decomposition, frame budgets, layer graphs
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│ 4. Asset Ingestion        │  <- Indexing footage, icons, logos, vector shapes
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│ 5. Intro & Hook Staging   │  <- High-energy multi-layer entrance, kinetic typography
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│ 6. Body & UI Motion       │  <- 3D glass cards, proximity rigs, metric counters
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│ 7. Sound Design Sync      │  <- Keyframe-accurate whooshes, clicks, ambient beds
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│ 8. Autonomous QA & Fixes  │  <- Frame capture, visual verification, self-correction
└───────────────────────────┘
```

---

## 15 Standing Rules for Autonomous Editing

1. **Rule 1 — Zero Guessing on Application State**: Always call `inspect/get` or `project/get` before issuing mutations.
2. **Rule 2 — Hard Cut Synchronization**: Cut changes must land on emphasis words within a 1-to-2 frame window.
3. **Rule 3 — 3D Camera Hierarchy**: Never animate Camera position directly; parent to a 3D Null controller at `[960, 540, 0]` to eliminate gimbal lock.
4. **Rule 4 — Standard Easing Influence**: UI elements use 85% In / 40% Out; dramatic reveals use 95% In / 15% Out.
5. **Rule 5 — Text Animator Native Integration**: Never use shape layer faux text animators; use native AE Text Animators with Range Selectors.
6. **Rule 6 — Hairline Edge Lighting**: Every dark card must have a 1.5px bevel stroke at 30-40% opacity to catch light.
7. **Rule 7 — Multi-Stop Ambient Gradients**: Avoid flat black backgrounds; use radial ramps with emerald, teal, or violet underglow.
8. **Rule 8 — Proximity Rigs via Expressions**: Use `ProximityEngine` expressions referencing an Effector layer for living physics.
9. **Rule 9 — Stagger Timing**: Stagger consecutive list or card elements by 2 to 5 frames (never pop all simultaneously).
10. **Rule 10 — Camera Drift**: Every scene must feature subtle camera drift (`wiggle(0.4, 8)`) to maintain organic life.
11. **Rule 11 — Clean Separation of Audio Tracks**: Separate voiceover, SFX whooshes, UI ticks, and music into dedicated audio tracks.
12. **Rule 12 — Idempotent Execution**: Commands must not duplicate existing layers if retried.
13. **Rule 13 — Representative Frame Sampling**: Inspect frames at 0.5s, 1.5s, and 3.0s using `frame/capture` to verify motion flow.
14. **Rule 14 — No Placeholder Claims**: Never report an operation as successful without verifying returned data or rendered frames.
15. **Rule 15 — Project Persistence**: Explicitly call `project/save` after every verified production milestone.

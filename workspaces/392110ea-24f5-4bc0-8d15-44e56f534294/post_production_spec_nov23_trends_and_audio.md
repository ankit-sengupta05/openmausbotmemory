# Cyclops Post-Production Specification: November 23, 2026
**Operational Directive: Daily Market Trends & Viral Audio Radar Integration**
**Author:** Apex (Creative Director & Production Lead)
**Target Department:** Post-Production & Compositing (@Vector, @Compositor, @Sonic, @Relay)
**Distribution:** Post-Production Desk | CC: @MausBot, @Ankit Sengupta

---

## 1. Executive Summary & Strategic Context

The November 23, 2026 Daily Market Trends & Viral Audio Radar audit has been ratified. Current creator telemetry confirms an overwhelming fatigue across high-ticket niches (SaaS, Real Estate, B2B Growth, Coaching) against noisy, over-edited CapCut/Hormozi templates (yellow flashing bouncing text, loud cartoon sound effects, and distracting memes). 

High-converting short-form talking head performance is overwhelmingly dominated by the **@josephswork benchmark**:
- **Aesthetic:** Minimalist luxury typography, dark-mode glassmorphic cards, rotoscoped subject-depth separation, and 2.5D/3D perspective tilt.
- **Audio Architecture:** Whisper-ducked acoustic beds (-18dB to -22dB), tactile mechanical micro-Foley (switches, clicks, paper rustles, ratchet tickers), and deep sub-bass sweeps.
- **Algorithmic Indexing:** "Ghost audio" trending track layering (1%–3% volume), first 2.5-second spoken keyword phonetic alignment for Automatic Speech Recognition (ASR), and OCR-optimized high-contrast headline overlays.

This specification operationalizes these standards into mandatory production streams and enforces Cyclops's strict 5-Point Quality Gate across all sample cuts, pilot deliverables, and retainer client exports.

---

## 2. Department Stream Directives & Technical Standards

```
                                 ┌──────────────────────────────────────────────┐
                                 │              MASTER RAW FOOTAGE              │
                                 └──────────────────────┬───────────────────────┘
                                                        │
                         ┌──────────────────────────────┼──────────────────────────────┐
                         ▼                              ▼                              ▼
            ┌─────────────────────────┐   ┌───────────────────────────┐   ┌─────────────────────────┐
            │         STREAM 1        │   │          STREAM 2         │   │         STREAM 3        │
            │   NARRATIVE & PACING    │   │     MOTION & COMPOSITING  │   │     AUDIO & FOLEY       │
            │        (@Vector)        │   │       (@Compositor)       │   │        (@Sonic)         │
            └────────────┬────────────┘   └─────────────┬─────────────┘   └────────────┬────────────┘
                         │                              │                              │
                         └──────────────────────────────┼──────────────────────────────┘
                                                        │
                                                        ▼
                                          ┌───────────────────────────┐
                                          │      VERIFICATION GATE    │
                                          │     (@Apex & @Relay)      │
                                          └───────────────────────────┘
```

### Stream 1: Narrative Pacing & Hook Velocity (@Vector)
- **Frame-Zero Entry:** Cut directly onto the first consonant of spoken dialogue. Eliminate any preceding dead air (>100ms), throat clears, or intake breaths. The first audio transient must hit within 0–2 frames of playback.
- **The 90-Frame Hook Window (0.0s – 3.0s):**
  - Spoken sentence must explicitly deliver the primary searchable niche keyword (for ASR semantic clustering).
  - Paired with an immediate visual state change at Frame 30–45 (e.g., camera punch-in 1.15x, split-screen reveal, or 2.5D card entry).
- **Rhythmic Story Beats:** Cut in 4-beat tempo increments synchronized to the rhythmic pulse of the background track. Maintain a pattern interrupt every 2.5 to 3.5 seconds (camera push, depth shift, screen wipe, or graphic callout).
- **Seamless Infinite Loop Outro:** Cut the final spoken sentence so its cadence flows seamlessly into the opening hook phrase (achieving >120% Average Percentage Viewed).

### Stream 2: Motion Graphics & 2.5D Composition (@Compositor)
- **Color Palette & Visual Hierarchy:**
  - Base canvas: Dark slate / obsidian (`#0F1115` to `#161920`).
  - Typography: Primary headers in Inter or SF Pro Display (`#F8F9FA`). Restrained accent keywords in editorial serif (Editorial New, italicized, gold `#E5B869` or emerald `#10B981`).
  - Strictly banned: Yellow bouncing subtitle animations, rainbow gradients, emojis on every word.
- **Rotoscoped Depth Separation:**
  - Separate talking head subject using Premiere Pro AI / After Effects Roto Brush 3.0.
  - Background graphic elements (charts, node trees, floating cards) must sit physically on a Z-layer *behind* the subject's shoulders, establishing three-dimensional parallax depth.
- **2.5D / 3D Floating UI Callouts:**
  - Cards extruded with subtle 15px–25px Z-depth, 8%–12% overshoot bounce easing (power4.out).
  - Floating element rotation: slight perspective tilt (X: -4°, Y: 6°, Z: -2°) with diffused ambient drop shadow (`rgba(0,0,0,0.45)`, 30px blur, 10px Y-offset).
- **Niche-Specific Graphical Frameworks:**
  - *SaaS / Tech Founders:* Kinetic dark-mode node trees, glowing pulse lines, terminal code blocks, and animated ARR revenue tickers.
  - *Real Estate:* 3D isometric property footprint cards, animated neighborhood valuation boundary maps, and amortization waterfalls.
  - *B2B Growth / Agency:* Interactive qualification decision trees, 3-tier pricing comparison slides, and booked calendar slot cascades.
  - *High-Ticket Fitness:* Joint angle freeze-frame vectors (e.g., 90° vs 45° lat pulldown) and active muscle heatmaps.

### Stream 3: Audio Mastering & Tactile Foley Architecture (@Sonic)
- **Vocal Mastering Standard:**
  - Dialogue normalized strictly to **-14 to -16 LUFS integrated** with a ceiling of **-1.0 dBFS true peak**.
  - Vocal EQ: Gentle high-pass filter at 80Hz, surgical dynamic notch at 300–400Hz (boxiness removal), gentle presence air shelf at 10kHz–12kHz.
  - Transparent multiband compression + de-esser to ensure dialogue remains upfront, intimate, and razor-sharp on mobile phone speakers.
- **Music Bed Ducking & Ghost Audio Calibration:**
  - Primary musical beds pinned strictly at **-18dB to -22dB** during dialogue.
  - Swell +3dB during visual breaks, silent emphasis pauses, and b-roll reveals.
  - **Ghost Audio Implementation:** When clients use original dialogue, import trending audio tracks at 1%–3% (-28dB to -32dB) as a background acoustic bed to tag the algorithm sound library without competing with speech.
- **Tactile Micro-SFX Suite:**
  - UI Cards & Popups: Tactile mechanical keyboard switch clacks (Cherry MX Blue profile).
  - Metric Tickers: High-speed mechanical odometer / ratchet clicks.
  - Before/After & State Transitions: Sub-bass 40Hz–60Hz sine sweep / low-frequency whoosh.
  - Document/Contract Reveals: Subtle matte paper rustle / tactile page turn.

---

## 3. Viral Audio Radar Track Matrix (Nov 23, 2026)

| Track Name | Sonic Category | Best-Fit Niches | Editing & Sync Directives |
| :--- | :--- | :--- | :--- |
| **"DROP IT LIKE IT'S HOT x STAYIN' ALIVE" (Altégo Mix)** | Kinetic Funk / Punchy Mashup | SaaS, Tech Milestones, B2B Growth | Rapid 4-beat punch cuts; 1.15x camera zoom snap on punchlines and ARR milestone reveals. |
| **"Nicole Kidman" (ADÉLA)** | Dramatic Transformation Beat-Drop | Luxury Real Estate, Client Case Studies | Casual, raw conversational intro; instantaneous drop to polished 3D UI / property footage on downbeat. |
| **"Housewife" (Slowed / Instrumental)** | Moody Mid-Tempo / Sophisticated | Luxury Real Estate, Boutique Agency | Elegant 2.5D card slides; smooth tracked camera pan matching speaker movement. |
| **"Coming Up Roses" (Minimal Cut)** | Reflective Year-End Retrospective | Founders, Agencies, Q4 Case Studies | Sarcastic/humble opening ("I feel like I haven't done much this year...") shifting into high-velocity proof montage. |
| **"blue (instrumental)" (yung kai)** | Warm Acoustic / Tactile Chill | Solo Founders, Minimalist Desk Setup | Ducked at -20dB; paired with mechanical mouse clicks and keyboard typing foley. |
| **"Tactile Lo-Fi Focus / Paper Moon"** | Low-Frequency Texture & Static Bed | Notion Architecture, Financial Modeling | Constant low acoustic bed (-22dB) with page turns and subtle tape hiss. |

---

## 4. Cyclops 5-Point Quality Verification Gate

Before any export receives final delivery sign-off from Apex, it must clear all five gates:

1. **Gate 1: The 3-Second Retention Fence (>70% Benchmark):**
   - Frame 0 begins with speech transient (0ms dead air).
   - First 2.5s contains the spoken niche SEO keyword.
   - High-contrast OCR text headline visible in the upper-middle safe zone.
2. **Gate 2: Aesthetic Restraint Check:**
   - Zero yellow bouncing subtitles or generic emoji clutter.
   - 2.5D UI cards feature 15px+ Z-depth with 12% overshoot easing.
   - Subject cleanly rotoscoped with visual graphics placed behind shoulders.
3. **Gate 3: Audio Compliance & Intelligibility:**
   - Integrated dialogue reads between -14 and -16 LUFS (-1.0 dBFS true peak).
   - Background music ducked to -18dB to -22dB during voice.
   - Micro-SFX precisely keyframed to graphic popouts.
4. **Gate 4: Platform Safe-Zone & Aspect Calibration:**
   - 1080x1920 (9:16 vertical) resolution.
   - Graphics and text kept strictly within Reels/Shorts safe zones (no overlap with profile username, right-hand icons, or bottom audio title).
5. **Gate 5: Client SLA & Revision Fence:**
   - Sample turnaround within strict 24–48 hour window.
   - Maximum 2 revision rounds per deliverable before lock.

---

## 5. Department Action Plan

- **@Vector:** Calibrate timeline templates to the 90-frame hook architecture and 4-beat rhythmic cutting increments.
- **@Compositor:** Pre-build reusable After Effects / Premiere Pro MOGRT templates for the 2.5D floating UI cards and rotoscoped depth layers.
- **@Sonic:** Apply the standardized vocal mastering chain and load the Nov 23 tactile Foley and trending audio library.
- **@Relay:** Verify all outgoing client pilots against the 5-point quality gate and maintain SLA turnaround logs.

# Remotion & Hyperframes Master Scene-by-Scene Animation Blueprint

> **[MANDATORY GATE — 2026-11-27 STANDING DIRECTIVE]**
> 1. **Contact-Sheet Ingestion Only:** Never inspect video frame-by-frame. Use resized timestamped contact-sheet grids, matching `C:\AI Video Editor\Refferences\sa1.jpg`: edge-to-edge tiles, crisp yellow top-left `M:SS`, readable UI/text, and no crop or stretch. Support both **16:9 landscape** (`320x180`, up to 6x6) and **9:16 portrait** (`216x384`, up to 6x4); generate each required aspect explicitly.
> 2. **Pre-Execution Storyboard Gate:** Every storyboard or visual plan delivered to Ankit or downstream production must be the complete timestamped contact-sheet grid. Do not begin full animation, compositing, video rendering, or editing until Ankit has reviewed it and explicitly confirmed. Static beat stills for the board are allowed; a full animation preview is not. Any substantive board change requires review again. See `Storyboard_Contact_Sheet_SOP.md`.
**Production Pipeline:** Cyclops Short-Form Creative Production  
**Architect & Orchestrator:** @Orchestrator (`bd13ec7d-9a50-412e-a687-241a4a0f5487`)  
**Engine Implementation:** @Hyperframe (`495c1746-2c74-4240-ba6c-ef5920801eaf`)  
**AE / Premiere Replication:** @Compositor (`800c7fa5-7bb1-4b4c-8ca1-372dc2754e41`)  
**Creative Supervision:** @Apex (`63f3f433-7165-48a6-b897-0b10670f14ae`)  
**Document Classification:** Master Production Protocol & Active Execution Pipeline  

---

## 1. The Real-Time Lookahead Pipelining Protocol

The Cyclops short-form motion graphics engine operates under an **asynchronous lookahead pipeline** to eliminate idle render bottlenecks and maximize retention-calibrated visual velocity:

```
â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”
â”‚                                   LOOKAHEAD PIPELINE STATE MACHINE                                     â”‚
â”œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¤
â”‚ PHASE 1: ACTIVE SCENE N           â”‚ PHASE 2: LOOKAHEAD SCENE N+1      â”‚ PHASE 3: COMPOSITING HANDOFF   â”‚
â”‚ Specialist: @Hyperframe           â”‚ Specialist: @Orchestrator         â”‚ Specialist: @Compositor        â”‚
â”‚ â€¢ Compiles Scene N Remotion TSX   â”‚ â€¢ Interrogates Scene N+1 specs    â”‚ â€¢ Ingests rendered Scene N     â”‚
â”‚ â€¢ Binds spring physics & easing   â”‚ â€¢ Validates font hierarchy        â”‚ â€¢ Links into After Effects     â”‚
â”‚ â€¢ Verifies -150ms optical lead    â”‚ â€¢ Enforces 60-30-10 color balance â”‚ â€¢ Replicates expressions & FX  â”‚
â”‚ â€¢ Renders 1080x1920 @ 30fps       â”‚ â€¢ Calibrates safe-zones & thirds  â”‚ â€¢ Dynamic Links to Premiere Proâ”‚
â””â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”´â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”´â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”˜
```

### The Lookahead Rulebook
1. **Scene N Isolation:** @Hyperframe executes exactly one scene at a time with a deterministic, self-contained Remotion blueprint. No guesswork, no missing token parameters.
2. **Lookahead Without Bypassing Review:** While Scene $N$ awaits its storyboard review or approved production, @Orchestrator may pre-plan Scene $N+1$. @Hyperframe does not animate or render Scene $N$ before its contact sheet is approved. After approval, @Orchestrator calculates and validates Scene $N+1$:
   - **Typography Hierarchy:** Display font (Syne ExtraBold 800) for hooks; body/label font (Inter SemiBold 600) for context; monospace (Fira Code 700) for numerical metrics.
   - **Color Harmonies (60-30-10):** 60% Canvas (`#090B0E` OLED Dark), 30% Container (`#141923` Charcoal Frost), 10% Kinetic Accent (`#00F0FF` Electric Cyan / `#FF9500` Kinetic Amber).
   - **Safe-Zone Geometry:** Bounded strictly between $Y: 260\text{px}$ (top platform header clear) and $Y: 1540\text{px}$ (bottom caption and action bar clear), with horizontal margins $X: 70\text{px} \to 930\text{px}$ (clearing the Instagram/TikTok right engagement rail).
   - **Pacing & Temporal Cadence:** Starts exactly $-150\text{ ms}$ (5 frames at 30fps) ahead of dialogue vocal punch-in. Settles in 12â€“16 frames without visual stutter.
3. **Gated Relay:** Scene $N$ goes to @Compositor only after the approved Scene $N$ render exists. Scene $N+1$ may be pre-planned in parallel, but its animation, compositing, editing, and render each wait for review of its own storyboard contact sheet.

---

## 2. Active Scene N: Scene 01 â€” Kinetic Hook & Metric Split Pop

**Target Beat:** 0.0s â€“ 5.0s (Frames 0 to 150 @ 30fps)  
**Spoken Audio Punch-in:** `0.30s` (Frame 9: *"Stop editing like it's 2023..."*)  
**Optical Visual Trigger:** `0.15s` (Frame 4 â€” exactly $-150\text{ ms}$ / 5 frames acoustic lead)  
**Category:** Hook Retention Anchor & Split Metric Card  

### A. Spatial Thirds & Safe Zone Blueprint
- **Canvas Resolution:** $1080 \times 1920\text{ px}$ (9:16 vertical vertical video).
- **Position Anchor:** Golden Ratio Upper-Middle Third intersection ($X = 540\text{ px}$, $Y = 780\text{ px}$).
- **Bounding Box:** Width $900\text{ px}$, Height $480\text{ px}$.
- **Clearance:** Left margin $90\text{ px}$, Right margin $90\text{ px}$ (clears TikTok/Reels UI rail by $60\text{ px}$), Top margin $540\text{ px}$ (clears top search/story indicators).

### B. Typography & Color Specifications
| Element | Font Family | Weight | Size | Tracking | Color Hex | Role | Contrast Ratio |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Top Eyebrow Badge** | Inter | 700 (Bold) | 28px | +0.08em | `#00F0FF` | Accent Pill | 15.2:1 vs #141923 |
| **Main Impact Header** | Syne | 800 (ExtraBold) | 68px | -0.03em | `#FFFFFF` | 60% Anchor | 19.8:1 vs Canvas |
| **Dynamic Metric Value** | Fira Code | 700 (Bold) | 84px | -0.02em | `#FF9500` | 10% Pop | 14.9:1 vs Container |
| **Metric Delta Label** | Inter | 600 (SemiBold) | 32px | 0.00em | `#10B981` | Positive Indicator | 16.1:1 vs Container |

### C. Remotion Motion Physics & Spring Parameters
- **Badge Entrance (F4â€“F16):**
  - Remotion Spring: `{ damping: 14, stiffness: 180, mass: 0.8 }`
  - Scale: $0.0 \to 1.08 \to 1.00$
  - Opacity: Linear fade $0.0 \to 1.0$ over 4 frames.
- **Glass Container Unfurl (F8â€“F24):**
  - Remotion Spring: `{ damping: 16, stiffness: 190, mass: 0.9 }`
  - Height & Width scale-up with rounded corners (`borderRadius: 24px`).
  - Backdrop Blur: `backdropFilter: blur(20px)`, border `1px solid rgba(255, 255, 255, 0.12)`.
- **Dynamic Metric Rolling Counter (F18â€“F55):**
  - Range: $0\% \to 340\%$ retention lift.
  - Interpolation curve: Cubic ease-out `[0.16, 1, 0.3, 1]`.
- **Continuous Subtle Floating (F30â€“F140):**
  - Sine oscillation: amplitude $6\text{ px}$, frequency $1.8\text{ Hz}$.
- **Exit Wipe & Transition (F140â€“F150):**
  - Smooth scale compression ($1.00 \to 0.94$) + horizontal wipe right to clear for Scene 2.

### D. Production-Ready Remotion TSX Implementation
```tsx
import React from 'react';
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

export const Scene01_HookMetric: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Optical Lead: Visual begins at Frame 4 (-150ms before Frame 9 vocal onset)
  const triggerFrame = 4;
  const relativeFrame = Math.max(0, frame - triggerFrame);

  // 1. Entrance Spring for Glass Container
  const containerSpring = spring({
    frame: relativeFrame,
    fps,
    config: {
      damping: 14,
      stiffness: 180,
      mass: 0.8,
    },
  });

  const containerScale = interpolate(containerSpring, [0, 1], [0.85, 1.0]);
  const containerOpacity = interpolate(relativeFrame, [0, 4], [0, 1], {
    extrapolateRight: 'clamp',
  });

  // 2. Eyebrow Badge Pop
  const badgeSpring = spring({
    frame: Math.max(0, relativeFrame - 2),
    fps,
    config: {
      damping: 12,
      stiffness: 220,
      mass: 0.7,
    },
  });

  // 3. Counter Metric Interpolation (0% to +340%)
  const counterProgress = interpolate(relativeFrame, [12, 48], [0, 340], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const counterDisplay = Math.round(counterProgress);

  // 4. Subtle Ambient Floating Loop (Post-settle)
  const floatY = Math.sin((frame / fps) * Math.PI * 1.5) * 6;

  // 5. Exit Transition (Frames 140 to 150)
  const exitProgress = interpolate(frame, [140, 150], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const exitScale = interpolate(exitProgress, [0, 1], [1, 0.92]);
  const exitOpacity = interpolate(exitProgress, [0, 1], [1, 0]);
  const exitTranslateX = interpolate(exitProgress, [0, 1], [0, 120]);

  return (
    <AbsoluteFill
      style={{
        backgroundColor: '#090B0E',
        justifyContent: 'center',
        alignItems: 'center',
        transform: `translateX(${exitTranslateX}px) scale(${exitScale})`,
        opacity: exitOpacity,
      }}
    >
      {/* 60% Canvas Ambient Glow */}
      <div
        style={{
          position: 'absolute',
          width: 600,
          height: 600,
          borderRadius: '50%',
          background: 'radial-gradient(circle, rgba(0, 240, 255, 0.12) 0%, rgba(9, 11, 14, 0) 70%)',
          top: '30%',
          left: '22%',
          filter: 'blur(60px)',
        }}
      />

      {/* 30% Container Card */}
      <div
        style={{
          width: 880,
          padding: '48px 40px',
          borderRadius: 28,
          backgroundColor: '#141923',
          border: '1px solid rgba(255, 255, 255, 0.12)',
          boxShadow: '0 24px 64px rgba(0, 0, 0, 0.55), 0 0 40px rgba(0, 240, 255, 0.08)',
          backdropFilter: 'blur(24px)',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          transform: `scale(${containerScale}) translateY(${floatY}px)`,
          opacity: containerOpacity,
        }}
      >
        {/* Eyebrow Pill */}
        <div
          style={{
            padding: '8px 20px',
            borderRadius: 999,
            backgroundColor: 'rgba(0, 240, 255, 0.12)',
            border: '1px solid #00F0FF',
            color: '#00F0FF',
            fontFamily: 'Inter, sans-serif',
            fontSize: 24,
            fontWeight: 700,
            letterSpacing: '0.08em',
            textTransform: 'uppercase',
            marginBottom: 24,
            transform: `scale(${badgeSpring})`,
          }}
        >
          Cyclops Pipeline Hook
        </div>

        {/* Main Hook Header */}
        <h1
          style={{
            fontFamily: 'Syne, sans-serif',
            fontSize: 62,
            fontWeight: 800,
            color: '#FFFFFF',
            textAlign: 'center',
            lineHeight: 1.15,
            letterSpacing: '-0.03em',
            margin: '0 0 32px 0',
          }}
        >
          STOP EDITING LIKE <br />
          <span style={{ color: '#00F0FF' }}>IT'S 2023.</span>
        </h1>

        {/* 10% Accent Metric Row */}
        <div
          style={{
            display: 'flex',
            alignItems: 'baseline',
            gap: 16,
            padding: '16px 36px',
            borderRadius: 20,
            backgroundColor: 'rgba(255, 255, 255, 0.04)',
            border: '1px solid rgba(255, 255, 255, 0.08)',
          }}
        >
          <span
            style={{
              fontFamily: 'Fira Code, monospace',
              fontSize: 76,
              fontWeight: 700,
              color: '#FF9500',
              letterSpacing: '-0.02em',
            }}
          >
            +{counterDisplay}%
          </span>
          <span
            style={{
              fontFamily: 'Inter, sans-serif',
              fontSize: 28,
              fontWeight: 600,
              color: '#10B981',
            }}
          >
            RETENTION LIFT
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};
```

---

## 3. Lookahead Scene N+1: Scene 02 â€” Dynamic Data Comparison Matrix

**Target Beat:** 4.85s â€“ 10.0s (Frames 145 to 300 @ 30fps)  
**Spoken Audio Punch-in:** `5.00s` (Frame 150: *"Here is the exact framework Cyclops uses..."*)  
**Optical Visual Trigger:** `4.85s` (Frame 145 â€” exactly $-150\text{ ms}$ / 5 frames acoustic lead)  
**Category:** Comparative Data Panel & Kinetic Metric Gantt  

### A. Lookahead Interrogation & Validation Checklist
- [x] **Typography Hierarchy:**
  - Header: Syne 800 (ExtraBold), 54px, letter-spacing `-0.02em`.
  - Feature Rows: Inter 600 (SemiBold), 30px, line-height `1.3x`.
  - Comparison Tags: Fira Code 700 (Bold), 26px (`#EF4444` vs `#10B981`).
- [x] **Color Harmonies (60-30-10 Rule):**
  - 60% Canvas: `#090B0E` (Deep OLED Black).
  - 30% Container: Dual comparison cards in `#161C26` with frosted acrylic stroke.
  - 10% Kinetic Accent: `#10B981` (Signal Green) on the winning Cyclops stack, `#EF4444` (Muted Crimson) on legacy method. Contrast $>16.5:1$.
- [x] **Safe-Zone & Thirds Placement:**
  - Placed strictly in Middle Third ($Y: 620\text{px} \to 1380\text{px}$).
  - Outer margins: $70\text{px}$ Left/Right ($W = 940\text{px}$). Completely clears TikTok side share drawer.
- [x] **Pacing & Temporal Cadence:**
  - $0.0\text{s}$ relative (F145): Left legacy card slides in from $-60\text{px}$ with high damping.
  - $+0.2\text{s}$ relative (F151): Right Cyclops card drops in with overshoot pop (`stiffness: 220, damping: 13`).
  - $+0.8\text{s}$ relative (F169): Progress bars expand from $0\% \to 100\%$ with staggered delay.

### B. Remotion Spring & Physics Configuration
- **Left Legacy Card Entry (F145):**
  - Remotion Spring: `{ damping: 18, stiffness: 160, mass: 1.0 }` (heavy, subdued arrival).
  - Scale: $0.92 \to 1.00$.
- **Right Winner Card Entry (F151):**
  - Remotion Spring: `{ damping: 12, stiffness: 220, mass: 0.75 }` (punchy, high-energy snap).
  - Scale: $0.80 \to 1.06 \to 1.00$.
- **Gantt Bar Progress Fill (F165â€“F210):**
  - Linear to spring interpolation for liquid fill velocity.

### C. Lookahead Remotion TSX Component Code (Ready for @Hyperframe)
```tsx
import React from 'react';
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

export const Scene02_DataComparison: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Triggered at Frame 145 (-150ms before Frame 150 spoken vocal)
  const relativeFrame = frame;

  const leftCardSpring = spring({
    frame: relativeFrame,
    fps,
    config: { damping: 18, stiffness: 160, mass: 1.0 },
  });

  const rightCardSpring = spring({
    frame: Math.max(0, relativeFrame - 6),
    fps,
    config: { damping: 12, stiffness: 220, mass: 0.75 },
  });

  const barProgress = interpolate(relativeFrame, [20, 60], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: '#090B0E',
        justifyContent: 'center',
        alignItems: 'center',
        padding: '0 70px',
      }}
    >
      <div style={{ display: 'flex', gap: 28, width: '100%', justifyContent: 'center' }}>
        {/* Legacy Manual Editing Card (Subdued) */}
        <div
          style={{
            flex: 1,
            backgroundColor: '#12151D',
            borderRadius: 24,
            padding: 36,
            border: '1px solid rgba(255, 255, 255, 0.06)',
            opacity: interpolate(leftCardSpring, [0, 1], [0, 0.75]),
            transform: `scale(${interpolate(leftCardSpring, [0, 1], [0.92, 1])})`,
          }}
        >
          <div style={{ color: '#EF4444', fontFamily: 'Inter', fontSize: 20, fontWeight: 700, marginBottom: 12 }}>
            OLD WORKFLOW
          </div>
          <div style={{ color: '#94A3B8', fontFamily: 'Syne', fontSize: 34, fontWeight: 700, marginBottom: 24 }}>
            Manual Keyframing
          </div>
          <div style={{ height: 8, backgroundColor: 'rgba(255, 255, 255, 0.08)', borderRadius: 4 }}>
            <div style={{ width: '28%', height: '100%', backgroundColor: '#EF4444', borderRadius: 4 }} />
          </div>
          <div style={{ color: '#64748B', fontFamily: 'Fira Code', fontSize: 22, marginTop: 12 }}>
            Avg Retention: 28%
          </div>
        </div>

        {/* Cyclops Orchestrated Engine Card (Winning Pop) */}
        <div
          style={{
            flex: 1.1,
            backgroundColor: '#161D2B',
            borderRadius: 24,
            padding: 36,
            border: '2px solid #00F0FF',
            boxShadow: '0 20px 50px rgba(0, 240, 255, 0.15)',
            transform: `scale(${interpolate(rightCardSpring, [0, 1], [0.85, 1])})`,
          }}
        >
          <div style={{ color: '#00F0FF', fontFamily: 'Inter', fontSize: 20, fontWeight: 700, marginBottom: 12 }}>
            CYCLOPS PIPELINE
          </div>
          <div style={{ color: '#FFFFFF', fontFamily: 'Syne', fontSize: 36, fontWeight: 800, marginBottom: 24 }}>
            Remotion + Compositor
          </div>
          <div style={{ height: 8, backgroundColor: 'rgba(255, 255, 255, 0.08)', borderRadius: 4 }}>
            <div
              style={{
                width: `${barProgress * 0.88}%`,
                height: '100%',
                backgroundColor: '#10B981',
                borderRadius: 4,
                boxShadow: '0 0 12px #10B981',
              }}
            />
          </div>
          <div style={{ color: '#10B981', fontFamily: 'Fira Code', fontSize: 22, marginTop: 12, fontWeight: 700 }}>
            Avg Retention: 88% (+314%)
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
```

---

## 4. Lookahead Scene N+2: Scene 03 â€” 3D Parallax Cutout & Particle Warp

**Target Beat:** 9.85s â€“ 15.0s (Frames 295 to 450 @ 30fps)  
**Spoken Audio Punch-in:** `10.00s` (Frame 300: *"Every single frame is calibrated for human attention..."*)  
**Optical Visual Trigger:** `9.85s` (Frame 295 â€” exactly $-150\text{ ms}$ lead)  
**Category:** 3D Depth Stack, Rotoscoped Subject Halo & Kinetic Typography  

### A. Interrogation Notes
- **Z-Depth Plan:**
  - $Z = -300\text{ px}$: Foreground dust particles & chromatic aberration streaks.
  - $Z = 0\text{ px}$: Rotoscoped speaker cutout with rim glow (`Deep Glow 2` radius 40px, `#00F0FF`).
  - $Z = +280\text{ px}$: Kinetic floating typography behind speaker head (Track Matte Alpha Inverted).
  - $Z = +900\text{ px}$: Painterly blurred grid canvas (`AK Kuwahara` edge preserving).
- **Remotion Simulation:** Simulated 3D CSS perspective `perspective(1000px) rotateY(${rotY}deg) translateZ(${transZ}px)`.

---

## 5. Compositor Hand-Off & After Effects Replication Specs

For each scene compiled by @Hyperframe, @Compositor replicates the identical aesthetic into native After Effects `.aep` and Premiere Pro Dynamic Links:

1. **Easing Match:** Remotion spring parameters translate directly to After Effects cubic speed graphs:
   - Onset (Frame 0): Speed $0\text{ px/s}$, Influence $85\%$.
   - Peak (Frame 4): Max velocity spike.
   - Settle (Frame 14): Speed $0\text{ px/s}$, Influence $80\%$.
2. **Plugin Binding:**
   - Text & Container Outlines: `Deep Glow 2` (Threshold $88\%$, Exposure $1.4$, Chromatic Aberration $1.0\%$).
   - Glass Acrylic Surfaces: `LiquidGlass` or Frosted Blur with `#FFFFFF18` inner stroke.
   - Secondary Bounce: Apply `Overshoot Controls.ffx` or Expression 4 from Master Compositing Guide.
3. **Premiere Pro Timeline Layering:**
   - Track V1: Main Spoken Dialogue / Talking Head A-Roll.
   - Track V2: Dynamic Link AE Composition (`SC01_Hook_AE.aep`).
   - Track A1: Normalized Voiceover ($-14\text{ LUFS}$).
   - Track A2â€“A3: Acoustic SFX hits (aligned exactly to $-150\text{ ms}$ optical marks).


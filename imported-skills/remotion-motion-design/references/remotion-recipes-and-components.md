# Clean Remotion Recipes & Component Engine

This reference provides production-ready React and TypeScript components designed for **Remotion**, engineered according to the **Clean, Anti-AI Minimalist Motion Standard**.

---

## 1. Master Clean Spring Presets (`MotionSpringPresets.ts`)

```typescript
import { SpringConfig } from 'remotion';

export const MotionSpringPresets = {
  // Architectural: Solid, precision landing for cards and containers (zero cartoon bounce)
  Architectural: {
    damping: 22,
    mass: 0.8,
    stiffness: 140,
    overshootClamping: false,
  } as SpringConfig,

  // Subtle Pop: Micro-interaction with minimal settle for badges and buttons
  SubtlePop: {
    damping: 18,
    mass: 0.6,
    stiffness: 160,
    overshootClamping: false,
  } as SpringConfig,

  // Inertial Decel: Pure deceleration for camera sweeps and sliding lists
  InertialDecel: {
    damping: 28,
    mass: 1.0,
    stiffness: 90,
    overshootClamping: true,
  } as SpringConfig,
};

// Clean Professional Color Tokens (Anti-AI Cliché)
export const CleanThemeTokens = {
  canvas: '#0b0c0e',
  cardSurface: 'rgba(20, 22, 27, 0.70)',
  cardBorder: '1px solid rgba(255, 255, 255, 0.08)',
  textPrimary: '#f3f4f6',
  textMuted: '#717684',
  textSecondary: '#9ca3af',
  accentSubtle: '#3b82f6', // Single quiet cobalt accent or pure silver
  shadowSubtle: '0 32px 64px -16px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.08)',
};
```

---

## 2. Clean Kinetic Typography (`KineticText.tsx`)

Features:
- Micro-drop character cascade (16px translation instead of 40px).
- Refined active-word highlight: transitions from muted graphite (`#64748b`) to pure bone white (`#ffffff`) with subtle scale pop and a clean pill backplate, eliminating garish neon green karaoke.

```tsx
import React from 'react';
import { useCurrentFrame, useVideoConfig, spring, interpolate } from 'remotion';
import { MotionSpringPresets } from './MotionSpringPresets';

export interface WordCue {
  word: string;
  startFrame: number;
  endFrame: number;
}

export interface KineticTextProps {
  text: string;
  startFrame?: number;
  mode?: 'character-cascade' | 'word-karaoke';
  wordCues?: WordCue[];
  fontSize?: number;
  style?: React.CSSProperties;
}

export const KineticText: React.FC<KineticTextProps> = ({
  text,
  startFrame = 0,
  mode = 'character-cascade',
  wordCues = [],
  fontSize = 54,
  style = {},
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Mode A: Clean Character Cascade
  if (mode === 'character-cascade') {
    const characters = text.split('');
    return (
      <div
        style={{
          display: 'flex',
          flexWrap: 'wrap',
          alignItems: 'center',
          justifyContent: 'center',
          fontSize,
          fontWeight: 700,
          letterSpacing: '-0.03em',
          color: '#f3f4f6',
          ...style,
        }}
      >
        {characters.map((char, index) => {
          const charDelay = startFrame + index * 2;
          const spr = spring({
            frame: frame - charDelay,
            fps,
            config: MotionSpringPresets.Architectural,
          });

          const translateY = interpolate(spr, [0, 1], [16, 0]);
          const opacity = interpolate(spr, [0, 0.5], [0, 1], { extrapolateRight: 'clamp' });

          return (
            <span
              key={index}
              style={{
                display: 'inline-block',
                transform: `translateY(${translateY}px)`,
                opacity,
                whiteSpace: char === ' ' ? 'pre' : 'normal',
              }}
            >
              {char}
            </span>
          );
        })}
      </div>
    );
  }

  // Mode B: Clean Active Word Highlight (No Neon AI Slop)
  return (
    <div
      style={{
        display: 'flex',
        flexWrap: 'wrap',
        alignItems: 'center',
        justifyContent: 'center',
        gap: '12px',
        fontSize,
        fontWeight: 600,
        letterSpacing: '-0.025em',
        ...style,
      }}
    >
      {wordCues.map((cue, index) => {
        const isActive = frame >= cue.startFrame && frame <= cue.endFrame;

        const popSpr = spring({
          frame: frame - cue.startFrame,
          fps,
          config: MotionSpringPresets.SubtlePop,
        });

        const scale = isActive ? interpolate(popSpr, [0, 1], [1.0, 1.04]) : 1.0;
        const color = isActive ? '#ffffff' : '#64748b';
        const bg = isActive ? 'rgba(255, 255, 255, 0.08)' : 'transparent';
        const border = isActive ? '1px solid rgba(255, 255, 255, 0.12)' : '1px solid transparent';

        return (
          <span
            key={index}
            style={{
              transform: `scale(${scale})`,
              color,
              background: bg,
              border,
              borderRadius: '8px',
              padding: '2px 10px',
              transition: 'all 0.15s ease',
              display: 'inline-block',
            }}
          >
            {cue.word}
          </span>
        );
      })}
    </div>
  );
};
```

---

## 3. Clean Satin Glass Card (`GlassCard.tsx`)

Features:
- Whisper-thin 1px border (`rgba(255,255,255,0.08)`).
- Ultra-soft ambient shadow with 64px spread.
- Delicate specular light sheen (8% opacity white) moving across the edge.

```tsx
import React from 'react';
import { useCurrentFrame, useVideoConfig, spring, interpolate } from 'remotion';
import { MotionSpringPresets } from './MotionSpringPresets';

export interface GlassCardProps {
  title: string;
  subtitle: string;
  metricBadge?: string;
  icon?: React.ReactNode;
  delayFrame?: number;
  width?: number;
  style?: React.CSSProperties;
}

export const GlassCard: React.FC<GlassCardProps> = ({
  title,
  subtitle,
  metricBadge,
  icon,
  delayFrame = 0,
  width = 500,
  style = {},
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Entrance spring
  const enterSpr = spring({
    frame: frame - delayFrame,
    fps,
    config: MotionSpringPresets.Architectural,
  });

  const cardY = interpolate(enterSpr, [0, 1], [30, 0]);
  const cardScale = interpolate(enterSpr, [0, 1], [0.97, 1.0]);
  const cardOpacity = interpolate(enterSpr, [0, 0.5], [0, 1], { extrapolateRight: 'clamp' });

  // Subtle specular light sheen (10% opacity, not blinding)
  const sweepProgress = interpolate(frame - (delayFrame + 8), [0, 28], [-100, 200], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <div
      style={{
        position: 'relative',
        width,
        overflow: 'hidden',
        borderRadius: '16px',
        padding: '20px 24px',
        background: 'rgba(20, 22, 27, 0.70)',
        backdropFilter: 'blur(24px)',
        border: '1px solid rgba(255, 255, 255, 0.08)',
        boxShadow:
          '0 32px 64px -16px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.08)',
        transform: `translateY(${cardY}px) scale(${cardScale})`,
        opacity: cardOpacity,
        fontFamily: 'Inter, system-ui, sans-serif',
        ...style,
      }}
    >
      {/* Delicate Specular Sheen */}
      <div
        style={{
          position: 'absolute',
          inset: 0,
          pointerEvents: 'none',
          background:
            'linear-gradient(115deg, transparent 35%, rgba(255,255,255,0.08) 50%, transparent 65%)',
          transform: `translateX(${sweepProgress}%)`,
        }}
      />

      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '14px' }}>
          {icon && <div style={{ color: '#9ca3af' }}>{icon}</div>}
          <div>
            <h3
              style={{
                margin: 0,
                fontSize: '17px',
                fontWeight: 600,
                color: '#f3f4f6',
                letterSpacing: '-0.02em',
              }}
            >
              {title}
            </h3>
            <p
              style={{
                margin: '3px 0 0 0',
                fontSize: '13px',
                fontWeight: 400,
                color: '#717684',
              }}
            >
              {subtitle}
            </p>
          </div>
        </div>

        {metricBadge && (
          <div
            style={{
              borderRadius: '9999px',
              border: '1px solid rgba(255, 255, 255, 0.1)',
              background: 'rgba(255, 255, 255, 0.04)',
              padding: '4px 12px',
              fontSize: '12px',
              fontWeight: 500,
              color: '#d1d5db',
              fontFamily: 'Geist Mono, monospace',
            }}
          >
            {metricBadge}
          </div>
        )}
      </div>
    </div>
  );
};
```

---

## 4. Subtle Proximity Rig (`ProximityRig.tsx`)

Features:
- Micro 3D tilt (max 8 degrees) and gentle 3% scale pop.
- Subtle diffuse light wash (zero neon green).

```tsx
import React from 'react';

export interface ProximityCardProps {
  x: number;
  y: number;
  cursorPos: { x: number; y: number };
  radius?: number;
  children: React.ReactNode;
}

export const ProximityCard: React.FC<ProximityCardProps> = ({
  x,
  y,
  cursorPos,
  radius = 320,
  children,
}) => {
  const distance = Math.hypot(x - cursorPos.x, y - cursorPos.y);
  const factor = Math.max(0, 1 - distance / radius);

  const deltaX = cursorPos.x - x;
  const deltaY = cursorPos.y - y;

  const rotateY = factor * (deltaX / radius) * 8; // subtle 8deg max
  const rotateX = -factor * (deltaY / radius) * 8;
  const scale = 1.0 + factor * 0.03; // quiet 3% lift

  return (
    <div
      style={{
        position: 'absolute',
        left: x,
        top: y,
        transformStyle: 'preserve-3d',
        transform: `perspective(1200px) scale(${scale}) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`,
      }}
    >
      {children}
    </div>
  );
};
```

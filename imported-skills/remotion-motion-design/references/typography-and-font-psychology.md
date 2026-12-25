# Typography & Font Psychology Engine

This reference details the neuropsychology of reading in motion, typeface emotional semiotics, kinetic typography mechanics, and programmatic font pairing matrices for video and motion graphics.

---

## 1. Neuro-Typographic Reading Psychology

### 1.1 How the Brain Reads Kinetic Text
Reading in a video context is fundamentally different from reading a static book or article:
- **Saccadic Fixation & Word Chunking**: The brain reads in bursts called fixations (lasting 200–250ms), processing chunks of 7–9 characters at a time.
  - *Mistake*: Displaying entire paragraphs in video. The viewer cannot read the block and watch the animation simultaneously, inducing cognitive paralysis.
  - *Mastery*: Display text in 2-to-4 word rhythmic pulses synchronized to the spoken audio cadence.
- **Bouma Shape Recognition**: Experienced readers do not decode individual letters; they recognize the overall silhouette ("Bouma shape") of words.
  - Overly decorative or distorted fonts destroy word silhouettes and slow comprehension by 300%.
  - High x-height, clear ascenders/descenders, and open counters preserve Bouma shapes even during rapid motion.

### 1.2 The Active-Word "Karaoke" Anchoring Effect
In creator and talking head videos, viewers retain spoken arguments with **up to 85% higher fidelity** when the currently spoken word is visually highlighted:
- **Dimmed Buffer State**: Upcoming words in the phrase are rendered in low-contrast white/slate (`rgba(255, 255, 255, 0.45)`).
- **Spoken Activation Frame**: Exactly when the speaker stresses the word, it transitions to a high-luminance accent color (`#1fe08c` emerald, `#00e0ff` cyan, or `#facc15` gold) and pops up by `1.06x` to `1.10x` scale.
- **Cognitive Result**: The viewer’s eye is locked onto the spoken word without having to search the screen, aligning the phonological loop with the visual sketchpad.

---

## 2. Emotional Semiotics of Typeface Classifications

| Font Classification | Psychological Traits & Emotional Subtext | Primary Archetypes | Best Used In |
|---|---|---|---|
| **Geometric Sans**<br>*(Inter, Satoshi, Geist, Space Grotesk)* | Objectivity, precision, modern engineering, clean rationality, transparency. | The Engineer, The Modern Architect. | SaaS product explainers, dashboard UI, technical value props. |
| **Heavy Display Sans**<br>*(Montserrat Black, The Bold Font, Syne, Anton)* | Uncompromising authority, urgent conviction, high energy, disruptiveness. | The Visionary Founder, The High-Performance Athlete. | Viral talking head hooks, YouTube thumbnails, dramatic statements. |
| **Neo-Grotesque**<br>*(Neue Haas Grotesk, Helvetica Now, SF Pro)* | Neutral authority, timeless institutional trust, corporate clarity. | The Global Standard, The Unbiased Arbiter. | Corporate trailers, long-form documentaries, UI navigation. |
| **Modern Editorial Serif**<br>*(Instrument Serif, Playfair, Cormorant Garamond)* | Intellectual depth, literary prestige, bespoke craft, human vulnerability. | The Scholar, The Master Craftsman, The Philosopher. | Minimalist explainers, luxury branding, thought leadership reflections. |
| **Monospace / Code Sans**<br>*(JetBrains Mono, Fira Code, Space Mono)* | Algorithmic authenticity, developer culture, raw data truth, terminal telemetry. | The Hacker, The Quantitative Analyst, The Protocol. | Code blocks, status pill badges, financial metrics, timestamp counters. |

---

## 3. Master Font Pairing Matrix by Style

### 3.1 Elite SaaS Explainer Standard (Elyxir 2026 / Linear Style)
- **Primary Display (H1 / Hero Titles)**: `Inter Display` (Font Weight: 700 / Bold), Letter Spacing: `-0.035em`, Line Height: `1.05`.
- **Secondary UI (Subheadings / Card Headers)**: `Inter` or `Geist Sans` (Font Weight: 600 / SemiBold), Letter Spacing: `-0.02em`.
- **Body & Explanatory Copy**: `Inter Text` (Font Weight: 400 / Regular), Color: `#94a3b8` (Muted Slate).
- **Telemetry & Status Badges**: `JetBrains Mono` or `Geist Mono` (Font Weight: 500 / Medium, All-Caps), Letter Spacing: `+0.08em`, Font Size: `12px - 14px`.

### 3.2 Viral Talking Head / High-Retention Creator (Devin Jatho / Hormozi 2.0)
- **Primary Kinetic Captions**: `Montserrat Black` or `The Bold Font` (Font Weight: 900 / Extra Black, All-Caps).
- **Secondary Emphasizers**: `Outfit` or `Plus Jakarta Sans` (Font Weight: 800 / ExtraBold).
- **Highlight Color Tokens**: Active Word: `#10B981` (Vibrant Emerald) or `#FACC15` (Warning Gold), Text Base: `#FFFFFF` with deep drop shadow `rgba(0, 0, 0, 0.8) 0px 4px 12px`.

### 3.3 Minimalist / Swiss Documentary (Dieter Rams / Joseph Style)
- **Primary Hero Typography**: `Instrument Serif` (Font Weight: 400 Italic) paired with `Neue Montreal` (Font Weight: 500 / Medium).
- **Sub-Headlines & Labels**: `Neue Montreal` (Font Weight: 400 / Regular), Letter Spacing: `-0.01em`.
- **Palette**: Monochromatic contrast — `#000000` text on `#F8F9FA` background or `#F3F4F6` text on `#0A0A0A` canvas.

### 3.4 Cinematic Motivational
- **Main Titles**: `Cinzel` or `Bodoni Poster` (Font Weight: 700 / Bold, All-Caps), Letter Spacing: `+0.25em`.
- **Subtitles & Spoken Stems**: `Montserrat Light` (Font Weight: 300), Letter Spacing: `+0.15em`, Opacity: `85%`.

---

## 4. Kinetic Typography Physics & Easing Curves

```
Scale / Position Curve
  120% │        ╭──╮ (Elastic Overshoot: 104%)
  100% │       ╭╯  ╰─────────── (Settled: 100%)
   50% │     ╭─╯
    0% └───┬─╯────────────────
         Frame 0     Frame 12      Frame 24
```

### 4.1 Character Cascade Reveal
- **Mechanism**: Each letter drops in with a 2-frame stagger.
- **Transform**: Translate Y from `+30px` to `0px`, Opacity from `0` to `1`.
- **Spring Parameters**:
  - `mass: 0.8`
  - `damping: 12`
  - `stiffness: 180`
  - *Result*: Snappy, energetic typewriter cascade that commands focus without feeling slow.

### 4.2 Tracking Expansion on Climactic Headlines
- **Concept**: Expanding letter spacing conveys expanding vision, scale, or philosophical importance.
- **Execution**: As the camera zooms in gently over 45 frames (1.5s), animate `letterSpacing` from `-0.04em` (compressed, intense) to `+0.02em` (expansive, authoritative).

### 4.3 Word Pop Easing for Spoken Emphasis
- **Activation**: Triggers on exact spoken emphasis frame.
- **Scale**: `100%` -> `112%` (over 4 frames) -> `100%` (over 8 frames).
- **Remotion Spring Preset**:
  ```typescript
  const wordPop = spring({
    frame: currentFrame - spokenWordStartFrame,
    fps: 30,
    config: { damping: 10, mass: 0.5, stiffness: 220 }
  });
  ```

---

## 5. Typographic Scale & Hierarchy Mathematics

Use the **Major Third (1.25x)** modular scale for balanced, harmonic screen typography:

| Hierarchy Level | Base Scale (1080p Canvas) | Remotion CSS Equivalent | Font Weight | Line Height |
|---|---|---|---|---|
| **Display Hero (H1)** | `64px - 80px` | `text-6xl font-bold` | 800 / 900 | `1.05` |
| **Section Title (H2)** | `44px - 52px` | `text-4xl font-semibold` | 700 | `1.15` |
| **Card Header (H3)** | `28px - 32px` | `text-2xl font-medium` | 600 | `1.25` |
| **Body / Description** | `18px - 20px` | `text-lg font-normal` | 400 | `1.50` |
| **Meta / Badge Pill** | `12px - 14px` | `text-xs font-mono font-semibold` | 600 | `1.00` |

---

## 6. Contrast & Readability Safeguards

1. **The Luminance Ratio Law**: Text must maintain a minimum contrast ratio of **4.5:1** against underlying backgrounds (WCAG AA), reaching **7:1** for critical data points and headlines.
2. **Backdrop Protection**: Always place translucent dark backing (`bg-black/40 backdrop-blur-md`) or soft ambient dropshadow (`drop-shadow-[0_4px_16px_rgba(0,0,0,0.8)]`) behind text floating over dynamic video footage or particle systems.
3. **Safe Zone Margins**: Maintain minimum **80px horizontal padding** on 1920x1080 canvas to prevent edge clipping on television screens and mobile displays. In 9:16 vertical video, keep text inside the vertical range `15%` to `75%` to avoid TikTok/Reels UI overlays.

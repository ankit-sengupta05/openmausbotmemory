# Video Editing Psychology & Attention Architecture

This reference codifies the neuropsychology, cognitive load dynamics, attention mechanics, and retention curve engineering distilled from the 75 masterclasses and professional video editing workflows in `data/`.

---

## 1. The Neurobiology of the Modern Viewer

### 1.1 The Attention Economy & The 3-Second Window
In digital video (YouTube, SaaS explainers, short-form Reels/TikTok, product trailers), viewers evaluate content within **800 milliseconds to 3 seconds**. 
- The human brain's **Reticular Activating System (RAS)** filters out 99% of ambient sensory data.
- It is biologically wired to detect **threats, novelty, motion contrast, and status shifts**.
- If a video begins with static framing, generic titles, or monotonous speech, the RAS classifies the visual stream as low-priority noise and triggers viewer abandonment.

### 1.2 Cognitive Load Theory & Dual Coding
- **Sweller’s Cognitive Load Theory**: Humans possess limited working memory (~4 informational chunks at once). Cognitive overload causes immediate drop-off, while cognitive underload causes boredom.
- **Paivio’s Dual Coding Theory**: The human brain processes verbal and visual information through two separate channels:
  1. *Auditory / Phonological loop* (spoken narration, dialogue, sound effects).
  2. *Visual / Visuospatial sketchpad* (text on screen, motion graphics, UI layout, facial cues).
- **The Golden Rule of Dual Coding**: Audio and visuals must **reinforce each other**, never compete.
  - *Competition (Mistake)*: Showing complex text on screen while saying something completely different causes split-attention cognitive friction.
  - *Reinforcement (Mastery)*: The spoken emphasis word appears on screen at the exact millisecond of vocal stress, paired with a subtle UI click sound effect. This creates a multi-sensory anchor, increasing retention by up to 600%.

---

## 2. The 2.5-Second Pattern Interrupt Principle

### 2.1 The Habituation Trap
When the visual landscape remains unchanged for more than **2.5 to 3.0 seconds**, the viewer's brain experiences **neural adaptation** (habituation). Firing rates in visual cortex neurons decrease, dopamine levels drop, and the thumb moves toward the scroll or skip button.

### 2.2 Hierarchy of Pattern Interrupts
A pattern interrupt resets the orienting reflex without breaking narrative continuity. In high-retention video design, rotate through these 6 levels of interrupts:

```
[Level 1: Micro-Movement] -> [Level 2: Typography Pop] -> [Level 3: Camera Punch-In] 
          -> [Level 4: Contextual B-Roll / UI Card] -> [Level 5: Motion Vector Shift] -> [Level 6: Sound Drop / Silence]
```

1. **Level 1 — Micro-Movement (Continuous)**: Subtle organic camera breathing (`wiggle(0.4, 8)` or continuous slow 1.02x scale drift), pulsing ambient glow, floating particles. The frame is never 100% frozen.
2. **Level 2 — Kinetic Typography Pop (Every 1.5 - 2.5s)**: Active spoken keywords popping in with spring overshoot and karaoke highlight.
3. **Level 3 — Dynamic Camera Punch-In (Every 3 - 5s)**: Rapid focal scale shift from 100% to 112%-118%, shifting the focal center precisely to the speaker's eyes or active UI element.
4. **Level 4 — Contextual Graphic / UI Card Reveal (Every 4 - 8s)**: A 3D frosted glass card, metric counter, or hardware mockup sliding into the midground with physical momentum.
5. **Level 5 — Motion Vector Shift (Scene Transitions)**: Transitioning from horizontal sliding motion to vertical upward sweeps or rotational morphs, keeping the brain predicting new spatial paths.
6. **Level 6 — Sound Drop / Visual Silence (Crucial Epiphanies)**: Abruptly cutting the music bed to pure silence for 12-18 frames before delivering a high-stakes insight. Silence acts as a massive psychological spotlight.

---

## 3. Eye-Tracking, Saccades & Gaze Anchoring

### 3.1 The Mechanics of Visual Saccades
Human vision is sharp only within the central 2 degrees of the visual field (the **fovea**). The rest is low-resolution peripheral vision. The eyes jump between points of interest in rapid ballistic movements called **saccades** (lasting 20 to 200ms).

### 3.2 Gaze Anchoring Laws
If visual elements appear randomly across different screen quadrants, the viewer suffers **saccadic exhaustion**, causing fatigue and drop-off.
- **Law of Exit-to-Entry Continuity**: If an outgoing object exits toward the upper-right quadrant, the incoming focal element must enter from or appear near that same upper-right quadrant.
- **Center-Stage Anchoring (The Golden Cross)**: Keep 75% of primary visual actions within the central 40% bounding box of the frame (the Golden Cross).
- **The Motion Guide Principle**: Use motion vectors (directional wipes, trailing glow lines, flying cursor pointers) to deliberately "ferry" the viewer's fovea from a headline to a button to an analytics chart.

---

## 4. Retention Graph Engineering & Pacing Curves

### 4.1 Anatomy of a High-Retention Video
Every retention curve on YouTube, TikTok, or SaaS landing pages has predictable vulnerability zones:

```
Retention %
100% ────┐ 
         │ (0-3s: The Hook Cliff - Lose 20-30% if weak)
 80%     └───┐
             │ (3-15s: The Context Bridge - Must establish clear stakes)
 70%         └───────────┐ 
                         │ (Mid-Video Dip - Prevent with pacing cycles)
 60%                     └──────────────/\─────┐ (Climax / Value Spike)
 50%                                           └─── (CTA / Resolution)
      0s     15s         45s            90s    120s
```

### 4.2 Harmonic Pacing: Compression vs. Decompression
Pacing must never be constant. Constant rapid cuts become exhausting noise; constant slow shots become boring. High-end motion design uses **harmonic pacing**:

- **Compression (High Frequency)**:
  - 12 to 24 frames per visual beat.
  - Used during: The Hook (0-3s), Problem Escalation, and Montage Showcases.
  - Rapid cuts, cascading typography, punchy SFX whooshes, explosive scale pops.
  - Psychological effect: Elevates heart rate, stimulates adrenaline, forces acute focus.
- **Decompression (Low Frequency / Visual Breathing Room)**:
  - 2.5 to 5.0 seconds per visual beat.
  - Used during: The Core Solution Reveal, Strategic Principles, and Climax Metrics.
  - Smooth camera drift, elegant frosted glass cards settling, subtle gradient breathing.
  - Psychological effect: Allows working memory consolidation, creates a sense of luxury, authority, and deep comprehension.

---

## 5. The Psychology of Cuts & Transitions

| Transition Type | Cognitive Impact | Best Used For | Timing / Curve |
|---|---|---|---|
| **Hard Cut** | Objective, instantaneous, subconscious acceptance of truth. | Syllable-level emphasis, A-roll punch-ins, topic shifts. | 1 frame instant cut on spoken consonant stress. |
| **Punch-In Zoom** | Artificial proximity simulates leaning in close to hear a secret. | Revealing the core thesis, confidential insight, emotional urgency. | 3-5 frames cubic bezier (`in: 95%, out: 15%`) from 100% to 115%. |
| **Directional Push / Wipe** | Conveys continuous progress along a timeline or spatial journey. | Progressing from Problem to Solution, Step 1 to Step 2. | 12-18 frames with heavy ease-out (`influence: 85%`). |
| **3D Perspective Tilt / Morph** | Perceived high value, software tactile depth, multi-dimensional thinking. | Revealing backend architecture, multi-model AI routing, deep analytics. | 24-36 frames with smooth spring damping. |
| **Luminance / Gradient Wipe** | Organic, elegant, sophisticated dissolution of boundaries. | SaaS hero cards, feature transitions, premium product reveals. | 18-24 frames with 50px feathered edge. |

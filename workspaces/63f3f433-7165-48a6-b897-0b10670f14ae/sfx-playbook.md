# ViralHighRetentionReel Sound Design & SFX Playbook
**Production Entity:** Cyclops Media  
**Specialist:** Sonic (Sound Design & Audio Specialist)  
**Supervising Director:** Apex (Creative Director & Production Lead)  
**Standard Version:** 2.0.0 (Calibrated R&D Specification)

---

## 1. Master Loudness & Dynamic Architecture

All short-form video deliverables (Instagram Reels, YouTube Shorts, TikTok 9:16 @ 60 FPS) must conform strictly to the Cyclops mobile acoustic mastering standard:

- **Master Integrated Loudness:** `-14.0 LUFS` (tolerance: ±0.5 LUFS)
- **Dialogue Target Loudness:** `-14.0 LUFS` integrated
- **Maximum True Peak Ceiling:** `-1.0 dBTP` (prevents inter-sample clipping across mobile AAC/Opus lossy transcodes)
- **Loudness Range (LRA):** `4.0 to 6.0 LU` (tight mobile dynamics preventing inaudible whispered tails or harsh transients)
- **Music Bed Ducking:** `-14.0 dB` attenuation during active spoken dialogue
- **Music Ducking Release Hold:** `120 ms` hold, `250 ms` smooth exponential decay release
- **Stereo Imaging:** Dialogue centered (mono compatibility check >0.92 correlation); SFX stereo spread 85–115%; Music stereo width 120% with center channel carved for dialogue pocket.

---

## 2. Calibrated SFX Cue Matrix

| Cue Identifier | Target Gain (Trim) | Cue Timing / Offset (60 FPS) | Acoustic Character | Primary Trigger Condition |
|---|---|---|---|---|
| **`POP_SWOOSH`** | **`-6.0 dB`** | **`-4 frames` (-66.67 ms)** | Fast kinetic air displacement + short click transient | Kinetic visual card entry, sticker pop, or spoken emphasis keyword |
| **`GLASS_TAP`** | **`-9.0 dB`** | **`0 frames` (0.0 ms)** | High-frequency acoustic tap, crisp transient, short decay | UI card clicks, tap gestures, cursor clicks, toggles |
| **`CASH_REGISTER`** | **`-6.0 dB`** | **`0 frames` (0.0 ms)** | Resonant bell chime + mechanical register ratchet | Metric callouts, revenue statistics, growth KPIs, financial proof badges |
| **`DEEP_SUB_BOOM`** | **`-4.0 dB`** | **`0 frames` (0.0 ms)** | 45–65 Hz resonant sub-bass drop with 350 ms exponential tail | Major topic cutaway, 3–5s retention loop seam cut, dramatic hook pivot |

---

## 3. Acoustic Pattern Interrupt & Timing Mechanics

### A. The 4-Frame Pre-Cue Standard (`POP_SWOOSH`)
In high-retention short-form video, visual elements moving onto the screen require an acoustic anticipation cue. The human auditory system processes sound transients approximately 20–30 ms faster than visual cortex integration.
- **Pre-Cue Offset:** Queued **exactly 4 frames prior** (at 60 FPS = `-66.67 ms`; at 30 FPS = `-2 frames` / `-66.67 ms`).
- **Alignment Anchor:** If a visual card arrives at Frame `F_entry` (or a vocal punch word occurs at Frame `F_word`), the `POP_SWOOSH` onset begins at `F_entry - 4`.
- **Level Calibration:** Mastered at `-6.0 dB` relative to the -14 LUFS dialogue stem.

### B. On-Seam Acoustic Resets (`DEEP_SUB_BOOM`)
- Fired precisely on retention seam cuts (every 3 to 5 seconds).
- Level mastered at `-4.0 dB` with high-pass roll-off below 35 Hz to preserve transducer headroom on smartphone bottom-firing speakers.

### C. Micro-Interactions (`GLASS_TAP` & `CASH_REGISTER`)
- Aligned on the exact visual contact frame (0 ms offset).
- Filtered to occupy 2.5 kHz – 8 kHz, floating above ducked background music.

---

## 4. Channel Bus Routing & Mastering Chain

```
[ A1-A2: Dialogue Stem ] ──> High-Pass (80Hz) ──> De-Mud (280Hz -2.5dB) ──> Presence (4.2kHz +2dB) ──> Fast Compressor (2.5:1) ──> Target -14.0 LUFS ──┐
                                                                                                                                                           │
[ A3-A4: Music Bed ]     ──> Vocal Pocket EQ (2.5kHz -2dB) ──> Sidechain Ducking (-14dB via Dialogue) ───────────────────────────────────────────────────┼──> [ Master Bus ] ──> True Peak Limiter (-1.0 dBTP) ──> Target: -14.0 LUFS
                                                                                                                                                           │
[ A5-A8: SFX Bus ]       ──> Cues Matrix (Pop: -6dB @ -4f | Tap: -9dB | Cash: -6dB | Sub: -4dB) ──────────────────────────────────────────────────────────┘
```

---

## 5. Verification Gate & Sign-Off Criteria

1. **Integrated Loudness Check:** Master audio file measured via ITU-R BS.1770-4 must read `-14.0 LUFS ± 0.5 LUFS`.
2. **True Peak Ceiling:** Maximum true peak must not exceed `-1.0 dBTP`.
3. **Dialogue Dominance:** Dialogue intelligibility score maintained with minimum 14 dB signal-to-music separation during active speech.
4. **SFX Sync Verification:** All kinetic text underlines and card entries audited for the -4 frame acoustic lead.

---

## Mandatory Contact Sheet Ingestion & Storyboard Approval Gate (Updated Nov 27, 2026)
- **Zero Frame-by-Frame Ingestion:** Strictly prohibit individual frame extraction (`frame_01.jpg`, etc.). All visual ingestion and render QA must use resized, edge-to-edge timestamped grid contact sheets matching `C:\AI Video Editor\Refferences\sa1.jpg` (`M:SS` top-left timestamps) via `scripts/generate_contact_sheet.py`:
  - **16:9 Landscape:** `6x6` grid (36 tiles @ `320x180` = `1920x1080`)
  - **9:16 Portrait:** `6x4` grid (24 tiles @ `180x320` = `1080x1280`, or `9x4` = `1620x1280` for >65s)
- **Pre-Execution Storyboard Gate:** Deliver the complete storyboard in this exact timestamped contact-sheet grid format (`generate_contact_sheet.py storyboard`) for Ankit's explicit confirmation **before** starting any full edit, After Effects composition, or animation render.

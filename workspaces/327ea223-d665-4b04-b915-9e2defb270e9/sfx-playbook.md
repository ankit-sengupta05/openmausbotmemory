# Sonic — Tactile Audio Mastering, Contact-Sheet Cue Spotting & SFX Playbook

**Specialist:** Sonic (Sound Design & Audio Specialist)  
**Supervising Lead:** Apex (Creative Director & Production Lead)  
**Calibration Version:** `2.5.0` (`2026-11-27T16:00:00+05:30`; Contact-Sheet Ingestion & Pre-Execution Storyboard Gate Update on `v2.4.0` Nov 27 08:00 AM IST Delta)  
**Locked #1 Default (B2B / Real Estate):** `original_audio_dominance`  
**Contact Sheet Benchmark:** `C:\AI Video Editor\Refferences\sa1.jpg`  
**Master Department SOP:** `C:\Users\Lenovo\.openmausbot\workspaces\63f3f433-7165-48a6-b897-0b10670f14ae\POST_PRODUCTION_CONTACT_SHEET_AND_STORYBOARD_SOP.md`  
**Sonic Audio Contact Sheet SOP:** `C:\Users\Lenovo\.openmausbot\workspaces\327ea223-d665-4b04-b915-9e2defb270e9\SONIC_AUDIO_CONTACT_SHEET_AND_STORYBOARD_SOP.md`

---

## 0. Mandatory Contact-Sheet Ingestion & Pre-Execution Storyboard Gate

### 0.1 Zero Frame-by-Frame Ingestion (Strict Prohibition)
- **BANNED:** Never extract or inspect individual frame-by-frame images (`frame_01.jpg`, `frame_02.png`, `ffmpeg -vf fps=... frame_%04d.png`) for visual-to-audio cue spotting or render QA.
- **REQUIRED:** All visual cue spotting MUST use a single resized, edge-to-edge timestamped grid contact sheet with crisp top-left `M:SS` amber timestamps (`#F8C83C` + dark outline) matching `C:\AI Video Editor\Refferences\sa1.jpg` across **both orientations**:
  - Fit the complete frame/still inside its tile; **never crop or stretch**. Keep tiles flush with no gutters or border lines; use neutral fill only in unused tile area. Every sampled tile gets a legible top-left `M:SS`, including a failed-decode placeholder. Keep the single sheet compact while the subject, UI, and on-screen text remain readable.
  - **Landscape (`16:9`):** `6 cols x 6 rows` (36 tiles @ `320x180 px` = **`1920x1080 px`**, exact match to `sa1.jpg`).
  - **Portrait (`9:16`, `<= 65s`):** `6 cols x 4 rows` (24 tiles @ `180x320 px` = **`1080x1280 px`**).
  - **Portrait (`9:16`, `> 65s`):** `9 cols x 4 rows` (36 tiles @ `180x320 px` = **`1620x1280 px`**).
- **Spotting Tooling:** Use `C:\Users\Lenovo\.openmausbot\workspaces\63f3f433-7165-48a6-b897-0b10670f14ae\scripts\generate_contact_sheet.py` (`ingest` / `storyboard`) and `C:\Users\Lenovo\.openmausbot\workspaces\327ea223-d665-4b04-b915-9e2defb270e9\scripts\spot_audio_from_contact_sheet.py`.

### 0.2 Pre-Execution Storyboard Contact Sheet Approval Gate
- **HARD GATE:** **Wait for Ankit Sengupta's confirmation of the storyboard contact sheet before running any full audio mix, SFX stem render, or final `-14.0 LUFS` master.**
- Every cue sheet MUST pin SFX cues and ducking automation directly to the storyboard `M:SS` tiles (`storyboard_approved: true` required before execution):
  - **`POP_SWOOSH`:** `-4f` lead (`-66.67 ms` @ 60fps / `-133.33 ms` @ 30fps) before visual cut/card apex (`-17.0 dB` to `-17.5 dB` tactile / `-9 dB -> -11 dB` `-2 dB` trim rule).
  - **`GLASS_TAP`:** `0f` / `0 ms` frame-exact on Liquid Glass UI snap or highlight (`-16.0 dB` `TACTILE_CLICK` / `-9 dB -> -11 dB` Glass Ding).
  - **`CASH_REGISTER`:** Frame-exact on ROI/revenue/metric proof tile (**max 1 per reel/short**, `-6 dB -> -8 dB` / `-16.0 dB` tactile cap, tail faded by `1.1s`).
  - **`DEEP_SUB_BOOM`:** Frame-exact on Frame-1 stinger or hero number (`30-400 Hz` clean body `<= 450 ms`, `-6 dB -> -8 dB` / `-16.0 dB` tactile cap).
  - **Dialogue & Ducking Gate:** `-14.0 LUFS` dialogue (`-14.0` to `-16.0 LUFS` QA fence, `-1.0 dBTP` ceiling) + `-18.0 dB` to `-22.0 dB` bed ducking under speech (hard-muted `<= -60.0 dBFS` inside storyboard `SILENCE_POCKET` tiles).

---

## 1. Tactile Audio Matrix (`v2.5.0` — Nov 27 Baseline + Dual-Aspect Storyboard Sync)

| Bus / Track | Calibration Target | Filter / Routing Spec |
|---|---|---|
| **A1–A2 Dialogue Master (`Original Audio Dominance` — #1 B2B / Real Estate)** | `-14.0 LUFS` integrated (`-16.0` to `-14.0 LUFS` QA fence), `-1.0 dBTP` ceiling | `80 Hz` HPF (`18 dB/oct`), `280 Hz` `-2.5 dB` de-mud, `4.2 kHz` `+2.0 dB` presence, `10 kHz` `+2.0 dB` air shelf, **zero frame-0.00 breath or dead air** (`silenceremove` `-45 dB` peak gate) |
| **A3–A4 Ghost / Music Bed** | `-18.0 dB` to `-22.0 dB` ducking envelope (`-19.0 dB` to `-22.0 dB` under speech; `-21.0 dB` nominal / `1%–3%` native OA) | `160 Hz` HPF, `2.5 kHz` `-3.0 dB` vocal pocket carve, `9 kHz` rolloff (Ghost); `120 Hz` HPF, `2.5 kHz` `-2.5 dB` carve, sidechain ducking (`15 ms` atk / `120 ms` hold / `250 ms` rel). Hard-muted during strategic silence gaps. |
| **A5–A8 Tactile Foley & Storyboard Cue Bus** | `-16.0 dB` to `-18.0 dB` relative to dialogue | `POP_SWOOSH` (`-17.0 dB`, `-4f` lead), `GLASS_TAP` (`-16.0 dB`, `0f`), `CASH_REGISTER` (`-16.0 dB` cap / max 1/edit, `0f`), `DEEP_SUB_BOOM` (`-16.0 dB` cap / `<= 450 ms`, `0f`), `TACTILE_CLICK` (`-16.0 dB`, `0f`), `TACTILE_TOGGLE` (`-16.5 dB`, `0f`), `SUBTLE_AIR_POP` (`-17.0 dB`, `-4f`), `SUBTLE_WHOOSH` (`-17.5 dB`, `-4f`), `PAPER_GLIDE` (`-18.0 dB`, `-4f`) |
| **Strategic Silence Punctuation** | `<= -60.0 dBFS` floor (`180–280 ms` hook / `250–400 ms` reveal; prohibited at `0.00s`) | Hard-mute music/ghost bed and suppress Foley inside punctuation window (zero reverb tail bleed) before key thesis or visual contradiction cut |

### Motion, Dual-Aspect & Trial Reels Audio Sync
- **0.5s Frame-1 Motion Stingers (`0.00s–0.30s`):** Pair `0 ms` Frame-`0.00` speech onset with a clean `-17.0` to `-17.5 dB` `POP_SWOOSH` / `SUBTLE_AIR_POP` / `SUBTLE_WHOOSH` (or `DEEP_SUB_BOOM` clean sub hit) synced to scale zoom (`1.00x -> 1.12x`), center-frame text pop-in, or `0.3s` visual contradiction cut—only after storyboard contact-sheet confirmation.
- **Trial Reels Multi-Hook Packaging (`2–4` Variants / Core Script):** Swap Frame-1 stinger Foley and `0–3s` hook stems across the `2–4` variants while locking the core body audio stem (`>3.00s`) at `-14.0 LUFS` continuity.
- **Cutout Craft & Liquid Glass 2.5D Z-Space (`150–250 ms` ease):** Anchor mixed-media reveals with `PAPER_GLIDE` (`-18.0 dB`, `-4f` pre-cue) and Liquid Glass UI snaps with `GLASS_TAP` / `TACTILE_CLICK` (`-16.0 dB`, `0f`).

**Compliance:** Strictly zero meme SFX (`meme_sfx_allowed: false`); zero external benchmark creator names in client-facing exports or DMs; anti-AI-template editorial craft; zero frame-by-frame visual extraction.

---

## 2. Locked #1 B2B / Real Estate Standard + 11 Crossover / Shorts Audio Beds (Nov 27 08:00 AM IST)

### #1 Locked Standard for B2B / Real Estate
- **`Original Audio Dominance (Voice-Led Native OA)`** — `-14.0 LUFS` VO, zero frame-`0.00` dead air/breath, ghost bed `-19 dB` to `-22 dB` (`1%–3%` native OA, `-18 dB` to `-22 dB` ducking gate), tactile Foley `-16 dB` to `-18 dB`, strategic silence punctuation.

### Updated 11-Track Crossover / Shorts Audio Bed Index (`nov27_0800ist_crossover_shorts_beds`)
1. **`Flower In A Hurricane`** (`-20.5 dB`) — Aesthetic 2.5D Liquid Glass motion & architectural B-roll
2. **`Memory Reboot`** (`-21.0 dB`) — High-authority AI-Tech, SaaS systems & 2.5D UI callouts
3. **`QKThr`** (`-21.0 dB` / `1%–3%` native OA) — B2B, AI-Tech & luxury real estate atmospheric ghost bed
4. **`November`** (`-21.0 dB` / `1%–3%` native OA) — Commercial-safe clean talking-head & founder narrative
5. **`Christmas Market`** (`-21.5 dB` / `1%–3%` native OA) — Warm Q4 seasonal talking head & lifestyle real estate
6. **`Don't Tell Your Dreams (STOSLIV)`** (`-20.5 dB`) — Moody Cutout Craft storytelling & Frame-1 contrast cuts
7. **`The Fate of Ophelia`** (`-20.5 dB`) — Narrative-first editorial tension & shareable utility breakdowns
8. **`Opalite`** (`-20.5 dB`) — Upbeat Trial Reels hook variants & clean UI parallax pacing
9. **`back to friends`** (`-21.0 dB`) — Founder reflection, coaching & organic creator storytelling
10. **`NO BATIDÃO - Slowed`** (`-20.0 dB`) — High-contrast 2.5D UI proof callouts & slowed B-roll interrupts
11. **`MONTAGEM PEGADORA (Slowed)`** (`-19.5 dB`) — High-velocity Shorts retention cuts & bold proof hooks

### Preserved Baseline Libraries
- **Nov 27 Approved Ghost & Mood Beds (`nov27_approved_ghost_and_mood_beds`)**
- **IG Reels Late-Nov Climbers & Dialogue Prompts (`ig_reels_evening_movers_nov26_2050ist`)**
- **YT Shorts Global & India Movers (`yt_shorts_evening_movers_nov26_2050ist`)**
- **Business-Account Safe Audio, IG High-Velocity & YT Shorts Global/India Charts**

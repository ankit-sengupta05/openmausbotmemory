# EDIT WORKFLOW · CREATOR STYLE STUDIO

The production workflow executes in six strict phases, enforcing an explicit human-in-the-loop review gate prior to motion graphics rendering.

```mermaid
flowchart TD
    A["Raw Footage Ingestion"] --> B["Word-Level Transcript & Silence Cut"]
    B --> C["9:16 Reframe & Face Tracking"]
    C --> D["Scene Color Extraction & Wheel Generation"]
    D --> E["Two-Column Storyboard Edit Plan"]
    E --> F{"Editor Approval Gate"}
    F -->|Revision Requested| E
    F -->|Approved| G["Asset Harvesting & Design Sheets"]
    G --> H["Remotion / AE Kinetic Rendering"]
    H --> I["Sound Design Audit & Mix (-14 LUFS)"]
    I --> J["Final 1080x1920 Export"]
```

---

## Phase 1: Raw Footage Ingest & Pre-Processing
1. **Millisecond-Level Transcription:**
   - Execute word-level transcription with exact timestamps using `faster-whisper`.
2. **Silence Elimination & Pacing Optimization:**
   - Detect non-speech intervals with `scripts/cut_silences.py`.
   - Trim dead air to 30ms pad, tightening pacing down to target duration (e.g. 60 seconds).
3. **9:16 Vertical Reframing with Nose/Facial Tracking:**
   - Track speaker facial landmarks (specifically nose/eye-line) across all cuts.
   - Lock speaker's head in the upper-third vertical center line to ensure no subject drifts out of frame on mobile displays.
4. **Visual Contact Sheet Generation:**
   - Sample raw footage at 5 fps.
   - Generate 6x4 (24-frame) timestamped contact sheets (`sheet_00.jpg`, `sheet_01.jpg`) for rapid keyframe reference.

---

## Phase 2: Color Palette Extraction & Choice Prompt
1. **Scene Lighting & Accent Extraction:**
   - Scan contact sheets to isolate dominant ambient lighting, subject apparel, and background elements.
   - Derive the primary root hue and calculate color temperature.
2. **Harmonic Palette Strategy Generation:**
   - Generate the 12-segment color wheel visualization (`color_wheel_card.png`).
   - Derive 3 distinct palette strategies based on the **60-30-10 distribution rule**:
     - **Strategy A (Monochromatic / Tonal):** Root 60% base + deep rich shade 30% + vibrant pop 10%. Best for clean corporate and minimal tech.
     - **Strategy B (Harmonious / Analogous):** Root hue + two adjacent +/- 30° hues (e.g. blue, purple, cyan). Smooth, cinematic, organic.
     - **Strategy C (Triadic Opposing Y-Pattern):** Root hue + two split-opposing hues at 150° and 210° (e.g. warm gold/orange + cyan + magenta). High energy, maximum viewer contrast.
3. **Dynamic Temperature Tinting:**
   - Tint pure white to warm ivory (`#FAF8F5`) or cool mist (`#F5F8FA`).
   - Tint pure black to warm obsidian (`#141210`) or cool slate (`#0F1215`).
4. **Editor Prompt Gate:**
   - Present the extracted wheel and swatches to the user/client to select the active color palette and font pairing (Main Sans + Accent Script/Serif) before proceeding to storyboard generation.

---

## Phase 3: Two-Column Storyboard Edit Plan & Review Gate
AI models must never jump directly into animation rendering. The editor customizes or confirms the visual pacing in a two-column planning document:

### Storyboard Architecture
- **Header:** Active Color Palette Hex codes (60-30-10) and Typography Pairing (Sans body + Script/Serif highlight).
- **Left Column (Script & Audio Beat):**
  - Beat index (`L01`, `L02`, etc.) and cut timestamp (`0:00.0 - 0:03.2`).
  - Spoken script sentence with highlighted trigger words.
  - User notes input field for custom director instructions.
- **Right Column (Visual Plan & Design Choices):**
  - **Design A (Recommended):** Primary animation pattern from catalog (e.g. `R03-HOOK-01`, selector box, molecule pop-up). Placement zone, entry/hold/exit frame timing.
  - **Design B (Alternative):** B-roll cutaway or split-screen half-and-half layout.
  - **Design C (Alternative):** Kinetic typography emphasis with script font pop.
  - **Design D (Alternative):** Clean talking-head A-roll bridge with lower-third badge.

### Standard Pacing Rules:
- **Hook & New Speaker Introduction:** Center-screen bold captions with lower-third white speaker intro badge bottom-left.
- **Transitional Statements:** Hold A-roll talking head with subtle captions to bridge scenes.
- **Explanatory Concepts:** B-roll with subject selector boxes, directional arrows, and descriptive tags.
- **Abstract / Scientific Mechanisms:** Full-screen kinetic animations (e.g. molecule pop-up circles with drop shadows and edge accent elements).
- **Conclusions / Peaks:** Climax breakthrough motion resolving cleanly into final A-roll.

> [!IMPORTANT]
> **Approval Gate:** The editor must review the storyboard, adjust choices or notes, and grant explicit approval (`Export plan.json` or text confirmation) before Phase 4 begins.

---

## Phase 4: Asset Harvesting & Scene Design Sheets
1. **Asset Manifest Extraction:**
   - Parse approved `plan.json` for required illustrations, photos, icons, and textures.
   - Fetch or generate required assets.
2. **Pre-Render Design Sheets:**
   - Generate static design sheets for captions, B-roll framing, and kinetic cards.
   - Present design sheets to verify layout alignment, typography contrast, and safe-zone compliance.

---

## Phase 5: Code-Driven Kinetic Rendering (Remotion / AE)
1. Assemble scenes in `remotion-v4-pipeline` using strict tokens (`tokens.json` / `STYLE.md`).
2. Apply standard physics:
   - Spring easing for pop-ups (`damping: 12, stiffness: 100`).
   - Constant subtle drift/rotation (0.5 deg/sec) to avoid static dead frames.
   - Staggered entrances (2-4 frame offsets) across text, cards, and arrows.
3. Render full composition at 1080x1920 @ 60fps.

---

## Phase 6: Sound Design Audit & Master Delivery
1. **Timecode Audio Audit:**
   - Scan timeline and generate a sound cue sheet (`sound_cue_sheet.md`).
   - Map every animation cut, pop-up, selector, and card entry to high-impact SFX (whoosh, tactile click, riser, sub-drop).
2. **Audio Mixing & Loudness Standards:**
   - Voice audio anchored at -1.0 dB True Peak, dialog normalized.
   - Background music ducked 12-16 dB during dialog.
   - Master mixed to -14 LUFS broadcast standard.
3. Deliver final export package with source project files.

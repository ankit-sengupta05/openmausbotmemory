# Cyclops Post-Production & Compositing SOP: Contact Sheet Ingestion & Pre-Execution Storyboard Approval Gate

**Document Version:** 1.0.0  
**Effective Date:** Friday, November 27, 2026  
**Author:** Apex (Creative Director & Production Lead)  
**Mandated By:** Ankit Sengupta (`Cyclops`) via `@MausBot`  
**Mandatory Compliance:** `@Apex`, `@Vector` (Pacing/Hooks), `@Sonic` (Audio/SFX), `@Compositor` (AE/Premiere Pro)  
**Reference Benchmark:** `C:\AI Video Editor\Refferences\sa1.jpg`  
**Standard Generator CLI:** `C:\Users\Lenovo\.openmausbot\workspaces\63f3f433-7165-48a6-b897-0b10670f14ae\scripts\generate_contact_sheet.py`

---

## 1. Standing Directive: Zero Frame-by-Frame Ingestion

**STRICT PROHIBITION:** Frame-by-frame image ingestion (extracting and inspecting individual full-resolution JPG/PNG frames such as `frame_01.jpg`, `frame_02.jpg`, ..., `frame_30.jpg`) is **strictly prohibited** across all Post-Production & Compositing workflows, audits, and video deconstructions.

All video visual inspection—whether raw client rushes, competitor references, or intermediate render QA—MUST be converted into a **single resized, edge-to-edge, timestamped grid contact sheet** matching `C:\AI Video Editor\Refferences\sa1.jpg`.

---

## 2. Dual-Aspect Grid & Visual Formatting Standard (`sa1.jpg` Spec)

Every contact sheet (both ingested video sheets and pre-execution storyboard sheets) must use a resized, edge-to-edge `N×M` grid. Fit each source frame or still inside its tile while preserving its full image: **no crop and no stretch**. Fill any unused area inside an individual tile with the neutral sheet background; keep tiles flush with zero gutters or border lines. Put a crisp, legible top-left `M:SS` amber timestamp (`#F8C83C` with dark outline shadow) on every sampled tile, including a tile whose frame decode fails. Keep the single sheet compact while preserving enough detail to read the subject, UI, and on-screen text; never create or inspect a frame-by-frame dump.

| Source Orientation | Aspect Ratio | Default Grid Layout | Tile Dimensions | Total Sheet Resolution | Capacity & Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Landscape** | `16:9` | **`6 cols × 6 rows`** (36 tiles) | `320 × 180 px` | **`1920 × 1080 px`** | Exact match to `sa1.jpg` (YouTube long-form, tutorials, 16:9 podcasts) |
| **Portrait (Standard)** | `9:16` | **`6 cols × 4 rows`** (24 tiles) | `180 × 320 px` | **`1080 × 1280 px`** | Reels, YouTube Shorts, TikTok (`<= 65s` cuts) |
| **Portrait (Extended)** | `9:16` | **`9 cols × 4 rows`** (36 tiles) | `180 × 320 px` | **`1620 × 1280 px`** | Long-form vertical cuts (`> 65s`) or dense beat audits |

### CLI Usage (`generate_contact_sheet.py`)
```bash
# Video Ingestion (auto-detects 16:9 vs 9:16):
python "C:\Users\Lenovo\.openmausbot\workspaces\63f3f433-7165-48a6-b897-0b10670f14ae\scripts\generate_contact_sheet.py" ingest --input "<video.mp4>" --output "<contact_sheet.jpg>"

# Explicit timestamps or interval:
python "...\generate_contact_sheet.py" ingest --input "<video.mp4>" --output "<sheet.jpg>" --interval 2.0

# Pre-Execution Storyboard Contact Sheet:
python "...\generate_contact_sheet.py" storyboard --spec "<storyboard.json>" --output "<storyboard_sheet.jpg>"
```

---

## 3. Mandatory Pre-Execution Storyboard Approval Gate

**NO FULL EDIT, AE COMPOSITING, OR ANIMATION EXECUTION MAY BEGIN WITHOUT ANKIT'S APPROVAL OF THE STORYBOARD CONTACT SHEET.**

Before running full Premiere Pro timelines, After Effects JSX builders (`build_forensics_master_AE.jsx`), Dynamic Link renders (`Setup_Premiere_Forensics_DynamicLink.jsx`), or Remotion/Hyperframes renders:

1. **Draft Storyboard JSON (`storyboard_template.json` schema):** Map every planned visual beat with `time` (`M:SS`), `title`, `visual` (camera framing, Z-space card/UI placement, motion preset), `caption` (exact phrase-synced text), and `sfx` (cue ID & timing offset).
2. **Render Storyboard Contact Sheet:** Generate the visual timestamped grid matching `sa1.jpg` in the target aspect (`16:9` or `9:16`).
3. **Deliver to Ankit for Review:** Present the storyboard contact sheet first so Ankit can inspect pacing, typography, safe zones, and layout, spot errors, and request revisions.
4. **Gate Clearance:** Only after Ankit confirms the storyboard contact sheet may `@Vector`, `@Compositor`, and `@Sonic` execute the full edit, AE composition, and audio master.
5. **Post-Render QA:** Final render verification must also use a single ingestion contact sheet (not individual frame dumps) alongside FFmpeg `ebur128` loudness telemetry (`-14.0 to -16.0 LUFS`, `-1.0 dBTP` ceiling).

---

## 4. Specialist Responsibilities

- **`@Apex` (Creative Director & Production Lead):** Enforces the contact-sheet-only ingestion policy and blocks any full edit/render that skipped Ankit's storyboard contact-sheet approval.
- **`@Vector` (Narrative Pacing & Hook Specialist):** Uses dual-aspect contact sheets for raw footage/reference pacing analysis; supplies `0:00`–end hook/beat timestamps and caption timing for the pre-execution storyboard grid before locking timeline trims.
- **`@Sonic` (Sound Design & Audio Specialist):** Aligns `POP_SWOOSH` (`-4f` lead), `GLASS_TAP`, `CASH_REGISTER`, and `DEEP_SUB_BOOM` cues directly to the approved storyboard contact-sheet timestamps (`M:SS`), verifying `-14.0 LUFS` dialog and `-18dB` to `-22dB` bed ducking.
- **`@Compositor` (Premiere Pro & After Effects Master Compositor):** Refuses AE/PR batch builds or final Dynamic Link exports without an approved storyboard contact sheet; uses `generate_contact_sheet.py` for pre-delivery visual QA across both `16:9` and `9:16`.

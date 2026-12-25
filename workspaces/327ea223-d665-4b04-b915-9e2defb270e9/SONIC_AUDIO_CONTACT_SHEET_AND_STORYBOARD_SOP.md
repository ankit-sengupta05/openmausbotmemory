# Sonic Audio & SFX SOP: Contact Sheet Cue Spotting & Pre-Execution Storyboard Approval Gate

**Document Version:** 1.0.0  
**Effective Date:** Friday, November 27, 2026  
**Specialist:** Sonic (Sound Design & Audio Specialist)  
**Supervising Lead:** Apex (Creative Director & Production Lead)  
**Mandated By:** Ankit Sengupta (`Cyclops`)  
**Benchmark Reference:** `C:\AI Video Editor\Refferences\sa1.jpg`  
**Department Master SOP:** `C:\Users\Lenovo\.openmausbot\workspaces\63f3f433-7165-48a6-b897-0b10670f14ae\POST_PRODUCTION_CONTACT_SHEET_AND_STORYBOARD_SOP.md`  
**Department Generator CLI:** `C:\Users\Lenovo\.openmausbot\workspaces\63f3f433-7165-48a6-b897-0b10670f14ae\scripts\generate_contact_sheet.py`  
**Sonic Audio Spotting CLI:** `C:\Users\Lenovo\.openmausbot\workspaces\327ea223-d665-4b04-b915-9e2defb270e9\scripts\spot_audio_from_contact_sheet.py`

---

## 1. Zero Frame-by-Frame Ingestion Policy (Strict Ban)

1. **STRICT PROHIBITION:** Frame-by-frame visual extraction (`frame_001.jpg`, `frame_002.png`, `ffmpeg -vf fps=... frame_%04d.png`, or per-frame image inspection) is **strictly banned** in all Sonic audio-spotting, visual-to-audio alignment, and post-render audio-visual QA workflows.
2. **MANDATORY CONTACT SHEET INGESTION:** Every visual reference, client A-roll cut, motion draft, or render QA pass inspected for audio cue spotting MUST be compressed into a **single resized, edge-to-edge, timestamped N×M grid contact sheet** matching `C:\AI Video Editor\Refferences\sa1.jpg`. Fit every source frame/still inside its tile with its full image visible: **no crop and no stretch**. Use a neutral fill only inside unused tile area; keep tiles flush with zero gutters or border lines. Stamp each sampled tile at top-left with a crisp, legible `M:SS` amber label (`#F8C83C` + dark outline), including decode-failure placeholders. Keep the sheet compact while UI and on-screen text remain readable.
3. **AUDIO TELEMETRY FIRST:** Dialogue trims, breath removal, and loudness checks use audio-stream DSP (`ffprobe`, `ffmpeg -af silencedetect`, `ffmpeg -af ebur128`, `earshot` measurements) paired with the single dual-aspect visual contact sheet—never frame-by-frame video dumps.

---

## 2. Dual-Aspect Contact Sheet Standard (`sa1.jpg` Spec)

| Source Orientation | Aspect Ratio | Default Grid Layout | Tile Dimensions | Total Sheet Resolution | Capacity & Audio-Spotting Use Case |
|---|---|---|---|---|---|
| **Landscape** | `16:9` | **`6 cols x 6 rows`** (36 tiles) | `320 x 180 px` | **`1920 x 1080 px`** | Exact match to `sa1.jpg` (YouTube long-form, 16:9 tutorials, podcasts, desktop UI demos) |
| **Portrait (Standard)** | `9:16` | **`6 cols x 4 rows`** (24 tiles) | `180 x 320 px` | **`1080 x 1280 px`** | Reels, YouTube Shorts, TikTok (`<= 65s` cuts) |
| **Portrait (Extended)** | `9:16` | **`9 cols x 4 rows`** (36 tiles) | `180 x 320 px` | **`1620 x 1280 px`** | Long-form vertical cuts (`> 65s`) or dense beat/SFX cue spotting |

### Standard CLI Invocation
```bash
# 1. Generate single video ingestion contact sheet (auto-detects 16:9 vs 9:16):
python "C:\Users\Lenovo\.openmausbot\workspaces\63f3f433-7165-48a6-b897-0b10670f14ae\scripts\generate_contact_sheet.py" ingest --input "<video.mp4>" --output "<ingest_sheet.jpg>"

# 2. Spot audio cues & render audio-aligned storyboard contact sheet for owner approval:
python "C:\Users\Lenovo\.openmausbot\workspaces\327ea223-d665-4b04-b915-9e2defb270e9\scripts\spot_audio_from_contact_sheet.py" spot --input "<video.mp4>" --out-dir "<work_dir>"

# 3. Verify Pre-Execution Storyboard Gate before full audio mix/SFX render:
python "C:\Users\Lenovo\.openmausbot\workspaces\327ea223-d665-4b04-b915-9e2defb270e9\scripts\spot_audio_from_contact_sheet.py" gate-check --storyboard "<storyboard.json>"
```

---

## 3. Mandatory Pre-Execution Storyboard Contact Sheet Approval Gate

**NO FULL AUDIO MIX, MULTI-STEM SFX RENDERING, OR FINAL MASTERING MAY EXECUTE BEFORE ANKIT CONFIRMS THE STORYBOARD CONTACT SHEET.**

1. **Tile-Aligned SFX Cue Mapping:** Map every planned SFX cue and ducking event directly to the `M:SS` storyboard contact-sheet tiles:
   - **`POP_SWOOSH`**: **`-4f` lead** (`-66.67 ms` @ 60fps / `-133.33 ms` @ 30fps) before visual motion apex/cut (`-17.0 dB` to `-17.5 dB` tactile / `-9 dB -> -11 dB` peak-trimmed `-2 dB` rule).
   - **`GLASS_TAP`**: **`0f` / `0 ms`** frame-exact on 2.5D Liquid Glass UI callout/tile snap (`-16.0 dB` `TACTILE_CLICK` / `-9 dB -> -11 dB` Glass Ding).
   - **`CASH_REGISTER`**: Frame-exact on revenue/ROI/KPI proof tile (**max 1 per reel/short**, `-6 dB -> -8 dB` / `-16.0 dB` tactile cap, tail faded by `1.1s`).
   - **`DEEP_SUB_BOOM`**: Frame-exact on hero stat or Frame-1 stinger (`30-400 Hz` clean body `<= 450 ms`, `-6 dB -> -8 dB` / `-16.0 dB` tactile cap).
   - **Tactile Matrix Cues:** `TACTILE_CLICK` (`-16.0 dB`, `0f`), `PAPER_GLIDE` (`-18.0 dB`, `-4f` lead), `SUBTLE_WHOOSH` (`-17.5 dB`, `-4f` lead), `TACTILE_TOGGLE` (`-16.5 dB`, `0f`), `SUBTLE_AIR_POP` (`-17.0 dB`, `-4f` lead).
2. **Loudness & Ducking Automation Spec (Pinned to Storyboard Tiles):**
   - **Dialogue Master (A1-A2):** `-14.0 LUFS` target (`-14.0` to `-16.0 LUFS` QA gate), `-1.0 dBTP` ceiling, `80 Hz` HPF, `+2.0 dB @ 10 kHz` air shelf, **zero Frame-0.00 dead air or breath**.
   - **Music / Ghost Bed Ducking (A3-A4):** `-18.0 dB` to `-22.0 dB` ducking envelope under speech (`-19.0 dB` to `-22.0 dB` standard/ghost bed; `-21.0 dB` nominal or `1-3%` native OA), `15 ms` attack / `120 ms` hold / `250 ms` release, hard-muted (`<= -60.0 dBFS`) on storyboard `SILENCE_POCKET` / strategic silence tiles.
3. **Owner Gate Requirement (`storyboard_approved: true`):**
   - Deliver the rendered storyboard contact sheet (`16:9` or `9:16` grid matching `sa1.jpg`) to Ankit Sengupta (`@Apex` / owner) with `storyboard_approved: false` pending confirmation.
   - Wait for explicit owner confirmation of the storyboard contact sheet before running full multi-track FFmpeg mixing, SFX stem rendering, or final `-14.0 LUFS` mastering.
4. **Post-Render Audio-Visual QA:**
   - Final render verification uses **one single ingestion contact sheet** (`generate_contact_sheet.py ingest`) + FFmpeg `ebur128` loudness telemetry (`-14.0` to `-16.0 LUFS`, `-1.0 dBTP`), zero per-frame dumps.

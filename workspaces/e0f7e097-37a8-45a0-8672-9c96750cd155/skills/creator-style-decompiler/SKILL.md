---
name: creator-style-decompiler
description: "Decompiles creator reels and longform video archives into standardized Style Bible PDFs and reusable .skill packages using resized timestamped contact sheets (16:9 and 9:16, matching sa1.jpg) instead of frame-by-frame ingestion."
---

# Creator Style Decompiler & Skill Architect Protocol

Autonomous pipeline for decompiling creator videos (MP4, MOV, ZIP archives) into the standardized Cyclops Style Bible framework and reusable .skill packages.

## Mandatory Contact Sheet & Storyboard Gate Rules
1. **Zero Frame-by-Frame Ingestion:** Never ingest or review video frame-by-frame, and never feed loose individual frame images into vision models. Use resized, edge-to-edge `M:SS` timestamped contact sheets matching `C:\AI Video Editor\Refferences\sa1.jpg` (zero tile gaps, crisp, legible top-left timestamps on every tile).
2. **Dual Aspect Support:** Support native **Landscape (16:9)** and **Portrait (9:16)**. Preserve source aspect ratios without cropping or stretching; use contain-fit with neutral letterboxing when needed. Keep each sheet at or below 1920px in either dimension while preserving text/UI readability; use additional grids when detail needs inspection.
3. **Storyboard Contact Sheet Gate:** Every storyboard or visual plan sent to Ankit or downstream production must be a resized, timestamped contact-sheet grid. Deliver it for Ankit's review and explicit confirmation before starting full animation, compositing, video rendering, or editing.

## When to Run
- User provides a `.zip` archive or folder path of creator reels/longform videos.
- User requests: "break down this creator style", "decompile this zip", or "create a style bible for [Creator]".

## Autonomous Execution Commands
Run the updated Spectra Decompilation Engine (uses `contact_sheet_engine.py` automatically):
```bash
python "C:\Users\Lenovo\.openmausbot\workspaces\e0f7e097-37a8-45a0-8672-9c96750cd155\spectra_decompiler.py" --input "<path_to_zip_or_folder>" --creator "<CreatorName>" --output "<output_directory>" --aspect auto
```

Generate standalone Contact Sheets or Storyboard Contact Sheets:
```bash
python "C:\Users\Lenovo\.openmausbot\workspaces\e0f7e097-37a8-45a0-8672-9c96750cd155\contact_sheet_engine.py" --mode ingest --input "<video_or_folder>" --output "<out_dir>" --aspect auto
python "C:\Users\Lenovo\.openmausbot\workspaces\e0f7e097-37a8-45a0-8672-9c96750cd155\contact_sheet_engine.py" --mode storyboard --input "<beats.json>" --output "<storyboard_contact_sheet.jpg>" --aspect portrait
```

## Standardized Deliverables Generated
1. **Resized Timestamped Contact Sheets (`16:9` & `9:16`):** Edge-to-edge `sa1.jpg`-format ingestion sheets & pre-execution Storyboard Contact Sheet Gate image.
2. **Master Style Bible Specification PDF:**
   - **Executive Cover & Style Lock:** 1920x1080 (16:9) or 1080x1920 (9:16), FPS, font hierarchy, master audio loudness (-14 LUFS, <= -1 dBTP).
   - **Color Harmony & Distribution:** Exact 12-hue 3-ring tutorial color wheel with Y-triad vectors and 60-30-10 Gantt chart bars.
   - **Contact Sheet Filmstrip & Storyboard Gate Pages:** Embedded edge-to-edge timestamped contact sheets.
   - **Per-Beat Breakdown & 17 Design Principles Audit:** Audits P01 through P17 with In/Hold/Out budgets and Remotion/AE easing tokens.
3. **Standardized .skill Definition Package:**
   - `SKILL.md`, `design-system/tokens.json`, `animation-library/presets.json`, `sound-design/sfx-playbook.md`, and `pipeline/01-cut.md` through `06-final.md` (with Step 02 enforcing Storyboard Contact Sheet approval).

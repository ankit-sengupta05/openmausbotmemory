---
name: creator-style-decompiler
description: "Decompiles creator reels and longform video archives into unified Style Bibles, board.html reference boards, Remotion/AE tokens, and .skill packages using resized edge-to-edge M:SS timestamped contact sheets (16:9 and 9:16, matching sa1.jpg) instead of frame-by-frame ingestion."
---

# Creator Style Decompiler & Style Bible Architect (Archetype)

Autonomous pipeline for decompiling 20-30+ creator reels or longform videos (`.mp4`, `.mov`, `.mkv`, `.zip` archives) into a unified Style Bible PDF, interactive `board.html`, animation tokens, and reusable `.skill` packages.

## Mandatory Contact Sheet, Storyboard, and Production Gate Rules
1. **Never ingest frame-by-frame:** Do not review video by opening, extracting, or sending a sequence of loose individual frames to a vision model or LLM. Ingest video visually through resized, timestamped contact-sheet grids only. Individual frames may be sampled internally to build a sheet, but they are not a review or delivery format.
2. **Match the sa1.jpg reference:** Use edge-to-edge tiles with no gutters, margins, or header row. Put a legible warm-yellow M:SS timestamp at the top-left of every tile, with dark contrast/outline. Use a regular N×M grid; use 6×6 when it fits the footage, as in the reference. Keep the sheet compact for efficient review, but increase tile size or make additional timestamped grid sheets whenever on-screen text, UI, or other relevant detail cannot be read. Never solve legibility by sending loose frames.
3. **Preserve both native orientations:** Support landscape 16:9 and portrait 9:16, auto-detecting orientation where possible. Preserve each frame's aspect ratio; never crop or stretch to force a tile shape. Make separate landscape and portrait grids for mixed-orientation footage, or use contain-fit with neutral letterboxing if a mixed sheet is needed. Keep the contact sheet itself resized to at most 1920px on either dimension where that still keeps relevant UI/text readable.
4. **Every storyboard is a contact-sheet grid:** Send Ankit and any downstream production teammate every storyboard or visual plan as a resized, timestamped contact-sheet grid with the planned beats/shots represented in the grid. Do not substitute a prose-only storyboard, a list of frames, or standalone stills for this review format. Make its timestamps reflect planned sequence time, in M:SS format.
5. **Wait for Ankit's review before production:** Deliver the storyboard contact sheet to Ankit and wait for his explicit confirmation before starting full animation, compositing, rendering, or editing in any tool, including Remotion, HyperFrames, After Effects, or Premiere. Creating the contact sheet for review is allowed; production work stays stopped until confirmation.

The reference at C:\AI Video Editor\Refferences\sa1.jpg was reachable and visually checked on 2026-12-04. The SOP commands below reference a contact-sheet engine in another bot's workspace; do not inspect or change that bot's private files as part of this SOP. Confirm the approved engine is available to Archetype before relying on those commands.
## Autonomous Execution Commands
Run the Style Lab Decompilation Engine (uses `contact_sheet_engine.py` automatically):
```bash
python "C:\Users\Lenovo\.openmausbot\workspaces\e0f7e097-37a8-45a0-8672-9c96750cd155\spectra_decompiler.py" --input "<path_to_zip_or_folder>" --creator "<CreatorName>" --output "<output_directory>" --aspect auto
```

Generate standalone Contact Sheets or Storyboard Contact Sheets:
```bash
python "C:\Users\Lenovo\.openmausbot\workspaces\e0f7e097-37a8-45a0-8672-9c96750cd155\contact_sheet_engine.py" --mode ingest --input "<video_or_folder>" --output "<out_dir>" --aspect auto
For storyboard JSON, explicitly choose the source aspect: use --aspect 16:9 for landscape; use --aspect 9:16 for portrait.
python "C:\Users\Lenovo\.openmausbot\workspaces\e0f7e097-37a8-45a0-8672-9c96750cd155\contact_sheet_engine.py" --mode storyboard --input "<beats.json>" --output "<storyboard_contact_sheet.jpg>" --aspect 16:9
```
Or via Archetype's local wrapper:
```bash
python "C:\Users\Lenovo\.openmausbot\workspaces\ca108bda-1dae-448f-b670-546f8ebc63de\archetype_contact_sheet.py" --mode ingest --input "<video_or_folder>" --output "<out_dir>" --aspect auto
```

## Standardized Deliverables
1. **Resized Timestamped Contact Sheets (16:9 & 9:16):** Edge-to-edge sa1.jpg-format ingestion grids with aspect preserved and readable UI/text, plus the storyboard contact-sheet grid for Ankit review before any production work.
2. **Master Style Bible Specification PDF & `board.html`:** Color harmony (`60-30-10`), typography pairings, safe-zone overlays, 17-principle beat audits, and embedded contact sheets.
3. **Machine-Executable Tokens & Presets:** `animation_tokens.json`, `remotion_presets.ts`, `edit_plan.json`, and standardized `.skill` package.

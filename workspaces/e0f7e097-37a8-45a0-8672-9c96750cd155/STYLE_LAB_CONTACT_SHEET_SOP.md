# Style Lab & Deconstruction — Mandatory Contact Sheet & Storyboard Gate SOP

**Department:** Style Lab & Deconstruction (`@Spectra` Chief of Staff, `@Archetype` Specialist)  
**Benchmark Reference:** `C:\AI Video Editor\Refferences\sa1.jpg`  
**Engine Module:** `C:\Users\Lenovo\.openmausbot\workspaces\e0f7e097-37a8-45a0-8672-9c96750cd155\contact_sheet_engine.py`

---

## 1. Zero Frame-by-Frame Ingestion Rule (Token & Compute Efficiency)
- **STRICT PROHIBITION:** Never ingest or review video frame-by-frame, and never feed loose individual frame images (`frame_01.jpg`, `frame_02.jpg`, ...) into vision models or LLM contexts.
- **MANDATORY INGESTION FORMAT:** All video ingestion (`.mp4`, `.mov`, `.mkv`, `.zip` archives) MUST run through `contact_sheet_engine.py --mode ingest` (or `spectra_decompiler.py` / `deconstruct_creator_style.py`), which extracts frames directly into resized, edge-to-edge timestamped contact sheet grids and cleans up all temporary tiles.

---

## 2. Exact Contact Sheet Visual Spec (Matching `sa1.jpg`)
Every ingestion sheet and storyboard sheet MUST adhere to:
- **Edge-to-Edge Zero-Gap Tiles:** `0px` margin, `0px` padding, `0px` outer header banner.
- **Top-Left `M:SS` Timestamps:** Crisp, legible warm-yellow (`#FACC15`) `M:SS` timestamp in the top-left corner of every tile with a dark `#000000` outline/shadow for legibility across dark and bright scenes.
- **Resized Token-Optimized Resolution:** Keep the full sheet at or below `1920px` on either dimension. Preserve legibility for typography, UI callouts, and safe-zone geometry by using fewer tiles per page or a higher-detail follow-up contact sheet, never by sending loose frames.

---

## 3. Dual Aspect Ratio Standards (`16:9` Landscape & `9:16` Portrait)
`contact_sheet_engine.py` auto-detects source dimensions via `ffprobe` (or accepts `--aspect landscape|portrait|auto`):

| Aspect Mode | Native Ratio | Default Grid Layouts | Tile Size (px) | Total Sheet Canvas (px) |
| :--- | :---: | :--- | :--- | :--- |
| **Landscape (`16:9`)** | `16:9` | `6x6` (36 tiles, exact `sa1.jpg`) / `5x4` (20) / `4x3` (12) | `320x180` / `384x216` / `420x236` | `1920x1080` / `1920x864` / `1680x708` |
| **Portrait (`9:16`)** | `9:16` | `6x6` (36) / `6x4` (24) / `5x4` (20) / `6x3` (18) | `180x320` / `216x384` / `270x480` | `1080x1920` / `1296x1536` / `1080x1536` / `1296x1152` |

- Landscape tiles MUST preserve `16:9`; portrait tiles MUST preserve `9:16`. Never crop or stretch source imagery to force a tile shape. Use contain-fit with neutral letterboxing when needed.
- Longform videos exceeding 36 tiles automatically paginate into `_contact_sheet_01.jpg`, `_contact_sheet_02.jpg`, etc.

---

## 4. Mandatory Storyboard Contact Sheet Gate (Pre-Execution Confirmation)
- **BEFORE** starting any full animation, compositing, video rendering, or editing in Remotion, Hyperframes, Premiere Pro, or After Effects:
  1. Compile the planned beat sequence (`timecode`, `role`, `caption`, `motion`, `accent`).
  2. Render the visual storyboard in the exact `sa1.jpg` contact-sheet grid format:
     ```bash
     python "C:\Users\Lenovo\.openmausbot\workspaces\e0f7e097-37a8-45a0-8672-9c96750cd155\contact_sheet_engine.py" --mode storyboard --input storyboard_beats.json --aspect auto --output storyboard_contact_sheet.jpg
     ```
  3. Deliver the Storyboard Contact Sheet image to **Ankit** (via chat attachment) for visual inspection and confirmation.
  4. The storyboard JSON used with `--aspect auto` MUST include a top-level `"aspect": "landscape"` or `"aspect": "portrait"`; otherwise pass `--aspect 16:9` or `--aspect 9:16` explicitly.
  5. **ONLY** proceed to Kinetic Code (`@Orchestrator` / `@Hyperframe`) and Post-Production (`@Apex` / `@Compositor`) after Ankit has reviewed and explicitly confirmed the Storyboard Contact Sheet. Do not start animation, compositing, video rendering, or editing before that confirmation.

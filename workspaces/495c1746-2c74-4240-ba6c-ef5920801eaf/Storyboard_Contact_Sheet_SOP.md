# Cyclops Kinetic Code & Animation — Contact-Sheet Ingestion & Pre-Execution Storyboard Gate SOP

**Department:** Kinetic Code & Animation (`@Orchestrator`, `@Hyperframe`, `@Aura`)  
**Mandate Origin:** Ankit Sengupta Standing Directive (2026-11-27)  
**Visual Reference Standard:** `C:\AI Video Editor\Refferences\sa1.jpg`  
**Local Tool:** `C:\Users\Lenovo\.openmausbot\workspaces\495c1746-2c74-4240-ba6c-ef5920801eaf\scripts\storyboard_contact_sheet.py`
**Render Gate Guard:** `C:\Users\Lenovo\.openmausbot\workspaces\495c1746-2c74-4240-ba6c-ef5920801eaf\scripts\render_gate.py`

---

## 1. Non-Negotiable Rules

1. **No Frame-by-Frame Video Ingestion:**
   - Never ingest, review, or QA source videos or renders by manually inspecting frames one by one. Use `storyboard_contact_sheet.py ingest` to sample and compile a resized timestamped grid. Automated timestamp/cut detection may run without human frame-by-frame review.
   - Reference-video research, creator-style breakdowns (`rea-video` / `deconstruct_creator_style.py`), and post-render QA must present visual evidence as contact-sheet grids.
2. **Mandatory Pre-Execution Approval Gate:**
   - Before any full animation is built or run, compositing, video editing/cutting, full video render, or video export, prepare the complete visual storyboard from static plan/keyframe artwork. Do not build or run the full animation to make the storyboard.
   - Produce both 16:9 landscape and 9:16 portrait contact-sheet sets, review the complete grids for every planned beat/shot, and hand both sets to Ankit (and downstream recipients) in the contact-sheet grid format.
   - **Stop all animation, compositing, editing, and rendering work** until Ankit has reviewed the complete grids and explicitly confirmed them. A partial sheet, a verbal assumption, a generated still by itself, or a command-line flag is not confirmation.
   - If a confirmed storyboard changes, regenerate and deliver both complete aspect-ratio sets and wait for explicit confirmation of the revised version before resuming.
3. **Dual-Aspect Contact Sheet Standard (match `sa1.jpg`):**
   - Each aspect ratio is its own resized contact-sheet set. Use edge-to-edge `N×M` tiles (`0px` outer margin, `0px` tile gap); black fill is allowed only for unused trailing grid cells.
   - Every tile has a crisp, legible yellow `M:SS` timestamp at top-left on a subtle dark backing, matching `sa1.jpg`. Keep UI and on-screen text readable at thumbnail size; use token-efficient resized tiles and split long sequences into sequential sheets instead of shrinking text.
   - Preserve every source still's aspect ratio when fitting each target tile. Never crop or stretch; letterbox/pillarbox with black only as needed.
   - **Landscape (`16:9`):** `320 × 180` px tiles, `6 columns × up to 6 rows` (max `36` tiles/sheet → `1920 × 1080` px). Multi-page `_sheet_01.jpg`, `_sheet_02.jpg` if > 36 beats.
   - **Portrait (`9:16`):** `216 × 384` px tiles, `6 columns × up to 4 rows` (max `24` tiles/sheet → `1296 × 1536` px). Multi-page `_sheet_01.jpg`, `_sheet_02.jpg` if > 24 beats.

---

## 2. Standard Execution Workflow

### Phase A: Reference & Footage Ingestion (`ingest`)
```bash
# Build both 16:9 and 9:16 token-efficient contact-sheet sets; source images are never cropped or stretched
python "C:\Users\Lenovo\.openmausbot\workspaces\495c1746-2c74-4240-ba6c-ef5920801eaf\scripts\storyboard_contact_sheet.py" ingest ^
  --video "<path_to_reference_video>" ^
  --out "<output_dir>\reference_contact_sheet.jpg"
```
- Optional flag: `--interval 6.0` (fixed seconds per tile like `sa1.jpg`). The helper always writes both aspect ratios and labels every tile `M:SS`.

### Phase B: Pre-Execution Storyboard Gate (`storyboard`)
Create the beat plan and static keyframe artwork before implementation. Compile it from a static stills directory and manifest (do not render an animation or composition to create these stills):
```bash
python "C:\Users\Lenovo\.openmausbot\workspaces\495c1746-2c74-4240-ba6c-ef5920801eaf\scripts\storyboard_contact_sheet.py" storyboard ^
  --frames-dir "<stills_dir>" ^
  --manifest "<storyboard_beats.json>" ^
  --out "<output_dir>\storyboard_contact_sheet.jpg"
```
Where `storyboard_beats.json` is an array of `{"file": "beat_01.png", "t": 0.0, "label": "S01"}`. The helper produces landscape and portrait grids from the same complete beat list.

### Phase C: Owner Confirmation Gate & Gated Full Render
1. `@Orchestrator` verifies both complete storyboard contact-sheet sets against the review gate:
   - Typography hierarchy & tracking
   - 60/30/10 OLED contrast (`>14.5:1`)
   - Safe-zone clearance (TikTok/Reels/Shorts overlays for `9:16`; clean margins for `16:9`)
   - `-150ms` optical punch-in lead alignment
2. Present every page in both aspect-ratio sets to Ankit as contact-sheet grids.
3. Record `gate_status: CONFIRMED_BY_ANKIT` in the storyboard manifest only after Ankit explicitly confirms the complete sets. The render guard also requires the explicit confirmation flag; the flag alone never changes an awaiting manifest into an approved one.
4. Before starting any animation, compositing, edit, or render, run the approval preflight. It verifies both sheet sets, the target project, the confirmation status, and that the approved images have not changed:
```bash
python "C:\Users\Lenovo\.openmausbot\workspaces\495c1746-2c74-4240-ba6c-ef5920801eaf\scripts\render_gate.py" check-approved ^
  --project "<project_dir>" ^
  --composition "<CompositionId>" ^
  --storyboard-json "<output_dir>\storyboard_contact_sheet.json" ^
  --confirmed-by-ankit
```
   Omit `--composition` for HyperFrames. A failed or skipped preflight means stop. **Only after the preflight passes** begin full animation, compositing/editing, or production rendering through the guarded workflow. Post-render QA remains contact-sheet-only and emits both aspect ratios:
```bash
# Remotion gated render
python "C:\Users\Lenovo\.openmausbot\workspaces\495c1746-2c74-4240-ba6c-ef5920801eaf\scripts\render_gate.py" render-remotion ^
  --project "<remotion_dir>" ^
  --composition "<CompositionId>" ^
  --storyboard-json "<output_dir>\storyboard_contact_sheet.json" ^
  --confirmed-by-ankit ^
  --out "<output_dir>\final.mp4"

# HyperFrames gated render
python "C:\Users\Lenovo\.openmausbot\workspaces\495c1746-2c74-4240-ba6c-ef5920801eaf\scripts\render_gate.py" render-hyperframes ^
  --project "<hyperframes_dir>" ^
  --storyboard-json "<output_dir>\storyboard_contact_sheet.json" ^
  --confirmed-by-ankit ^
  --format mp4 ^
  --out "<output_dir>\final.mp4"
```
After recording Ankit's explicit confirmation in the manifest, pass `--confirmed-by-ankit` on the corresponding `render-remotion` or `render-hyperframes` command. Never set that manifest status or pass the flag without the explicit review and approval.

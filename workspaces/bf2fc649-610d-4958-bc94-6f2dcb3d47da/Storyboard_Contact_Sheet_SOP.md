# Cyclops Kinetic Code & Animation — Contact-Sheet Ingestion & Pre-Execution Storyboard Gate SOP

**Department:** Kinetic Code & Animation (`@Orchestrator`, `@Hyperframe`, `@Aura`)  
**Mandate Origin:** Ankit Sengupta Standing Directive (2026-11-27)  
**Visual Reference Standard:** `C:\AI Video Editor\Refferences\sa1.jpg` (inspected: flush edge-to-edge grid with top-left timestamps)  
**Local Workspace Tools:**
- `C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\storyboard_contact_sheet.py` (canonical copy from `@Orchestrator`)
- `C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\capture_gsap_storyboard.mjs` (Aura HTML/GSAP & HyperFrames beat-still capture)

---

## 1. Non-Negotiable Rules

1. **ZERO Frame-by-Frame Video Ingestion:**
   - Never extract, read, or inspect reference videos or full renders frame-by-frame.
   - All visual references, creator style breakdowns (`rea-video` / `deconstruct_creator_style`), and post-render checks MUST first be sampled at representative timestamps and converted into resized, edge-to-edge timestamped contact-sheet grids via `storyboard_contact_sheet.py ingest`. Inspect the grid only, never individual frames or frame sequences.
2. **Mandatory Pre-Execution Storyboard Gate (Before ANY Full Render):**
   - Before any full animation, compositing, video rendering, or editing, create complete storyboard keyframe stills for both native formats (`16:9` and `9:16`) and compile them into complete contact-sheet grids with `storyboard_contact_sheet.py storyboard` (e.g. `npx remotion still` or `capture_gsap_storyboard.mjs` at each beat timestamp). The gate applies to motion graphics and any other video workflow handled or passed downstream by this department.
   - Every visual plan handed to Ankit or any downstream teammate MUST be the complete contact-sheet grid set for both aspects, including all numbered pages; loose stills, text lists, or one-aspect sheets alone do not satisfy the handoff.
   - Deliver the complete set to Ankit and **STOP until he reviews it and explicitly confirms**. Confirmation must precede full animation, compositing, rendering, or editing.
3. **Dual-Aspect Contact Sheet Standards (Exact `sa1.jpg` Format):**
   - Edge-to-edge tiles (`0px` outer margin, `0px` tile gap, `#000000` fill only on trailing empty slots).
   - Crisp, legible top-left `M:SS` timestamp on every tile (high-contrast yellow text with a dark backing/edge, matching `sa1.jpg`; use `M:SS.d` for sub-second beats).
   - Preserve each keyframe's native aspect ratio. Fit with contain/letterbox or pillarbox inside the tile; never crop or stretch to simulate the alternate layout. Tiles touch edge-to-edge, with no gaps or outer margin.
   - Token-efficient resized presets:
     - **Landscape (`16:9`):** `320 x 180` px tiles, `6 columns x up to 6 rows` (max `36` tiles/sheet -> `1920 x 1080` px). Multi-page `_sheet_01.jpg`, `_sheet_02.jpg` if > 36 beats.
     - **Portrait (`9:16`):** `216 x 384` px tiles, `6 columns x up to 4 rows` (max `24` tiles/sheet -> `1296 x 1536` px). Multi-page `_sheet_01.jpg`, `_sheet_02.jpg` if > 24 beats.

---

## 2. Standard Execution Workflow

### Phase A: Reference & Footage Ingestion (`ingest`)
```bash
# Build both token-efficient aspect-ratio contact sheets from representative samples
python "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\storyboard_contact_sheet.py" ingest ^
  --video "<path_to_reference_video>" ^
  --out "<output_dir>\reference_contact_sheet.jpg" --aspect both
```
- Optional flags: `--interval 6.0` (fixed seconds per tile like `sa1.jpg`), `--count 24`, `--aspect 16:9|9:16|auto|both`, `--subsecond`. For video ingestion, `both` emits two tile-format sheets from the same representative samples.

### Phase B: Pre-Execution Storyboard Gate (`storyboard`)
**Option 1 — Direct from Remotion Project (`npx remotion still`, zero full-video render):**
```bash
python "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\storyboard_contact_sheet.py" storyboard ^
  --remotion-project "<remotion_dir>" ^
  --composition "<CompositionId>" ^
  --beats "0,1.5,3.0,4.5,6.0,7.5,9.0,10.5,12.0" ^
  --fps 60 ^
  --out "<output_dir>\storyboard_16x9.jpg" --aspect 16:9
```
**Option 2 — From Pre-Rendered Keyframe Stills Directory + Manifest:**
```bash
python "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\storyboard_contact_sheet.py" storyboard ^
  --frames-dir "<stills_dir>" ^
  --manifest "<storyboard_beats.json>" ^
  --out "<output_dir>\storyboard_16x9.jpg" --aspect 16:9
```
Where `storyboard_beats.json` is an array of `{"file": "beat_01.png", "t": 0.0, "label": "S01"}`.

Capture the portrait layout separately and pack its native still directory/manifest with `--aspect 9:16` to `storyboard_9x16.jpg`. The Remotion option likewise must be run for each native composition. `--aspect both` only repacks the same stills into two tile shapes; it does not create an alternate layout.

**Option 3 — Direct from HTML/GSAP or HyperFrames Composition (Zero Full-Video Render):**
```bash
node "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\capture_gsap_storyboard.mjs" ^
  --html "<comp_dir>\index.html" ^
  --beats "0,0.5,1.0,1.5,2.0,2.5,3.0" ^
  --aspect auto ^
  --out "<output_dir>\storyboard_16x9.jpg"
```

For Option 3, run again against the native portrait composition and save `storyboard_9x16.jpg`. Do not reuse one aspect's stills as the other aspect's storyboard.

### Phase C: Owner Confirmation Gate & Full Render
1. `@Aura` / `@Orchestrator` verifies the storyboard contact sheet(s) against the Senior Verification Gate:
   - Typography hierarchy & tracking
   - 60/30/10 OLED contrast (`>14.5:1`)
   - Safe-zone clearance (TikTok/Reels/Shorts overlays for `9:16`; clean margins for `16:9`)
   - `-150ms` optical punch-in lead alignment
2. Present the complete `16:9` and `9:16` storyboard contact-sheet grids, including every page, to Ankit. This grid set is the only visual-storyboard handoff to Ankit or downstream teammates.
3. **Only after Ankit reviews the complete set and explicitly confirms**, authorize any full animation, compositing, editing, `npx remotion render`, `hyperframes render`, or MP4/ProRes production export.

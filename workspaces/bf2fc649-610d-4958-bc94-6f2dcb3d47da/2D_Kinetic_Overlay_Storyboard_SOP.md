# Aura 2D Kinetic Typography, Subtitle & Overlay Storyboard SOP

**Owner:** `@Aura` (Motion Graphics & 2D Kinetic Specialist)  
**Department:** Kinetic Code & Animation (`@Orchestrator`, `@Hyperframe`, `@Aura`)  
**Mandate:** Ankit Sengupta Standing Directive (2026-11-27)  
**Visual Standard:** `C:\AI Video Editor\Refferences\sa1.jpg` (reference inspected; use its flush edge-to-edge grid and timestamp placement)  
**Core SOP:** `C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\Storyboard_Contact_Sheet_SOP.md`

---

## 1. Non-Negotiable Ingestion Rule (ZERO Frame-by-Frame)

- **Strictly prohibit frame-by-frame visual ingestion.** Never extract or inspect raw frame sequences from reference reels, talking-head source footage, or rendered outputs.
- Before analyzing any reference video, creator edit (`rea-video`), or post-render verification clip, sample only representative timestamps and compile them into a resized timestamped contact-sheet grid; inspect the grid only:
  ```bash
  python "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\storyboard_contact_sheet.py" ingest ^
    --video "<path_to_video>" ^
    --out "<output_dir>\reference_contact_sheet.jpg" --aspect both
  ```
- `--aspect both` creates both `16:9` and `9:16` sheets from the same sampled stills. Preserve each still's source aspect ratio with contain/letterbox fitting; never crop or stretch.

---

## 2. Mandatory Pre-Execution Storyboard Contact-Sheet Gate (16:9 & 9:16)

Before running ANY full-length 2D kinetic overlay, animated subtitle, 2D illustration, or HyperFrames/Remotion/Manim production render (`hyperframes render`, `npx remotion render`, `manim -qh`, After Effects render):

1. Prepare a complete storyboard for both native layouts and capture **only keyframe/beat stills** (never a full render). Do not crop or stretch one layout to fake the other.
2. Pack all beat stills into edge-to-edge (`0px` outer margin, `0px` tile gap) N×M timestamped contact-sheet grids matching `sa1.jpg`. Each tile gets a crisp, legible top-left `M:SS` timestamp:
   - **Landscape (`16:9`):** `320 x 180` px tiles, `6 cols x up to 6 rows` (max `36` tiles/sheet = `1920 x 1080` px; multi-page `_sheet_01.jpg`, `_sheet_02.jpg` if > 36 beats).
   - **Portrait (`9:16`):** `216 x 384` px tiles, `6 cols x up to 4 rows` (max `24` tiles/sheet = `1296 x 1536` px; multi-page `_sheet_01.jpg`, `_sheet_02.jpg` if > 24 beats).
   - **Timestamps:** Crisp top-left `M:SS` in high-contrast yellow with a dark backing/edge (`M:SS.d` for sub-second beats). Preserve still aspect ratios without crop/stretch; letterbox or pillarbox within a tile as needed.
3. **HARD STOP:** The complete storyboard handoff to Ankit or any downstream teammate is the contact-sheet grid set for both formats (`*_16x9.jpg` and `*_9x16.jpg`, including all numbered pages). Deliver it to Ankit and wait for his review of the complete set and explicit confirmation. Do not begin full animation, compositing, video rendering, or editing before that confirmation. Pre-approval visual work is limited to keyframe still capture and contact-sheet assembly.

---

## 3. HTML / GSAP & HyperFrames Storyboard Keyframe Capture Workflow

Use `scripts/capture_gsap_storyboard.mjs` to scrub any HTML/GSAP or HyperFrames composition directly via headless Chromium/Edge DevTools Protocol at exact beat timestamps—with zero full-video render:

```bash
node "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\capture_gsap_storyboard.mjs" ^
  --html "<path_to_composition\index.html>" ^
  --beats "0,0.4,0.8,1.2,1.6,2.0,2.4,2.8" ^
  --aspect auto ^
  --out "<output_dir>\storyboard_<native_aspect>.jpg"
```

Run the capture once per native composition: save the landscape grid as `storyboard_16x9.jpg`, then capture the portrait composition and save `storyboard_9x16.jpg`.

### Authoring Requirements for Scrubbable HTML/GSAP Beats
- Declare composition dimensions in the root element (`data-width="1080" data-height="1920"` for `9:16`, or `data-width="1920" data-height="1080"` for `16:9`) and `data-fps="60"`.
- Build animations on a deterministic GSAP timeline (`window.tl = gsap.timeline({ paused: true })` or `gsap.globalTimeline`) or expose `window.__hfSeek(tSeconds)` / `window.__seek(tSeconds)`.
- Avoid non-deterministic `Math.random()` or `Date.now()` in beat layouts.
- For custom beat labels (e.g. `S01`, `S02`, `HOOK`, `KPI`), pass a JSON beats file (`[{"t": 0.0, "label": "S01"}, {"t": 0.65, "label": "S02"}]`) to `--beats`.
- Capture each native composition separately: run once for the `16:9` project/layout with a `*_16x9.jpg` output, then once for the `9:16` project/layout with a `*_9x16.jpg` output. `--aspect both` repacks the same stills into two tile shapes; it is for source-video ingestion and does not create the alternate storyboard layout.

### Manual / Custom Stills Packing (`storyboard_contact_sheet.py storyboard`)
If stills come from Remotion (`npx remotion still`), Manim (`manim -s`), After Effects keyframe exports, or a custom headless capture:
```bash
python "C:\Users\Lenovo\.openmausbot\workspaces\bf2fc649-610d-4958-bc94-6f2dcb3d47da\scripts\storyboard_contact_sheet.py" storyboard ^
  --frames-dir "<stills_dir>" ^
  --manifest "<storyboard_beats.json>" ^
  --out "<output_dir>\storyboard_9x16.jpg" --aspect 9:16
```
Where `storyboard_beats.json` is an array of `{"file": "beat_01.png", "t": 0.0, "label": "S01"}`.

Run the manual packing command again using the native `16:9` still directory/manifest, `--aspect 16:9`, and a `*_16x9.jpg` output. `--aspect both` is not a substitute for native-layout beat stills.

Run the manual packing command separately for the native `16:9` still set with `--aspect 16:9` and output `storyboard_16x9.jpg`. For every Ankit/downstream handoff, include both complete native-layout grid sets and all numbered continuation sheets. A single-aspect sheet, loose stills, or written shot list alone is not the visual storyboard deliverable. `--aspect both` is for ingestion and does not create a second native storyboard layout.

---

## 4. 2D Kinetic Typography, Subtitle & Overlay Gate Checklist

Inspect every tile on the generated contact sheet before presenting to Ankit:
1. **Aspect & Tile Integrity:** `16:9` renders as `320x180` tiles (`6xN`, max `1920x1080`); `9:16` renders as `216x384` tiles (`6xN`, max `1296x1536`), zero outer margin, zero inner gap, legible top-left timestamps.
2. **Typography & Contrast:** Clean sans/serif hierarchy (`SF Pro` / `Montserrat` / `Gotham` / `Inter`), 60/30/10 OLED contrast (`>= 14.5:1`), zero clipped glyphs or overlapping subtitle lines.
3. **Motion Doctrine:** Calm `outCubic` / `power4.out` entrances (`13-14f` / `12-18f`), overshoot `<= 4%`, `-150ms` optical punch-in lead alignment.
4. **Safe Zones:**
   - **Portrait `9:16`:** Content inside `x: 5.5%–95.1%`, `y: 11.6%–79.6%`; right action column clear (`x <= 81.9%` / `<= 877px` below `y 44.1%`).
   - **Landscape `16:9`:** Action-safe `5%` / title-safe `10%` margins clear of lower-third overlays.

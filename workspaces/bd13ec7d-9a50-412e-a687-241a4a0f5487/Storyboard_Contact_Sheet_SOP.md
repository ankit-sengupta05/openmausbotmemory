# Kinetic Code & Animation Contact-Sheet SOP

**Applies to:** Orchestrator, Hyperframe, Aura, and all downstream production handoffs  
**Visual standard:** `C:\AI Video Editor\Refferences\sa1.jpg`  
**Generator:** `C:\Users\Lenovo\.openmausbot\workspaces\bd13ec7d-9a50-412e-a687-241a4a0f5487\scripts\storyboard_contact_sheet.py`

## Mandatory rules

1. **Never inspect video frame by frame.** Ingest reference footage, creator examples, and rendered video only through resized, timestamped grid contact sheets. Do not open a sequence of individual extracted frames as a substitute.
2. **Match `sa1.jpg`.** Pack tiles edge-to-edge in an N×M grid with no outer margin or gaps. Put a crisp, legible yellow `M:SS` timestamp at the top-left of every tile, backed subtly for legibility. Keep the sheet resized for token efficiency while preserving visible UI and text. Do not crop or stretch source images; preserve aspect ratio and letterbox with black when tile and source ratios differ.
3. **Support both delivery shapes.** Use landscape tiles at `320×180` (`16:9`, up to 6×6 per sheet) and portrait tiles at `216×384` (`9:16`, up to 6×4 per sheet). If both formats are needed, make and inspect both sheets; use `--aspect 16:9` and `--aspect 9:16` separately. Long inputs paginate without dropping timestamps.
4. **Every storyboard going to Ankit or downstream production is a timestamped contact-sheet grid.** Do not hand off only a beat list, individual stills, or an un-timestamped board.
5. **Storyboard confirmation is a hard production gate.** Do not begin full animation, compositing, video rendering, or editing until Ankit has reviewed the complete storyboard contact sheet and explicitly confirmed it. Static keyframes used to create the board are allowed; a full animated preview/render is not. Record the approval before production starts.

## Workflow

### A. Reference or footage ingestion

For the source-native aspect:

```powershell
python "C:\Users\Lenovo\.openmausbot\workspaces\bd13ec7d-9a50-412e-a687-241a4a0f5487\scripts\storyboard_contact_sheet.py" ingest --video "<source.mp4>" --aspect auto --interval 6 --out "<out>\reference_native.jpg"
```

When both downstream shapes are needed, run the same input once per shape:

```powershell
python "C:\Users\Lenovo\.openmausbot\workspaces\bd13ec7d-9a50-412e-a687-241a4a0f5487\scripts\storyboard_contact_sheet.py" ingest --video "<source.mp4>" --aspect 16:9 --interval 6 --out "<out>\reference_16x9.jpg"
python "C:\Users\Lenovo\.openmausbot\workspaces\bd13ec7d-9a50-412e-a687-241a4a0f5487\scripts\storyboard_contact_sheet.py" ingest --video "<source.mp4>" --aspect 9:16 --interval 6 --out "<out>\reference_9x16.jpg"
```

The generator samples selected timestamps, preserves source proportions, and pads rather than crops or stretches.

### B. Storyboard creation

Create a static keyframe for every planned beat, then pack those stills. A Remotion `still` capture is allowed for board creation; never render the full composition to create its storyboard.

```powershell
python "C:\Users\Lenovo\.openmausbot\workspaces\bd13ec7d-9a50-412e-a687-241a4a0f5487\scripts\storyboard_contact_sheet.py" storyboard --remotion-project "<project>" --composition "<CompositionId>" --beats "0,1.5,3,4.5,6" --fps 60 --aspect 9:16 --out "<out>\storyboard_9x16.jpg"
```

For Hyperframe/Aura stills, use `--frames-dir` and a manifest of `{ "file": "beat_01.png", "t": 0.0, "label": "S01" }`. Build a separate board for each required aspect.

### C. Review, confirmation, and production

1. Orchestrator checks the complete sheets for legible copy/UI, framing, safe zones, typography, color/contrast, and beat timing.
2. Present the timestamped grid contact sheet(s) to Ankit. Keep the board and approval record with the project.
3. Stop at the gate. Only after Ankit explicitly confirms may Hyperframe/Aura start full animation or rendering, and may Compositor or another editor start compositing or editing.
4. Any substantive storyboard change returns to review and requires confirmation before the changed production work begins.
5. Downstream handoffs include the approved contact-sheet grid and its aspect/timestamp manifest.

## Verification checklist

- [ ] No frame-by-frame video inspection was used.
- [ ] Every tile is edge-to-edge, proportion-preserving, and uncropped/unstretched.
- [ ] Each tile has a legible yellow top-left `M:SS` timestamp.
- [ ] Required 16:9 and/or 9:16 grids exist and are readable at the chosen size.
- [ ] The complete storyboard sheet was reviewed and explicitly approved by Ankit.
- [ ] Animation, compositing, rendering, and editing began only after that approval.

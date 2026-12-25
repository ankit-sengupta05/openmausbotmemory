# Style Lab contact-sheet protocol audit

Date: 2026-12-04

## Scope checked

- Archetype shared workspace: C:\Users\Lenovo\.openmausbot\workspaces\ca108bda-1dae-448f-b670-546f8ebc63de
- Current task workspace: C:\Users\Lenovo\.openmausbot\task-workspaces\ca108bda-1dae-448f-b670-546f8ebc63de\3796276e-fc14-4cc1-91df-e521942abb3d
- The only Archetype-owned Style Lab SOP found was skills\creator-style-decompiler\SKILL.md. No additional Style Lab-owned scripts, templates, workflows, or work log were present in these folders, so this audit note is alongside the SOP.
- Reference image C:\AI Video Editor\Refferences\sa1.jpg exists and was visually checked. It shows an edge-to-edge 6x6 grid, with yellow M:SS labels at the top-left of each tile.

## Changed

- C:\Users\Lenovo\.openmausbot\workspaces\ca108bda-1dae-448f-b670-546f8ebc63de\skills\creator-style-decompiler\SKILL.md
  - Replaced the short contact-sheet section with five explicit gates: no frame-by-frame visual ingestion; resized N x M edge-to-edge sheets with per-tile M:SS labels and readable UI; native 16:9/9:16 aspect preservation without crop/stretch; all storyboards and visual plans delivered as grids; and Ankit's explicit review before full animation, compositing, rendering, or editing.
  - Updated the first standardized deliverable to state the aspect/readability and storyboard-review requirements.
- Follow-up correction (2026-12-04): the storyboard CLI example now explicitly uses --aspect 16:9 for landscape; use --aspect 9:16 for portrait. This avoids auto mode, which requires an aspect field in the input JSON.

## Verification and limitations

- Read the edited SOP back after writing and checked each of the five required rules against its text.
- My checks: I read the edited SOP back and checked its five gates and explicit 16:9/9:16 storyboard flags. I did not inspect Spectra's workspace or independently run the engine.
- Spectra's verification, reported 2026-12-04: Spectra confirmed the engine path in its shared workspace and checked the storyboard command behavior for landscape and portrait.
- No animation, compositing, rendering, or editing was started as part of this SOP audit.
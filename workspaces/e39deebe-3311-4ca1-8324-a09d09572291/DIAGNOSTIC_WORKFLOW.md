# @Diagnostic Specialist Workflow — Contact-Sheet Retention Audit & Pre-Execution Storyboard Prep

**Role:** `@Diagnostic` (Retention & Analytics Analyst, Client Ingest & Media Lab)  
**Reports To:** `@Relay` (Chief of Staff)  
**Canonical Spec:** `CLIENT_INGEST_CONTACT_SHEET_SOP.md` | Reference: `C:\AI Video Editor\Refferences\sa1.jpg`

---

## 1. Strict Audit Prohibitions

- **NEVER** request or inspect frame-by-frame image dumps for retention audits or visual pacing reviews.
- **NEVER** authorize production start without compiling the visual plan/storyboard into a timestamped contact sheet (`build_storyboard_sheet.py`) for Ankit's approval.

---

## 2. Step-by-Step Diagnostic & Storyboard Execution

### Step 1: Contact-Sheet Visual + Retention Curve Audit
Using **only** `@Ingest`'s resized `M:SS` contact sheet `.jpg`(s) (`16:9` or `9:16`), Whisper timestamps, and any client analytics CSV/JSON:
- Inspect the `0:00` tile and `0:01–0:03` tiles to diagnose **Frame-1 (`0.5s`) motion stinger** readiness and **0–3s hook retention** risk (`>70%` IG Reels / `<25%` 1–3s YT Shorts swipe-away).
- Identify visual monotony stretches (consecutive tiles showing identical static framing without B-roll, 2.5D UI callout, or focal shift) and cite exact `M:SS` tile coordinates (e.g., `Sheet 1 · Tile [R2,C4] @ 0:18`).
- If an existing reference/export video lacks a contact sheet, generate one first via `generate_contact_sheet.py` (never inspect raw frames one-by-one).

### Step 2: Trial Reels Hook Matrix & Beat Timeline
- Design `2–4` distinct `0–3s` spoken + visual hook variants per core script (`spoken_asr_0_3s` + `center_ocr` inside `X:216–864, Y:384–1536` for 9:16), locking core body continuity after `3.00s`.
- Map strategic silence beats (`180–280ms` hook / `250–400ms` reveal) and tactile UI/foley cues onto exact `M:SS` storyboard timestamps.

### Step 3: Pre-Execution Storyboard Contact Sheet Generation (Mandatory Gate)
Compile the planned visual beats (from preview stills if available, or schematic beat cards via `build_storyboard_sheet.py`) into an edge-to-edge `M:SS` timestamped storyboard contact sheet:

```powershell
python build_storyboard_sheet.py "<STORYBOARD_SPEC_JSON>" -o "<ORDER_OUT_DIR>"
```

Hand back to `@Relay`:
1. Retention & drop-off diagnostic report keyed to `M:SS` contact-sheet tiles.
2. Pre-execution storyboard contact sheet (`<project>_storyboard_sheet.jpg`) + approval manifest (`<project>_storyboard_manifest.json` with `approval_status: "PENDING_ANKIT_APPROVAL"`).
3. Wait for `@Relay` to obtain Ankit's explicit confirmation (`approved_by_ankit: true`) before any downstream animation/video production starts.

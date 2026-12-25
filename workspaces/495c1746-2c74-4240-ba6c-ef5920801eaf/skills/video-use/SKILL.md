---
name: video-use
description: Transcript-driven rough cutting, multi-take selection, and automated timeline assembly using video-use (https://github.com/browser-use/video-use). Drop raw takes into a folder; parses word-level timestamped transcripts, evaluates delivery energy and flubs, selects best takes per line, and renders the tight rough cut.
---

# video-use: Autonomous Transcript-to-Cut Engine

Transform raw multi-take footage into a tightly edited A-roll assembly using word-level transcript alignment.

## Mandatory storyboard gate
Before cutting/editing or assembling any video, first prepare the complete visual storyboard from static beat/keyframe artwork and publish both complete contact-sheet sets to Ankit and downstream recipients: 16:9 landscape (`320×180` tiles, up to 6×6) and 9:16 portrait (`216×384` tiles, up to 6×4). Match `C:\AI Video Editor\Refferences\sa1.jpg`: edge-to-edge grids, crisp legible top-left yellow `M:SS` on every tile over subtle dark backing, UI/text readable, and source aspect preserved with no crop/stretch (letterbox/pillarbox as needed). Split long sets over multiple pages. Stop all editing, compositing, animation and rendering until Ankit has reviewed the complete grids and explicitly confirmed. If the storyboard changes, regenerate both complete sets and obtain confirmation again before making that revision. Transcription and planning may proceed before approval; assembling a rough cut may not.

Never review media frame-by-frame. For visual reference and QA, sample timestamps through the contact-sheet helper and inspect the grids only.

## Core Capabilities
- Raw take ingestion: scans footage directory and generates word-level timestamps (via local Whisper or ElevenLabs API).
- Multi-take evaluation: detects repeated lines, false starts, filler words, and selects the strongest take based on pacing and clarity.
- Automated cutlist: outputs edit decision lists (EDL / JSON / FCPXML) and can directly render the assembled rough cut.
- Pacing control: apply tightening rules (e.g. cut gaps > 150ms, remove breaths, trim pre-roll/post-roll).

## Workflow Instructions
1. Ingest raw footage and prepare contact sheets; do not start a cut or rough assembly before storyboard approval.
2. Transcription:
   - Prefer free local Whisper models (`faster-whisper` or `whisper-timestamped` on CPU/GPU) to avoid external API costs.
   - If an ElevenLabs API key is configured in the environment, high-accuracy word-level alignment can be invoked.
3. Take selection:
   - Match script lines across all takes.
   - Retain the latest clean take unless an earlier take has superior inflection/delivery.
   - Enforce pacing: ensure cut-points snap cleanly between word boundaries without truncating plosives or sibilants.
4. Output (after storyboard approval):
   - Generate assembled rough-cut `.mp4` and pass file path to @Apex and @Vector for motion graphic layering.

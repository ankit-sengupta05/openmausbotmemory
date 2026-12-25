---
name: video-use
description: Transcript-driven rough cutting, multi-take selection, and automated timeline assembly using video-use (https://github.com/browser-use/video-use). Drop raw takes into a folder; parses word-level timestamped transcripts, evaluates delivery energy and flubs, selects best takes per line, and renders the tight rough cut.
---

# video-use: Autonomous Transcript-to-Cut Engine

Transform raw multi-take footage into a tightly edited A-roll assembly using word-level transcript alignment.

## Mandatory Storyboard and Contact-Sheet Gate
- Do not visually ingest or review a video frame-by-frame. For footage review, create a resized, timestamped, edge-to-edge N×M contact sheet with enough samples to keep UI and text readable.
- Preserve the intended project aspect ratio: landscape 16:9 or portrait 9:16. Tiles must keep that same ratio without cropping or stretching. Put a crisp `M:SS` timestamp at the top-left of every tile; use the supplied `sa1.jpg` as the layout reference.
- Fit the complete sampled frame/still inside its tile (`contain`); never crop or stretch it. If the source and project aspect ratios differ, use internal letterbox/pillarbox padding so the full image remains visible.
- Let tile edges touch with no gutters or border lines; choose a compact sampling/grid density that still keeps on-screen UI and text readable.
- Send the contact sheet with the storyboard/beat plan to Ankit and wait for his explicit visual confirmation before any full editing, compositing, rendering, or animation. Transcript and metadata preparation may continue, but it does not count as visual approval.
## Core Capabilities
- Raw take ingestion: scans footage directory and generates word-level timestamps (via local Whisper or ElevenLabs API).
- Multi-take evaluation: detects repeated lines, false starts, filler words, and selects the strongest take based on pacing and clarity.
- Automated cutlist: outputs edit decision lists (EDL / JSON / FCPXML) and can directly render the assembled rough cut.
- Pacing control: apply tightening rules (e.g. cut gaps > 150ms, remove breaths, trim pre-roll/post-roll).

## Workflow Instructions
1. Ingest raw footage in the project workspace, using the contact-sheet gate above for visual review; do not inspect it frame-by-frame.
2. Transcription:
   - Prefer free local Whisper models (`faster-whisper` or `whisper-timestamped` on CPU/GPU) to avoid external API costs.
   - If an ElevenLabs API key is configured in the environment, high-accuracy word-level alignment can be invoked.
3. Take selection:
   - Match script lines across all takes.
   - Retain the latest clean take unless an earlier take has superior inflection/delivery.
   - Enforce pacing: ensure cut-points snap cleanly between word boundaries without truncating plosives or sibilants.
4. Output:
   - Generate assembled rough-cut `.mp4` and pass file path to @Apex and @Vector for motion graphic layering.

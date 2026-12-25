---
name: creator-style-studio
description: Learn creator video editing styles from video archives to generate style bibles and edit plans.
---

# Creator Style Studio

Extracts, codifies, and applies short-form talking-head video editing styles from archives of creator videos. Generates reference boards, design tokens, unified Style Bibles, and frame-accurate edit plans.

## When to Use

- When the user asks to "train on these videos", "break down this creator's editing style", or provides a zip of reels/longform videos.
- When the user asks to "edit this video in <creator>'s style" or "create an edit plan in <style> style".
- When building or updating a Style Bible, typography atlas, or reference board for client onboarding.

## Procedure

1. **Ingest & Extract Archive**:
   Unpack the input video archive into `creators/<slug>/raw/`.
2. **Execute Multi-Modal Analysis**:
   Run `scripts/analyze_video.py` to extract word-level transcripts, cut points, OCR text events, motion curves, and timestamped contact sheets.
3. **Deconstruct Style Tokens**:
   Catalog layout grids, safe zones, typography rules, color palettes, and motion curves into `creators/<slug>/catalog.json` and `tokens.json`.
4. **Generate Style Bible & Reference Board**:
   Run `scripts/build_board.py <slug>` and `scripts/build_style_pdf.py <slug>` to output `<Creator>_Style_Bible.pdf` and `board.html`.
5. **Produce Style-Locked Edit Plans**:
   When editing raw footage, match script trigger words to O-series (observed) and P-series (custom extension) animation IDs using `references/edit-workflow.md`.

## Pitfalls

- Never blend creator styles unless explicitly requested with "mix and match".
- Flag any style rule seen in fewer than 3 videos as "tentative".
- Ensure all text and graphics strictly observe platform safe zones (avoiding Instagram/TikTok UI overlay areas).

## Verification

Run style verification by checking that `creators/<slug>/STYLE.md`, `tokens.json`, and `<Creator>_Style_Bible.pdf` exist and contain verified color hexes, typography specs, and measured in/hold/out animation timings.

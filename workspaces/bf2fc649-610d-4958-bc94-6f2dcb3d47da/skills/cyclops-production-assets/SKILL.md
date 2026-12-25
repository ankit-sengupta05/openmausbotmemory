---
name: cyclops-production-assets
description: Token-minimal asset index, spot-on playback/transient timestamps, NTFS timestamps, and lookup CLI for all 2,232 production files across 110 folders in C:\Users\Lenovo\Documents\Projects\Assets. Use before hunting or generating overlays, SFX, music beds, fonts, LUTs, 3D GLBs, emojis, textures, or presets in Remotion, After Effects, Premiere Pro, or Joseph Eid v5 workflows.
---

# Cyclops Production Assets (`Projects\Assets` — 2,232 Files, 110 Folders)

**Source Root:** `C:\Users\Lenovo\Documents\Projects\Assets` (verified `2,232/2,232` live files, `0` probe errors).  
**Token Rule:** **Never load all 2,232 rows or the raw 2.3 MB JSON.** First run `lookup_assets.py` (~150 tokens/query), or read ONLY the single `references/<category>.md` table needed for the current edit beat.

**Storyboard Gate for Motion/Video:** When these assets support a motion/video task, make the only visual-plan handoff to Ankit or downstream the complete native `16:9` and `9:16` contact-sheet storyboard grids (edge-to-edge, timestamped `M:SS` at every tile's top-left, all pages included, no crop/stretch). Do not begin full animation, compositing, rendering, or editing until Ankit reviews that complete set and explicitly confirms. Never visually inspect a video frame-by-frame; inspect representative samples only through resized contact-sheet grids.

---

## 1. Zero-Token CLI Lookup (`scripts/lookup_assets.py`)

```bash
# Find short tactile clicks / whooshes with peak & hit timestamps:
python scripts/lookup_assets.py --cat sfx --q click --max-dur 2.0

# Find transparent RGBA overlays only (no Screen keying needed):
python scripts/lookup_assets.py --cat overlays --alpha --limit 25

# Curated picks that fit Joseph Eid Era C Premium Minimal:
python scripts/lookup_assets.py --joseph-picks --limit 30

# Search viral songs or LUTs or fonts or specific folders:
python scripts/lookup_assets.py --cat music --q "after dark"
python scripts/lookup_assets.py --folders --q nox
```

All queries automatically skip the 139 exact duplicate copies inside `Assets/Background/BG from nox` and `Assets/Nox Pack/more Textures/Sounds` (pass `--include-mirrors` to show them).

---

## 2. Category Map (Read Only What You Need)

| Category Table | Files | Reference File | What's Inside |
|---|---:|---|---|
| [Complete 110-Folder Tree](references/00-folder-map.md) | 2,232 | `references/00-folder-map.md` | Full folder-by-folder directory tree, counts & mirror alerts |
| [3D Objects & Models](references/01-3d-models.md) | 4 | `references/01-3d-models.md` | Spatial 3D `.glb` props for Remotion `<Canvas>` / Three.js / AE Element 3D |
| [Sound Effects (SFX)](references/02-sfx.md) | 401 | `references/02-sfx.md` | 401 tactile clicks, pops, whooshes, camera shutters, risers, multi-hit SFX packs & anime FX |
| [Music & Viral Audio Beds](references/03-music-viral-beds.md) | 99 | `references/03-music-viral-beds.md` | 99 trending viral instrumental & Phonk/ambient BGM tracks (`Most Viral 100 Songs`) |
| [Motion Graphics Overlays & Shapes](references/04-overlays-shapes.md) | 331 | `references/04-overlays-shapes.md` | 331 circles, arrows, checkmarks, HUD rings, shockwaves & hand gestures |
| [Animated Backgrounds & Textures](references/05-backgrounds-textures.md) | 436 | `references/05-backgrounds-textures.md` | 436 typography textures, paper backdrops, topography loops, bokeh & Nox VJ backgrounds |
| [Film Grain, Texture & Light Leaks](references/06-film-grain-light-leaks.md) | 39 | `references/06-film-grain-light-leaks.md` | 39 analog Super 8 sprockets, film dirt, lens flares & light leak whip transitions |
| [Green Screen & Stock Animations](references/07-green-screen-effects.md) | 8 | `references/07-green-screen-effects.md` | 8 chroma-key `#00FF00` / blue-screen subscribe outros, falling cash/coins & hand gestures |
| [Emojis & Reaction Graphics](references/08-emojis-reaction-graphics.md) | 459 | `references/08-emojis-reaction-graphics.md` | 459 iPhone/AI transparent PNG stickers & reaction GIFs across 6 emotions |
| [Typography & Fonts](references/09-fonts-typography.md) | 353 | `references/09-fonts-typography.md` | 353 `.otf`/`.ttf` families (SF Pro, Gotham, Montserrat, Helvetica Neue, Coolvetica, Alex Brush, Vivaldi, Nexa) |
| [Color Grading (LUTs)](references/10-luts-color-grades.md) | 22 | `references/10-luts-color-grades.md` | 22 `.cube` 3D LUTs (`Mega Cinematic LUT Pack`) for Lumetri/DaVinci/AE |
| [Icons & UI Elements](references/11-icons-ui.md) | 5 | `references/11-icons-ui.md` | 5 transparent `512x512` PNG UI icons (`eye`, `heart`, `motion-graphics`, `video`, `windows`) |
| [Presets & Expressions](references/12-presets-expressions.md) | 7 | `references/12-presets-expressions.md` | After Effects `.ffx` text presets, proximity expression PDF, `.txt` scripts & Alight Motion `.xml` |
| [Archives & Project Documentation](references/13-archives-docs.md) | 68 | `references/13-archives-docs.md` | 68 source `.zip`/`.rar` bundles, license/shortcut files, Google Drive `links.docx`, macOS fork cleanup targets |

---

## 3. Critical Spot-On Timestamp Discoveries (Multi-Hit Packs & Padded Files)

Do **not** drop these raw onto a timeline at `00:00` — slice at the probed burst timestamps:

| File | Total Dur | Why It Traps Blind Edits | Spot-On Probed Timestamps (`pk` = peak transient) |
|---|---|---|---|
| `sfx/ui mordern.m4a` | `01:04.435` | **First 12.41s is silence**, then `14` distinct UI tones | `12.41-12.48s(pk@12.42)`, `14.57-14.60s(pk@14.58)`, `16.72-16.80s`, `18.88-18.93s(pk@18.90)` |
| `sfx/ui.m4a` | `00:36.084` | **First 3.73s is silence**, then `17` UI tones | `3.73-4.08s(pk@3.84)`, `4.49-4.59s`, `5.05-5.97s(pk@5.42)`, `7.17-9.56s` |
| `sfx/Raiser.m4a` | `01:00.116` | `17` separate risers back-to-back | `0.56-0.78s(pk@0.76)`, `1.68-3.11s(pk@2.99)`, `4.79-8.62s(pk@8.51)`, `10.15-11.32s` |
| `sfx/downlofters.m4a` | `01:32.787` | `13` downlifters/hits across `93s` | `0.14-0.37s(pk@0.22)`, `0.64-4.65s(pk@1.02)`, `6.71-8.63s`, `28.64-35.06s(pk@28.65)` |
| `sfx/Sound Effects By Motionix_/Pop/Premium And Smooth Pop.wav` | `00:04.000` | **`4` evenly spaced pops**, 1s apart | `0.01-0.07s(pk@0.05)`, `1.00-1.05s(pk@1.04)`, `2.00-2.07s(pk@2.06)`, `3.00-3.07s(pk@3.00)` |
| `sfx/Sound Effects By Motionix_/Clicks/mouse-click-198485.wav` | `00:28.787` | **`12` clicks** spread over `29s` | `0.60-0.71s(pk@0.70)`, `2.83-3.00s(pk@2.83)`, `5.14-5.27s(pk@5.14)` |
| `sfx/Sound Effects By Motionix_/Ui Sound Effects_/Ui All In One.wma` | `00:09.472` | **`9` UI cues** in one file | `0.16-0.41s(pk@0.21)`, `0.63-1.20s`, `1.56-1.76s`, `4.04-4.45s`, `4.93-5.71s` |
| `Assets/Nox Pack/Sounds/Wooshes/11th Woosh.mp3` | `00:57.613` | **`17` separate whooshes** | `2.86-5.01s(pk@3.48)`, `5.69-6.53s(pk@6.00)`, `7.91-9.96s(pk@8.03)` |

---

## 4. Joseph Eid Style Alignment & Mixing Standards

- **Audio Levels (Joseph `S01–S20` + Cyclops Sonic Matrix)**:
  - Master dialogue `-14.0 LUFS` (`<= -1.0 dBTP`); apply mandatory **`-2 dB` trim** on every SFX after placing at cue dB (`-12 to -6 dB`).
  - Lead whooshes (`S05`/`S06`) **`3–6 frames` early** so their `peak_tc` lands on `f0` of the hard cut.
  - Duck BGM beds (`Most Viral 100 Songs`) `-14 to -20 dB` under speech with `LPF 9 kHz`, `1–3 kHz -4 dB` vocal pocket, sidechain `15–20 ms` attack / `250 ms` release.
- **Visual Filtering by Style**:
  - **Fits Joseph Era C Minimal**: `Assets/Overlays/` RGBA hand-drawn circles/arrows/checkmarks (`Copy of 11_Circle_Thin.mov`), `Topography_*.mp4` / paper / grid backgrounds, `Icons/*.png`, `SF Pro` / `Montserrat` / `Gotham` / `Helvetica Neue`, subtle `Film Light Leak` (`Screen 50–70%` or `Multiply 30–40%`), `Motionix/` & `30+ UI SFX Pack/` single clicks/pops/whooshes.
  - **Isolate to Hype/Legacy/Anime Edits Only**: `Nox Pack/backgrounds/` psychedelic kaleidoscopes, neon shockwaves (`shckwaves/`), heavy `Coolvetica`/`Komika` bounce typography, and `Anime SFX/Vocals/` Naruto stems.

---

## 5. Premium Finishing Playbook (`references/14-joseph-craft-playbook.md`)
Read `references/14-joseph-craft-playbook.md` before grading LUTs, compositing overlays/textures/leaks, or slotting `S01–S20` SFX so local stock assets match Joseph Eid Era C agency polish (`ANGLEO.CUBE` 45–65%, Cream textures 4–8% Multiply, RGBA stroke speed-up to 8–14f + palette tint, `-2 dB` SFX peak lead, `-14 to -20 dB` vocal-carved BGM).

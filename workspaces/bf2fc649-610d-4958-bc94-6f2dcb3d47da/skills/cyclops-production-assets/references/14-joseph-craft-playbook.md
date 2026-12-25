# Joseph Eid Premium Finishing Playbook — Turning Local Assets Into $10k Editorial Quality

> **Purpose:** Raw stock assets look amateur when dropped at `100%` opacity, default scale, un-tinted white strokes, and `0 dB` gain. This playbook defines the exact grading, compositing, speed-remapping, tinting, and `S01–S20` audio finishing rules that turn `C:\Users\Lenovo\Documents\Projects\Assets` (`2,232` files) into authentic **Joseph Eid (`@josephswork`) Era C Premium Minimal** quality.

---

## 0. The Restraint Law (Why Agency Edits Look Expensive)

1. **85% Exclusion Filter**: Over half of `Assets\` (neon `Nox Pack` VJ loops, glowing plasma shockwaves, cartoon AI emojis, `Coolvetica`/`Komika` bounce typography, Naruto fight vocals) is built for loud hype/meme edits. **Exclude them from Joseph Era C work.**
2. **Never Leave Anything at `100%` Raw**:
   - **LUTs** sit at **`35–60%`**, never `100%`.
   - **Paper / topography backgrounds** sit at **`3–10%` opacity**, never fighting text contrast (`>= 4.5:1`; Joseph target `14.6:1`).
   - **Dust & light leaks** sit at **`8–15%`** (dust) or **`35–55%` across `10–18f` cuts** (leaks).
   - **Every SFX** gets **`-2 dB` master trim** after cue placement, aligned by its **probed `peak_tc`** (`-2 to -6 frames` early for motion cues).
3. **3-Layer Build Order (Design Principle 13)**: Always assemble and judge **Assets -> Effects -> Animation** per line inside the **Three Questions** (Speaker upper third -> Caption center `y=56.5%` -> Support card lower third `y >= 67%`).

---

## 1. Color Grading A-Roll (`Mega Cinematic LUT Pack` + `palette_options.py`)

Match the A-roll grade to your locked Stage 4 palette from `palette_options.py` **before** building Cream or Cobalt cards:

| Goal / Scene Palette | Verified `.cube` File | Intensity | Why It Works (Measured RGB Transform) |
|---|---|---|---|
| **Joseph Era C Default (Cobalt / Azure / Neutral)** | `ANGLEO.CUBE` (`16^3`) | **`45–65%`** | `1.20x` contrast, `0.93x` sat, **Teal/Blue shadows**, Neutral highlights, **`0.00` skin-hue shift** |
| **Versatile Balanced Talking Head** | `STOLEN.CUBE` (`16^3`) | **`45–65%`** | `1.07x` contrast, cool teal shadows, neutral highs, `+0.03` minimal skin shift |
| **Dark Navy (`#111842`) / Steel Moody Studio** | `METALIC.cube` (`16^3`) | **`45–65%`** | Soft `0.92x` contrast, `HiRoll -0.04`, steel-blue shadows matching Cobalt/Navy worlds |
| **High-Contrast Punchy Dark Studio** | `MYSTIC.CUBE` (`16^3`) | **`40–60%`** | `1.30x` contrast, deep cool shadows, `+0.14` warm skin pop (pair with subtle `0.24` vignette) |
| **Editorial Faded / Cream Contrast** | `LCD.CUBE` (`16^3`) | **`40–60%`** | Lifted matte blacks (`+0.07`), `1.23x` contrast, cool shadows, `+0.10` skin |
| **Warm Documentary / Lifestyle Skin** | `DAWN.cube` (`33^3`) | **`40–60%`** | `HiRoll -0.07`, soft golden highlights (`+0.28` skin — dial down if too warm) |
| **Matte Film Look (Talk + Cream Cuts)** | `ILLUSION.cube` / `IDKWHATOCALLTHIS.cube` | **`35–55%`** | Lifted film blacks (`+0.12` to `+0.16`), muted sat (`0.65x–0.80x`) |
| **B-Roll ONLY (Avoid on Bare Faces)** | `MARINE.cube`, `METRO.cube`, `NIGHTCLUB.cube`, `BUSHFIRE.CUBE`, `THIS LUT DOESN'T LOOK GOOD.CUBE` | **`25–50%`** | Heavy `1.39x–1.63x` Resolve saturation or cold `-0.13` to `-0.16` skin shift |

**Lumetri / Resolve Workflow:**
1. Basic Correction: balance exposure & white balance FIRST (skin luminance `60–72 IRE`).
2. Creative Look: load `ANGLEO.CUBE` or `STOLEN.CUBE` at **`50%`**.
3. Vignette (`E04`): subtle `-0.24` (Era C) or `-0.39` (Era B) so lower-third UI & captions (`y=56.5%`) pop cleanly over `E03` Gradient Bottom Blur (`12–20 px`).

---

## 2. Textures & Scene Canvases (`Assets/Background/` & `TOPOGRAPHY_`)

Joseph canvases are never dead flat fills and never noisy rainbow loops:

| Canvas Target | Local Asset Pick | Exact Composite Recipe |
|---|---|---|
| **Cream Blueprint (`#F1F0EA -> #EEECE5`)** | `Assets/Background/Copy of Paper 1.mp4` .. `Paper 4.mp4` (`3840x2160`, `5.172s`) or `TOPOGRAPHY_/Copy of Topography_white.mp4` (`01:32.415`) | `Multiply` blend @ **`4–8%` opacity** over `#F1F0EA` + `54 px` `1 px` black grid (`4%` opacity) |
| **Editorial Paper / Notebook Accent** | `Copy of Notebook Paper.mp4` / `Copy of Felt Clean.mp4` / `Copy of Fabric Clean.mp4` (`3840x2160`) | `Multiply` / `Soft Light` @ **`5–10%` opacity** behind floating white card (`E01` soft shadow `y 20, blur 50, 18%`) |
| **Cream Beige Warm World** | `TOPOGRAPHY_/Copy of Topography_light_beige.mp4` (`01:00.093`, `White BG`) | `Multiply` @ **`6–10%`** or full-frame under slow `1.00 -> 1.03` scale drift (`45 f` `SLOW_FAST_SLOW_45`) |
| **Cobalt / Dark Navy (`#4D8FD2` / `#111842`)** | `Copy of animated dots .mov` (`00:15.015`, `3840x2160`) or `Copy of Animated dots wave.mp4` (`00:13.981`) | `Screen` blend @ **`6–12%` opacity** + 3–4 skewed white light rays (`8–12%`, `60 px` blur) (`E07`) |
| **Micro Atmospheric Air (Dark Scenes Only)** | `Assets/Overlays/Copy of 6K_Dust_01_SlowFine.mp4` (`6144x3456`, `15.015s`) | `Screen` @ **`8–14%` opacity**, Gaussian blur `2–4 px` so dust feels out-of-focus in cinema lens depth |

**Strict Ban in Era C:** Do **NOT** use `BG from nox` / `Nox Pack/backgrounds` kaleidoscope loops, `Background - Neon Grid.mov`, or `Vapor Grid.mov` on clean Joseph reels.

---

## 3. Hand-Drawn Overlays & Shapes (`Assets/Overlays/` RGBA Alpha)

Files like `Copy of 11_Circle_Thin.mov` (`712x622`), `9_Circle.mov` (`905x831`), `21_Oval_Faded.mov` (`1401x787`), `13_CheckMark.mov` (`892x964`), `14_CheckMarkSmall.mov` (`486x572`), `15_Arrow.mov` (`1385x824`), `16_Arrow_Small.mov` (`588x702`), `4_Line_Thin.mov` (`1467x202`), `8_Line_SuperThin.mov` (`2663x257`), and `10_X.mov` (`834x852`) all ship as **`5.005 s` genuine `RGBA Alpha` `.mov` files**. Dropping them raw at `1x` speed looks sluggish (`5 s` to draw!) and harsh chalky white. Fix with 3 rules:

1. **Speed-Ramp / Time-Stretch (`2x–4x`)**: Trim/accelerate active stroke animation so the draw-on finishes inside **`8–14 frames` (`0.27–0.47 s` @ `30 fps`)**, matching Joseph's `8 f` `Trim Paths` rule (`C16`). Hold with gentle `1.00 -> 1.03` drift after landing.
2. **Tint to Palette Accent (`palette-block.json`)**:
   - **Never leave pure chalk `#FFFFFF` over Cream**: tint with `Tint` / `Fill` effect to **Tinted Black (`#111842`)**, **Azure (`#2289D4`)**, or **Claude Orange (`#D97757`)**.
   - **Single Red Ellipse Rule (`C16`)**: tint `Copy of 21_Oval_Faded.mov` or `11_Circle_Thin.mov` to **`#E5322D`** ONLY **once per reel** on a deadline/urgency phrase, paired with trimmed `Paper Swish - Editron .mp3` (`S15`).
3. **Clean Edge & Safe Zone**: Place arrows/checkmarks strictly left of `x = 877 px` (`81.2%`) and inside `y = 14.0–79.6%`. If any overlay has baked audio (`HasAudio`), **mute it** and cue your `S01–S20` mix.

---

## 4. Film Grain & Light Leaks (`Assets/Film Light Leak/` & `Nox Pack/leaks/`)

1. **Tactile Analog Grain (`Multiply`, NOT muddy overlays)**:
   - On Cream (`#F1F0EA`) or light cards: use `Copy of a-dirty-film-texture-with-a-mix-of-dust-specks-and-streaks-use-the-multiply-blendin-S_by_LUMO.mp4` (`28.061 s`, `White BG`) with **`Multiply` @ `15–28%`**.
   - Avoid putting dark vignette + heavy `Old FIlm Grain.mp4` on clean UI cards (`G01–G15`) unless intentionally styling Era B texture.
2. **Surgical Transition Light Leaks (`10–18 f` bridges only)**:
   - Slice **`10–18 frames`** around an organic flash peak from `Copy of DaVinciPro_LightLeak (1).mov` (`02:52.181`) or `Nox Pack/leaks/light leaks (2).mov` (`00:01.251`).
   - Place centered across a scene cut (`Screen` blend @ **`35–55%`** peak opacity), feathering opacity `0% -> 50% -> 0%`, shifted toward cool Azure/Warm Cream (`Hue/Sat`) so a harsh orange burn never clashes with a Cobalt palette.

---

## 5. Exact Local Asset Mapping for Joseph `S01–S20` Sound Design

Every cue below uses verified durations and probed peak transients (`peak_tc`) from `C:\Users\Lenovo\Documents\Projects\Assets`. **Always apply `-2 dB` master trim on every placed SFX (`-14.0 LUFS`, `<= -1.0 dBTP` ceiling) and align `peak_tc` `1–6 frames` early on visual moves.**

| Joseph Cue | Exact Local Asset File(s) & Spot-On Slice | Cue Level (+ `-2 dB` Rule) | Mix & Placement Spec |
|---|---|---|---|
| **`S01` Air Riser** | `sfx/Sound Effects By Motionix_/Risers/Smooth Riser.wav` (`2.497s, pk@2.279s, -15.6dB`) or slice `sfx/Raiser.m4a` (`4.79–8.62s(pk@8.51s)`) | `-12 dB -> -14 dB` | Expo fade-in; end peak right on first hook hero word |
| **`S02` Caption Tick** | `Motionix_/Ui Sound Effects_/UI Beatbox Click 01.wav` (`5f, pk@0.102s`) or `Ui Click Digital 04.wav` (`5f, -21.4dB`) or `v4) type & delete (2).wav` (`4f, pk@0.007s`) | `-12 dB -> -14 dB` | Dry mono center, `HPF 400 Hz`, no reverb, frame-exact on hero word |
| **`S03` Glass Pop** | `Motionix_/Pop/Smooth Pop.wav` (`0.500s, pk@0.013s`) or **slice** `Premium And Smooth Pop.wav` (`0.01–0.07s`, `1.00–1.05s`, `2.00–2.07s`, `3.00–3.07s`) | `-6 dB -> -8 dB` | Pitch step **`+0 / +2 / +4 st`** across multi-item bullets (`HPF 120 Hz`) |
| **`S04` Glass Ding** | `sfx/30+ UI SFX Pack/Soft Ping - Editron .mp3` (`1.305s, pk@0.038s`) or `Confirm - Editron .mp3` (`pk@0.111s`) | `-9 dB -> -11 dB` | Pair with `S05` whoosh `3f` earlier; rise `+1 step` per diamond badge |
| **`S05` Whoosh Short** | `Motionix_/Whooshes_/epic-fast-whoosh-345469.mp3` (`0.552s/17f, pk@0.252s`) or `Cinematic Fast Normal Whoosh.wav` (`0.856s, pk@0.294s`) or slice `sfx/woshes.m4a` (`0.19–0.28s`) | `-9 dB -> -11 dB` | Align `pk@` **`3f` (`100 ms`) BEFORE** card slide or hard cut (`HPF 200 Hz`) |
| **`S06` Whoosh Long** | `Motionix_/Whooshes_/Smooth And Fast Whoosh.wav` (`1.750s, pk@0.678s`) or `Whoosh Deep Short.wav` (`2.344s, pk@0.257s`) | `-9 dB -> -11 dB` | Whole-frame transitions (Cream/Cobalt swap, `X02` panel drop); small plate `12%` |
| **`S07` Soft Impact** | `Motionix_/Camera Shutters/Camera Shutter.wav` (`11f, pk@0.195s`) or `Copy of Camera Shutter 1A - 'Crunch' Click (-15 db)...mp3` (`19f, pk@0.184s`) | `-6 dB -> -8 dB` | Lands exact `f0` of card lock / hard cut; combine with `S05` |
| **`S08` Reverse Whoosh** | Reverse `epic-fast-whoosh-345469.mp3` (trim active `~350 ms` swell) | `-10 dB -> -12 dB` | Ends abruptly on final blurred frame before `X10` return to speaker |
| **`S09` UI Tick / Clock** | `Motionix_/Ui Sound Effects_/Ui Granular, Button, Select.wav` (`5f, pk@0.134s`) or `Data Collect_/MA_Tuttkile_Stopwatch_3.wav` (`5.619s`) | `-12 dB -> -14 dB` | Very dry (`HPF 500 Hz`) on progress rings (`G01–G02`) & stopwatch ticks |
| **`S11` Menu Notification** | `sfx/30+ UI SFX Pack/Ui Notification - Editron .mp3` (`1.350s, pk@0.229s, -9.0dB`) | `-9 dB -> -11 dB` | UI pop / badge alert card (`HPF 250 Hz`) |
| **`S12` Typing** | `Motionix_/Ui Sound Effects_/Ui Typing.wma` (`2.256s`) or slice `TYPEWRITER SOUND EFFECT.mp3` (`0.85–2.61s`) | `-15 dB -> -17 dB` | Low bed under prompt/code reveals (`HPF 300 Hz`, fade in/out `60/80 ms`) |
| **`S13` Cash / Money** | `Motionix_/Money_/Cinematic Money 2.wav` (`1.476s, pk@0.171s`) | `-6 dB -> -8 dB` | **Max once per reel** on hero price/revenue reveal; fade tail by `1.1s` |
| **`S14` Sub Bass Hit** | Slice initial low boom from `AP_Intro_Boom.wav` (`pk@0.414s`) or `sfx/impact cinematic.m4a` (`pk@0.108s`) + `LPF 400 Hz` | `-6 dB -> -8 dB` | Trim to `450 ms` clean sub body (`30–400 Hz`), frame-exact on hero number |
| **`S15 / S18` Paper Swipe** | `sfx/30+ UI SFX Pack/Paper Swish - Editron .mp3` (slice `0.78–1.10s, pk@0.915s`) or `Swipe Navigation - Editron .mp3` (`pk@0.077s, -14.9dB`) | `-10 to -14 dB` | Matches `8f` highlight swipe (`C14`), red ellipse draw (`C16`), or `X01` Cream whip |
| **`S19` Button Click** | `Motionix_/Clicks/Cinematic Click.wav` (`3f, pk@0.000s, -1.4dB`) or slice `mouse-click-198485.wav` (`0.60–0.71s`) | `-10 dB -> -12 dB` | Crisp single cursor tap (`G18` macOS dock / `G08` toggle) |
| **`S20` Calm BGM Bed** | `Most Viral 100 Songs/`: `After Dark x Sweater Weather - Instrumental.mp3`, `AFTER HOURS INSTRUMENTAL (Slowed Reverb).mp3`, `HOME resonance (432 hz) (slowed reverb).mp3`, `Frank Ocean - Lost (Instrumental).mp3`, `Affogato.mp3`, `Dana and Alden Dragonfly...mp3` | **`-14 to -20 dB` under voice** | `HPF 60 Hz`, `LPF 9 kHz`, `-4 dB @ 1–3 kHz` vocal carve, sidechain `-4 to -6 dB` (`20 ms / 250 ms`); **beat drop aligned to Step 1** |

**Trap Alert (Never Forget):** `sfx/ui mordern.m4a` opens with `12.41 s` of silence and `sfx/ui.m4a` opens with `3.73 s` of silence — always slice by their probed burst timestamps (`lookup_assets.py --cat sfx`), never place at `00:00`.

---

## 6. Fonts, UI Icons, 3D GLBs, Green Screen & AE Expressions

- **Fonts (`Fonts/`)**:
  - **Era C Safe Mapping**: Keep `Inter` (`Creato Display`) + `Playfair Display Italic` (`Apple Garamond Italic`) as default. If a client brand requires local disk fonts, use `SF Pro Display` / `General Sans` / `Gotham` / `Montserrat` (`400/600/700`) for the 80–90% clean base and `Vivaldi` / `Alex Brush` ONLY in Era B script slots (`2.0–2.5x`). Never mix `Coolvetica` / `Komika` into Era C.
- **UI Icons (`Icons/*.png`, `512x512 RGBA`)**:
  - Scale `eye.png`, `heart.png`, `motion-graphics.png`, `video.png`, `windows.png` to `~50%` of caption height (`28–42 px`), fill/tint to locked palette accent (`#2289D4` or `#111842`), enter with `POP_SOFT` (`damping 12, stiff 140, mass 0.8`, `<= 4%` overshoot).
- **3D `.glb` Props (`Assets/3D Objects/`)**:
  - Use `alarm_clock_jantar_4_jewels.glb` (speed/time hooks), `anatomical_eye_ball.glb` (retention/attention hooks), `dollar_quarter_usa1994.glb` (ROI/pricing beats). Place over subtle Cobalt/Cream studio gradient with `1.00 -> 1.03` slow orbit over `45 f` (`SLOW_FAST_SLOW_45`). Save `Rotten Brain.glb` only for non-minimal meme hooks.
- **Green Screen Stock (`youtube end screen`, `dollar money green screen`, `Falling Coins`, `Hand Gesture`)**:
  - Key with `Ultra Key` / `Keylight` (`#00FF00`, Matte Cleanup `Choke 10`, `Spill Suppression 50%`), **crop into a rounded `21–27 px` container card** (`E01` shadow) inside `y >= 67%` instead of slapping giant flying bills over the speaker's face.
- **AE Presets & Expressions (`Presets/text preset/`, `Proximity Expressions V2.pdf`)**:
  - Do **not** apply `bounce expertion.txt` (`ampY=180`, multi-oscillation bounce) in Era C — it breaks the `<= 4%` calm overshoot cap.
  - Instead apply Joseph's `outCubic` entrance (`translateY +10 -> 0 px`, `blur 6 -> 0 px`, `opacity 0 -> 1` over `13–14 f`), and use **Proximity Expressions (`V2.pdf`)** on Cream collage grids (`G14–G15`) with subtle `94% -> 104%` proximity magnification as an Effector null sweeps across cards!

---

## 7. Pre-Render Professional Quality Gate

Before delivering `v1.mp4` or final export:
1. Are background textures & overlays toned down to `3–15%` so typography (`>= 14.6:1` target contrast) stays razor crisp?
2. Are LUTs dialed to `35–60%` with zero unnatural orange/cyan skin clipping?
3. Are multi-hit SFX packs sliced at `peak_tc` (`-2 to -6 f` lead) with `-2 dB` master trim and music ducked `-14 to -20 dB` (`-14.0 LUFS` integrated)?
4. Are all graphics/icons/overlays outside the right action column (`x <= 877 px` below `y 44.1%`) and within `x 6.6–94.2%, y 14.0–79.6%`?
5. **Storyboard Contact-Sheet Gate (sa1.jpg Standard):** Before any full animation, compositing, editing, or rendering, did you prepare complete native-layout storyboards for both `16:9` and `9:16`, then deliver both complete edge-to-edge N×M timestamped grid sets (320×180 / 216×384 tiles, crisp top-left `M:SS` on every tile, every page included) as the only visual-plan handoff to Ankit/downstream, preserve aspect without crop/stretch, and receive Ankit's explicit confirmation after his review? Never inspect video frame-by-frame; use `storyboard_contact_sheet.py ingest` and inspect only its resized contact-sheet grids.


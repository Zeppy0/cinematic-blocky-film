---
name: cinematic-blocky-film
description: Cinematic blocky film — prestige dialogue episodes with blocky avatars, film-first 16:9 master, motivated lighting, VFX scale, multi-voice acting, grade gate, vertical cut-down. Use for PooshKroosh-level quality, villain-origin / dark-fantasy / emotional blocky films, weekly prestige episodes (not daily volume shorts).
---

# Cinematic Blocky Film

Make a **film**, not a daily short. One prestige episode: original story,
blocky cast, real dialogue scenes with pauses, dark motivated grade,
VFX that carry story, widescreen master cut into vertical parts.
Optimise for feeling, not volume. If the user wants fast daily volume,
use blocky-3d-story-video instead.

**Original only.** Never copy a reference channel's rule, characters,
names, dialogue, designs or episode structure beat-for-beat. Study
*why* it feels good; write your own world.

## Borrowed methods (concepts, not text)

- blocky-3d-story-video: approval gates, cast sheets, storyboard,
  caption discipline, sfx placement, lessons file.
- roblox-animation: headless Blender, animation as JSON pose data,
  FK keyframing, contact-sheet QA loop (author → render → tile → look
  → correct). Read its traps reference before debugging rigs.
- faceless-film-maker: cinematic lighting/atmosphere, single-studio
  folder rule, one double-click render button.
- 3d-animator-lite: atmosphere thinking — one hero small before
  something big, one low light source, haze, motion blur / soft focus,
  film curve. (Its files/licence stay separate; do not redistribute.)
- viral-story-check: opposite-turn story gate before any render.
- GV Viral Roblox Shorts (reference only): audio-first timing —
  animate to the real voice file, never guessed timing.
- cinematicanimation / robloxanimax / snx-style-skills /
  beta-version-blox-studio: check `~/workspace/custom-skills/` at
  session start; if installed, borrow their look-gate, camera and
  face methods and note what was used. If absent, proceed without.

## Format

- **Master: 16:9, 1920×1080, 24 or 30 fps.** Compose for cinema:
  low angles, tiny hero vs colossal gate/creature/sky, held shots.
- **Vertical cut-down: 1080×1920 parts** reframed per shot (track the
  speaker/action, never blind centre-crop), each part ends on a
  cliffhanger + follow card. Full film is the product; parts are ads.
- Length: 2–5 min episode, or 60–90s prestige short. Dialogue-driven.
- First 3 seconds: rule or wound in line 1, shown in image.
  No logo intro. First frame must work as a poster.

## Pipeline — stop at every gate ✋

| # | Stage | Produce | Gate |
|---|---|---|---|
| 1 | Premise | 3 premises, each with rule + opposite turn | ✋ pick |
| 2 | Story check | viral-story-check score + fixes | ✋ approve |
| 3 | Script | dialogue script, clean narration file separate | ✋ approve |
| 4 | Voices | real voice files per character (see below) | ✋ listen |
| 5 | Cast bible | sheets + face bible (templates/cast-bible.md) | ✋ approve |
| 6 | Beat table + storyboard | templates/beat-table.md, 1 frame/shot | ✋ approve |
| 7 | Animation | Blender/code scenes, contact sheets | internal QA |
| 8 | Grade + sound | look gate (references/look-gate.md), mix | ✋ preview |
| 9 | Render + cut-down | master MP4 + vertical parts | deliver |

Never run ahead of a gate. A change after a gate redoes later stages.

## Story

Opposite turn or nothing: victim → avenger, nobody → feared,
loved → exiled → returned. Start low, early hope, rollercoaster
middle, lowest point ~2/3, ending = emotional opposite + one extra.
Rule hook in line 1 ("In this town, …" family is fine; the rule,
cast and events must be yours). Cliffhanger opens a question, it does
not just stop.

## Cast and faces

- Cast bible per character: silhouette, palette, hair, outfit layers,
  height vs hero, signature prop, voice identity. Lock it; never
  redesign mid-episode.
- Faces: hand-drawn style expression set (neutral, hurt, anger, fear,
  resolve, smile, shout) as textures/decals, blink cycle, talk mouth
  shapes synced to that character's voice only. Off-screen narrator
  never lip-syncs the cast.
- Acting: anticipation → action → overshoot → held reaction →
  recovery. Pauses are acting. Gaze at scene partner, not camera,
  except deliberate fourth-wall beats.
- Rigs: R6-style blocky proportions, FK joint rotations as data.
  Walk = root travel + phase + planted feet; no sliding. Carried
  props attach to hand anchor; verify contact frame.

## Camera grammar

- **Scale shots:** low angle, hero small, colossal subject fills sky.
- **Dialogue:** over-shoulder / two-shot, cut on the word or reaction,
  crash push-in on revelation, slow dolly on dread.
- **Held emotional shots:** let a face sit 2–4s after bad news.
- One motivated move per shot; no random shake/zoom. Shake only on
  impact, 2–4 frames, decaying.
- Safe framing: heads and active props never cropped by accident.

## Lighting and atmosphere (the cinema feel)

- **Motivated light only:** every light has a visible source — sun,
  moon, lamp, torch, window shaft, fire, glowing eyes. Light colour
  vs shade colour must differ (warm key / blue shade etc.).
- Dark grade by default; flat Studio daylight is the look to beat.
- Haze/fog for depth, dust in light shafts, rain front + back layers.
- Shallow depth of field on dialogue close-ups; soft focus edges.
- Motion blur via sub-frame accumulation where the renderer allows.
- Contact shadows always; characters sit *in* the scene, never
  stickered on. Rim light after transformations/reveals.
- Sky is a character: eclipse, red sky, stars out at noon, storm
  wall — grade the whole frame when the sky changes.

## VFX

- **Creature scale:** serpent/monster as silhouette + rim + smoke;
  partial reveal beats full model. Eclipse the sun/moon with it.
- **Crowds:** instanced low-detail figures, kneeling/fleeing waves,
  glowing eyes in darkness. Hundreds, cheap.
- **Particles:** embers, ash, rain, dust, soul wisps — deterministic
  (seeded), no per-frame random flicker.
- **Transformation:** aura flame, eye glow, ground crack, debris,
  flash frame, sound sting — cause then consequence, always visible.
- VFX serve a story beat; no effect spam, no whoosh on every cut.

## Voices and captions

- **Audio-first:** final voice files exist before animation timing.
  Measure real duration/word boundaries; animate to them.
- Multi-voice: one distinct voice per character (ElevenLabs-class
  preferred; TTS fallback clearly labelled). Narrator ≠ hero voice.
  Keep original voice files untouched; mix around them.
- Sentence captions synced to speech, bold white, dark edge, lower
  third above platform UI; one-word captions only for vertical parts
  if style demands. No caption during silence.
- User must listen and approve voices — agent cannot hear.

## Sound design

- Dialogue first, everything ducks under it. Target ≈ −16 LUFS,
  true peak ≤ −1 dBTP; measure, don't guess.
- Beds: wind/rain/room/crowd matched to scene; music follows mood
  (dread, grief, resolve, reveal), sting on turn, silence before
  the biggest line.
- SFX on visible contact: steps by surface, cloth, gate, impact,
  creature breath. Stereo pan matches screen position.

## Grade and look gate

Five named looks (pick per episode, lock it): `ember-night`,
`eclipse-red`, `rain-grey`, `dawn-gold`, `ashen`. Apply via ffmpeg
grade or DaVinci Resolve (free) on PC. Every preview passes
references/look-gate.md: brightness, shadow detail, saturation,
skin/face readability, caption contrast. Fix and re-render failed
shots; never ship a failed gate silently.

## QA

- Storyboard contact sheet before animation; frame contact sheets
  after. Extract first/mid/last + action frames; look at them.
- Motion proof: frame pairs 0.5s apart in-scene must differ.
  **Preview is real animation — never keyframe stills with zoom
  (no PPT).** Lower res/fps is fine; slideshow is not.
- Check: cast consistency, face readability, prop contacts, caption
  timing vs voice, loudness, exact frame count, vertical reframing.
- Score honestly, write lessons into the studio lessons file.

## PC workflow (user's machine)

- One studio folder; films live inside it, e.g.
  `C:\Users\mdiho\Downloads\faceless-film-maker\films\<film>\`
  for Faceless-engine films, or the blocky studio equivalent.
  Never scatter standalone installs when the studio can host it.
- Blender (free) + Edge on RTX 3050 (High performance) + ffmpeg.
- **Double-click `.bat` buttons only. No PowerShell typing.**
  `1-PREVIEW.bat`, `2-RENDER-MASTER.bat`, `3-CUT-VERTICAL-PARTS.bat`.
  Warn: blue "protected your PC" → More info → Run anyway.
  Use `npm.cmd`, never `npm.ps1`. Renders resume; re-run continues.
- Agent previews here are reduced (CPU, no GPU): state res/fps
  honestly; full quality renders on the RTX 3050.

## Honest gaps to state every time

Agent cannot hear audio; preview res/fps ≠ master; creature/crowd
scale may be silhouette/particle tricks; voice quality depends on
provider; render time on RTX 3050 is an estimate until measured.
Never claim a reference channel's exact tools or look was matched
without frame-level comparison.

---

# v2.0 — Category Playbooks (measured format engines)

Added from cross-platform analysis of top public accounts (YouTube /
Instagram / TikTok, Dec 2026). Numbers are format mechanics only —
never copy stories, characters, dialogue, voices or designs.
Universal: hook/rule in first 2s · new picture every 1–3.5s ·
burned synced captions · multi-voice > flat TTS · twist at 55–80% ·
CTA is a serial question / comment keyword, never generic ·
daily template + weekly prestige · Shorts/Reels are discovery,
money = long-form, compilations, brand deals, IP.

## Render spec (all categories)

- **Master 30 fps constant** (1080×1920 vertical or 1920×1080 film),
  motion blur / sub-frame accumulation ON — half the "fluid" feel.
- Preview minimum 24 fps at reduced resolution. **Never deliver a
  12 fps preview as "the animation"** — it reads as broken.
- No linear interpolation on character/camera moves; ease in-out min.
- Acting numbers at 30 fps: anticipation 4–8f · quick gesture
  8–15f · dread lean 30–60f · fear hold 15–30f with tremble ·
  hair/cloth lag 2–6f · blink every 2–4s · eyes lead head by 3–5f ·
  walk 24–32f/cycle, no foot slide.
- Proportions: child ~4 heads, adult ~6, ghost/entity ~7 (too tall
  reads wrong). True 3D rigged cast, locked cast bible.

## 1. Hindi horror (100–140s reel, ~190 words)

Title = [Place] + [Entity] + Part N. Hook options: rule-first
(elder's prohibition), impossible-count (N people, N+1 shadows),
mimic voice (familiar voice, wrong place). Beats: rule+normal
0–15% · sound anomaly 15–35% (sound before sight) · wrongness
35–55% · follow gate ~55% · rule broken 60–80% · false safety
80–90% · morning-after evidence twist 90–100% + comment question.
Narration 105–120 wpm, pause-heavy, first-person; entity voice =
pitch-shifted elder. Devanagari captions 2–4 words/card, change
every 1.8–2.8s, lower-third ~72% height, scare word red sparingly.
35–50 shots, 2.5–3.5s avg, 40% close-ups, ghost reveal held 2–3s
face ≥60% frame height. Locked camera for mimic moments; push-in
3–6%/shot on dread. Sting only on reveal; silence before twist.
Series: daily parts → YouTube compilation → podcast/IP endgame.
Never claim invented stories are "sacchi kahani" (true story).

## 2. Blocky "In This Town" (60–76s short / 2:00–2:51 long)

Rule stated 0:00, exception by 0:02, proof + 3 examples (3rd
absurd), dated turn 26–35%, **twist 64–66%**, consequence +
callback sting, hard cut. Rule must be filmable in one shot
(worn/held/counted). Narration: 207 wpm short (~260 words/75s),
244 wpm long (~585 words/2:30); sentences ≤8 words; one shot per
sentence (~1.3–2.5s). One lowercase word caption, centre frame,
white/black outline; punch word yellow, danger red. One deadpan
voice reads all dialogue; reusable mascot + 3–5 sets re-angled.
Series: winners → Part 2 → 5-part arc → fullscreen
Movie/compilation (mid-rolls/session time is the money, not
Shorts RPM). In-video CTA rare; put it in bio/description.

## 3. Prestige cinematic (16:9 master → vertical parts)

Rule 0–3% (≤12 words, widest shot) · want 3–15% · humiliation
15–30% · cost montage 30–55% · false rescue/cliff 55–65% ·
power reveal 65–80% · moral reversal 80–92% · serial question
92–100%. Suffering >50% of runtime so payoff feels earned.
Dialogue 110–140 wpm, narration ≤25% of lines, 4–6 voices cast
once and reused, reaction pauses 0.4–0.8s. Sentence captions
≤7 words/line, lower-third. Shot length 3–5s dialogue, 1.5–2.5s
climax, one held 6–8s shot per episode. Original score motif,
ducked under dialogue, silence before the turn, no trend audio.
Cadence: 1 film/week max, parts 48–72h apart. Funnel: Part 1 →
Part 2 → full film → season compilation → merch → sponsors.

## 4. Low-poly serial fantasy (140–152s episode)

Stat hook line 1, quest 3–15%, fail 15–45%, level-up 45–70%,
reversal 70–92%, cliffhanger 92–100%. Persistent LEVEL/HP/stat
UI; every episode changes a countable number. Narration
150–170 wpm. Cast/set reuse is the economics; compounding canon
and game-menu first frame. Standalone variant: claim → 3
mechanisms → body payoff → meme stop, 165–190 wpm, yellow
captions + giant stat gags.

## 5. Satisfying loops (6–13s)

Already moving frame 1, escalation inside the loop, exact state-A
reset at 90–100%, invisible seam **including audio**, payoff the
viewer waits for. No captions, no CTA, 0 wpm. Material/lighting
is the hook. Few perfect uploads beat daily filler. Watch
kids/reused-content monetisation risk.

## Platform cuts (one master, three lengths)

- Hindi horror: Instagram + YouTube (TikTok blocked in India —
  skip). IG 100–130s Devanagari; YT keyword Hindi title, punchier.
- English blocky: TikTok 60–75s · YouTube 2:00–2:30 · IG parts.
- Prestige: YouTube full film first, IG vertical parts as funnel.
- Hook in first 2 seconds everywhere; burned synced captions
  everywhere; multi-voice everywhere story allows.

## Benchmark fixes (v2.1)
- Anti-patterns: never 12fps preview, never PPT/keyframe zoom, never flat pose swaps, never copy characters/dialogue, never fake measured timestamps, never deliver without motion proof.
- Self-test eval: 10s scene must pass: hook line 1, 30fps, close-up 40%, caption sync, look gate, contact sheet, one-button PC bat. Score each gate pass/fail in report.
- Examples: Hindi horror rule/mimic, blocky rule/exception, prestige suffering/reversal — one worked beat table per category in templates/.
- Tools: Blender 5.2, ffmpeg, Faceless renderer, yt-dlp for reference analysis; state versions and fallback if missing.

---

# v2.1 — Test-scene & preview addendum (measured 2026-12-30)

From a 10s end-to-end test (Hindi horror excerpt: mimic call → answer →
ghost lean, Faceless kit, CPU SwiftShader preview).

## Scaling the gates to a test/excerpt
- A 10s test still writes premise, story check, script, cast bible and
  beat table — but score hook/rule gates against the *excerpt*: a
  mid-episode beat may imply wrongness without restating the rule.
  Mark that PARTIAL, never silently PASS. User-approval gates become
  "approval not sought — test scope" in the docs.
- Twist % is measured inside the test length (reveal at 6.4/10s = 64%
  passed the 55–80% window even though the full-episode template
  percentages do not apply).

## Captions: burn them in ffmpeg, not in-scene
- In-scene caption planes (camera-parented) anchored off-frame in
  testing: pill cropped bottom-right, absent in 3 of 4 shots.
  Reliable path: render clean, burn an .ass file with ffmpeg
  (`subtitles=` filter), Devanagari font verified via `fc-list`,
  PlayRes = preview size, alignment bottom-centre, MarginV ≈ 25% of
  height for the ~72–75% lower-third, bold white + dark outline,
  scare word red via inline colour override. Re-check placement on
  extracted frames, not just the .ass timings.
- One-word caption is allowed for a single-word answer ("माँ?") —
  note it as a deliberate exception to the 2–4 word card rule.

## CPU preview render economics (SwiftShader, no GPU)
- Benchmark one still first (res + spp), then commit: measured
  ~1.0 s/picture at 270×480 spp4, ~1.4 s at spp8 (uncontended).
- **Never parallel-render segments on CPU**: 3 concurrent browsers
  thrashed memory and slowed to ~17 s/picture. One process, frames
  cache/resume, beats parallel every time here. Check for other
  renders already running on the machine before starting.
- Stochastic ghost/fresnel cloth reads dotted/noisy at spp ≤ 8.
  Judge ghost *silhouette and lean* at preview spp; judge texture
  only at master spp (36) on GPU. Say so in the report.
- 180×320 spp4 is an acceptable fluid-motion preview (30 fps,
  sub-frame accumulation on); 270×480 spp4–6 when the machine is free.

## Faces when the kit has none
- Some kits (Faceless human) have no face decals, blink or talk
  mouths. Do not fake the cast-bible face set: mark it NOT
  IMPLEMENTED, and carry acting with posture, gaze/head turns,
  tremble, cover-mouth gestures and hair-over-face for entities.
  Gate 5 is then PARTIAL, with the gap named.

## Voices and loudness, concretely
- Single-voice narration performing all parts fails the multi-voice
  rule even when audio-first timing is perfect: mark gate 4 PARTIAL.
  Remediation: re-record or pitch-shift the entity lines separately.
- Measure, then two-pass loudnorm to ≈ −16 LUFS / TP ≤ −1 dBTP:
  first pass `loudnorm=print_format=json` on the voice+bed mix,
  second pass with the measured values. A raw voice excerpt measured
  −24.6 LUFS — never assume the source is near target. Bed ducks
  ~12 dB under dialogue; sting sits on the reveal word.

# v2.2 — Runnable Blender builders (scripts/)

Original code shipped with the skill; no other skill's code bundled.

- `scripts/build_cast.py` — blocky child (4 heads) / adult (6) / ghost
  (7, long hair, dress cone, hollow eyes), pivot limbs for FK acting,
  face features on -Y. `build_cast()` returns part dicts.
- `scripts/build_room.py` — night interior: bed, ajar door, moon
  window, lamp practical, shelf/picture, motivated lights, dark world.
- `scripts/animate_beat.py` — 30 fps horror beat: anticipation 4-8f,
  dread lean 30-60f, fear hold + tremble, cover-mouth gesture, mother
  reach, lamp flicker, camera push ~5%, motion blur. Run:
  `blender --background --python scripts/animate_beat.py -- --out DIR --frames 90`
  Engine: EEVEE on GPU PC; `CBF_ENGINE=CYCLES` headless VM fallback
  (slow, stills/short tests); Workbench needs EGL.
- `scripts/render_preview.py` — ffmpeg PNG sequence -> MP4 + contact
  sheet. Windows: `templates/RENDER-PREVIEW.bat` one-button version.
- Parenting trap: set `matrix_parent_inverse` after parenting or parts
  double-offset and vanish from frame (found in v2.2 test).

## Test findings (v2.0.1, 10s Hindi horror excerpt, 2026-12-30)

- Category format wins over Format section: Hindi horror/blocky/low-poly
  are vertical-native masters; 16:9 master is prestige-only.
- Preview recipe (Faceless engine, CPU VM): set `FILM_BROWSER` to the
  bundled chrome-headless-shell, render `--w 180 --spp 4` for a 30fps
  fluid preview (measured ~6.5s/frame SwiftShader; renders resume from
  kept frames). Upscale preview to 360x640 for viewing; state native res.
- Captions: burn Devanagari captions in post (ASS + ffmpeg subtitles),
  do not rely on an in-scene caption plane — camera moves can crop it.
  Scare word red, 2-4 words/card, ~72% height.
- Look-gate failures found in test: child face cropped at frame edge in
  close shots, ghost face hair-covered (by design, but check readability).
  Fix by reframing close-ups with head fully inside safe area before render;
  check first/mid/last stills BEFORE the full frame render, not after.
- Multi-voice fallback: if only one TTS voice exists, label it partial,
  pitch-shift entity line, and keep user listen-gate open — do not claim
  multi-voice pass.

# v2.3 — Toolchain + licence rules (2026-12-30)

Learned installing Imran's tool list; original notes, no copied text.

- **Word-timed Hindi captions:** WhisperX (BSD code, MIT weights)
  on the RTX 3050 PC — `large-v3-turbo`, int8_float16, batch 4;
  Hindi wav2vec2 aligner gives true word timestamps. Feed timings
  into the ASS burn-in path above. Not in the CPU VM.
- **Hindi voice:** Chatterbox (MIT code + MIT weights, Hindi
  finetune, ~3GB, fits 6GB VRAM) is the commercial-safe clone/
  narrator option. Project retired Aug 2026 — pin version, expect
  no updates. User listen-gate still applies.
- **Licence red flags — never in monetised films:** Fish Speech
  weights (non-commercial community/research licence; small models
  have no Hindi anyway) and AudioCraft/MusicGen weights
  (CC-BY-NC). Draft/temp audio only, replaced before upload.
- **Assembly:** MoviePy 2.2.1 (MIT) for scripted stitching/voice/
  music layout; raw ffmpeg for final encode. MoviePy TextClip
  needs an explicit font path — pass a Devanagari font for Hindi.
- **Captions/cards:** HyperFrames (Apache 2.0, HTML→MP4,
  deterministic) for kinetic captions, hooks, end cards,
  compilations; scenes stay Faceless/Blender. Ignore its
  telemetry/Studio upsell paths.
- **Explainer inserts:** Manim 0.22.1 (MIT, VM venv) for rule
  text/shape/energy graphics; avoid MathTex (no LaTeX here).
- **AI video inserts:** ComfyUI + Wan2.2 TI2V-5B GGUF on PC
  (544×960, 3–5s, minutes/clip on 6GB) for silent clips;
  dialogue/sound added in edit. One PC zip, numbered buttons.
- **Blender MCP** (ahujasid/mcp-for-blender 2.7.1, GPL-3.0): owner
  approved and smoke-tested 2026-12-30 in Blender 5.2.2 (xvfb GUI,
  localhost:9876 only, telemetry disabled) — scene read, object
  created via MCP, EEVEE still rendered. Free core only, no premium;
  generation/asset tools need separate approval + licence check.

# v2.4 — Aura short variant (2026-12-31)

From reviewing a public tutorial on the "aura" sub-format of blocky
town shorts; mechanics only, original wording, no copied script,
characters or prompts. This is a third blocky length beside the
60-76s town short and the prestige episode: a ~35s vertical power
moment. Use when the payoff is one huge beat, not a story arc.

- **Contrast casting:** a quiet, unbothered hero against a loud,
  oversized authority figure (ruler, giant, army). The hero's calm
  is the engine — if the hero shouts back, it collapses into an
  ordinary fight and the moment dies. Give the hero one small
  signature prop/habit and the antagonist everything the hero lacks
  (size, armour, entourage, volume).
- **Five beats only:** rule → provocation → quiet warning → the
  moment → calm reset. The ending line should rhyme back into the
  opening line so the short loops without a visible seam; test by
  watching it twice back-to-back before delivery.
- **Layer the moment, never one effect:** build the reveal in
  stacked layers — ground/rim light first, a 2-4 frame drawn flash
  frame (flat ink-style, contrasting palette), shockwave/debris,
  then an escalation ladder where each beat out-scales the last
  (room → street → sky → celestial). Cause, then consequence,
  each layer readable on its own still.
- **Silence is a layer:** cut music (and most ambience) for ~2s
  before the hit, nobody moves, then bring the beat back exactly
  on the impact frame. Code-generated music at a slow heavy tempo
  (~80-90 BPM) is enough; never lift audio from a reference short.
- **Cold world, warm payoff:** keep the town desaturated grey-blue
  so the warm aura light is the only saturated thing in frame.
  Toy proportions with realistic cloth texture (visible knit/weave)
  is the look contrast that sells scale.
- **One location, many cameras:** ~25-30 shots in ~35s, mostly one
  set re-angled (far, low, extreme close). Voices first, word
  timings drive mouths and cuts, as in the main pipeline.
- **Fix by time range:** review notes name a second-range and the
  change; re-render only that range at identical settings, keep
  everything else untouched. Captions few words at a time, big.
- **Cover:** one large character, 2-3 words, palette matches the
  aura colour. First frame doubles as the cover.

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
  beta-version-blox-studio: check your installed skills folder at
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

## PC workflow

- One studio folder; films live inside it, e.g.
  `<studio>\films\<film>\`
  for Faceless-engine films, or the blocky studio equivalent.
  Never scatter standalone installs when the studio can host it.
- Blender (free) + a GPU-accelerated browser (Edge/Chrome, High performance) + ffmpeg.
- **Double-click `.bat` buttons only. No PowerShell typing.**
  `1-PREVIEW.bat`, `2-RENDER-MASTER.bat`, `3-CUT-VERTICAL-PARTS.bat`.
  Warn: blue "protected your PC" → More info → Run anyway.
  Use `npm.cmd`, never `npm.ps1`. Renders resume; re-run continues.
- Agent previews here are reduced (CPU, no GPU): state res/fps
  honestly; full quality renders on the user's GPU.

## Honest gaps to state every time

Agent cannot hear audio; preview res/fps ≠ master; creature/crowd
scale may be silhouette/particle tricks; voice quality depends on
provider; render time on the user's GPU is an estimate until measured.
Never claim a reference channel's exact tools or look was matched
without frame-level comparison.

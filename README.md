# Cinematic Blocky Film

Created by Imran. **Version 2.4**

A skill for AI agents (Claude and compatible agent-skill systems) that makes
**prestige cinematic blocky films** — film-first dialogue episodes with
blocky avatars, motivated lighting, VFX scale, multi-voice acting and a
colour-grade gate, mastered in 16:9 and cut into vertical parts for
Shorts/Reels.

This is for the weekly prestige episode, not daily volume shorts. Think
villain-origin, dark-fantasy and emotional blocky films where the feeling
matters more than the upload count.

> Original stories only. Study why reference channels feel good; never copy
> their rules, characters, names, dialogue or designs.

## Features

- **Film-first format** — 16:9 1920×1080 master, vertical cut-down parts
- **9 approval gates** — titles, story, script, voice, cast, storyboard,
  project, render, QA. Nothing renders before you approve it
- **Opposite-turn story rule** — start low, hope, rollercoaster, ending as
  the emotional opposite of the opening
- **Cast & face bible** — consistent characters, expression sets,
  talk-mouth sync (template included)
- **Motivated lighting** — every light has a visible source; haze, depth
  of field, motion blur, contact shadows
- **Camera grammar** — low-angle scale shots, held emotional shots,
  cuts on the word
- **VFX scale** — monster/serpent silhouettes, instanced crowds,
  red-sky eclipse, deterministic particles
- **Audio-first multi-voice workflow** — animate to the real voice file,
  sentence captions, sound-design targets
- **Five grade looks + look gate** — brightness/shadow/saturation checks
  before delivery (checklist included)
- **Motion-proof QA** — previews are real animation, never stills with
  zoom; storyboard/contact-sheet review
- **One-studio PC workflow** — double-click render buttons, no terminal
  typing for the creator

## Install

### Claude / agent skills

Copy the `cinematic-blocky-film/` folder into your skills directory, e.g.:

- Claude Code: `~/.claude/skills/cinematic-blocky-film/`
- Other agent systems: your custom-skills folder

Then start a session and say something like:

> Make a cinematic blocky film — give me 10 title ideas first.

The skill stops at every gate and waits for your approval.

### What you need on your PC

- **Blender** (free, 4.2+; 5.x recommended) — rendering
- **A GPU** — any modern gaming GPU works; renders run locally
- **Edge or Chrome** set to High performance graphics — browser-based steps
- **ffmpeg** — encoding, captions, grade finishing
- Optional: **ElevenLabs** (or another voice provider) for multi-voice
  acting; free TTS works as a fallback
- Optional: **DaVinci Resolve** (free) for final grade/sound

## Workflow

1. **Titles** — 10 ideas, you pick one
2. **Story check** — opposite-turn test before writing
3. **Script** — dialogue scenes with pauses, not a narration list
4. **Voice** — record/generate first; animation follows real timing
5. **Cast bible** — characters, faces, expressions locked
6. **Beat table + storyboard** — every shot planned and approved
7. **Project build** — sets, rigs, VFX, lighting
8. **Render** — preview first (real motion), then master on your GPU
9. **QA + grade gate** — frames inspected, look checked, lessons saved

Templates for the cast bible and beat table are in
`cinematic-blocky-film/templates/`; the look-gate checklist is in
`cinematic-blocky-film/references/`.

## Credits & inspiration

This skill's methods were informed by studying these projects (concepts
only — no code or text from them is included in this repo):

- [cinematicanimation](https://github.com/aaksa/cinematicanimation) —
  cinematic blocky films in Blender, look gate
- [robloxanimax](https://github.com/aaksa/robloxanimax) — narrated
  cinematic Roblox films, live faces
- [snx-style-skills](https://github.com/Stupi9/snx-style-skills) —
  measured viral blocky-short method, camera grammar
- [beta-version-blox-studio](https://github.com/BetaVersionHQ/beta-version-blox-studio) —
  script-to-short pipeline
- blocky-3d-story-video — approval gates, cast sheets, storyboard QA
- faceless-film-maker — cinematic lighting, single-studio workflow

Please check those projects out and support their authors.

## License

MIT — see [LICENSE](LICENSE). Use it, fork it, make films with it,
including monetised ones. Attribution appreciated.

## Changelog

### v2.0 — 2026-12-30
- Added category playbooks from cross-platform analysis of top public
  accounts: Hindi horror, blocky In This Town, prestige cinematic,
  low-poly serial, satisfying loops — beat-% templates, narration
  wpm budgets, caption rules, hook rules, series/monetisation system
- 30 fps master spec, preview minimum 24 fps, motion-blur rule
- Acting numbers at 30 fps (anticipation, holds, lag, walk cycles)
  and character proportion locks in templates
- Platform cuts: one master, three lengths (IG / YouTube / TikTok)

### v1.0 — 2026-12-29
- Initial release: prestige film pipeline, 9 gates, cast/face bible,
  motivated lighting, VFX scale, grade look gate

### v2.1 — 2026-12-30
- Test-scene addendum from a measured 10s Hindi-horror end-to-end test:
  gate scaling for excerpts, ffmpeg .ass caption burn-in (in-scene
  caption planes anchored off-frame), CPU preview render economics
  (benchmark first, never parallel-render on SwiftShader, ghost noise
  floor at low spp), no-face-kit acting fallback, two-pass loudnorm
  to -16 LUFS
- Look gate: numeric brightness/caption/motion-proof checks

## Changelog
- v2.4 (2026-12-31): aura short variant (~35s vertical) — calm hero
  vs loud authority contrast, five-beat loop structure, layered
  reveal (light → drawn flash frame → escalation ladder), ~2s
  pre-hit silence, cold-grey world / warm payoff palette, one
  location many cameras, fix-by-time-range re-renders, cover rule.
- v2.3 (2026-12-30): toolchain + licence rules from installing the
  owner's tool list — WhisperX word-timed Hindi captions, Chatterbox
  Hindi voice (MIT), Fish Speech / AudioCraft non-commercial ban for
  monetised films, MoviePy assembly, HyperFrames captions/cards,
  Manim inserts, ComfyUI + Wan2.2 AI clips, Blender MCP smoke-tested
  (localhost only, telemetry off, free core only).
- v2.2: runnable Blender builder scripts (`scripts/build_cast.py`,
  `build_room.py`, `animate_beat.py`, `render_preview.py`) + Windows
  one-button template; tested headless (90 frames, 30 fps).
- v2.1: benchmark fixes, test-scene addendum.
- v2.0: five category playbooks, 30 fps spec, acting numbers.

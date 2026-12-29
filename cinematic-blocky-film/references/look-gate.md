# Look gate — pass before delivery

Grade look chosen: ember-night / eclipse-red / rain-grey / dawn-gold / ashen

Inspect first/mid/last + action frames at full size. All must pass:

- [ ] Brightness: faces readable, blacks not crushed to void
- [ ] Shadows: contact shadow under every character/prop
- [ ] Saturation: one accent colour leads; no neon clipping
- [ ] Light motivation: every light has a visible source
- [ ] Light vs shade colours differ; grade consistent across cuts
- [ ] Haze/depth present; background not flat
- [ ] DOF/soft focus on close-ups; hero sharp
- [ ] Captions: contrast vs background, above platform UI, synced
- [ ] Motion proof: 0.5s frame pairs differ in-scene (no PPT)
- [ ] Audio: ≈ −16 LUFS, true peak ≤ −1 dBTP, dialogue clear
- [ ] Vertical parts reframed per shot, cliffhanger endings

Fail = fix shot, re-render, re-check. Report failures honestly;
never ship a failed gate silently.
- [ ] 30 fps master (preview ≥24 fps) + motion blur/sub-frame ON
- [ ] Hook/rule visible+spoken in first 2s; first frame = poster
- [ ] New picture every 1–3.5s; twist inside category % window
- [ ] Captions match category rule (Devanagari 2–4w / one-word /
      sentence ≤7w / none for loops), synced, above platform UI
- [ ] Acting numbers checked: anticipation, holds, lag, no foot slide
- [ ] Numeric brightness: `signalstats` YAVG per shot — faces not
      crushed (raise expo/ambient and re-render if a face shot reads
      as silhouette only); caption pill fully in-frame on extracted
      frames (burned .ass, ~72–75% height)
- [ ] Preview honesty: res/spp stated; ghost/fresnel noise at
      spp ≤ 8 judged on silhouette only, texture at master spp
- [ ] Motion proof numeric: mean abs frame-diff 0.5s apart > 0 in
      every shot (ffmpeg blend=difference + signalstats), not eyeball only

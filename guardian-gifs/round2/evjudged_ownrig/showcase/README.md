# Evelyn, the Judged: showcase

Game branch `tripo-rigs-evjudged` at 85f1d14, not merged. It follows the same pattern as Evelyn Duskheart's showcase.

- `evelyn_judged_showcase_small.mp4` (11.8 MB, 79 s, with sound). It has two parts.
  - **In game.** Floor 1, zoom 8, open floor, with the hero hidden (`--hide_hero=1 --clear=1`). The camera follows her and she stays in frame. She uses all 8 abilities with her round 2 VFX, foley and voice: lunge, verdict, seal slam, scales, bound, crown bash, two-handed, sentence. Then she dies, and she is shown lying dead for 4 s.
  - **Close shots.** Blender EEVEE, all 17 clips under a slowly orbiting camera, each labelled.
- `evelyn_judged_showcase_sheet.jpg`: frames from both parts.

## Final review fixes (2026-12-08, game a4c2859 on `tripo-rigs-evjudged`)
Re-recorded with the same command (camera on her, `--hide_hero=1 --clear=1`).
- Her gold shield now reads as tarnished gold in game, with its emblem visible, instead of a flat black disc. It is re-tuned for the game in her own prop entry (metallic 0.4, roughness 0.6).
- Her sword gets metallic 0.5.
- Nothing else changed, and no light was added.

`evelyn_judged_showcase_small.mp4` is 11.9 MB. `evelyn_judged_showcase_sheet.jpg` now shows a frame every 3 s from both parts. See round2/vfx/evelyn_judged/README.md for the cause.

Last pass: the sentence now lands as a bone-white column of light, and her sword charge is drawn in front of her body.

After her death her sword and shield lie flat on the stone (see round2/vfx/evelyn_judged/README.md for the low side still). See that README for the VFX and their scores.

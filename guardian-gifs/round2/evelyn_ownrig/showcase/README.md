# Evelyn Duskheart showcase

Game branch `tripo-rigs-evelyn` at 8ec9dd1, not merged. It follows the same pattern as chained Lazarus's showcase.

- `evelyn_showcase_small.mp4` (9.8 MB, 73 s, with sound). It has two parts.
  - **In game.** Floor 1, zoom 8, open floor, with the hero hidden (`--hide_hero=1 --clear=1`). The camera follows her, so the leap and crusade landings are in shot. She uses all 8 abilities with her round 3 VFX and sound: combo, rush, parry and riposte, leap, oath, bash, wings, crusade. Then she dies, and she is shown lying dead for 4 s.
  - **Close shots.** Blender EEVEE, all 16 clips (rig b19, bake k4) under a slowly orbiting camera.
- `evelyn_showcase_contact.jpg`: frames every 3 s from both parts.

## Final review fixes (2026-12-08, game a4c2859 on `tripo-rigs-evjudged`)
Re-recorded with the same command (camera on her, `--hide_hero=1 --clear=1`) after the final review's fixes:
- Her rush leaves a soft violet wake and fading afterimages of her. The pale card and the white blocks are gone.
- Her red warnings stop at the walls.
- Her leap and crusade landings leave a plum-brown scorch that fades in 3.5 s, instead of a lasting black mark.

The close shots are the same. `evelyn_showcase_small.mp4` is 9.8 MB. See round2/vfx/evelyn/README.md.

Her death glow is gone. Two things caused it:
- the hero's level-up flash next to her;
- the shared death light sitting inside her chest.

Now she is lit only from outside. See round2/vfx/evelyn/README.md for the VFX and their scores.

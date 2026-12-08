# Malakar the Dread Executioner: his own attack effects (branch vfx-malakar)

Blood-red, the headsman's own colour (Isaac is gold, Evelyn violet, Lilith green): rose-white at the
hottest (255,234,224), crimson (238,44,46), blood (170,16,26), cooling to deep (92,8,16) over a dark
backing (34,8,10). 8 Effekseer effects (`VFX_Malakar_*`), all depth-tested 3D; none adds a light,
nothing glows on his body. Fallback: with `MALAKAR_FX=0`, without the Effekseer runtime, or in the
Classic look his old effects are drawn (tested). Only `"fx"` keys were added to mobs.json; no gameplay
value changed. His effects use their own random numbers, so the fight's are untouched (tested); the stock
execute effects' random draws were dropped with them (accepted, as for Lilith).
Axe metal: 9.5 % of the axe texture is >0.8 metallic, so no per-prop metallic key; in game the axe
reads dark steel grey, not black.

## Effects (in-game, judged from the game camera)

Scores: a fresh reviewer on the final floor 1 zoom 8 sheets (information only; 27 = 9 criteria x 3).
The sheets use fixed frame times, which miss part of the lash arc and the shackle's 0.1 s flight.
Final judge: by eye.

| move | starts at | look | score |
|---|---|---|---|
| every wind-up | his axe's edge | red heat gathers on the edge; his warnings stop at the walls | - |
| every swing | the axe itself | a dark blood ribbon under a crimson trail following the real axe | - |
| chop | where the edge bites the floor | a split of crimson light runs out along the blow, cracks, sparks, dust | 17 |
| sweep | round his feet at blade height | a flat crimson arc with a rose-white edge from his right round the front to his left, over the axe trail | 16 |
| lash | round his feet | the same arc (the clip swings the same way) | 13 |
| shackle | his left (throwing) hand | a red-hot manacle flies to the hero and bites with an impact (star, sparks, cracks) | 12 |
| march | where each chop lands | a red impact per chop: rose-white star, sparks, glowing cracks, chips, dust | 20 |
| charge | his feet, every 1.3 m | a red scouring wake behind him along his run | 14 |
| execute | the target circle | crimson flash and ring, cracks, then his own dark-red scorch, gone by 3.5 s | 22 |
| chains | along each chain | each chain burns blood-red along the floor for its linger; no stock orange cracks | 22 |

Rounds: 1 (all effects), 2 (impacts and cleave bolder and bigger; arc darker band and deeper crimson;
lash on the one arc), 3 (the arc: it was drawn face down and never seen from the game camera; now face
up, starting at his right and running round the front to his left as both clips swing, reaching past a
hero in reach).

## What is here

- `clips/malakar_<move>_floor1_zoom8.mp4`, `..._floor7_zoom12.mp4`: before (old look, left) | after
  (right), in-game, with sound.
- `malakar_before_after_phone.mp4`: every move before then after, floor 1 zoom 8, with sound.
- `review_scores.json`: the reviewer's scores, worst criterion and suggested fix per effect.
- `showcase/`: camera on him, hero hidden, room cleared, every move then his death, his new look,
  plus a contact sheet.

## Seen in game / accepted minors

- Sweep and lash swing directions checked against the clips (axe-edge track through each clip): both
  go from his right round the front to his left, so both use one arc (the second, reversed arc was dropped).
- Chop: the split reads as a run of red pulses along the line more than one continuous crack, most of
  all at zoom 12 (reviewer agrees). Left as is (round limit).
- Shackle: in these takes the hero stands at his feet, so the manacle's flight lasts ~0.1 s and mostly
  the bite reads. A chain from his left hand trails away from the hero during the throw; that is
  the existing chain, not changed here.
- Lash: the arc is brief and the stock hit flash on the hero sits on top of it at contact.
- Charge: the wake reads as a bright streak behind him rather than a wide scoured groove (reviewer).
- The large white/gold starburst and red tint on the hero when hit are the game's stock hit feedback.

## Fixes along the way (branch vfx-malakar)

- His effect timers no longer capture freed objects (they hold instance ids), and the charge's stride
  marker no longer logs a missing-meta error.

## Tests

Full run (the 15 groups plus wall_debris, vfx_lilith, vfx_malakar), no Blender, Godot lock held:
ALL TESTS PASSED (502 checks, 292 s). Game commits on vfx-malakar: c502f57, 546c211 (on top of the WIP 1edacb3).

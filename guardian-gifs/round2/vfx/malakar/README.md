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

Scores: a fresh reviewer on the final floor 1 zoom 8 sheets (information only; 27 = 9 criteria x 3). Round 2
rescored the four core axe moves; the other four are unchanged since round 1. Final judge: by eye.

| move | starts at | look | score (r1 -> r2) |
|---|---|---|---|
| every wind-up | his axe's edge | red heat gathers on the edge; his warnings stop at the walls | - |
| every swing | the axe itself | a dark blood ribbon under a crimson trail following the real axe | - |
| chop | where the blade bites the floor | a heavy impact at the axe head (rose-white star, cracks, stone chips, dust), then ONE continuous crimson crack races out along his line in 0.13 s (jagged, with branch cracks, stops at walls), white-hot for 0.6 s, cools to a dark scar and is gone by 2.2 s; sparks, chips and dust thrown along it | 17 -> 24 |
| sweep | the axe head's path round him | a wide crimson crescent ribbon lying face up at blade height, from his right round the front to his left, following the axe head (time-driven where the clip lags); dark rim, hot white-crimson edge; held 0.38 s then dissolves from its tail. The hit sparks land on the arc where it meets the hero, in place of the shared white/gold hit flash | 16 -> 19 |
| lash | the same | the same ribbon with a thinner band, wider swing (170) | 13 -> 18 |
| shackle | his left (throwing) hand | a burning chain of glowing links with a red-hot manacle on its end flies along the real path to the hero (at least 0.16 s even at his feet), a binding flash on the hero, a loop of glowing links bound round them, the chain held taut ~0.45 s, then let go (seen ~0.65 s in all) | 12 -> 21 |
| march | where each chop lands | a red impact per chop: rose-white star, sparks, glowing cracks, chips, dust | 20 |
| charge | his feet, every 1.3 m | a red scouring wake behind him along his run | 14 |
| execute | the target circle | crimson flash and ring, cracks, then his own dark-red scorch, gone by 3.5 s | 22 |
| chains | along each chain | each chain burns blood-red along the floor for its linger; no stock orange cracks | 22 |

Rounds: 1 (all effects), 2 (impacts and cleave bolder and bigger; arc darker band and deeper crimson;
lash on the one arc), 3 (the arc face up), round 2 of the core moves (this one): the chop's split, the sweep's
and lash's arc and the shackle's chain are now real meshes in the game (`MalakarMarks`), driven each frame from
the blow; the old dotted split and flat Effekseer arc are gone (VFX_Malakar_Arc is no longer played), a new
VFX_Malakar_Hit lands the swing's sparks on its arc and the shackle's binding flash.

## What is here

- `clips/malakar_<move>_floor1_zoom8.mp4`, `..._floor7_zoom12.mp4` (chop, sweep, lash, shackle re-cut after the core-move round): before (old look, left) | after
  (right), in-game, with sound.
- `malakar_before_after_phone.mp4`: every move before then after, floor 1 zoom 8, with sound.
- `review_scores.json`: the reviewer's scores, worst criterion and suggested fix per effect.
- `showcase/`: camera on him, hero hidden, room cleared, every move then his death, his new look,
  plus a contact sheet.

## Seen in game / accepted minors

- Seen at zoom 8 (floor 1) and zoom 12 (floor 7), frame by frame round each blow. All four core moves now read at
  game speed as his own: the crack, the crescent, the chain.
- Sweep and lash swing from his right round the front to his left (axe-head track through both clips). The sweep's
  axe goes round in ~6 frames, so the ribbon is complete within a frame or two of the axe; the lash clip barely moves
  the axe sideways (it stays raised), so its arc is driven by time over the gameplay cone (accepted).
- Accepted minors (reviewer, information only): the chop's dust puff reads olive-brown next to the crimson;
  the sweep's crescent holds whole before it dissolves rather than eroding as a wake; the lash is close to the
  sweep in look (thinner band only); the shackle's links read a little like white outlined loops at zoom 8.
- The hero's solid red tint when hit is the stock damage feedback; the red warning bands are his telegraphs.
- His model's own iron chain still trails away from the hero during the throw (model left alone); the new
  burning chain is the bright, thick one that reaches the hero.
- The shackle hits the hero at the throw (gameplay), so the hero tints red a moment before the manacle arrives.
- Charge: the wake reads as a bright streak behind him rather than a wide scoured groove (round 1, unchanged).

## Fixes along the way (branch vfx-malakar)

- His effect timers no longer capture freed objects (they hold instance ids), and the charge's stride
  marker no longer logs a missing-meta error.

## Tests

Full run (the 15 groups plus wall_debris, vfx_lilith, vfx_malakar), no Blender, Godot lock held:
ALL TESTS PASSED (510 checks, 288 s), after the round on the core moves. Game commits on vfx-malakar: c502f57, 546c211 (on top of the WIP 1edacb3), 178547f (core axe moves).

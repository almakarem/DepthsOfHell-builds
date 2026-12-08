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
| chop, sweep, execute | the axe itself | a soft, feathered dark blood ribbon under a crimson trail following the real axe through the blow only (never a flat card; none on the lift or the march) | - |
| chop | where the blade bites the floor | a heavy impact at the axe head (rose-white star, cracks, stone chips, dust), then ONE continuous crimson crack races out along his line in 0.13 s (jagged, with branch cracks, stops at walls), white-hot for 0.6 s, cools to a dark ember-brown and black scar with grain and is gone by 2.2 s; sparks, chips and dust thrown along it | 17 -> 24 |
| sweep | the axe head's path round him | a wide crimson crescent ribbon lying face up at blade height, from his right round the front to his left, following the axe head (time-driven where the clip lags); dark rim, hot white-crimson edge; rounded to a point at both ends; held 0.38 s then dissolves from its tail. The hit sparks land on the arc where it meets the hero, in place of the shared white/gold hit flash | 16 -> 19 |
| lash | his left hand (the chain on it) | his axe stays raised; a burning whip of glowing links leaves his left hand (following the hand bone every frame), its tip lashes across the 170-degree cone from his right to his left cutting a thin white-hot streak, sparks where it meets the hero, then it is pulled back (final review fix; not rescored) | 13 -> 18 |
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

- `clips/malakar_<move>_floor1_zoom8.mp4`, `..._floor7_zoom12.mp4` (lash, march, execute, sweep, chop re-cut after the final review fixes): before (old look, left) | after
  (right), in-game, with sound.
- `malakar_before_after_phone.mp4`: every move before then after, floor 1 zoom 8, with sound.
- `review_scores.json`: the reviewer's scores, worst criterion and suggested fix per effect.
- `showcase/`: camera on him, hero hidden, room cleared, every move then his death, his new look,
  plus a contact sheet (the head before the scene is set is cut, so it opens on him alone).
- `final_fixes/`: before/after stills of each final review fix.

## Seen in game / accepted minors

- Seen at zoom 8 (floor 1) and zoom 12 (floor 7), frame by frame round each blow. All four core moves now read at
  game speed as his own: the crack, the crescent, the chain.
- The sweep swings from his right round the front to his left (axe-head track through the clip); its axe goes
  round in ~6 frames, so the ribbon is complete within a frame or two of the axe. The lash clip keeps the axe
  raised and flings the left arm out, so the lash is the chain on his left hand (final review fixes).
- Accepted minors (reviewer, information only): the chop's dust puff reads olive-brown next to the crimson;
  the sweep's crescent holds whole before it dissolves rather than eroding as a wake; the shackle's links read a little like white outlined loops at zoom 8.
- The hero's solid red tint when hit is the stock damage feedback; the red warning bands are his telegraphs.
- His model's own iron chain still trails away from the hero during the throw (model left alone); the new
  burning chain is the bright, thick one that reaches the hero.
- The shackle hits the hero at the throw (gameplay), so the hero tints red a moment before the manacle arrives.
- Charge: the wake reads as a bright streak behind him rather than a wide scoured groove (round 1, unchanged).

## Fixes along the way (branch vfx-malakar)

- His effect timers no longer capture freed objects (they hold instance ids), and the charge's stride
  marker no longer logs a missing-meta error.

## Final review fixes

The final independent review's must-fix items and two borderline ones. Before/after stills of each fix
(previous round left, now right, floor 1 zoom 8, game camera) are in `final_fixes/`.

1. **Lash comes from the chain on his left hand** (`final_fixes/1_lash_from_his_left_hand.jpg`). His lash clip
   keeps the axe raised and flings the left arm out, so the old crescent at floor level had nothing on its
   path. Now (`MalakarMarks.Lash`) a burning whip of glowing links leaves his left hand, re-read from the hand
   bone every frame, and its tip lashes across his 170-degree cone from his right to his left. The tip cuts a
   thin white-hot streak through the air (tapered both ends), the sparks land where the tip meets the hero,
   then the chain is pulled back to his hand. It is thrown in the wind-up so the tip crosses his aim as the
   blow lands; the clip and the gameplay are unchanged. The axe draws no trail on the lash (it doesn't move).
2. **The axe trail never makes cards** (`2_trail_march_overhead.jpg`, `2_trail_execute.jpg`). The trail now
   draws only the blow itself, from 0.3 s before it lands, on the chop, the sweep and the execute; the march's
   chops are carried by their impacts and draw no trail (its wind-up lifts and its overhead snap made the panes).
   His own trail class (`MalakarFx.MalakarTrail`; the hero's shared WeaponTrail is untouched): every edge
   feathered (clear at tip and grip), each run tapered and narrowed at its head and tail; a frame where the axe
   head jumps further than 1.5 m x his scale starts a new run instead of a pane; the axe being lifted draws
   nothing; the part above his head fades out (nothing goes up out of frame) and the part at the floor fades
   (no hard line where the stone cuts it); a ribbon seen edge on fades (no sliver); once the axe stops, what
   is left fades three times as fast (no sliver along the resting haft). On the sweep it still reads as a
   soft crimson smear behind the axe. The wind-up heat on his edge also hides while the edge is down by the
   floor, so its glow is never cut by the stone.
3. **Showcase opening.** The showcase script now cuts the head automatically: it starts 0.1 s after the
   recorder's first move has re-placed him in the cleared spot (hero hidden, camera on him). The HUD, minimap,
   floor title, wide shot and the hero in the first room are gone; the first frame shows only him.
4. **Crescent's leading end** (`4_sweep_leading_end.jpg`): rounded off to a point like its tail, and the
   dark outline is softer. (The lash no longer draws a crescent.)
5. **The chop's cooled scar** (`5_chop_cooled_scar.jpg`): cools from crimson to a dark ember-brown and black
   scar with grain, not a flat mid-red strip, before it fades by 2.2 s.

Unchanged as asked: the chains' snap flash, the shared death flash, the stock red warnings, the hero's red
tint at the throw, his model's chain, the recorder re-placing him; and everything that passed (chop crack
and impact, sweep crescent look, shackle, march impacts, execute, chains, charge). No light added, no body
glow, warnings FloorClip-ed, his own RNG, the fallback, no gameplay value changed.

Seen in game (floor 1 zoom 8 and floor 7 zoom 12, frame by frame round each blow): the lash's chain leaves
his left hand and whips across the cone to the hero; no red panes, slivers or detached shapes on the march,
execute, chop or sweep; the sweep crescent ends in a point; the chop's scar goes dark brown-black.
Clips re-cut: lash, march, execute, sweep, chop on both floors; the phone cut and the showcase re-cut.

## Tests

Full run (the 15 groups plus wall_debris, vfx_lilith, vfx_malakar), no Blender, Godot lock held:
ALL TESTS PASSED (513 checks, 280 s), after the final review fixes. Game commits on vfx-malakar: c502f57, 546c211 (on top of the WIP 1edacb3), 178547f (core axe moves), d157cb5 (final review fixes).

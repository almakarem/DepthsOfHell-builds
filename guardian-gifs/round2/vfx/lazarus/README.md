# Lazarus (unchained): his own attack effects (branch vfx-lazarus)

Grave-light, cold soul-blue over black grave soil (Isaac is gold, Evelyn violet, Lilith green, Malakar crimson):
bone-white at the hottest (232,248,255), pale (168,226,255), soul blue (78,182,246), grave (36,110,198), deep
(16,48,108) over a dark backing (8,16,30). 10 Effekseer effects (`VFX_Lazarus_*`), all depth-tested 3D; none adds a
light, nothing glows on his body. Fallback: with `LAZARUS_FX=0`, without the Effekseer runtime, or in the Classic look
his old effects are drawn (tested). Only `"fx"` keys were added to mobs.json on his 9 abilities; no gameplay value
changed. His effects use their own random numbers, so the fight's are untouched (tested). `lazarus_chained` is not
touched (a separate, later job).
Props: lazarus_axe and lazarus_shield have 0 % of their pixels >0.8 metallic, so no per-prop metallic key.
His warnings are opted into FloorClip (they stop at walls); his landing and grave marks are his own fading cold scorch
(grave-dark with a blue ragged rim, gone by 3.5 s), not the stock lasting black mark.

## Effects (in game, judged from the game camera)

Scores: a fresh independent reviewer on the final floor 1 zoom 8 sheets (information only; 27 = 9 criteria x 3).
Final judge: by eye. Full reviewer notes in `review_scores.json`.

| move | starts at | look | score |
|---|---|---|---|
| every wind-up | the axe edge (chop, toss, whirl), the axe butt (roots), his left hand (graves, summon) | grave-light gathers on the casting part, riding it frame by frame | - |
| chop | where the axe bites the floor | soul-blue impact at the axe head (bone-white star, rune ring, cracks, chips), his own hit on the hero; the axe trail is his own feathered trail (no hard-edged panes); no stock arc. The combo's second chop is re-told | 20 |
| guard | his shield's face | a grave-light ward sitting on the shield (rim ring, turning runes, wisps); a blocked blow flares on the face | 12 |
| toss | the axe head | grave earth flung off the axe head along the cone: soul flare, dark clods and bone chips, a bright soul-blue wake on the floor, grey grave dust, landing as a dark fan that fades | 16 |
| roots | the axe butt's point on the floor | dark crystal roots with soul-blue light burst up along his line, piece by piece outward, stopped at walls | 25 |
| burrow | his feet | a grave opens as he sinks, furrows torn over him while he tunnels, he bursts out of a grave and leaves his cold scorch | 22 |
| charge | his shield / his feet | the ward on his shield through the rush, furrows behind him every 1.3 m; warnings stop at walls | 17 |
| summon | his left hand -> each spot | grave-light in his left hand (no stock purple burst), a soul wisp flies to each spot and a small grave opens where each dead one rises | 19 |
| graves | his left hand -> each circle | a wisp leaves his left hand for each grave, timed to land at its burst; each grave bursts in blue and leaves his scorch (no stock cracks, debris or chains) | 23 |
| whirl | the axe / his feet | his trail through the spin and a soul-blue ring round him; no stock slash arc | 17 |

Rounds (2 of the 3 allowed): first look (all effects, seen at floor 1 zoom 8); round 1 (toss much bolder, roots
darker edges, ward softer, furrow wider; the first take after it still showed the old builds because Godot had not
re-imported them, so it was imported and taken again); round 2 (this one): the ward made smaller and dimmer so it sits
on the shield instead of a bright disc hiding it, and the toss's wake brighter and longer, with grey grave dust and more
soul motes so it reads on the dark floor.

## What is here

- `clips/lazarus_<move>_floor1_zoom8.mp4`, `..._floor7_zoom12.mp4`: before (old look, left) | after (right), in game,
  with sound.
- `lazarus_before_after_phone.mp4`: every move before then after, floor 1 zoom 8, with sound.
- `review_scores.json`: the reviewer's scores, worst criterion and suggested fix per effect.
- `showcase/`: camera on him, hero hidden, room cleared, opening on him alone, every move then his death, plus a
  contact sheet.

## Seen in game / accepted minors

- Seen at zoom 8 (floor 1) and zoom 12 (floor 7), frame by frame round each move. Chop, roots, burrow, graves and
  summon read at game speed as his own: the blue bite, the root line, the graves. Every effect rides the casting part
  (axe edge, axe butt, shield face, left hand) frame by frame. The axe trail is the feathered trail with no panes.
- The chop's axe trail is faint (an overhead chop seen nearly edge-on); the bite carries the move.
- Guard: the ward lies flat on the shield face, so when the shield is seen edge-on (as in the showcase, with no hero to
  face) it shows only as a thin cyan rim (reviewer's lowest score, 12). Face-on (charge, most guards at the hero) it
  reads clearly.
- Toss: reads as a soul flare at the axe head, dark clods and chips and a short bright wake; when the hero is close the
  wake looks short. At zoom 12 the wake reads along the cone.
- Whirl: a steady soul-blue ring round him rather than arcs that turn with the spin.
- Charge: the furrows behind him are small next to the bright ward.
- The orange beam in some clips and the small skeletons are his minions' stock attacks, not his effects. The hero's
  solid red tint when hit is the stock damage feedback; the red floor shapes are his stock warnings.

## Fixes along the way

- `LazarusFx.stop` (called as he dies) tested `is CombatVfxHandle` on a ward handle that could already be freed,
  which printed a SCRIPT ERROR at his death in a take; every such check now tests `is_instance_valid` first.

## Tests

Full run (the 15 base groups plus vfx_evelyn, vfx_evjudged, wall_debris, vfx_lilith, vfx_malakar and vfx_lazarus),
no Blender, Godot lock held, failing on SCRIPT ERROR / Parse Error: ALL TESTS PASSED (594 checks, 336 s), on the final
code. Game commits on vfx-lazarus: 0863e10 (WIP: LazarusFx, 10 effects, the vfx_lazarus test), f76f9b6 (round 2 and
the freed-handle fix); b6734ed (the Evelyn scorch-fade test fix) is a separate commit on the same branch.

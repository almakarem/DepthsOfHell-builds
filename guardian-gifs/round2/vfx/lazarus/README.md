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
| guard | his shield's face | round 3: a 3D dome of grave-light standing out of the shield's face (bright along its silhouette, a ripple running over it), a soft halo round the rim that always faces the camera and wisps orbiting the rim, over the runes on the face; reads from every side, edge-on too; a blocked blow flares on the face | 12 (before round 3) |
| toss | the axe head | grave earth flung off the axe head along the cone: soul flare, dark clods and bone chips, a bright soul-blue wake on the floor, grey grave dust, landing as a dark fan that fades | 16 |
| roots | the axe butt's point on the floor | dark crystal roots with soul-blue light burst up along his line, piece by piece outward, stopped at walls | 25 |
| burrow | his feet | a grave opens as he sinks, furrows torn over him while he tunnels, he bursts out of a grave and leaves his cold scorch | 22 |
| charge | his shield / his feet | the same 3D ward on his shield through the rush, furrows behind him every 1.3 m; warnings stop at walls | 17 (before round 3) |
| summon | his left hand -> each spot | grave-light in his left hand (no stock purple burst), a soul wisp flies to each spot and a small grave opens where each dead one rises | 19 |
| graves | his left hand -> each circle | a wisp leaves his left hand for each grave, timed to land at its burst; each grave bursts in blue and leaves his scorch (no stock cracks, debris or chains) | 23 |
| whirl | the axe / his feet | round 3: two arcs of grave-light that turn with the axe through the spin (re-read from the axe every frame), pale soul-blue at the axe (final review: its head fades to nothing and thins to a soft point, edges feathered, no white pane) and fading behind it into soul blue, one at the axe head's height and a fainter one over the floor; his trail, a dark scoured ring and dust at his feet; the old steady ring is gone; no stock slash arc | 17 (before round 3) |

Rounds (all 3 allowed): first look (all effects, seen at floor 1 zoom 8); round 1 (toss much bolder, roots
darker edges, ward softer, furrow wider; the first take after it still showed the old builds because Godot had not
re-imported them, so it was imported and taken again); round 2 (this one): the ward made smaller and dimmer so it sits
on the shield instead of a bright disc hiding it, and the toss's wake brighter and longer, with grey grave dust and more
soul motes so it reads on the dark floor; round 3 (the last, guard and whirl only, approved by the coordinator): the
ward is real 3D geometry (dome, camera-facing halo, orbiting wisps; game meshes `LazarusFx.WardShell`) and the whirl's
ring is replaced by arcs that turn with the axe (`LazarusFx.WhirlArcs`; the azure ring layer left VFX_Lazarus_Whirl).
Both are unshaded and additive and test the depth buffer; no Light3D, and nothing on his body's materials. Scores are the
reviewer's from before round 3 (not rescored).

Final-review fixes (verdict FIX; everything else passed): (1) the whirl arc's leading end was an opaque white
square-cut pane at zoom 8 and 12; its alpha now fades to 0 over the leading 15 %, its width rounds off to a point
there, both edges are feathered along the bright head third, and its brightest colour is pale soul-blue (158,219,255)
instead of white. (2) A regular grid of white dots sat on the chop's bite and on every grave (graves, summon, burrow)
for about 0.3 s: the rising souls drew their texture, a 4x4 sheet of sixteen wisps, whole, so each soul was a 4x4
grid of dots. Each soul now holds one random wisp of the sheet (VFX_Lazarus_Impact and VFX_Lazarus_Grave rebuilt,
synced and re-imported before the takes). (3) The ward's halo and wisps are no longer drawn more than 3 cm behind
the shield's face, so edge-on no teal lands on its back or his forearm (the dome was already all in front).
Seen at floor 1 zoom 8 and floor 7 zoom 12, frame by frame: the whirl's head is a soft pale-blue tip turning with the
axe, with no pane; the chop's bite and the graves show single soul wisps, with no lattice. All clips, the phone cut
and the showcase are re-cut from fresh takes (old look and new look, both floors). The other sheet textures drawn
whole (grave dust T_AmsaDust on the furrow and toss decals, T_AmsaWind in the whirl's dust) show no repeated
shapes in game (they read as dark smudges), so they are left as they are.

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
- Guard (round 3): seen face-on (floor 1 zoom 8) the dome reads as a lit lens on the shield with wisps on its rim;
  seen edge-on (floor 7 zoom 12, and the charge in the showcase) it stands out of the shield as a bright lens, where it
  used to be a thin cyan rim. The halo is soft and only shows at the rim. His body next to the shield is not brightened: the
  mean brightness of his ribs beside the shield stays 55.7-58.1 from +1.0 s to +3.25 s while the ward fades out from
  +2.9 s (floor 1 zoom 8 guard).
- Toss: reads as a soul flare at the axe head, dark clods and chips and a short bright wake; when the hero is close the
  wake looks short. At zoom 12 the wake reads along the cone.
- Whirl (round 3, final review): the arcs follow the axe round him at game speed at both zooms, pale blue with a soft
  tapered head; they read fainter than before on the pink floor.
- Charge: the furrows behind him are small next to the bright ward.
- The orange beam in some clips and the small skeletons are his minions' stock attacks, not his effects. The hero's
  solid red tint when hit is the stock damage feedback; the red floor shapes are his stock warnings.

## Fixes along the way

- `LazarusFx.stop` (called as he dies) tested `is CombatVfxHandle` on a ward handle that could already be freed,
  which printed a SCRIPT ERROR at his death in a take; every such check now tests `is_instance_valid` first.

## Tests

Full run (the 15 base groups plus vfx_evelyn, vfx_evjudged, wall_debris, vfx_lilith, vfx_malakar and vfx_lazarus),
no Blender, Godot lock held, failing on SCRIPT ERROR / Parse Error: ALL TESTS PASSED (602 checks, 320 s) on the final
code after the final-review fixes, merged with tripo-rigs bde3513 (Malakar's 3D chains; vfx_malakar includes its chain
checks). vfx_lazarus also checks that the whirl arc's head alpha is 0 at the tip and its width 0 there, its edges are
feathered, its peak colour is pale blue not white, the souls of the bite and the graves hold one cell of their sheet,
and the ward's halo is cut at the shield's face plane. Earlier, on round 3: 596 checks, 326 s. vfx_lazarus now also checks that the ward is a 3D dome standing out of the shield's face (0.48 m deep in
the test) with a camera-facing halo and orbiting wisps and no light, and that the whirl arcs' head stays on the axe as
he spins (0.0 rad off at four turns). One earlier run of the full suite failed two Behemoth checks ("the inferno's vents
rise as columns of fire"), a frame-counting test, while a video encode ran alongside it. Those checks passed in the run
before it and in this clean re-run; no Lazarus check failed.

Game commits on vfx-lazarus: 0863e10 (WIP: LazarusFx, 10 effects, the vfx_lazarus test), f76f9b6 (round 2 and the
freed-handle fix), 1ceb198 (round 3: the 3D ward, the whirl arcs, the tests), 3865dc6 (final review: whirl arc head, souls lattice,
ward halo cut), 9c826e9 (merge of tripo-rigs bde3513); b6734ed (the Evelyn scorch-fade test fix)
is a separate commit on the same branch.

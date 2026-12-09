# Ravus the Vengeful Specter: his own attack effects, voice and foley (branch tripo-rigs-ravus)

Ghost-ash: the drained moon-pale light of a hanged man's ghost, near colourless on purpose (Isaac is gold, Evelyn
violet, Evelyn Judged bronze, Lilith green, Malakar crimson, Lazarus soul-blue, lazarus_chained chain-teal). Ink-black
grave-smoke (3,4,5 %) under ash-grey (128,140,158 at most in the 3D marks) with one thin pale edge (184,196,214); the
Effekseer layers peak at (140,143,148) and none at white. 8 Effekseer effects (`VFX_Ravus_*`, made from Lazarus's
and drained, then dimmed by hand in round 3) plus game meshes in `scripts/combat/ravus_fx.gd` (`RavusFx`): his cut's
crescent, his real three-strand hemp rope and nooses, his wanted poster, the rings of his wail, his own fading scorch.
All are real 3D and test the depth buffer; no Light3D; nothing on his body's materials (tested: his body is never
self-lit). Fallback: with `RAVUS_FX=0`, without the Effekseer runtime, or in the Classic look his old effects are drawn
(tested). Only `"fx"` keys were added to mobs.json; no gameplay value changed; his effects use their own random
numbers (tested). Code at 17145a1 (tripo-rigs-ravus; rig b12 89c3200) on top of the approved sabre arm (bake k7, e1741b2).

Props: ravus_sabre "metallic": 0.5 in data/mob_models.json (51 % of its pixels were >0.8 metallic).
Warnings: all his telegraphs opt into FloorClip (they stop at walls). Marks: his own fading scorch (ash rim round a
slate middle, at most 42 % opaque, gone by 3.2 s), never the stock lasting black mark.

## The chest orb (removed)
The round-2 wind-up on his chest (phase, count) and head (wail) was VFX_Ravus_Charge at 1.8x with a glow, a bone-white
flare and bright specks: a white orb sitting on him. The phase's burst off his chest was VFX_Ravus_Wisp played in
place (a soul glow with a white heart): a second orb. Both are gone. On his body the wind-up is now
**VFX_Ravus_Shroud**: ink grave-smoke curling off the part, ash wisps (T_AmsaSouls 4x4 flipbook) tearing loose and
drifting up, a few dim strands; no glow, no flare, no white point; Add layers under half alpha and emissive under 1.
The phase sheds the same smoke off his chest, left behind as he rushes. VFX_Ravus_Charge (sabre point, left hand) lost
its bone-white point and half its glow. Test vfx_ravus: "the wind-ups on his body (chest, head) are grave-smoke, never a
lit orb".

## Effects (in game, judged from the game camera)
Scores: one fresh independent reviewer (vfx-review rubric) on floor 1 zoom 8 sheets of the round-3 iteration take,
before the round-3 polish below (information only; 27 = 9 criteria x 3; final judge by eye). Full notes in
`review_scores.json`. The polish answered its main points (white on and near him, olive earth, still poster).

| move | starts at | look | score |
|---|---|---|---|
| every wind-up | his sabre's point (cuts, gallows: dim ghost-ash charge); his left hand (wanted, mist, nooses), his chest (phase, count) and head (wail): grave-smoke (Shroud), no light | rides the part frame by frame (test: 0.000 m off while the point moved 2.17 m) | - |
| cuts | his blade / round him | his sabre's feathered ink+ash trail through the three blows; a see-through crescent of torn grave-smoke with one thin ash-pale edge per blow, cut round him; the bite and his fading scorch on the floor, cold sparks on the hero | 18 ship |
| phase | his chest / his feet | he sheds grave-smoke off his chest and goes thin; a grave opens where he leaves; grey furrows torn behind him every 0.9 m; mist settles and his scorch where he stops | 17 revise |
| wanted | his left hand -> over the hero | a grey soul from his hand to over the hero, his poster (a parchment with a noose, swaying on its nail) over their head and a ring at their feet that follow them | 17 revise |
| nooses | his left hand -> each circle | real three-strand hemp ropes thrown from his hand (read every frame), each noose dropped round its circle and drawn tight, held through the root, pulled back; a small grave and scorch where it lands | 18 revise |
| mist | his feet -> behind the hero | he goes in grave-mist and a whirl of grey dust, a soul streaks to the spot, he comes out of a grave there; dim ash cracks, no lightning | 20 revise |
| wail | his head -> the floor | three thin ash rings of his scream pushed from his head out and down over the floor, a dark scoured ring and grey dust round him | 20 ship |
| gallows | his sabre's point -> over each circle | dim souls flung off the point up over every circle, a noose dropping out of the dark onto each on a rope that rises out of sight, drawn tight, held, hauled up | 19 revise |
| count | his chest / his feet | as the phase, for each dash of the count | 16 revise |

At zoom 8 (floor 1 and floor 7) the cuts read at game speed as grey crescents round him with the hero visible through
them; the ropes and posters read; the graves read as grey pits. At zoom 12 (floor 7) the cuts still read as pale-grey
arcs; the wail rings and ropes read; the chest/hand smoke is not visible (by design: no light). Nothing white sits on
him in the final takes; his sabre's point carries a small dim grey charge.

## Rounds (3 allowed, 3 used)
- Round 1 (judged floor 1 zoom 8, on the old clips): effects dimmed (were white discs), dash trail darker (hard white
  streak), cut crescent darker (white slab), rope thicker hemp (thin black line).
- Round 2 (code from the paused worker, first judged here on the k7 clips, floor 1 zoom 8): still a pale opaque
  crescent slab with a stepped inner edge, white lightning cracks and a white column in every grave (mist, phase,
  nooses, gallows), a white streak along the floor behind the dash (the furrow's vein), white dots of the souls on his
  body (gallows), the white chest orb, thick flat wail rings.
- Round 3 (the last): the chest orb replaced by VFX_Ravus_Shroud; his cut has its own see-through shader on
  Malakar's crescent geometry (torn grave-smoke streaks, ink at his side, ash body, a thin pale edge, feathered both
  sides; band narrowed to the outer half of the reach); every Effekseer layer above 1.0 emissive cut to 62 %, his
  bone-white core (166) to 140, the crack decals to a dim ash at 60 % alpha, the grave's flash and light column
  dimmed; the wail rings thinner and half as opaque; the scorch lighter; the rope now follows his hand after the
  skeleton's pose is applied (it lagged a frame in fast swings: test failed on the k7 clips, passes now).
- Round 3 polish, from the independent review of the round-3 iteration take (no new round of judging; the final
  takes show it): the wind-up on his left hand (wanted, mist, nooses) is the Shroud's smoke too, so nothing lit sits
  anywhere on him; the souls' heart and glow and the landing stars of the nooses and gallows dimmed to ash; his grave
  earth, dust and clods cold grey instead of brown (they read olive-green on his floors); the cut's edge and the wail
  rings pushed down from pale to ash-grey; his poster sways on its nail.

## Sound
Re-checked against the k7 clip events (data/guardian_events/ravus.json, rebuilt with the sabre fix): every event of
every clip resolves to a sound with files. The new whooshes (cuts 4, mist 2, nooses 1, roar 2) take his sabre whoosh
(gd_whoosh_sabre) or, in the roar, the coat swish; count's whoosh moved to 1.4 s; gallows keeps the coat whoosh.
Voice kit: vox_ravus_* (grunt, hurt, roar, breath, death, last breath) and 3 shouts for each of his 8 moves and the
enrage (mobs.json). Foley: tools/derive_guardian_foley.py (ghost boots, sabre ring, phase whisper, wail layer, rope
snap and creak, poster, mist hiss, bell, coat, the dropped sabre). Test clip_events passes. Every clip here has sound.

## His death and the marks of blows (fix after the coordinator's zoom-8 check)
- **Death mist:** the pale white-blue cloud lying at his feet through his death was the stock death splat of his
  "blood" (Enemy._die -> Remains.blood, mobs.json "blood" #8090a8: unshaded, fully opaque, never fades). Now, in his
  own look only (Ravus._die; stock with RAVUS_FX=0 or Classic), no lasting splat is left: dim grave-smoke (the Shroud,
  no glow) tears off his hips, chest and shins as he falls, fed 0.6 s and gone by about 1.5 s; the stock pale-blue
  chips a ghost throws at death are slate. Feet box at zoom 8, floor 7 (showcase take, 570,310-710,410): from +2 s
  to the end peak 178 / p99 176 / mean 122 before, peak ~205 / p99 136 / mean 66 after (the peak after is a lit
  stone edge, not a mark); at +1.25 s peak 254 / mean 160 before, 196 / 59 after. `ravus_death_before_after.jpg`
  (top before, bottom after, 34.0-37.0 s).
- **Marks of blows on him:** the same pale splat was left under him by blows (45 % of hits). In his own look the
  mark is his dim slate (RavusFx.HIT_MARK #2b2f37, half opaque); the sparks of a blow keep his colour. In-game take,
  floor 7 zoom 8, hero visible, 10 blows: splat area peak 202-208 / p99 165-175 before (RAVUS_FX=0), peak 166-182 /
  p99 123-129 after (same box; 105-106 p99 before any blow). `ravus_hit_mark_before_after.jpg` (left before, right
  after, after the 10th blow).
- **The reddish-orange patch** on the floor near him in the showcase (opening, wanted, nooses, gallows, count) is the
  level's floor: the ground shader's dirt patch (data/ground.json theme "patch") under the room's warm lamps. It is
  there from the first second of the RAVUS_FX=0 before takes too. Not his; left.
- Tests: vfx_ravus (new: his death is smoke off his body with no lasting pale mark, let go within 0.8 s; blows leave
  his slate mark, the stock mark with RAVUS_FX=0, the sparks keep his colour), clip_events, guardian_death_props,
  second_circle_guardians, vfx: ALL TESTS PASSED, 0 SCRIPT ERROR. Showcase re-recorded (same setup).

## Accepted minor
- His body reads as a lit, see-through blue-violet figure in some frames (most in wanted, mist, gallows): it is his
  ghost material (mobs.json alpha over the floor), the same in the BEFORE takes; no effect touches his materials
  (test). Left for the coordinator.
- The phase and count furrows still read dark olive on floor 7's blue floor (the painted dust texture under grey).
- The chest and hand smoke is hard to see at zoom 12 (it carries no light on purpose); the warnings carry the tell.
- The gallows' hanged ropes stay solid until they are hauled up (they show the root, which is gameplay).
- A small dim grey point on his sabre's tip during the cuts and gallows wind-ups.
- The white ring at the hero's feet in the phase, count and wanted (and the showcase's hidden hero) is the game's own
  hero marker, not his effect.
- The independent scores predate the polish and were not re-scored (3 rounds used).

## Files
- clips/: ravus_<move>_floor1_zoom8.mp4, _floor7_zoom12.mp4, _floor7_zoom8.mp4: BEFORE (RAVUS_FX=0, his old look) |
  AFTER side by side, the AFTER take's sound; b12 rig + k7 clips, seed 11.
- ravus_before_after_phone.mp4: each move before then after, floor 1 zoom 8 and floor 7 zoom 12, with sound.
- review_scores.json: the independent review.
- Showcase: ../../ravus_ownrig/showcase/ravus_showcase.mp4 (+ contact sheet): floor 7 zoom 8, hero hidden, clear
  room, every move with his effects and sound, then his death.

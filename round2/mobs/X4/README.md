# X4, the Glutton (tripo-mobs-x4)

Serves `glutton` (mobs.json scale 1.25). Body 2.35 rig units x entry scale 0.681 x 1.25 = 2.0 m. 18,999 triangles,
no stock animations, no emissive (checked: no emissiveFactor / KHR_materials_emissive_strength), material double-sided.

## Rig
- rig_a `mob_x4` (JOINTS/FEAT), then `tools/mob_tripo/x4_belly.py`: a `belly` bone under spine (graded weights over
  the belly and the bib apron), hip_forward cap opened to 45, a guard that refuses a scrambled build.
- His arms are fused to his flanks in the source mesh from armpit to hip. `arm_split` divides that zone into arm
  and trunk and keeps the faces across the seam twice (once per side). Shoulder raise is capped at 90 (out 75):
  above that the seam opens.
- Raw audit (loincloth/apron insides open): solved with a double-sided material at no triangle cost.

## Clips (gmoves_x4.py), lengths and blows
Idle 3.4 s | Walk 1.5 s (0.43 m/s) | Run 0.9 s (1.35 m/s) | Hit 0.55 s | Death 2.6 s |
Belly 2.15 s, blow 0.9 s (= windup; HIT_FRAC 0.42) | Maul 1.8 s, blow 0.75 s.
Belly slam: a gather, a heave up with the arms out and the head thrown back, then he drops his whole weight (knees
give, hips sink, trunk pitched over) and the belly swings out and bounces. Maul: wound right, both clawed hands
raked across his front to the left. The belly bone is keyed in every clip and trails the body (lag 0.09).

## Gate numbers
See gateB/gate_b_summary.txt and gateA/summary.txt. Every clip: 0 past cap, 0 roll fails, 0 roll flips, 0 wrist over 40.
Hand snaps only in strike windows (Belly 8, Maul 10, Hit 1 frames; max 34 deg/frame in the Maul swipe).
Foot slide: 0 in Idle/Hit/Belly/Maul; Walk/Run are in place (their slide = ground speed); Death 4.3 cm/frame at
frame ~112, the frames where the hips land.

## Accepted minors
- A small fold sticks out behind the upper arm when the trunk bows with the arms hanging (Belly 56-110).
- Black notches show at the inner elbows in front close-ups (the seam; culled render). In game the material is double-sided.
- Death: the toes drag over the landing frames.

## Godot (tripo-mobs-x4, Godot 4.7.2)
- `--import`, then tests `--only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs`: ALL TESTS PASSED
  (284 ok; "a glutton spawns, attacks (maul) and hurts", "a Glutton bursts into slowing sludge").
  SCRIPT ERROR 0, Parse Error 0, "couldn't resolve track" 0 (import, tests, probe and all 13 takes).
- Bone probe (lessons §20, `tools/mob_tripo/x4/probe.tscn` + `probe_blender.py`): the game's own clips on the body
  against Blender at the quarters and at the attack peaks. Worst per clip in ingame/probe.txt: Idle 0.001 ru,
  Belly 0.002, Hit 0.004, Death 0.007, Walk 0.003, Run 0.012, Maul 0.040 ru (right hand in the fastest swipe frames,
  about 3.4 cm in game; Godot's animation import compression). Rests unchanged; nothing off at the peaks.

## In-game take (ingame/)
main.gd `guardian_look`, `--mobs=glutton`, Mob look New, 1280x720 at the game camera:
idle z12/z8, Belly slam at its blow (frac 0.42 = 0.9 s) z12/z8 and side z8, Belly gather (0.25) z12,
Maul at its blow (0.42 = 0.75 s) z12/z8 and side z8, Hit z12, Death (end) z12, back z8, and beside the hero z12
(`glutton_player_z12`: he stands about the hero's height and twice his width, as a 2.0 m glutton should).
crops_sheet1/2.jpg are 2-3x crops of the same frames.
Checked by eye at z12 and z8: no see-through (well under 1 %), no arm tears or seam openings in the raised Maul arm or
the Belly heave, body textured (not white), no glow. No fixes were needed.

# evelyn_judged: gate A round 2, rig b20 (the armpit fix)

Branch tripo-rigs-evjudged, commit 497079f (on top of cc827d4, the round-1 b15). Rig b20 is installed as
assets/characters/guardians/evelyn_judged/evelyn_judged_tripo.glb. It is not merged anywhere. No clips were keyed.
Round 1 (b15) is in ../gateA/. Everything there still holds except the armpit items below.

## The fault (coordinator, round 1)
With the arm raised (caps raise 140 / out 140, both sides), up_side showed a big dark sheet from the arm down to the waist, like a bat wing. On the left raise, up_game showed a dark mass between the arm and the torso.

## What was tried and found
- b16, weights only (`armpit_back`): the upper-arm share (about 0.49) was taken off the big coat/cloak shells around the armpit, medial of x 0.25-0.31, at z 1.42-1.76, and given to the chest/spine. Nothing changed visibly, and the stretched-edge count went up (253 -> 277).
  - A stretch map showed why. Her mail coat runs unbroken from the inner sleeve into the side of her chest. The raised arm draws a fan of crease faces out of the armpit, and the fan's area is the gap the arm opens, so no weighting can hide it.
- b17/b18, `armpit_cut`: the rig predicts the stretch of each crease face. It blends each vertex's arm share through a 140-degree forward raise and a 140-degree out raise, then opens the faces of the big shells around the armpit that would stretch past 2.2x (320 faces). The bat wing was gone. But a reader found background showing through her hollow torso.
- b19/b20, `armpit_backing`: the crease faces are kept as a separate piece, rigid on the chest, so the opened armpit has a back. b19 split that piece between chest and spine and it tore on chest twists (x9), so b20 puts it all on the chest.
- All of it is behind env switches: EVJ_ARMPIT=off (weights), EVJ_ARMCUT=off (cut and backing), EVJ_PITBACK=off (backing only).

## Result (b20)
- FIXED:
  - Single-arm raises 60-160, out 90-160, across 30 and up 110 bent, both sides: there is no sheet or web from the arm to the torso in up_side, up_game, up_back, z12 or z8 (two readers over the arm, torso and caps sheets). The armpit now reads as dark mail or the chest backing under the raised arm.
  - Nothing shows at rest or with the arm down. The backing pokes through nothing (across 30, chest twist ±25). See compare/ for b15 against b20.
- Stretch: arm up 140 dropped from x16.9 to x7.1 (left) and from x17.4 to x10.1 (right). Chest twist is x4.4-x5.5 (b15: x3.4-x3.7).
- NOT FIXED: with BOTH arms raised together (combined "both overhead", "both fwd 90", "both out 90"), up_side shows background through the torso. You look in at one open armpit and out through the other; the backing does not cover that line of sight. Single-arm poses have no hole. This is now a clip rule (rule 8). See compare/b20_both_arms_up_side_hole.jpg.
- Accepted minor (new):
  - the opened crease edge is a saw-tooth mail fringe with small pale flecks. It is visible at 2x, and only borderline at normal size (up_front, up_game, up_back) under a raised arm;
  - a thin dark sliver (about 2x35 px) under the right pauldron in up_back at out 90-120 / up 140;
  - the underside of the right upper arm looks a little crumpled at fwd/out 160 (past the cap).

## Gate numbers (b20, g20 report.json)
- Prop gate: 0 crossings. CAPWARN: 0.
- Clearances (unchanged): sword on body 0.3 cm (back 30), shield on body 0.3 cm (up 110 bent), sword to skull 3.3 cm (elbow 140, past the cap).
- Top stretch:
  - right up 140 x10.1, squat x10.0, knee 100 x9.1;
  - left up 140 x7.1;
  - chest twist x5.5.

## Caps (unchanged from round 1)
- Arms: raise 140, back 30, across 0, in 30, elbow 130, roll 80, wrist 35.
- Legs: hip forward 45, back 25, out 30, knee 90.
- Head turn 30.

## Clip rules (round 1 rules 1-7 hold; see ../gateA/README.md, plus)
8. NEW: never raise BOTH arms past 90 together (sword and shield arm both up, forward or out). Her smites raise the sword arm only, with the shield arm low or in guard. One arm may go to 140 freely.
6. (from round 1) Rule 6 ("raise past 110 only in passing") is lifted for single-arm raises in b20. Raises up to the 140 cap may be held.

## Tests
- Godot import, then the 12 groups: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss, spring_jumps.
- Result: ALL TESTS PASSED on run_job try 2, no expectation changes. Try 1 had one unrelated flake, "the harpy's wings beat on their own bones" (mob_models), which passed on try 2 and in both round-1 runs; both tries are in the log (godot_tests_b20.log).

## Files
- cols/: every gate sheet of g20 as one image per pose (z12 | z8 | up_front | up_game | up_side / up_back | lo_front | lo_game | lo_side | lo_back), with BAR=1, the shoulder close-ups (92), the caps pages (95-98) and the combined poses (99).
- compare/: b15 against b20, raise 140 / out 140 in up_side for each side, and the both-arms hole.
- report.json: g20's per-pose numbers.

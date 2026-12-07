# evelyn_judged (Evelyn Duskheart, Second Circle form): gate A, rig b15

Branch tripo-rigs-evjudged (based on tripo-rigs-evelyn 459a4ef), commit cc827d4. Rig b15 is installed as
assets/characters/guardians/evelyn_judged/evelyn_judged_tripo.glb. It is not merged anywhere. Evelyn's own rig is unchanged.
Gate A only: no clips were keyed. The game still plays her template clips, retargeted.

## What was done
- Her own Tripo body is rigged with rig_a under a new FEAT/JOINTS spec, "evelyn_judged". It starts from Evelyn's spec, with these changes:
  - joints: her elbow, wrist and knuckles were measured on her mesh;
  - mesh prep: the same 3 cm remesh of the cloth regions as Evelyn ("ev_cloth" mark).
- Bone heat: small voxel islands (under 200 vertices) are dropped from the heat proxy (fit_heat heat_min_island). Without this the solve failed for every bone.
- Her cloak, tabard, mail coat and sleeves are ONE Tripo shell. They are split by masks:
  - cloak: behind her (back_y bands per height), above top_min 1.6, and kept away from the arm segments (arm_clear). Otherwise the forearm plates stayed behind with the cloak;
  - front_cut: the cut-out part goes to the tabard (kilt cloak_all);
  - cloak_seam: the cloak's faces are split from the coat's above z 1.2, so the arm no longer pulls a web out of the cloak.
- Cloak hinges cloak.l/.r: drive shares back 1.5, fwd 0.25, side 0.5 (rig extra cloak_drive).
- Rigid pieces:
  - the waist's side lames go wholly to the spine, and the inner arm lame to the upper arm (rigid_to). This fixed a x37-x218 stretch;
  - the neck chain links each take their mean weights (whole_pieces).
- Coat at the shoulders:
  - behind the shoulders (coat_back), the arm's share is eased to the chest;
  - under the armpits on the torso side (coat_side), the arm's share goes to the trunk. This applies only medial of x 0.28 and off the forearm.
- Wrist chains:
  - the gold manacle chains are kept (keep_chains) and hung on spring_chain_w{l,r}_1..3, driven by helpers_drive.chain;
  - the body capsules for the chain come from rig extra chain_body (arm, trunk and head radii).
- Hands: CC0 hands, with the gauntlet cuffs kept on the wrist bone.
  - The glove's forearm stub is 0.13 long (stub). Its closed end is carried a further 0.05 up inside the vambrace (stub_ext, b15).
- mob_models:
  - scale 1.1292 (in-game height 2.65 m, unchanged);
  - sword pos [0, 0.0493, 0], scale 0.4952;
  - shield rot [0, 0, 0], scale 0.8087.
- Gate grips: both hands "fist".

## Caps (rig extras; same as Evelyn's)
- Arms:
  - shoulder raise 140, shoulder back 30;
  - arm across 0, arm in 30;
  - elbow 130, forearm roll 80, wrist 35.
- Legs: hip forward 45, hip back 25, hip out 30, knee 90.
- Head turn 30.
- Why these values:
  - She is the same plate knight build as Evelyn, with the same pauldrons, cloak and tabard. The cap pages (95-98) at these values read clean at the bar: 0 MUST-FIX from the readers.
  - Elbow 140 (past the cap) puts the blade into the helm wing, so the elbow stays at 130.

## Gate numbers (b15, g15 report.json)
- Prop gate: 0 crossings. Smallest clearances (all at the caps or past them, see clip rules):
  - sword on the body 0.1 cm (elbow 130, roll -120);
  - shield on the body 0.3 cm (up 110 bent);
  - sword to skull 3.3 cm (elbow 140, past cap).
- CAPWARN: 0.
- Stretch:
  - arms up 140: x16.9 left, x17.4 right. Out 110: x12.5 left, x12.8 right. The worst vertex is at the back of the armpit, at the coat/cloak seam (±0.279, 0.138, 1.515);
  - head turn 45 (past cap): x7.0;
  - fingers fist: x6.8 (steel knuckle plates);
  - forearm roll ±80: x8.0;
  - legs: under x8.1.

## Items (four readers over all 234 columns of g13, then one reader over the arm/wrist sheets of g15, plus my own checks)
- FIXED:
  - (b11 -> b13) under the raised right arm, dark smeared streaks from the coat's torso side (reader MUST-FIX). The coat's sides held about 0.38 of the upper arm; fixed by coat_side;
  - (b13 -> b15) a gap at the left wrist between the glove cuff/manacle and the vambrace, with the arm raised (up 110 bent, fwd/out 160; reader MUST-FIX). Fixed by stub_ext. The b15 reader saw no gap in any pose and no glove poking through the vambrace;
  - (earlier) the cloak web from the arm (cloak_seam), the knee 90 sabaton through the cloak (cloak_drive back 1.5), the 5 cm vambrace-to-manacle gap (stub 0.13), and the forearm plates left behind with the cloak (arm_clear).
- Accepted minor:
  - arms raised 110-140 (and out 140), only in the up_side close-up: the mail of the inner upper arm and the coat seam behind the armpit look like a dark streaky sheet from the armpit down the side. Front, game, back, z12 and z8 views are clean. Readers split between MINOR and MUST-FIX on this side view; I accepted it at the game-camera bar (see clip rule 6);
  - tabard: a pale sheen on the front panel in lo_front at left hip forward and knee poses (about 15% brighter, cloth tilting to the light). lo_game looks normal;
  - knee 90: the cop folds a little at the front; the shin's top just grazes the cloak hem from behind;
  - squat: a thin sliver of the mail skirt behind the thigh, and a small kink in the cloak at the waist;
  - hip forward 45 / knee 100: a few gold tabard-hem flecks show past the knee in lo_side;
  - side 15: the shield rim tucks against the cloak's side edge (0.5-0.7 cm);
  - fingers sheets: the right hand stays nearly open (the grip helper holds the sword). The 17_hand_r grip is fine;
  - the wrist chain hangs against the crossguard at wrist side -30;
  - capsarm elbow 130: the left index fingertip touches the jaw line, and the sword's crossguard sits on the right pauldron edge (0.1 cm);
  - spring chain sheets 11-13 and 19-21 look like rest: the chain helper hangs the chain, overriding those poses.
- PAST-CAP / clip rules (the clips must keep them):
  1. Shield arm: elbow past 110 with the upper arm forward lays the board on the chest (0.3-0.4 cm). Elbows 140 hanging: never keyed.
  2. Sword arm: elbow 130 or more with roll -120, or elbow 140, puts the blade on the pauldron or into the helm wing (3.3 cm from the skull). Keep the elbow at 130 or less and the blade off the helm.
  3. Sword roll -80 with the elbow at her side: the blade's tip reaches the shield rim. Both arms up and in: never keyed.
  4. Knee past 90 with the thigh straight: the sabaton reaches the cloak hem.
  5. Head turn past 30.
  6. Arm raise or out past 110: only in passing (wind-ups and strikes), not held side-on to the camera.
  7. The clips must key cloak.l, cloak.r and the spring_chain_w* bones the way helpers_drive sets them (drive(): cloak, chain).
- NOT FIXED: none at the bar (see the accepted side-view underarm minor).

## Tests
- Godot import, then the groups guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss and spring_jumps.
- Result: ALL TESTS PASSED (415 ok lines), no expectation changes (godot_tests_b15.log).

## Files
- cols/: every gate sheet as one image per pose (z12 | z8 | up_front | up_game | up_side / up_back | lo_front | lo_game | lo_side | lo_back).
  - BAR=1 at zoom 12 and 8, plus medium close-ups.
  - Includes the shoulder close-ups (92), the caps pages (95-98) and the combined poses (99).
- report.json: the gate's per-pose numbers.

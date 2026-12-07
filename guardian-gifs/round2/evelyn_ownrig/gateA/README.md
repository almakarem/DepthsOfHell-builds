# evelyn (Guardian knight): gate A, rig b19

Branch tripo-rigs-evelyn, commit 459a4ef. Rig b19 is installed as assets/characters/guardians/evelyn/evelyn_tripo.glb.
It is not merged into tripo-rigs. Clips are NOT re-keyed (next round): the game still plays her old template clips, retargeted.

## What was done
- Her own Tripo body (M5, plate knight) is rigged with rig_a: a new FEAT/JOINTS spec "evelyn".
  - Joints were measured on her mesh.
  - Scale is 2.262, giving a height of 2.349 rig units.
  - Bone heat runs on a 5 mm voxel proxy.
- Mesh prep (lesson 2): before rigging, her cloth (the cloak and the front and back tabard) was re-meshed to 3 cm in remesh_regions, from an "ev_cloth" mark written on the mesh.
- Cloak (shoulders to ankles, behind):
  - It is freed from the arms and spring bones. Its upper part is smoothed over its own edges.
  - Its lower half rides two new driven hinges at the hip joints, cloak.l and cloak.r. helpers_drive.cloak aims each hinge at where that leg's toe went:
    - back, a share of 1.2;
    - forward, 0.25 (it stays behind the shin instead of swinging round in front);
    - out, 0.5.
  - The rig keeps these shares as "cloak_drive".
- Tabard: robe "legs" mode. It is shared between the hips and the thighs (0.9), with the hands, feet and leg plates kept out of it.
- Shoulders:
  - the pauldrons are blended from the shoulder to the deltoid and upper arm by height and distance;
  - plate weights are smoothed at the shoulder, armpit, elbow, hip and knee (plate_smooth).
- Hands: CC0 hands. Her own gauntlet cuffs are kept whole and wholly on the wrist bone. The CC0 forearm stub ends inside them.
  - Without the cuffs there was a 3-6 cm gap between the glove and the vambrace when the arm was raised.
- Arms:
  - forearm weight is taken off her waist's sides below the elbow and given to the trunk (it caused a x13 stretch in arm raises);
  - faces joining the arm to the body below the elbow are opened.
- Chin: her chin sits 1 cm above the neck joint and was half chest, so turning her head smeared her mouth. Now the face blends to the head under the chin (front only).
- mob_models:
  - scale 0.996 (in-game height unchanged at 2.34 m);
  - sword mount pos [0, 0.0493, 0], scale 0.4951;
  - shield mount rot [0, 180, 0], scale 0.6766.
- Gate grips: both hands "fist".

## Caps (rig extras; the gate's caps pages 95-98 sit on them)
- Arms:
  - shoulder raise 140, shoulder back 30;
  - arm across 0, arm in 30;
  - elbow 130, forearm roll 80, wrist 35.
- Legs: hip forward 45, hip back 25, hip out 30, knee 90.
- Head turn 30.
- Why these values:
  - Arms: plate arms with big pauldrons. Raise 140 and in 30 are clean. Across the chest, the pauldron and shield go into the chest and helm.
  - Hip forward 45: at 60+ the long tabard and cloak cannot follow the thigh without the knee coming through.
  - Hip back 25: the cloak behind.
  - Knee 90: past 90 the sabaton reaches the cloak's hem from behind.
  - Head turn 30: the open helm's cheek guards and the gorget. At 45 the neck under the chin twists visibly; at 30 it is clean.

## Gate numbers (b19, report.json)
- Prop gate: 0 crossings. The smallest clearance is the shield on the body, 0.1-0.2 cm, at elbow 130/140 with the shield arm (see clip rules).
- CAPWARN: 0. Every cap pose drove clean through helpers_drive.check.
- Stretch:
  - arms up 140 / out 140: x7.8 left, x12.4 right, both at the armpit and torso side under the pauldron. Nothing shows at the bar (readers and my own checks);
  - legs: x4.3 at most;
  - head turn 45 (past cap): x6.5;
  - fingers fist: x6.8 on the steel knuckle plates.
- open_tears: 19 faces opened (cloak hem tatters at the leg caps). 83 arm-to-body contact faces opened.

## Items (four readers over all 181 columns at AMSA's bar, plus my own full-size checks)
- FIXED (b10 -> b11): at hip forward 45 the cloak swung round with the thigh and covered the leg from the side. It now rides the driven hip hinges.
- FIXED (b11 -> b12/b14): a gap between the glove and the vambrace with the arm raised or across. The gauntlet cuffs are kept and bound to the wrist bone.
- FIXED (b12 -> b17): torso-side stretch from the forearm (x13 left), and a cuff piece on the trunk on the right (x37). Fixed by the arm clean, the contact cut and the cuffs on the wrist.
- FIXED (b17 -> b19): face smeared on head turn (reader MUST-FIX). Fixed by the chin blend.
- FIXED, partly (b17 -> b19): knee 90, the sabaton through the cloak's back (reader MUST-FIX). The hinge now aims at the toe with back share 1.2.
  At knee 90 the cloak lifts behind the bent shin and the foot shows under the hem. A thin slit stays above it in lo_back: accepted minor, see below.
- Accepted minor:
  - knee 90/100: the sabaton shows under the lifted cloak hem, with a thin dark slit above it in lo_back;
  - chest twist ±25: the tabard's sun emblem creases slightly;
  - hips/spine/chest twist -25: a small pale fleck by the right hip in lo_side (the shield's edge);
  - arms up 140: the pauldron lifts and the armpit stretches in the numbers. It reads well at normal size;
  - wrist roll ±80: the stretch counter fires on the torso side behind the elbow; glove and cuff are intact;
  - small steel knuckle plates (the old Tripo gauntlet) lie over the gloved fingers. They sit right in the fist and hover a little over an open hand;
  - the sword pommel is a pale ball (paint, also at rest);
  - shield back 30 / wrist ext 35: the shield's rim is close to the cloak's side (0.6 cm), not through.
- PAST-CAP / clip rules (the clips must keep them):
  1. Shield arm: elbow past 110 with the upper arm forward puts the board flat on the chest at the visor (0.1-0.2 cm). Elbows 140 hanging: never keyed.
  2. Sword arm: elbow 130-140 or roll -120 lays the blade behind the helm (0.8-1 cm). Keep the blade off the helm.
  3. Sword roll -80 with the elbow at her side: the blade's tip reaches the shield's rim by the left hip.
  4. Both up and in: never keyed.
  5. Twist + reach: the shield goes into the cloak. Keep the shield in front of the hip in twists.
  6. Knee past 90 with the thigh straight: the sabaton reaches the cloak hem from behind.
  7. Head turn past 30.
  8. The clips must key cloak.l and cloak.r: helpers_drive.drive sets them each frame, and present() lists them among the helpers.
- NOT FIXED: none at the bar.

## Tests
- Godot import, then these groups: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss and spring_jumps.
- Result: ALL TESTS PASSED, with no expectation changes (godot_tests_b19.log).

## Files
- cols/: every gate sheet as one image per pose (z12 | z8 | up_front | up_game | up_side / up_back | lo_front | lo_game | lo_side | lo_back).
  - Rendered with BAR=1 at zoom 12 and 8, plus medium close-ups.
  - Covers every bone through its range, the caps pages (95-98) and the combined poses (99).
  - Sheets 01-02 are not there: the cloak hinges are driven, with no poses of their own.
- report.json: the gate's per-pose numbers.

# Arm audit phase 1 (read-only): lucia

Worker arm_b, 2026-12-23. Source: origin/tripo-rigs ec8a6c43, `assets/characters/guardians/lucia/lucia_clips.glb` + `_tripo.glb` (the clips the game loads).

## Verdict: **MINOR (close-up only)**

15/32 clip-arms fail. Inverted elbows (forearm folds >90 deg away from the natural crease at flex>60): starfall R 100 frames (az 178 at 0.20), eclipse R 71 (az 130), dive R 38 (az 142, POP 58/frame), kneel/standup R 13 each, feathers R 7, run R 2; L arm in feathers, kneel, shard, standup, starfall (64). The arm-plane renders confirm the fold is away from the crease, but every case is an elbow-up/hand-down or wind-up pose keyed without upper-arm roll; at the game camera (8 azimuths, native px) they read as plausible sword-guard poses. Wrist: kneel/standup R total 159-162 (joint 84), feathers 128 (joint 47), shard 93; dev lance 55, constellation 61. idle R sits at |az|>45 on all 180 frames.

## Phase-2 fix plan

- elbow re-key with upper-arm roll on the INV clips (starfall/eclipse/dive first, then kneel/standup/feathers/shard) so the crease faces the fold; remove the dive POP
- hand regrip for kneel/standup (total 160) and feathers; deviation re-key for lance/constellation
- fold in the queued mesh fixes below in the same round

## Queued mesh fixes, folded into this Guardian's phase-2 round (all_guardians_mesh_audit_plan.md)

- backing for the open armpit / inner breastplate in the breastplate tone (large and dark in starfall f18 close-ups)
- restore the L forearm slivers inside the gauntlet (352 cm2)

## Rig

- arm layout: {'l': 'sibling', 'r': 'sibling'}; twist bone used for the wrist JOINT roll: {'l': 'wrist.l', 'r': 'wrist.r'}
- idle wrap baseline (max skin-band roll step in lucia_idle): l 0.3, r 49.8
- held props: lucia_sword.glb on handslot.r
- rules: elbow flex>110: wrapb<=60, |lowerarm own twist|<=60, band step<=15/frame (elbow_gate); flex>60: |az|<=90 (not inverted), az step<=30/frame (no pop); |az|>45 counted (k19 info); wrist held hand: |joint vs twist bone|<=30, |total|<=85, |flex|<=40, |dev|<=25; snaps hand vs lowerarm turn <=15/frame outside [hit-0.30,hit+0.12], <=30 inside, never >45
- 2H = an empty hand within 30 cm of the other hand's prop slot (on the same haft): gated as a held hand.

## Table (every clip x arm, every 60 fps frame)

Elbow: fail frames at flex>110 (wrap-idle>60 / own twist>60 / band step>15), worst; INV = elbow cap inverted (bend >90 deg off the natural hinge at flex>60), POP = bend direction jumps >30/frame. Wrist: fail frames (held hands only), worst joint / total / flex / dev. Snaps: frames over 15 (30 in strike windows), >45 count, max. Wrap: max (wrap - idle) over the clip.

| clip | arm | hand | flex max | elbow | INV / POP | wrist | joint | total | flex | dev | snaps | wrap-idle max | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| constellation | l | empty | 66 | ok | - | empty (0) | 0@2.20 | 2@0.67 | 8 | 18 | ok max 0@0.22 | 1@0.67 | PASS |
| constellation | r | sword | 92 | ok | - | **29** | 10@2.20 | 67@2.20 | 27 | 61 | ok max 10@0.77 | 50@0.53 | **FAIL** |
| death | l | empty | 14 | ok | - | empty (0) | 1@1.65 | 4@2.05 | 9 | 19 | ok max 2@0.42 | 3@2.05 | PASS |
| death | r | sword | 89 | ok | - | ok | 11@0.22 | 71@0.22 | 6 | 8 | ok max 6@0.42 | 50@1.20 | PASS |
| dive | l | 2H 14f | 118 | ok | - | ok | 0@0.78 | 9@0.58 | 8 | 18 | ok max 3@0.53 | 8@0.58 | PASS |
| dive | r | sword | 117 | ok | **INV 38** (az 142@0.70) **POP 2** (58/f@0.73) | **1** | 23@0.77 | 95@0.77 | 15 | 7 | ok max 30@0.75 | 50@0.67 | **FAIL** |
| eclipse | l | 2H 76f | 106 | ok | - | ok | 0@2.05 | 8@1.47 | 8 | 18 | ok max 2@0.78 | 7@1.47 | PASS |
| eclipse | r | sword | 92 | ok | **INV 71** (az 130@1.47) | **22** | 10@0.00 | 67@2.60 | 17 | 28 | ok max 7@0.78 | 27@1.82 | **FAIL** |
| feathers | l | empty | 78 | ok | **INV 29** (az 120@0.38) | empty (0) | 0@1.80 | 6@0.58 | 8 | 18 | ok max 1@0.65 | 5@0.58 | **FAIL** |
| feathers | r | sword | 121 | ok | **INV 7** (az 91@0.88) | **24** | 47@0.88 | 128@0.90 | 17 | 4 | ok max 12@0.65 | 20@0.90 | **FAIL** |
| hit | l | empty | 76 | ok | - | empty (0) | 0@0.45 | 2@0.17 | 8 | 18 | ok max 0@0.07 | 2@0.17 | PASS |
| hit | r | sword | 85 | ok | - | ok | 10@0.00 | 67@0.00 | 10 | 1 | ok max 1@0.07 | 4@0.13 | PASS |
| idle | l | empty | 19 | ok | - | empty (0) | 0@2.98 | 0@1.98 | 8 | 18 | ok max 0@1.75 | 0@1.63 | PASS |
| idle | r | sword | 85 | ok | - | ok | 10@0.52 | 68@0.52 | 6 | 0 | ok max 0@0.10 | 1@2.47 | PASS |
| kneel | l | 2H 40f | 119 | ok | **INV 21** (az 106@0.48) | ok | 0@1.00 | 6@0.88 | 8 | 18 | ok max 0@0.60 | 5@0.88 | **FAIL** |
| kneel | r | sword | 110 | ok | **INV 13** (az 114@0.42) | **49** | 84@0.72 | 159@0.72 | 7 | 2 | ok max 8@0.57 | 29@0.22 | **FAIL** |
| lance | l | empty | 5 | ok | - | empty (0) | 0@0.00 | 0@0.97 | 8 | 18 | ok max 0@0.10 | 0@0.10 | PASS |
| lance | r | sword | 85 | ok | - | **64** | 10@1.60 | 67@1.60 | 12 | 55 | ok max 11@0.65 | 48@0.98 | **FAIL** |
| roar | l | empty | 45 | ok | - | empty (0) | 0@2.20 | 1@0.50 | 8 | 18 | ok max 0@0.77 | 1@0.52 | PASS |
| roar | r | sword | 85 | ok | - | ok | 10@0.00 | 67@0.00 | 16 | 8 | ok max 3@0.13 | 26@0.38 | PASS |
| run | l | empty | 68 | ok | - | empty (0) | 0@0.70 | 1@0.17 | 8 | 18 | ok max 0@0.23 | 0@0.17 | PASS |
| run | r | sword | 89 | ok | **INV 2** (az 90@0.33) | ok | 12@0.33 | 78@0.33 | 6 | 2 | ok max 3@0.43 | 8@0.33 | **FAIL** |
| shard | l | empty | 108 | ok | **INV 5** (az 109@0.72) | empty (0) | 0@2.00 | 15@0.43 | 8 | 18 | ok max 3@0.73 | 13@0.43 | **FAIL** |
| shard | r | sword | 119 | ok | - | **74** | 16@0.90 | 93@0.37 | 8 | 4 | ok max 2@0.15 | 18@0.37 | **FAIL** |
| standup | l | 2H 38f | 120 | ok | **INV 26** (az 107@0.60) | ok | 0@0.00 | 6@0.23 | 8 | 18 | ok max 0@0.47 | 5@0.23 | **FAIL** |
| standup | r | sword | 110 | ok | **INV 13** (az 114@0.53) | **44** | 84@0.20 | 162@0.17 | 7 | 2 | ok max 8@0.35 | 31@0.70 | **FAIL** |
| starfall | l | 2H 64f | 102 | ok | **INV 64** (az 102@1.20) | ok | 0@1.82 | 5@0.30 | 8 | 18 | ok max 1@0.20 | 4@0.30 | **FAIL** |
| starfall | r | sword | 116 | ok | **INV 100** (az 178@0.20) | ok | 10@2.20 | 67@2.20 | 14 | 15 | ok max 10@0.08 | 48@0.18 | **FAIL** |
| supernova | l | empty | 104 | ok | - | empty (0) | 0@0.00 | 5@0.63 | 8 | 18 | ok max 1@0.88 | 4@0.63 | PASS |
| supernova | r | sword | 101 | ok | - | ok | 10@0.00 | 67@2.40 | 18 | 20 | ok max 11@0.97 | 36@1.12 | PASS |
| walk | l | empty | 26 | ok | - | empty (0) | 0@1.08 | 0@0.12 | 8 | 18 | ok max 0@0.22 | 0@0.70 | PASS |
| walk | r | sword | 85 | ok | - | ok | 11@0.53 | 68@0.53 | 6 | 0 | ok max 0@0.73 | 2@1.08 | PASS |

clip-arms failing: 15 / 32

## Renders

Each row image: close-up A (full 1024 px, forearm + wrist, real texture), close-up B (turned 90 deg round the forearm), the numbers at that frame, and the game camera (38 deg pitch, ortho 8/scale, the z8 view) facing him and 45 deg to the arm side, cropped at NATIVE pixels (what the player sees).

- overview (all rows at 1/4): https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/lucia_overview.jpg
- constellation r t=0.30: wrist joint -5 total -5 flex 11 dev -61 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_constellation.r.f018.jpg
- constellation r t=0.00: wrist worst-TOTAL 67 joint 10 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_constellation.r.f000.jpg
- dive r t=0.70: INVERTED az -142 flex 72; elbow POP 58/frame flex 62; wrist joint 23 total 95 flex 5 dev -4; wrist worst-TOTAL 95 joint 23 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_dive.r.f042.jpg
- eclipse r t=1.47: INVERTED az -130 flex 92 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_eclipse.r.f088.jpg
- eclipse r t=0.53: wrist joint 0 total 46 flex 17 dev -28 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_eclipse.r.f032.jpg
- eclipse r t=0.00: wrist worst-TOTAL 67 joint 10 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_eclipse.r.f000.jpg
- feathers l t=0.38: INVERTED az 120 flex 72 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_feathers.l.f023.jpg
- feathers r t=0.88: INVERTED az -91 flex 121; wrist joint 47 total 128 flex 6 dev -3; wrist worst-TOTAL 128 joint 47 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_feathers.r.f053.jpg
- kneel l t=0.48: INVERTED az -106 flex 118 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_kneel.l.f029.jpg
- kneel r t=0.42: INVERTED az -114 flex 90 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_kneel.r.f025.jpg
- kneel r t=0.72: wrist joint 84 total 159 flex 7 dev -0; wrist worst-TOTAL 159 joint 84 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_kneel.r.f043.jpg
- lance r t=0.80: wrist joint -4 total -6 flex 11 dev -55 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_lance.r.f048.jpg
- lance r t=0.00: wrist worst-TOTAL 67 joint 10 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_lance.r.f000.jpg
- run r t=0.33: INVERTED az 90 flex 88 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_run.r.f020.jpg
- shard l t=0.72: INVERTED az 109 flex 100 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_shard.l.f043.jpg
- shard r t=0.35: wrist joint 16 total 93 flex 8 dev -2; wrist worst-TOTAL 93 joint 16 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_shard.r.f021.jpg
- standup l t=0.60: INVERTED az -107 flex 119 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_standup.l.f036.jpg
- standup r t=0.53: INVERTED az -114 flex 88 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_standup.r.f032.jpg
- standup r t=0.17: wrist joint 83 total 162 flex 7 dev -0; wrist worst-TOTAL 162 joint 83 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_standup.r.f010.jpg
- starfall l t=1.20: INVERTED az -102 flex 102 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_starfall.l.f072.jpg
- starfall r t=0.20: INVERTED az -178 flex 69 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/rows/lucia_starfall.r.f012.jpg

Visibility checks (game camera at 8 azimuths round him + the arm-plane view; or a 7-frame strip round a >45 snap):

- dive r t=0.70 [INV az 142] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_dive.r.f042.turn.jpg
- eclipse r t=1.47 [INV az 130] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_eclipse.r.f088.turn.jpg
- feathers l t=0.38 [INV az 120] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_feathers.l.f023.turn.jpg
- feathers r t=0.88 [INV az 91] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_feathers.r.f053.turn.jpg
- kneel l t=0.48 [INV az 106] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_kneel.l.f029.turn.jpg
- kneel r t=0.42 [INV az 114] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_kneel.r.f025.turn.jpg
- run r t=0.33 [INV az 90] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_run.r.f020.turn.jpg
- shard l t=0.72 [INV az 109] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_shard.l.f043.turn.jpg
- standup l t=0.60 [INV az 107] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_standup.l.f036.turn.jpg
- standup r t=0.53 [INV az 114] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_standup.r.f032.turn.jpg
- starfall l t=1.20 [INV az 102] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_starfall.l.f072.turn.jpg
- starfall r t=0.20 [INV az 178] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_starfall.r.f012.turn.jpg
- standup r t=0.17 [worst total 162] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_standup.r.f010.turn.jpg
- kneel r t=0.72 [worst total 159] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/turn/lucia_kneel.r.f043.turn.jpg

Data: https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/lucia_table.txt, https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/lucia_audit.json, per-frame CSVs https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lucia/frames/<clip>.<arm>.csv
Tools: handoff/tools/arm_audit/ (arm_audit.py, pick_frames.py, arm_rend.py, arm_turn.py, sheet.py, turnsheet.py).

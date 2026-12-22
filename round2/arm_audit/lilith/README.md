# Arm audit phase 1 (read-only): lilith

Worker arm_b, 2026-12-23. Source: origin/tripo-rigs ec8a6c43, `assets/characters/guardians/lilith/lilith_clips.glb` + `_tripo.glb` (the clips the game loads).

## Verdict: **MINOR (close-up only)**

26/32 clip-arms fail, all wrist. Her far-forearm skin rides forearm_tw (the wrist bone is unskinned) and forearm_tw is almost unkeyed, so joint = total. Staff R: 34-36 in most clips, 88-92 in pyre, roar, skycurse, twigs; hit 73; dev 31-37. Book L: brew 69, ashstep 63. No elbow fails, no snaps, no inverted elbows. Renders: the bare R wrist reads pinched/turned in close-up (twigs 0.38, roar 1.03), not readable at the game camera.

## Phase-2 fix plan

- forearm_twist pass: key forearm_tw.<s> to take ~60% of the hand roll in every clip; that alone clears the 34-36 baseline and most 60-92 peaks
- hand re-key only where the pass leaves joint>30 (pyre/roar/skycurse/twigs R)

## Rig

- arm layout: {'l': 'sibling', 'r': 'sibling'}; twist bone used for the wrist JOINT roll: {'l': 'forearm_tw.l', 'r': 'forearm_tw.r'}
- idle wrap baseline (max skin-band roll step in lilith_idle): l 21.2, r 11.0
- held props: lilith_staff.glb on handslot.r, lilith_book.glb on handslot.l
- rules: elbow flex>110: wrapb<=60, |lowerarm own twist|<=60, band step<=15/frame (elbow_gate); flex>60: |az|<=90 (not inverted), az step<=30/frame (no pop); |az|>45 counted (k19 info); wrist held hand: |joint vs twist bone|<=30, |total|<=85, |flex|<=40, |dev|<=25; snaps hand vs lowerarm turn <=15/frame outside [hit-0.30,hit+0.12], <=30 inside, never >45
- 2H = an empty hand within 30 cm of the other hand's prop slot (on the same haft): gated as a held hand.

## Table (every clip x arm, every 60 fps frame)

Elbow: fail frames at flex>110 (wrap-idle>60 / own twist>60 / band step>15), worst; INV = elbow cap inverted (bend >90 deg off the natural hinge at flex>60), POP = bend direction jumps >30/frame. Wrist: fail frames (held hands only), worst joint / total / flex / dev. Snaps: frames over 15 (30 in strike windows), >45 count, max. Wrap: max (wrap - idle) over the clip.

| clip | arm | hand | flex max | elbow | INV / POP | wrist | joint | total | flex | dev | snaps | wrap-idle max | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ashstep | l | book | 68 | ok | - | **61** | 63@0.92 | 63@0.92 | 22 | 11 | ok max 2@0.57 | 32@0.92 | **FAIL** |
| ashstep | r | staff | 92 | ok | - | **61** | 62@0.35 | 62@0.35 | 0 | 7 | ok max 2@0.13 | 44@0.35 | **FAIL** |
| ashstep_in | l | book | 68 | ok | - | **61** | 62@0.00 | 62@0.00 | 22 | 11 | ok max 2@0.35 | 32@0.00 | **FAIL** |
| ashstep_in | r | staff | 94 | ok | - | **61** | 62@0.55 | 62@0.55 | 0 | 7 | ok max 2@0.78 | 44@0.55 | **FAIL** |
| block | l | book | 96 | ok | - | **7** | 32@0.60 | 32@0.00 | 20 | 4 | ok max 1@0.20 | 6@0.60 | **FAIL** |
| block | r | staff | 92 | ok | - | **36** | 36@0.13 | 36@0.13 | 1 | 21 | ok max 2@0.20 | 21@0.13 | **FAIL** |
| book | l | book | 80 | ok | - | **8** | 32@1.60 | 32@0.00 | 21 | 22 | ok max 6@0.63 | 10@0.98 | **FAIL** |
| book | r | staff | 93 | ok | - | **96** | 34@0.93 | 34@0.93 | 1 | 18 | ok max 6@0.63 | 19@0.93 | **FAIL** |
| brew | l | book | 64 | ok | - | **38** | 69@0.42 | 69@0.42 | 20 | 16 | ok max 15@0.52 | 38@0.42 | **FAIL** |
| brew | r | staff | 92 | ok | - | **78** | 35@0.67 | 35@0.67 | 0 | 11 | ok max 4@0.52 | 20@0.67 | **FAIL** |
| charms | l | book | 64 | ok | - | **57** | 32@1.30 | 32@0.00 | 28 | 11 | ok max 3@0.52 | 6@1.30 | **FAIL** |
| charms | r | staff | 92 | ok | - | **78** | 36@0.42 | 36@0.42 | 1 | 7 | ok max 2@0.52 | 20@0.42 | **FAIL** |
| death | l | book | 92 | ok | - | **18** | 41@0.27 | 41@0.27 | 20 | 7 | ok max 3@1.28 | 21@1.97 | **FAIL** |
| death | r | staff | 92 | ok | - | **18** | 35@0.27 | 35@0.27 | 11 | 8 | ok max 2@0.45 | 20@0.27 | **FAIL** |
| hit | l | book | 82 | ok | - | **4** | 32@0.45 | 32@0.00 | 19 | 18 | ok max 4@0.05 | 7@0.15 | **FAIL** |
| hit | r | staff | 92 | ok | - | **27** | 73@0.13 | 73@0.13 | 2 | 22 | ok max 8@0.05 | 53@0.13 | **FAIL** |
| idle | l | book | 67 | ok | - | ok | 6@2.98 | 35@3.48 | 20 | 8 | ok max 0@2.38 | 9@1.88 | PASS |
| idle | r | staff | 97 | ok | - | ok | 12@2.50 | 35@2.53 | 0 | 8 | ok max 0@1.12 | 1@3.48 | PASS |
| pages | l | book | 64 | ok | - | **57** | 43@0.68 | 43@0.68 | 28 | 22 | ok max 8@0.57 | 15@0.68 | **FAIL** |
| pages | r | staff | 92 | ok | - | **81** | 34@0.47 | 34@0.47 | 0 | 13 | ok max 4@0.57 | 19@0.47 | **FAIL** |
| pyre | l | book | 64 | ok | - | **59** | 44@0.67 | 44@0.67 | 20 | 9 | ok max 7@0.60 | 16@0.67 | **FAIL** |
| pyre | r | staff | 92 | ok | - | **90** | 91@0.48 | 91@0.48 | 8 | 37 | ok max 21@0.60 | 69@0.48 | **FAIL** |
| roar | l | book | 83 | ok | - | **33** | 32@0.23 | 32@0.23 | 21 | 25 | ok max 2@0.58 | 11@1.03 | **FAIL** |
| roar | r | staff | 92 | ok | - | **126** | 92@1.03 | 92@1.03 | 11 | 34 | ok max 5@0.57 | 70@1.03 | **FAIL** |
| run | l | book | 76 | ok | - | ok | 10@0.38 | 48@0.40 | 21 | 4 | ok max 1@0.47 | 7@0.40 | PASS |
| run | r | staff | 76 | ok | - | ok | 18@0.15 | 44@0.17 | 0 | 13 | ok max 1@0.27 | 5@0.15 | PASS |
| skycurse | l | book | 70 | ok | - | **17** | 32@2.20 | 32@0.00 | 21 | 23 | ok max 2@0.42 | 11@0.63 | **FAIL** |
| skycurse | r | staff | 92 | ok | - | **132** | 88@1.10 | 88@1.10 | 11 | 34 | ok max 5@0.40 | 67@1.10 | **FAIL** |
| twigs | l | book | 64 | ok | - | **53** | 38@0.70 | 38@0.53 | 20 | 5 | ok max 3@0.50 | 12@0.70 | **FAIL** |
| twigs | r | staff | 92 | ok | - | **75** | 92@0.38 | 92@0.38 | 1 | 22 | ok max 12@0.53 | 70@0.38 | **FAIL** |
| walk | l | book | 80 | ok | - | ok | 8@0.60 | 40@0.65 | 20 | 2 | ok max 1@0.58 | 3@0.67 | PASS |
| walk | r | staff | 95 | ok | - | ok | 16@0.25 | 42@0.27 | 1 | 5 | ok max 1@0.43 | 3@0.25 | PASS |

clip-arms failing: 26 / 32

## Renders

Each row image: close-up A (full 1024 px, forearm + wrist, real texture), close-up B (turned 90 deg round the forearm), the numbers at that frame, and the game camera (38 deg pitch, ortho 8/scale, the z8 view) facing him and 45 deg to the arm side, cropped at NATIVE pixels (what the player sees).

- overview (all rows at 1/4): https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/lilith_overview.jpg
- ashstep l t=0.92: wrist joint -63 total -63 flex 20 dev -11; wrist worst-TOTAL -63 joint -63 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_ashstep.l.f055.jpg
- ashstep r t=0.35: wrist joint 62 total 62 flex -0 dev -5; wrist worst-TOTAL 62 joint 62 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_ashstep.r.f021.jpg
- ashstep_in l t=0.00: wrist joint -62 total -62 flex 20 dev -11; wrist worst-TOTAL -62 joint -62 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_ashstep_in.l.f000.jpg
- ashstep_in r t=0.53: wrist joint 62 total 62 flex -0 dev -5; wrist worst-TOTAL 62 joint 62 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_ashstep_in.r.f032.jpg
- block l t=0.60: wrist joint -32 total -32 flex 19 dev 2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_block.l.f036.jpg
- block l t=0.00: wrist worst-TOTAL -32 joint -5 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_block.l.f000.jpg
- block r t=0.13: wrist joint 36 total 36 flex -0 dev -9; wrist worst-TOTAL 36 joint 36 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_block.r.f008.jpg
- book l t=1.60: wrist joint -32 total -32 flex 19 dev 2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_book.l.f096.jpg
- book l t=0.00: wrist worst-TOTAL -32 joint -5 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_book.l.f000.jpg
- book r t=0.75: wrist joint 34 total 34 flex 1 dev -17; wrist worst-TOTAL 34 joint 34 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_book.r.f045.jpg
- brew l t=0.42: wrist joint -69 total -69 flex 20 dev -13; wrist worst-TOTAL -69 joint -69 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_brew.l.f025.jpg
- brew r t=0.62: wrist joint 35 total 35 flex -0 dev 4; wrist worst-TOTAL 35 joint 35 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_brew.r.f037.jpg
- charms l t=0.02: wrist joint -32 total -32 flex 19 dev 2; wrist worst-TOTAL -32 joint -5 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_charms.l.f001.jpg
- charms r t=0.38: wrist joint 36 total 36 flex -1 dev 7; wrist worst-TOTAL 36 joint 36 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_charms.r.f023.jpg
- death l t=0.27: wrist joint -41 total -41 flex 20 dev -2; wrist worst-TOTAL -41 joint -41 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_death.l.f016.jpg
- death r t=0.25: wrist joint 35 total 35 flex -1 dev 5; wrist worst-TOTAL 35 joint 35 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_death.r.f015.jpg
- hit l t=0.45: wrist joint -32 total -32 flex 19 dev 2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_hit.l.f027.jpg
- hit l t=0.00: wrist worst-TOTAL -32 joint -5 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_hit.l.f000.jpg
- hit r t=0.13: wrist joint 73 total 73 flex 1 dev -17; wrist worst-TOTAL 73 joint 73 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_hit.r.f008.jpg
- pages l t=0.68: wrist joint -43 total -43 flex 28 dev 6; wrist worst-TOTAL -43 joint -43 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_pages.l.f041.jpg
- pages r t=0.43: wrist joint 34 total 34 flex 0 dev -13; wrist worst-TOTAL 34 joint 34 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_pages.r.f026.jpg
- pyre l t=0.67: wrist joint -44 total -44 flex 20 dev -3; wrist worst-TOTAL -44 joint -44 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_pyre.l.f040.jpg
- pyre r t=0.48: wrist joint 91 total 91 flex 8 dev -37; wrist worst-TOTAL 91 joint 91 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_pyre.r.f029.jpg
- roar l t=0.20: wrist joint -32 total -32 flex 20 dev -3; wrist worst-TOTAL -32 joint -32 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_roar.l.f012.jpg
- roar r t=1.03: wrist joint 92 total 92 flex 10 dev -31; wrist worst-TOTAL 92 joint 92 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_roar.r.f062.jpg
- skycurse l t=0.02: wrist joint -32 total -32 flex 19 dev 2; wrist worst-TOTAL -32 joint -5 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_skycurse.l.f001.jpg
- skycurse r t=1.08: wrist joint 88 total 88 flex 10 dev -31; wrist worst-TOTAL 88 joint 88 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_skycurse.r.f065.jpg
- twigs l t=0.67: wrist joint -38 total -38 flex 20 dev 0 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_twigs.l.f040.jpg
- twigs l t=0.53: wrist worst-TOTAL -38 joint -23 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_twigs.l.f032.jpg
- twigs r t=0.38: wrist joint 92 total 92 flex 1 dev -16; wrist worst-TOTAL 92 joint 92 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/rows/lilith_twigs.r.f023.jpg

Visibility checks (game camera at 8 azimuths round him + the arm-plane view; or a 7-frame strip round a >45 snap):

- roar r t=1.03 [worst total 92] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/turn/lilith_roar.r.f062.turn.jpg
- twigs r t=0.38 [worst total 92] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/turn/lilith_twigs.r.f023.turn.jpg

Data: https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/lilith_table.txt, https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/lilith_audit.json, per-frame CSVs https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lilith/frames/<clip>.<arm>.csv
Tools: handoff/tools/arm_audit/ (arm_audit.py, pick_frames.py, arm_rend.py, arm_turn.py, sheet.py, turnsheet.py).

# Arm audit phase 1 (read-only): lazarus_chained

Worker arm_b, 2026-12-23. Source: origin/tripo-rigs ec8a6c43, `assets/characters/guardians/lazarus_chained/lazarus_chained_clips.glb` + `_tripo.glb` (the clips the game loads).

## Verdict: **MINOR (close-up only); shield-grip exemption holds for 13 clips, 5 clips go on the re-key list**

36/36 clip-arms fail on absolute numbers, same rig family as Lazarus: L shield hand total 129-162 and joint 40-126 in every clip (idle grip total -137, joint -61), R dev 34 constant. Re-baselined on the idle grip: block, brace, death, hit, idle, run, walk pass; cyclone 27 frames, tripwire 33, brand 35, sweep 56, under 64, strangle 77 fail on joint only (rebased joint 42-65); roar (rebased total 87 / joint 91), sealbreak (102 / 94), rise (124 / 105), cross (163 / 135), emerge (167 / 133) roll the hand off the grip. Shield close-ups: at the raw worst frame (brand f38, total 162 / joint 126), sweep f76 and idle the shield covers the hand at the game camera and from his front; with the props hidden it is a closed fist across the chest with a straight wrist, natural. At the re-baselined worst frames (cross f31, emerge f38, rise f25, sealbreak f37) the hand is open and splayed on/beside the handle, not gripping it (not bent; close-up only). cross R: INV az 112 for 18 frames + wrap 60 over idle (flex 127): an overhead wind-up without upper-arm roll, reads fine at the game camera. rise R total 167 / joint 176, brand R joint 101, tripwire R 126; emerge L snaps 25/frame out of window (14 frames).

## Phase-2 fix plan

- exemption (to confirm): as Lazarus - clears block/brace/death/hit/idle/run/walk/cyclone/tripwire/brand/sweep/under/strangle
- re-key list: L hand regrip in cross, emerge, rise, roar, sealbreak
- R hand re-key for rise/brand/tripwire/emerge (joint >100) only if clean numbers are wanted
- cross R: upper-arm roll on the wind-up (optional)

## Rig

- arm layout: {'l': 'chain', 'r': 'chain'}; twist bone used for the wrist JOINT roll: {'l': 'forearm_tw.l', 'r': 'forearm_tw.r'}
- idle wrap baseline (max skin-band roll step in lazarus_chained_idle): l 52.8, r 9.2
- held props: lazarus_axe.glb on handslot.r, lazarus_shield.glb on handslot.l
- rules: elbow flex>110: wrapb<=60, |lowerarm own twist|<=60, band step<=15/frame (elbow_gate); flex>60: |az|<=90 (not inverted), az step<=30/frame (no pop); |az|>45 counted (k19 info); wrist held hand: |joint vs twist bone|<=30, |total|<=85, |flex|<=40, |dev|<=25; snaps hand vs lowerarm turn <=15/frame outside [hit-0.30,hit+0.12], <=30 inside, never >45
- 2H = an empty hand within 30 cm of the other hand's prop slot (on the same haft): gated as a held hand.

## Table (every clip x arm, every 60 fps frame)

Elbow: fail frames at flex>110 (wrap-idle>60 / own twist>60 / band step>15), worst; INV = elbow cap inverted (bend >90 deg off the natural hinge at flex>60), POP = bend direction jumps >30/frame. Wrist: fail frames (held hands only), worst joint / total / flex / dev. Snaps: frames over 15 (30 in strike windows), >45 count, max. Wrap: max (wrap - idle) over the clip.

| clip | arm | hand | flex max | elbow | INV / POP | wrist | joint | total | flex | dev | snaps | wrap-idle max | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| block | l | lazarus_shield | 117 | ok | - | **37** | 61@0.60 | 137@0.60 | 10 | 10 | ok max 0@0.08 | 3@0.00 | **FAIL** |
| block | r | lazarus_axe | 70 | ok | - | **37** | 20@0.17 | 35@0.20 | 18 | 34 | ok max 2@0.08 | 3@0.18 | **FAIL** |
| brace | l | lazarus_shield | 114 | ok | - | **61** | 40@0.00 | 129@0.00 | 8 | 10 | ok max 0@0.00 | 5@0.00 | **FAIL** |
| brace | r | lazarus_axe | 68 | ok | - | **61** | 21@0.00 | 34@0.00 | 16 | 32 | ok max 0@0.02 | 3@0.00 | **FAIL** |
| brand | l | lazarus_shield | 126 | ok | - | **145** | 126@0.63 | 162@0.63 | 13 | 10 | ok max 2@0.37 | 17@0.63 | **FAIL** |
| brand | r | lazarus_axe | 128 | ok | - | **110** | 101@0.63 | 134@0.63 | 24 | 34 | **7** (in 0 / out 7, >45: 0) max 19@0.37 | 47@0.63 | **FAIL** |
| cross | l | lazarus_shield | 120 | ok | - | **102** | 105@0.15 | 159@0.12 | 14 | 10 | **3** (in 0 / out 3, >45: 0) max 23@0.70 | 37@0.38 | **FAIL** |
| cross | r | lazarus_axe | 127 | **2** (wrap 60@0.55, step 9) | **INV 18** (az 112@0.53) | **78** | 139@0.55 | 127@0.55 | 18 | 37 | ok max 21@0.70 | 60@0.55 | **FAIL** |
| cyclone | l | lazarus_shield | 124 | ok | - | **55** | 109@0.55 | 155@0.55 | 12 | 9 | ok max 1@0.33 | 12@0.55 | **FAIL** |
| cyclone | r | lazarus_axe | 105 | ok | - | **39** | 88@0.23 | 96@0.23 | 25 | 28 | ok max 6@0.05 | 37@0.23 | **FAIL** |
| death | l | lazarus_shield | 121 | ok | - | **14** | 61@0.05 | 137@0.22 | 13 | 10 | ok max 4@1.15 | 10@1.10 | **FAIL** |
| death | r | lazarus_axe | 73 | ok | - | **14** | 16@0.22 | 23@0.22 | 13 | 36 | ok max 2@0.67 | 9@1.78 | **FAIL** |
| emerge | l | lazarus_shield | 136 | **1** (wrap 32@0.77, step 18) | - | **79** | 104@1.27 | 160@1.28 | 13 | 11 | **14** (in 0 / out 14, >45: 0) max 25@1.18 | 32@0.77 | **FAIL** |
| emerge | r | lazarus_axe | 122 | ok | - | **48** | 131@0.97 | 122@0.98 | 29 | 34 | ok max 10@1.18 | 57@0.97 | **FAIL** |
| hit | l | lazarus_shield | 120 | ok | - | **28** | 90@0.13 | 148@0.13 | 12 | 9 | ok max 2@0.07 | 5@0.13 | **FAIL** |
| hit | r | lazarus_axe | 73 | ok | - | **28** | 16@0.00 | 23@0.00 | 13 | 34 | ok max 1@0.07 | 2@0.18 | **FAIL** |
| idle | l | lazarus_shield | 119 | ok | - | **157** | 68@0.33 | 139@1.62 | 11 | 10 | ok max 0@2.03 | 4@0.05 | **FAIL** |
| idle | r | lazarus_axe | 70 | ok | - | **157** | 16@0.00 | 23@0.00 | 11 | 34 | ok max 0@0.00 | 0@0.00 | **FAIL** |
| rise | l | lazarus_shield | 124 | ok | - | **139** | 113@1.18 | 160@1.18 | 51 | 13 | ok max 6@0.68 | 20@0.80 | **FAIL** |
| rise | r | lazarus_axe | 76 | ok | - | **140** | 176@1.23 | 167@1.25 | 18 | 34 | ok max 11@1.60 | 80@1.23 | **FAIL** |
| roar | l | lazarus_shield | 119 | ok | - | **95** | 105@1.97 | 156@0.17 | 33 | 9 | ok max 9@0.32 | 15@1.10 | **FAIL** |
| roar | r | lazarus_axe | 99 | ok | - | **49** | 31@0.45 | 75@0.48 | 30 | 37 | ok max 6@0.32 | 16@0.50 | **FAIL** |
| run | l | lazarus_shield | 118 | ok | - | **44** | 58@0.18 | 135@0.18 | 10 | 10 | ok max 0@0.72 | 2@0.18 | **FAIL** |
| run | r | lazarus_axe | 73 | ok | - | **44** | 19@0.18 | 22@0.67 | 10 | 34 | ok max 0@0.30 | 1@0.18 | **FAIL** |
| sealbreak | l | lazarus_shield | 121 | ok | - | **69** | 102@2.15 | 154@2.17 | 12 | 9 | ok max 5@1.97 | 10@2.15 | **FAIL** |
| sealbreak | r | lazarus_axe | 116 | ok | - | **125** | 76@1.17 | 103@1.10 | 24 | 34 | ok max 9@0.93 | 34@1.13 | **FAIL** |
| strangle | l | lazarus_shield | 119 | ok | - | **127** | 123@1.17 | 161@1.17 | 13 | 11 | ok max 5@0.80 | 16@1.17 | **FAIL** |
| strangle | r | lazarus_axe | 125 | ok | - | **40** | 34@0.62 | 85@0.60 | 16 | 34 | ok max 10@0.82 | 20@0.60 | **FAIL** |
| sweep | l | lazarus_shield | 117 | ok | - | **121** | 124@1.27 | 161@1.27 | 13 | 9 | ok max 2@0.77 | 16@1.27 | **FAIL** |
| sweep | r | lazarus_axe | 70 | ok | - | **54** | 66@0.58 | 90@0.57 | 34 | 34 | ok max 7@0.78 | 28@0.58 | **FAIL** |
| tripwire | l | lazarus_shield | 117 | ok | - | **115** | 103@0.93 | 153@0.93 | 13 | 9 | ok max 1@0.73 | 10@0.93 | **FAIL** |
| tripwire | r | lazarus_axe | 70 | ok | - | **62** | 126@0.52 | 128@0.52 | 15 | 34 | ok max 17@0.73 | 56@0.52 | **FAIL** |
| under | l | lazarus_shield | 117 | ok | - | **85** | 61@0.00 | 137@0.00 | 10 | 10 | ok max 1@0.30 | 19@0.78 | **FAIL** |
| under | r | lazarus_axe | 70 | ok | - | **23** | 22@0.78 | 43@0.78 | 27 | 34 | ok max 1@0.30 | 5@0.78 | **FAIL** |
| walk | l | lazarus_shield | 118 | ok | - | **61** | 66@0.25 | 139@0.25 | 10 | 10 | ok max 0@0.03 | 4@0.48 | **FAIL** |
| walk | r | lazarus_axe | 71 | ok | - | **61** | 17@0.25 | 23@0.60 | 11 | 34 | ok max 0@0.42 | 0@0.75 | **FAIL** |

clip-arms failing: 36 / 36

## Renders

Each row image: close-up A (full 1024 px, forearm + wrist, real texture), close-up B (turned 90 deg round the forearm), the numbers at that frame, and the game camera (38 deg pitch, ortho 8/scale, the z8 view) facing him and 45 deg to the arm side, cropped at NATIVE pixels (what the player sees).

- overview (all rows at 1/4): https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/lazarus_chained_overview.jpg
- block l t=0.00: wrist joint -61 total -137 flex -10 dev -9; wrist worst-TOTAL -137 joint -61 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_block.l.f000.jpg
- block r t=0.00: wrist joint 16 total 23 flex -11 dev 34 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_block.r.f000.jpg
- block r t=0.18: wrist worst-TOTAL 35 joint 20 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_block.r.f011.jpg
- brace l t=0.00: wrist joint -40 total -129 flex -8 dev -10; wrist worst-TOTAL -129 joint -40 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_brace.l.f000.jpg
- brace r t=0.00: wrist joint 21 total 34 flex -16 dev 32; wrist worst-TOTAL 34 joint 21 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_brace.r.f000.jpg
- brand l t=0.63: wrist joint -126 total -162 flex -12 dev -5; wrist worst-TOTAL -162 joint -126 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_brand.l.f038.jpg
- brand r t=0.63: wrist joint -101 total -134 flex 5 dev -27; wrist worst-TOTAL -134 joint -101 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_brand.r.f038.jpg
- brand r t=0.37: hand snap 19/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_brand.r.f022.jpg
- cross l t=0.15: wrist joint -105 total -156 flex -13 dev -6; wrist worst-TOTAL -159 joint -102 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_cross.l.f009.jpg
- cross l t=0.30: hand snap 15/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_cross.l.f018.jpg
- cross r t=0.55: elbow wrapb 60 step 0 flex 127; INVERTED az 112 flex 127; wrist joint 139 total 127 flex -7 dev -26; wrist worst-TOTAL 127 joint 139 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_cross.r.f033.jpg
- cyclone l t=0.53: wrist joint -109 total -155 flex -12 dev -6; wrist worst-TOTAL -155 joint -109 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_cyclone.l.f032.jpg
- cyclone r t=0.23: wrist joint 88 total 96 flex -20 dev -20; wrist worst-TOTAL 96 joint 88 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_cyclone.r.f014.jpg
- death l t=0.00: wrist joint -61 total -137 flex -10 dev -9; wrist worst-TOTAL -137 joint -61 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_death.l.f000.jpg
- death r t=0.00: wrist joint 16 total 23 flex -11 dev 34; wrist worst-TOTAL 23 joint 16 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_death.r.f000.jpg
- emerge l t=0.55: elbow wrapb -31 step 18 flex 114 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_emerge.l.f033.jpg
- emerge l t=1.28: wrist joint -103 total -160 flex -13 dev -7; wrist worst-TOTAL -160 joint -103 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_emerge.l.f077.jpg
- emerge l t=1.18: hand snap 25/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_emerge.l.f071.jpg
- emerge r t=0.97: wrist joint 131 total 121 flex 0 dev -27; wrist worst-TOTAL 122 joint 131 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_emerge.r.f058.jpg
- hit l t=0.13: wrist joint -90 total -148 flex -12 dev -7; wrist worst-TOTAL -148 joint -90 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_hit.l.f008.jpg
- hit r t=0.00: wrist joint 16 total 23 flex -11 dev 34; wrist worst-TOTAL 23 joint 16 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_hit.r.f000.jpg
- idle l t=0.30: wrist joint -68 total -139 flex -11 dev -9; wrist worst-TOTAL -139 joint -68 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_idle.l.f018.jpg
- idle r t=0.00: wrist joint 16 total 23 flex -11 dev 34; wrist worst-TOTAL 23 joint 16 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_idle.r.f000.jpg
- rise l t=1.18: wrist joint -113 total -160 flex -15 dev -5; wrist worst-TOTAL -160 joint -113 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_rise.l.f071.jpg
- rise r t=1.22: wrist joint -176 total -167 flex -18 dev -33; wrist worst-TOTAL -167 joint -176 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_rise.r.f073.jpg
- roar l t=1.97: wrist joint -105 total -155 flex -12 dev -6 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_roar.l.f118.jpg
- roar l t=0.17: wrist worst-TOTAL -156 joint -104 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_roar.l.f010.jpg
- roar r t=0.13: wrist joint 16 total 20 flex -10 dev 37 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_roar.r.f008.jpg
- roar r t=0.48: wrist worst-TOTAL 75 joint 31 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_roar.r.f029.jpg
- run l t=0.17: wrist joint -57 total -135 flex -10 dev -10; wrist worst-TOTAL -135 joint -57 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_run.l.f010.jpg
- run r t=0.07: wrist joint 18 total 22 flex -10 dev 34 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_run.r.f004.jpg
- run r t=0.40: wrist worst-TOTAL 22 joint 17 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_run.r.f024.jpg
- sealbreak l t=2.15: wrist joint -102 total -154 flex -12 dev -6; wrist worst-TOTAL -154 joint -102 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_sealbreak.l.f129.jpg
- sealbreak r t=1.17: wrist joint 76 total 101 flex -11 dev -23 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_sealbreak.r.f070.jpg
- sealbreak r t=1.08: wrist worst-TOTAL 103 joint 74 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_sealbreak.r.f065.jpg
- strangle l t=1.17: wrist joint -123 total -161 flex -13 dev -5; wrist worst-TOTAL -161 joint -123 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_strangle.l.f070.jpg
- strangle r t=0.00: wrist joint 16 total 23 flex -11 dev 34 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_strangle.r.f000.jpg
- strangle r t=0.60: wrist worst-TOTAL 85 joint 34 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_strangle.r.f036.jpg
- sweep l t=1.25: wrist joint -124 total -161 flex -13 dev -4; wrist worst-TOTAL -161 joint -124 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_sweep.l.f075.jpg
- sweep r t=0.57: wrist joint 66 total 90 flex -31 dev 17; wrist worst-TOTAL 90 joint 65 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_sweep.r.f034.jpg
- tripwire l t=0.92: wrist joint -103 total -153 flex -13 dev -6; wrist worst-TOTAL -153 joint -103 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_tripwire.l.f055.jpg
- tripwire r t=0.50: wrist joint 126 total 128 flex 14 dev 25; wrist worst-TOTAL 128 joint 126 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_tripwire.r.f030.jpg
- under l t=0.00: wrist joint -61 total -137 flex -10 dev -9; wrist worst-TOTAL -137 joint -61 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_under.l.f000.jpg
- under r t=0.00: wrist joint 16 total 23 flex -11 dev 34 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_under.r.f000.jpg
- under r t=0.77: wrist worst-TOTAL 43 joint 22 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_under.r.f046.jpg
- walk l t=0.20: wrist joint -66 total -139 flex -10 dev -9; wrist worst-TOTAL -139 joint -66 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_walk.l.f012.jpg
- walk r t=0.12: wrist joint 17 total 23 flex -11 dev 34 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_walk.r.f007.jpg
- walk r t=0.53: wrist worst-TOTAL 23 joint 16 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/rows/lazarus_chained_walk.r.f032.jpg

Visibility checks (game camera at 8 azimuths round him + the arm-plane view; or a 7-frame strip round a >45 snap):

- cross r t=0.53 [INV az 112] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/turn/lazarus_chained_cross.r.f032.turn.jpg
- cross r t=0.55 [wrap 60] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/turn/lazarus_chained_cross.r.f033.turn.jpg
- rise r t=1.25 [worst total 167] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/turn/lazarus_chained_rise.r.f075.turn.jpg
- brand l t=0.63 [worst total 162] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/turn/lazarus_chained_brand.l.f038.turn.jpg

Shield-hand close-ups (coordinator condition for the exemption): full-size 1024 px, game-camera direction (facing and 45 deg to the shield side), his front, his body side, and game-camera / front with the props hidden to judge the hand itself:

- brand L t=0.633 [worst total 162 / joint 126] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/shield/lazarus_chained_brand.l.f038.shield.jpg
- sweep L t=1.267 [total 161 / joint 124] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/shield/lazarus_chained_sweep.l.f076.shield.jpg
- idle L t=1.617 [idle baseline total 139] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/shield/lazarus_chained_idle.l.f097.shield.jpg
- cross L t=0.517 [rebased-on-idle worst: total 60 joint 74 (vs idle -137 / -61)] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/shield/lazarus_chained_cross.l.f031.shield.jpg
- emerge L t=0.633 [rebased-on-idle worst: total 56 joint 72 (vs idle -137 / -61)] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/shield/lazarus_chained_emerge.l.f038.shield.jpg
- rise L t=0.417 [rebased-on-idle worst: total -13 joint 44 (vs idle -137 / -61)] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/shield/lazarus_chained_rise.l.f025.shield.jpg
- sealbreak L t=0.617 [rebased-on-idle worst: total -35 joint 33 (vs idle -137 / -61)] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/shield/lazarus_chained_sealbreak.l.f037.shield.jpg

Data: https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/lazarus_chained_table.txt, https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/lazarus_chained_audit.json, per-frame CSVs https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus_chained/frames/<clip>.<arm>.csv
Tools: handoff/tools/arm_audit/ (arm_audit.py, pick_frames.py, arm_rend.py, arm_turn.py, sheet.py, turnsheet.py).

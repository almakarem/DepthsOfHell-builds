# Arm audit phase 1 (read-only): lazarus

Worker arm_b, 2026-12-23. Source: origin/tripo-rigs ec8a6c43, `assets/characters/guardians/lazarus/lazarus_clips.glb` + `_tripo.glb` (the clips the game loads).

## Verdict: **MINOR (close-up only); shield-grip exemption holds for 8 clips, 10 clips go on the re-key list**

36/36 clip-arms fail on absolute numbers, driven by an authored grip: L shield hand total 133-165 and joint 47-132 in every clip, idle included (idle grip total -136, joint -56); R axe hand dev 33 constant (rest grip). Radius rig, rigid-bone skeleton: no skin to candy-wrap. Re-baselined on the idle grip (|total-idle|<=85, |joint-idle|<=30): block, brace, charge, death, guard, idle, run, walk pass; hit 9 frames, whirl 29, burrow 63, roots 68, chop 53, toss 63 fail on joint only (rebased joint 38-76: the fist rolls on the grip); roar (rebased total 77 / joint 77), rise (128 / 100), emerge (168 / 126), graves (175 / 125) roll the hand ~130-175 deg off the grip. Shield close-ups (full-size 1024, game-camera direction, his front, his body side, and with the props hidden): at the raw worst frame (toss f49, total 165 / joint 132) and idle the shield hides the hand at the game camera; with the props hidden it is a straight-wristed fist in line with the forearm, natural. But at the re-baselined worst frames (graves f76, emerge f38, rise f51, roar f31) the hand is OPEN, lying flat on or beside the handle, not closed on it: not bent, but the shield reads as floating next to an open hand in close-up (the shield turns edge-on there, so the hand shows at the game-camera direction too, tiny at native px). chop R: INV az 126, wrap 106 over idle (flex 137), joint 146, snap 44 (strike window): an overhead wind-up keyed without upper-arm roll; reads as a normal wind-up at all 8 game azimuths. emerge R wrap 66; rise/graves/toss/whirl R joint 88-142.

## Phase-2 fix plan

- exemption (to confirm): L shield wrist measured against the idle grip, joint check relaxed for the rolled fist (rebased joint up to ~76 reads natural: toss f49) - clears block/brace/charge/death/guard/idle/run/walk/hit/whirl/burrow/roots/chop/toss
- re-key list: L hand regrip (close the fingers on the handle, keep the roll within ~85 of the idle grip) in emerge, graves, rise, roar
- R axe hand: re-key only if clean numbers are wanted (dev 33 is the rest grip)
- chop R: upper-arm roll on the wind-up (optional, close-up only)

## Rig

- arm layout: {'l': 'chain', 'r': 'chain'}; twist bone used for the wrist JOINT roll: {'l': 'forearm_tw.l', 'r': 'forearm_tw.r'}
- idle wrap baseline (max skin-band roll step in lazarus_idle): l 83.1, r 15.1
- held props: lazarus_axe.glb on handslot.r, lazarus_shield.glb on handslot.l
- rules: elbow flex>110: wrapb<=60, |lowerarm own twist|<=60, band step<=15/frame (elbow_gate); flex>60: |az|<=90 (not inverted), az step<=30/frame (no pop); |az|>45 counted (k19 info); wrist held hand: |joint vs twist bone|<=30, |total|<=85, |flex|<=40, |dev|<=25; snaps hand vs lowerarm turn <=15/frame outside [hit-0.30,hit+0.12], <=30 inside, never >45
- 2H = an empty hand within 30 cm of the other hand's prop slot (on the same haft): gated as a held hand.

## Table (every clip x arm, every 60 fps frame)

Elbow: fail frames at flex>110 (wrap-idle>60 / own twist>60 / band step>15), worst; INV = elbow cap inverted (bend >90 deg off the natural hinge at flex>60), POP = bend direction jumps >30/frame. Wrist: fail frames (held hands only), worst joint / total / flex / dev. Snaps: frames over 15 (30 in strike windows), >45 count, max. Wrap: max (wrap - idle) over the clip.

| clip | arm | hand | flex max | elbow | INV / POP | wrist | joint | total | flex | dev | snaps | wrap-idle max | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| block | l | shield | 128 | ok | - | **37** | 56@0.00 | 136@0.60 | 7 | 11 | ok max 0@0.08 | 8@0.23 | **FAIL** |
| block | r | axe | 78 | ok | - | **37** | 17@0.23 | 42@0.20 | 6 | 33 | ok max 2@0.08 | 7@0.22 | **FAIL** |
| brace | l | shield | 114 | ok | - | **61** | 47@0.00 | 133@0.00 | 8 | 11 | ok max 0@0.00 | 10@0.00 | **FAIL** |
| brace | r | axe | 76 | ok | - | **61** | 16@0.00 | 41@0.00 | 1 | 33 | ok max 0@0.00 | 6@0.00 | **FAIL** |
| burrow | l | shield | 128 | ok | - | **85** | 56@0.00 | 136@0.00 | 12 | 12 | ok max 1@0.30 | 26@0.42 | **FAIL** |
| burrow | r | axe | 78 | ok | - | **79** | 16@0.78 | 45@0.78 | 17 | 33 | ok max 1@0.30 | 7@0.78 | **FAIL** |
| charge | l | shield | 116 | ok | - | **37** | 67@0.15 | 141@0.15 | 6 | 10 | ok max 0@0.28 | 2@0.15 | **FAIL** |
| charge | r | axe | 59 | ok | - | **37** | 16@0.15 | 44@0.15 | 4 | 33 | ok max 0@0.03 | 7@0.15 | **FAIL** |
| chop | l | shield | 128 | ok | - | **97** | 104@0.57 | 156@0.57 | 14 | 11 | ok max 20@0.65 | 32@1.23 | **FAIL** |
| chop | r | axe | 137 | **15** (wrap 106@0.55, step 36) hand snaps | **INV 18** (az 126@0.55) | **66** | 146@0.55 | 134@0.55 | 16 | 33 | **2** (in 2 / out 0, >45: 0) max 44@0.65 | 106@0.55 | **FAIL** |
| death | l | shield | 133 | ok | - | **17** | 56@0.03 | 136@0.07 | 17 | 10 | ok max 3@1.40 | 42@1.50 | **FAIL** |
| death | r | axe | 81 | ok | - | **17** | 12@0.27 | 30@0.27 | 9 | 34 | ok max 1@0.82 | 15@2.20 | **FAIL** |
| emerge | l | shield | 133 | **5** (wrap 49@0.78, step 23) | - | **79** | 96@1.27 | 158@1.28 | 13 | 13 | **14** (in 0 / out 14, >45: 0) max 24@1.18 | 63@1.12 | **FAIL** |
| emerge | r | axe | 114 | **2** (wrap 66@0.70, step 9) | - | **71** | 133@0.97 | 131@0.98 | 26 | 33 | ok max 10@0.52 | 98@0.97 | **FAIL** |
| graves | l | shield | 133 | **1** (wrap 52@0.85, step 16) | - | **95** | 96@1.82 | 158@1.83 | 14 | 10 | **5** (in 0 / out 5, >45: 0) max 23@0.80 | 62@1.60 | **FAIL** |
| graves | r | axe | 114 | ok | - | **106** | 114@1.30 | 125@1.32 | 15 | 33 | ok max 7@1.70 | 86@1.30 | **FAIL** |
| guard | l | shield | 117 | ok | - | **97** | 58@0.00 | 137@0.00 | 6 | 10 | ok max 0@0.00 | 4@0.00 | **FAIL** |
| guard | r | axe | 75 | ok | - | **97** | 17@0.00 | 41@0.00 | 4 | 32 | ok max 0@0.00 | 6@0.00 | **FAIL** |
| hit | l | shield | 128 | ok | - | **28** | 94@0.13 | 151@0.13 | 7 | 10 | ok max 2@0.07 | 19@0.13 | **FAIL** |
| hit | r | axe | 78 | ok | - | **28** | 14@0.13 | 30@0.13 | 6 | 33 | ok max 1@0.07 | 2@0.13 | **FAIL** |
| idle | l | shield | 131 | ok | - | **193** | 64@0.40 | 139@0.40 | 7 | 11 | ok max 0@2.32 | 9@2.80 | **FAIL** |
| idle | r | axe | 78 | ok | - | **193** | 12@0.00 | 30@0.00 | 6 | 33 | ok max 0@0.00 | 0@0.00 | **FAIL** |
| rise | l | shield | 130 | ok | - | **131** | 121@1.22 | 163@1.22 | 52 | 12 | ok max 14@1.07 | 56@1.02 | **FAIL** |
| rise | r | axe | 82 | ok | - | **133** | 131@1.22 | 151@0.78 | 11 | 36 | ok max 4@0.40 | 97@1.23 | **FAIL** |
| roar | l | shield | 128 | ok | - | **44** | 56@0.00 | 136@2.20 | 13 | 11 | ok max 4@0.22 | 41@0.33 | **FAIL** |
| roar | r | axe | 78 | ok | - | **29** | 32@0.47 | 81@0.47 | 22 | 33 | ok max 3@0.22 | 27@0.47 | **FAIL** |
| roots | l | shield | 134 | ok | - | **97** | 121@1.00 | 160@1.00 | 7 | 10 | ok max 2@0.65 | 35@1.00 | **FAIL** |
| roots | r | axe | 121 | ok | - | **81** | 40@0.55 | 94@0.55 | 32 | 37 | **1** (in 1 / out 0, >45: 0) max 32@0.65 | 37@0.55 | **FAIL** |
| run | l | shield | 130 | ok | - | **44** | 54@0.18 | 136@0.18 | 8 | 11 | ok max 0@0.72 | 11@0.53 | **FAIL** |
| run | r | axe | 81 | ok | - | **44** | 11@0.18 | 29@0.68 | 7 | 33 | ok max 0@0.27 | 1@0.53 | **FAIL** |
| toss | l | shield | 128 | ok | - | **91** | 132@0.82 | 165@0.82 | 7 | 10 | ok max 2@0.25 | 42@0.82 | **FAIL** |
| toss | r | axe | 82 | ok | - | **59** | 142@0.47 | 132@0.47 | 13 | 36 | **2** (in 2 / out 0, >45: 0) max 36@0.60 | 104@0.47 | **FAIL** |
| walk | l | shield | 130 | ok | - | **67** | 62@0.28 | 138@0.28 | 7 | 11 | ok max 0@0.53 | 6@0.83 | **FAIL** |
| walk | r | axe | 79 | ok | - | **67** | 12@0.28 | 30@0.82 | 6 | 33 | ok max 0@0.05 | 0@0.53 | **FAIL** |
| whirl | l | shield | 130 | ok | - | **55** | 109@0.53 | 156@0.53 | 6 | 10 | ok max 1@0.33 | 28@0.53 | **FAIL** |
| whirl | r | axe | 78 | ok | - | **35** | 88@0.23 | 110@0.23 | 17 | 24 | ok max 7@0.05 | 67@0.23 | **FAIL** |

clip-arms failing: 36 / 36

## Renders

Each row image: close-up A (full 1024 px, forearm + wrist, real texture), close-up B (turned 90 deg round the forearm), the numbers at that frame, and the game camera (38 deg pitch, ortho 8/scale, the z8 view) facing him and 45 deg to the arm side, cropped at NATIVE pixels (what the player sees).

- overview (all rows at 1/4): https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/lazarus_overview.jpg
- block l t=0.00: wrist joint -56 total -136 flex 7 dev -10; wrist worst-TOTAL -136 joint -56 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_block.l.f000.jpg
- block r t=0.00: wrist joint 12 total 30 flex 6 dev 33 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_block.r.f000.jpg
- block r t=0.20: wrist worst-TOTAL 42 joint 17 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_block.r.f012.jpg
- brace l t=0.00: wrist joint -47 total -133 flex 8 dev -11; wrist worst-TOTAL -133 joint -47 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_brace.l.f000.jpg
- brace r t=0.00: wrist joint 16 total 41 flex -1 dev 33; wrist worst-TOTAL 41 joint 16 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_brace.r.f000.jpg
- burrow l t=0.00: wrist joint -56 total -136 flex 7 dev -10; wrist worst-TOTAL -136 joint -56 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_burrow.l.f000.jpg
- burrow r t=0.00: wrist joint 12 total 30 flex 6 dev 33 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_burrow.r.f000.jpg
- burrow r t=0.77: wrist worst-TOTAL 45 joint 16 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_burrow.r.f046.jpg
- charge l t=0.13: wrist joint -67 total -141 flex 6 dev -10; wrist worst-TOTAL -141 joint -67 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_charge.l.f008.jpg
- charge r t=0.35: wrist joint 14 total 40 flex -1 dev 33 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_charge.r.f021.jpg
- charge r t=0.15: wrist worst-TOTAL 44 joint 16 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_charge.r.f009.jpg
- chop l t=0.57: wrist joint -104 total -156 flex 4 dev -8; wrist worst-TOTAL -156 joint -104 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_chop.l.f034.jpg
- chop r t=0.55: elbow wrapb 106 step 2 flex 137; INVERTED az 126 flex 137; wrist joint -146 total -134 flex 14 dev -23; wrist worst-TOTAL -134 joint -146 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_chop.r.f033.jpg
- chop r t=0.65: hand snap 44/frame (limit 30) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_chop.r.f039.jpg
- death l t=0.00: wrist joint -56 total -136 flex 7 dev -10; wrist worst-TOTAL -136 joint -56 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_death.l.f000.jpg
- death r t=0.00: wrist joint 12 total 30 flex 6 dev 33; wrist worst-TOTAL 30 joint 12 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_death.r.f000.jpg
- emerge l t=1.22: elbow wrapb 1 step 20 flex 119; wrist joint -95 total -158 flex 4 dev -9; wrist worst-TOTAL -158 joint -95; hand snap 24/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_emerge.l.f073.jpg
- emerge r t=0.70: elbow wrapb 66 step 3 flex 110 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_emerge.r.f042.jpg
- emerge r t=0.97: wrist joint 133 total 131 flex 19 dev -29; wrist worst-TOTAL 131 joint 132 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_emerge.r.f058.jpg
- graves l t=1.72: elbow wrapb -14 step 16 flex 111; hand snap 17/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_graves.l.f103.jpg
- graves l t=1.83: wrist joint -95 total -158 flex 4 dev -9; wrist worst-TOTAL -158 joint -95 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_graves.l.f110.jpg
- graves r t=1.27: wrist joint 114 total 125 flex 15 dev -29; wrist worst-TOTAL 125 joint 114 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_graves.r.f076.jpg
- guard l t=0.00: wrist joint -58 total -137 flex 6 dev -10; wrist worst-TOTAL -137 joint -58 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_guard.l.f000.jpg
- guard r t=0.00: wrist joint 17 total 41 flex -4 dev 32; wrist worst-TOTAL 41 joint 17 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_guard.r.f000.jpg
- hit l t=0.13: wrist joint -94 total -151 flex 4 dev -8; wrist worst-TOTAL -151 joint -94 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_hit.l.f008.jpg
- hit r t=0.00: wrist joint 12 total 30 flex 6 dev 33 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_hit.r.f000.jpg
- hit r t=0.12: wrist worst-TOTAL 30 joint 14 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_hit.r.f007.jpg
- idle l t=0.38: wrist joint -64 total -139 flex 6 dev -10; wrist worst-TOTAL -139 joint -64 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_idle.l.f023.jpg
- idle r t=0.00: wrist joint 12 total 30 flex 6 dev 33; wrist worst-TOTAL 30 joint 12 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_idle.r.f000.jpg
- rise l t=1.22: wrist joint -121 total -163 flex 2 dev -5; wrist worst-TOTAL -163 joint -121 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_rise.l.f073.jpg
- rise r t=1.22: wrist joint 131 total 131 flex 0 dev -28 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_rise.r.f073.jpg
- rise r t=0.77: wrist worst-TOTAL 151 joint 57 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_rise.r.f046.jpg
- roar l t=0.00: wrist joint -56 total -136 flex 7 dev -10; wrist worst-TOTAL -136 joint -56 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_roar.l.f000.jpg
- roar r t=0.00: wrist joint 12 total 30 flex 6 dev 33 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_roar.r.f000.jpg
- roar r t=0.47: wrist worst-TOTAL 81 joint 32 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_roar.r.f028.jpg
- roots l t=0.97: wrist joint -121 total -160 flex 4 dev -6; wrist worst-TOTAL -160 joint -121 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_roots.l.f058.jpg
- roots r t=0.82: wrist joint 3 total 19 flex -2 dev 37 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_roots.r.f049.jpg
- roots r t=0.55: wrist worst-TOTAL 94 joint 40 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_roots.r.f033.jpg
- roots r t=0.65: hand snap 32/frame (limit 30) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_roots.r.f039.jpg
- run l t=0.17: wrist joint -54 total -136 flex 7 dev -10; wrist worst-TOTAL -136 joint -54 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_run.l.f010.jpg
- run r t=0.00: wrist joint 11 total 29 flex 7 dev 33; wrist worst-TOTAL 29 joint 11 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_run.r.f000.jpg
- toss l t=0.80: wrist joint -132 total -165 flex 4 dev -6; wrist worst-TOTAL -165 joint -132 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_toss.l.f048.jpg
- toss r t=0.45: wrist joint -142 total -132 flex 8 dev -27; wrist worst-TOTAL -132 joint -142 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_toss.r.f027.jpg
- toss r t=0.60: hand snap 36/frame (limit 30) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_toss.r.f036.jpg
- walk l t=0.23: wrist joint -62 total -138 flex 6 dev -10; wrist worst-TOTAL -138 joint -62 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_walk.l.f014.jpg
- walk r t=0.00: wrist joint 12 total 30 flex 6 dev 33 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_walk.r.f000.jpg
- walk r t=0.77: wrist worst-TOTAL 30 joint 11 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_walk.r.f046.jpg
- whirl l t=0.53: wrist joint -109 total -156 flex 4 dev -7; wrist worst-TOTAL -156 joint -109 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_whirl.l.f032.jpg
- whirl r t=0.23: wrist joint 88 total 110 flex -5 dev -23; wrist worst-TOTAL 110 joint 88 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/rows/lazarus_whirl.r.f014.jpg

Visibility checks (game camera at 8 azimuths round him + the arm-plane view; or a 7-frame strip round a >45 snap):

- chop r t=0.55 [INV az 126] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/turn/lazarus_chop.r.f033.turn.jpg
- emerge r t=0.70 [wrap 66] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/turn/lazarus_emerge.r.f042.turn.jpg
- toss l t=0.82 [worst total 165] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/turn/lazarus_toss.l.f049.turn.jpg
- rise l t=1.22 [worst total 163] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/turn/lazarus_rise.l.f073.turn.jpg

Shield-hand close-ups (coordinator condition for the exemption): full-size 1024 px, game-camera direction (facing and 45 deg to the shield side), his front, his body side, and game-camera / front with the props hidden to judge the hand itself:

- toss L t=0.817 [worst total 165 / joint 132] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/shield/lazarus_toss.l.f049.shield.jpg
- rise L t=1.217 [total 163 / joint 121] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/shield/lazarus_rise.l.f073.shield.jpg
- idle L t=0.400 [idle baseline total 139 / joint 64] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/shield/lazarus_idle.l.f024.shield.jpg
- emerge L t=0.633 [rebased-on-idle worst: total 56 joint 70 (vs idle -136 / -56)] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/shield/lazarus_emerge.l.f038.shield.jpg
- graves L t=1.267 [rebased-on-idle worst: total 39 joint 69 (vs idle -136 / -56)] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/shield/lazarus_graves.l.f076.shield.jpg
- rise L t=0.850 [rebased-on-idle worst: total -8 joint 43 (vs idle -136 / -56)] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/shield/lazarus_rise.l.f051.shield.jpg
- roar L t=0.517 [rebased-on-idle worst: total -59 joint 20 (vs idle -136 / -56)] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/shield/lazarus_roar.l.f031.shield.jpg

Data: https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/lazarus_table.txt, https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/lazarus_audit.json, per-frame CSVs https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/lazarus/frames/<clip>.<arm>.csv
Tools: handoff/tools/arm_audit/ (arm_audit.py, pick_frames.py, arm_rend.py, arm_turn.py, sheet.py, turnsheet.py).

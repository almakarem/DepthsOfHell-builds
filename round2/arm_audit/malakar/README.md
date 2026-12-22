# Arm audit phase 1 (read-only): malakar

Worker arm_b, 2026-12-23. Source: origin/tripo-rigs ec8a6c43, `assets/characters/guardians/malakar/malakar_clips.glb` + `_tripo.glb` (the clips the game loads).

## Verdict: **MINOR (close-up only)**

21/32 clip-arms fail. Axe R: total 104 (sweep 0.80), 72-74 (roar 0.35, march 0.92); dev 30-34; flex 41-42. L hand on the haft (2H, gated as held): joint 46-82. Snaps L: 56 (block 0.05, inside the clip crossfade), 48 (chop 0.25), 56 (sweep 0.83, strike window), 37-39 elsewhere. Elbow: 1-frame band step 20 at frame 1 of chains/hit/lash/roar/shackle R (crossfade), death step 30 at 2.75 both arms (lying face down). Iron cuffs hide the wrist; the 7-frame game-camera strips show the L-hand turns as part of the axe swing.

## Phase-2 fix plan

- forearm_twist pass on R (sweep/roar/march)
- L hand regrip on the haft (k19-style) in block/chop/sweep: turn <=30/frame in strike windows
- frame-1 band steps sit inside the 0.1-0.2 s crossfade and the death step is face-down: no action

## Rig

- arm layout: {'l': 'sibling', 'r': 'sibling'}; twist bone used for the wrist JOINT roll: {'l': 'forearm_tw.l', 'r': 'forearm_tw.r'}
- idle wrap baseline (max skin-band roll step in malakar_idle): l 0.7, r 14.3
- held props: malakar_axe.glb on handslot.r
- rules: elbow flex>110: wrapb<=60, |lowerarm own twist|<=60, band step<=15/frame (elbow_gate); flex>60: |az|<=90 (not inverted), az step<=30/frame (no pop); |az|>45 counted (k19 info); wrist held hand: |joint vs twist bone|<=30, |total|<=85, |flex|<=40, |dev|<=25; snaps hand vs lowerarm turn <=15/frame outside [hit-0.30,hit+0.12], <=30 inside, never >45
- 2H = an empty hand within 30 cm of the other hand's prop slot (on the same haft): gated as a held hand.

## Table (every clip x arm, every 60 fps frame)

Elbow: fail frames at flex>110 (wrap-idle>60 / own twist>60 / band step>15), worst; INV = elbow cap inverted (bend >90 deg off the natural hinge at flex>60), POP = bend direction jumps >30/frame. Wrist: fail frames (held hands only), worst joint / total / flex / dev. Snaps: frames over 15 (30 in strike windows), >45 count, max. Wrap: max (wrap - idle) over the clip.

| clip | arm | hand | flex max | elbow | INV / POP | wrist | joint | total | flex | dev | snaps | wrap-idle max | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| block | l | 2H 13f | 45 | ok | - | **10** | 72@0.05 | 72@0.05 | 17 | 30 | **10** (in 0 / out 10, >45: 2) max 56@0.05 | 51@0.05 | **FAIL** |
| block | r | axe | 120 | ok | - | **22** | 46@0.20 | 46@0.20 | 42 | 33 | **1** (in 0 / out 1, >45: 0) max 23@0.05 | 18@0.20 | **FAIL** |
| brace | l | empty | 27 | ok | - | empty (61) | 36@0.10 | 36@0.60 | 12 | 6 | ok max 8@0.05 | 25@0.10 | PASS |
| brace | r | axe | 5 | ok | - | **61** | 38@0.20 | 38@0.20 | 41 | 17 | ok max 1@0.37 | 12@0.25 | **FAIL** |
| chains | l | empty | 5 | ok | - | empty (0) | 1@0.10 | 1@0.10 | 16 | 10 | ok max 0@0.28 | 1@0.73 | PASS |
| chains | r | axe | 122 | **1** (wrap 5@0.50, step 20) | - | ok | 27@0.50 | 27@0.50 | 18 | 14 | ok max 2@0.63 | 5@0.50 | **FAIL** |
| charge | l | empty | 40 | ok | - | empty (40) | 51@0.42 | 52@0.42 | 12 | 9 | **2** (in 0 / out 2, >45: 0) max 18@0.37 | 36@0.42 | **FAIL** |
| charge | r | axe | 5 | ok | - | **40** | 43@0.35 | 43@0.58 | 41 | 18 | ok max 4@0.37 | 16@0.35 | **FAIL** |
| chop | l | 2H 82f | 57 | ok | - | **69** | 55@0.12 | 55@0.12 | 28 | 33 | **9** (in 0 / out 9, >45: 1) max 48@0.25 | 39@0.12 | **FAIL** |
| chop | r | axe | 120 | ok | - | **79** | 45@1.03 | 45@1.03 | 33 | 33 | **4** (in 0 / out 4, >45: 0) max 23@1.97 | 18@1.03 | **FAIL** |
| death | l | empty | 131 | **10** (wrap 35@2.53, step 30) | - | empty (45) | 50@2.53 | 47@2.43 | 23 | 67 | ok max 13@1.92 | 35@2.53 | **FAIL** |
| death | r | axe | 131 | **10** (wrap 21@2.53, step 30) | - | ok | 24@0.00 | 24@0.00 | 23 | 68 | ok max 13@1.92 | 21@2.53 | **FAIL** |
| execute | l | 2H 75f | 50 | ok | - | **68** | 50@2.42 | 50@2.42 | 19 | 33 | **8** (in 0 / out 8, >45: 0) max 37@2.28 | 35@2.42 | **FAIL** |
| execute | r | axe | 120 | ok | - | **89** | 46@1.12 | 46@1.12 | 33 | 32 | **3** (in 0 / out 3, >45: 0) max 24@2.22 | 18@1.12 | **FAIL** |
| hit | l | empty | 5 | ok | - | empty (0) | 2@0.13 | 2@0.13 | 16 | 13 | ok max 4@0.07 | 1@0.05 | PASS |
| hit | r | axe | 120 | **1** (wrap 12@0.13, step 20) | - | **16** | 38@0.13 | 38@0.13 | 19 | 12 | ok max 2@0.07 | 12@0.13 | **FAIL** |
| idle | l | empty | 5 | ok | - | empty (0) | 1@4.47 | 1@4.47 | 17 | 10 | ok max 0@0.05 | 0@0.78 | PASS |
| idle | r | axe | 120 | ok | - | ok | 5@0.63 | 25@0.67 | 17 | 13 | ok max 0@2.87 | 1@3.08 | PASS |
| lash | l | empty | 6 | ok | - | empty (0) | 1@0.08 | 1@0.10 | 16 | 10 | ok max 1@0.28 | 1@0.42 | PASS |
| lash | r | axe | 121 | **1** (wrap 5@0.45, step 20) | - | ok | 27@0.45 | 27@0.45 | 18 | 14 | ok max 2@0.60 | 5@0.45 | **FAIL** |
| march | l | 2H 39f | 40 | ok | - | **15** | 82@0.92 | 82@0.92 | 41 | 32 | **2** (in 1 / out 1, >45: 0) max 39@0.88 | 58@0.92 | **FAIL** |
| march | r | axe | 93 | ok | - | **79** | 74@0.92 | 74@0.92 | 41 | 30 | ok max 28@0.88 | 38@0.92 | **FAIL** |
| roar | l | empty | 85 | ok | - | empty (0) | 7@1.77 | 7@1.77 | 16 | 10 | ok max 0@0.58 | 4@1.77 | PASS |
| roar | r | axe | 120 | **1** (wrap 27@2.15, step 20) | - | **137** | 72@2.00 | 72@2.00 | 20 | 34 | ok max 4@0.17 | 37@2.00 | **FAIL** |
| run | l | empty | 42 | ok | - | empty (42) | 48@0.48 | 50@0.53 | 14 | 10 | ok max 15@0.63 | 33@0.48 | PASS |
| run | r | axe | 5 | ok | - | **45** | 41@0.47 | 41@0.47 | 41 | 16 | ok max 3@0.65 | 15@0.47 | **FAIL** |
| shackle | l | empty | 5 | ok | - | empty (0) | 1@0.03 | 1@0.10 | 16 | 10 | ok max 1@1.80 | 1@1.10 | PASS |
| shackle | r | axe | 122 | **1** (wrap 9@1.40, step 20) | - | **36** | 32@1.40 | 32@1.40 | 18 | 13 | ok max 3@0.68 | 9@1.40 | **FAIL** |
| sweep | l | 2H 51f | 76 | ok | - | **14** | 46@1.63 | 46@1.63 | 16 | 33 | **1** (in 1 / out 0, >45: 1) max 56@0.83 | 82@0.80 | **FAIL** |
| sweep | r | axe | 120 | ok | - | **95** | 104@0.80 | 104@0.80 | 25 | 33 | **1** (in 1 / out 0, >45: 0) max 35@0.83 | 59@0.80 | **FAIL** |
| walk | l | empty | 40 | ok | - | empty (23) | 4@0.32 | 5@0.23 | 7 | 29 | ok max 2@0.10 | 2@0.32 | PASS |
| walk | r | axe | 124 | ok | - | ok | 4@0.67 | 23@0.68 | 17 | 14 | ok max 0@0.53 | 2@0.37 | PASS |

clip-arms failing: 21 / 32

## Renders

Each row image: close-up A (full 1024 px, forearm + wrist, real texture), close-up B (turned 90 deg round the forearm), the numbers at that frame, and the game camera (38 deg pitch, ortho 8/scale, the z8 view) facing him and 45 deg to the arm side, cropped at NATIVE pixels (what the player sees).

- overview (all rows at 1/4): https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/malakar_overview.jpg
- block l t=0.05: wrist joint 72 total 72 flex -11 dev -19; wrist worst-TOTAL 72 joint 72; hand snap 56/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_block.l.f003.jpg
- block r t=0.20: wrist joint -46 total -46 flex 42 dev 14; wrist worst-TOTAL -46 joint -46 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_block.r.f012.jpg
- block r t=0.05: hand snap 23/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_block.r.f003.jpg
- brace r t=0.07: wrist joint -38 total -38 flex 41 dev 17; wrist worst-TOTAL -38 joint -38 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_brace.r.f004.jpg
- chains r t=0.02: elbow wrapb 3 step 20 flex 120 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_chains.r.f001.jpg
- charge l t=0.37: hand snap 18/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_charge.l.f022.jpg
- charge r t=0.35: wrist joint -43 total -43 flex 35 dev 11 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_charge.r.f021.jpg
- charge r t=0.58: wrist worst-TOTAL -43 joint -43 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_charge.r.f035.jpg
- chop l t=0.12: wrist joint 55 total 55 flex 1 dev -19; wrist worst-TOTAL 55 joint 55 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_chop.l.f007.jpg
- chop l t=0.25: hand snap 48/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_chop.l.f015.jpg
- chop r t=1.03: wrist joint 45 total 45 flex 27 dev -30; wrist worst-TOTAL 45 joint 45 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_chop.r.f062.jpg
- chop r t=1.97: hand snap 23/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_chop.r.f118.jpg
- death l t=2.75: elbow wrapb 25 step 30 flex 131 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_death.l.f165.jpg
- death r t=2.75: elbow wrapb 11 step 30 flex 131 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_death.r.f165.jpg
- execute l t=2.42: wrist joint 50 total 50 flex 2 dev -22; wrist worst-TOTAL 50 joint 50 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_execute.l.f145.jpg
- execute l t=2.28: hand snap 37/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_execute.l.f137.jpg
- execute r t=1.12: wrist joint 46 total 46 flex 28 dev -30; wrist worst-TOTAL 46 joint 46 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_execute.r.f067.jpg
- execute r t=2.22: hand snap 24/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_execute.r.f133.jpg
- hit r t=0.02: elbow wrapb 3 step 20 flex 120 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_hit.r.f001.jpg
- hit r t=0.13: wrist joint 38 total 38 flex -19 dev 4; wrist worst-TOTAL 38 joint 38 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_hit.r.f008.jpg
- lash r t=0.02: elbow wrapb 3 step 20 flex 120 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_lash.r.f001.jpg
- march l t=0.92: wrist joint 82 total 82 flex 12 dev 30; wrist worst-TOTAL 82 joint 82; hand snap 39/frame (limit 30) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_march.l.f055.jpg
- march r t=0.92: wrist joint 74 total 74 flex 26 dev -28; wrist worst-TOTAL 74 joint 74 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_march.r.f055.jpg
- roar r t=0.02: elbow wrapb 4 step 20 flex 120 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_roar.r.f001.jpg
- roar r t=0.35: wrist joint 72 total 72 flex 9 dev -32; wrist worst-TOTAL 72 joint 72 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_roar.r.f021.jpg
- run r t=0.45: wrist joint -41 total -41 flex 41 dev 16; wrist worst-TOTAL -41 joint -41 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_run.r.f027.jpg
- shackle r t=0.02: elbow wrapb 3 step 20 flex 120 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_shackle.r.f001.jpg
- shackle r t=1.38: wrist joint 32 total 32 flex -18 dev 7; wrist worst-TOTAL 32 joint 32 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_shackle.r.f083.jpg
- sweep l t=1.63: wrist joint 46 total 46 flex 0 dev -18; wrist worst-TOTAL 46 joint 46 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_sweep.l.f098.jpg
- sweep l t=0.83: hand snap 56/frame (limit 30) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_sweep.l.f050.jpg
- sweep r t=0.80: wrist joint 104 total 104 flex -16 dev -5; wrist worst-TOTAL 104 joint 104; hand snap 35/frame (limit 30) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/rows/malakar_sweep.r.f048.jpg

Visibility checks (game camera at 8 azimuths round him + the arm-plane view; or a 7-frame strip round a >45 snap):

- block l t=0.05 [snap 56] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/turn/malakar_block.l.f003.strip.jpg
- chop l t=0.25 [snap 48] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/turn/malakar_chop.l.f015.strip.jpg
- sweep l t=0.83 [snap 56] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/turn/malakar_sweep.l.f050.strip.jpg
- sweep r t=0.80 [worst total 104] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/turn/malakar_sweep.r.f048.turn.jpg
- march l t=0.92 [worst total 82] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/turn/malakar_march.l.f055.turn.jpg

Data: https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/malakar_table.txt, https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/malakar_audit.json, per-frame CSVs https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/malakar/frames/<clip>.<arm>.csv
Tools: handoff/tools/arm_audit/ (arm_audit.py, pick_frames.py, arm_rend.py, arm_turn.py, sheet.py, turnsheet.py).

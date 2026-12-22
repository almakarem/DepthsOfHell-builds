# Arm audit phase 1 (read-only): ravus

Worker arm_b, 2026-12-23. Source: origin/tripo-rigs ec8a6c43, `assets/characters/guardians/ravus/ravus_clips.glb` + `_tripo.glb` (the clips the game loads).

## Verdict: **VISIBLE (borderline: the cuts sabre flip)**

8/34 clip-arms fail. cuts R: the hand turns 88 deg in ONE frame at 0.65 s (2 frames over 45, inside a strike window); in the game-camera strip (f36-42) the sabre visibly flips between f38 and f39; at that frame total 147, joint 68, and the close-up shows the grip floating in an open hand. gallows R: true hyperextension, the elbow bends 64 deg the wrong way (az 180 at 0.95) for 42 frames (0.7 s), confirmed by the arm-plane view; at the game camera the coat sleeve hides the joint and it reads as a dropped arm. cuts R INV az 131 + POP 40/frame (0.57); mist R INV az 120. Wrist total 86-95 in count/gallows/mist/nooses/phase/roar/wail with joint only 12-18 (forearm twist, not the hand).

## Phase-2 fix plan

- cuts R: hand regrip (k19-style), the turn spread over 3+ frames (<=30/frame), grip closed on the haft
- gallows/cuts/mist R: elbow re-key with upper-arm roll (remove the hyperextension and the POP)
- forearm_twist pass for the 86-95 totals (the wrist bone carries the far-forearm skin)
- fold in the queued mesh fix below

## Queued mesh fixes, folded into this Guardian's phase-2 round (all_guardians_mesh_audit_plan.md)

- re-measured (raw M7 vs shipped ravus_tripo.glb, align 5.3 mm, forearm zone): removed forearm area L / R = 544 / 651 cm2 at 6 mm, 117 / 212 cm2 at 15 mm, 14 / 34 cm2 at 25 mm. So ~84% of the 15 mm loss is remesh shift (surface moved 15-25 mm), and the real deletion is about 14 cm2 L / 34 cm2 R, one island per arm, reaching 29 cm above the wrist (the cuff). Hand zone ~600 cm2 at 25 mm is the replaced posable hands (expected). Phase 2: restore only that 25 mm residue at the cuff, and only if it shows in a close-up.

## Rig

- arm layout: {'l': 'sibling', 'r': 'sibling'}; twist bone used for the wrist JOINT roll: {'l': 'wrist.l', 'r': 'wrist.r'}
- idle wrap baseline (max skin-band roll step in ravus_idle): l 0.8, r 27.8
- held props: ravus_sabre.glb on handslot.r
- rules: elbow flex>110: wrapb<=60, |lowerarm own twist|<=60, band step<=15/frame (elbow_gate); flex>60: |az|<=90 (not inverted), az step<=30/frame (no pop); |az|>45 counted (k19 info); wrist held hand: |joint vs twist bone|<=30, |total|<=85, |flex|<=40, |dev|<=25; snaps hand vs lowerarm turn <=15/frame outside [hit-0.30,hit+0.12], <=30 inside, never >45
- 2H = an empty hand within 30 cm of the other hand's prop slot (on the same haft): gated as a held hand.

## Table (every clip x arm, every 60 fps frame)

Elbow: fail frames at flex>110 (wrap-idle>60 / own twist>60 / band step>15), worst; INV = elbow cap inverted (bend >90 deg off the natural hinge at flex>60), POP = bend direction jumps >30/frame. Wrist: fail frames (held hands only), worst joint / total / flex / dev. Snaps: frames over 15 (30 in strike windows), >45 count, max. Wrap: max (wrap - idle) over the clip.

| clip | arm | hand | flex max | elbow | INV / POP | wrist | joint | total | flex | dev | snaps | wrap-idle max | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| count | l | empty | 62 | ok | - | empty (0) | 0@1.60 | 2@0.05 | 16 | 6 | ok max 2@0.10 | 1@0.10 | PASS |
| count | r | sabre | 116 | ok | - | **18** | 13@0.90 | 92@0.90 | 6 | 11 | ok max 14@0.62 | 28@1.30 | **FAIL** |
| cuts | l | empty | 41 | ok | - | empty (0) | 0@1.60 | 2@0.05 | 16 | 6 | ok max 2@0.10 | 1@0.10 | PASS |
| cuts | r | sabre | 116 | ok | **INV 2** (az 131@1.00) **POP 2** (40/f@0.57) | **39** | 68@0.65 | 147@0.65 | 17 | 14 | **9** (in 4 / out 5, >45: 2) max 88@0.65 | 34@0.65 | **FAIL** |
| dash | l | empty | 5 | ok | - | empty (0) | 0@0.00 | 0@0.00 | 16 | 6 | ok max 0@0.00 | 1@0.00 | PASS |
| dash | r | sabre | 107 | ok | - | ok | 11@0.15 | 78@0.18 | 5 | 2 | ok max 0@0.12 | 3@0.43 | PASS |
| dash_recover | l | empty | 34 | ok | - | empty (0) | 0@0.00 | 1@0.33 | 16 | 6 | ok max 0@0.25 | 1@0.07 | PASS |
| dash_recover | r | sabre | 116 | ok | - | ok | 12@0.07 | 82@0.07 | 5 | 2 | ok max 3@0.13 | 5@0.07 | PASS |
| dash_wind | l | empty | 26 | ok | - | empty (0) | 0@0.00 | 1@0.00 | 16 | 6 | ok max 0@0.17 | 1@0.25 | PASS |
| dash_wind | r | sabre | 121 | ok | - | ok | 11@0.25 | 78@0.25 | 5 | 2 | ok max 8@0.05 | 13@0.12 | PASS |
| death | l | empty | 43 | ok | - | empty (0) | 2@0.70 | 3@2.05 | 17 | 11 | ok max 2@1.80 | 1@0.68 | PASS |
| death | r | sabre | 121 | ok | - | ok | 9@0.22 | 69@0.22 | 12 | 12 | ok max 4@0.45 | 27@1.78 | PASS |
| gallows | l | empty | 41 | ok | - | empty (0) | 0@2.60 | 2@1.60 | 16 | 6 | ok max 0@1.52 | 1@0.93 | PASS |
| gallows | r | sabre | 116 | ok | **INV 42** (az 180@0.95) | **36** | 14@1.78 | 94@1.78 | 16 | 4 | ok max 13@1.03 | 26@1.05 | **FAIL** |
| hit | l | empty | 41 | ok | - | empty (0) | 0@0.00 | 2@0.00 | 16 | 6 | ok max 0@0.07 | 0@0.13 | PASS |
| hit | r | sabre | 116 | ok | - | ok | 9@0.00 | 66@0.00 | 4 | 1 | ok max 3@0.07 | 9@0.13 | PASS |
| idle | l | empty | 46 | ok | - | empty (0) | 0@2.62 | 2@2.37 | 16 | 6 | ok max 0@2.23 | 0@1.98 | PASS |
| idle | r | sabre | 116 | ok | - | ok | 9@2.38 | 69@2.37 | 4 | 1 | ok max 0@2.13 | 3@0.30 | PASS |
| mist | l | empty | 41 | ok | - | empty (0) | 0@1.20 | 2@0.05 | 16 | 6 | ok max 2@0.10 | 1@0.10 | PASS |
| mist | r | sabre | 126 | ok | **INV 4** (az 120@0.83) | **2** | 13@0.18 | 86@0.18 | 12 | 9 | **3** (in 0 / out 3, >45: 0) max 21@0.97 | 27@1.07 | **FAIL** |
| nooses | l | empty | 44 | ok | - | empty (0) | 0@2.20 | 2@0.30 | 16 | 6 | ok max 0@0.60 | 1@1.37 | PASS |
| nooses | r | sabre | 119 | ok | - | **73** | 18@1.32 | 95@1.27 | 13 | 4 | ok max 2@0.87 | 8@1.22 | **FAIL** |
| phase | l | empty | 41 | ok | - | empty (0) | 0@0.00 | 2@0.08 | 16 | 6 | ok max 2@0.10 | 1@0.10 | PASS |
| phase | r | sabre | 119 | ok | - | **13** | 12@1.15 | 86@1.15 | 5 | 4 | ok max 8@0.78 | 27@1.82 | **FAIL** |
| roar | l | empty | 72 | ok | - | empty (0) | 0@2.20 | 2@0.58 | 16 | 6 | ok max 2@0.12 | 1@0.10 | PASS |
| roar | r | sabre | 117 | ok | - | **31** | 14@1.05 | 92@1.05 | 6 | 6 | ok max 6@1.55 | 27@0.50 | **FAIL** |
| run | l | empty | 30 | ok | - | empty (0) | 0@0.37 | 1@0.02 | 16 | 6 | ok max 0@0.68 | 1@0.27 | PASS |
| run | r | sabre | 117 | ok | - | ok | 11@0.40 | 77@0.40 | 7 | 2 | ok max 1@0.72 | 3@0.40 | PASS |
| wail | l | empty | 94 | ok | - | empty (0) | 0@2.20 | 3@0.75 | 16 | 6 | ok max 2@0.12 | 1@0.10 | PASS |
| wail | r | sabre | 120 | ok | - | **28** | 14@1.15 | 92@1.15 | 7 | 7 | ok max 15@0.87 | 27@0.40 | **FAIL** |
| walk | l | empty | 42 | ok | - | empty (0) | 0@0.02 | 2@0.82 | 16 | 6 | ok max 0@0.63 | 1@0.42 | PASS |
| walk | r | sabre | 115 | ok | - | ok | 9@0.83 | 67@0.83 | 5 | 2 | ok max 1@0.12 | 4@0.38 | PASS |
| wanted | l | empty | 105 | ok | - | empty (0) | 0@1.50 | 3@0.43 | 16 | 6 | ok max 1@0.58 | 1@0.43 | PASS |
| wanted | r | sabre | 116 | ok | - | ok | 9@0.43 | 66@1.37 | 4 | 4 | ok max 4@0.58 | 13@0.75 | PASS |

clip-arms failing: 8 / 34

## Renders

Each row image: close-up A (full 1024 px, forearm + wrist, real texture), close-up B (turned 90 deg round the forearm), the numbers at that frame, and the game camera (38 deg pitch, ortho 8/scale, the z8 view) facing him and 45 deg to the arm side, cropped at NATIVE pixels (what the player sees).

- overview (all rows at 1/4): https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/ravus_overview.jpg
- count r t=0.88: wrist joint 13 total 92 flex 6 dev -1; wrist worst-TOTAL 92 joint 13 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_count.r.f053.jpg
- cuts r t=1.00: INVERTED az 131 flex 63 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_cuts.r.f060.jpg
- cuts r t=0.57: elbow POP 40/frame flex 67 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_cuts.r.f034.jpg
- cuts r t=0.65: wrist joint 68 total 147 flex 6 dev -2; wrist worst-TOTAL 147 joint 68; hand snap 88/frame (limit 30) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_cuts.r.f039.jpg
- gallows r t=0.95: INVERTED az 180 flex 64 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_gallows.r.f057.jpg
- gallows r t=1.77: wrist joint 14 total 94 flex 3 dev 2; wrist worst-TOTAL 94 joint 14 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_gallows.r.f106.jpg
- mist r t=0.83: INVERTED az 120 flex 62 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_mist.r.f050.jpg
- mist r t=0.18: wrist joint 13 total 86 flex 4 dev -1; wrist worst-TOTAL 86 joint 13 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_mist.r.f011.jpg
- mist r t=0.97: hand snap 21/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_mist.r.f058.jpg
- nooses r t=1.25: wrist joint 18 total 95 flex 13 dev -4; wrist worst-TOTAL 95 joint 18 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_nooses.r.f075.jpg
- phase r t=1.15: wrist joint 12 total 86 flex 5 dev -2; wrist worst-TOTAL 86 joint 12 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_phase.r.f069.jpg
- roar r t=1.03: wrist joint 14 total 92 flex 5 dev 3; wrist worst-TOTAL 92 joint 14 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_roar.r.f062.jpg
- wail r t=1.13: wrist joint 14 total 92 flex 7 dev 4; wrist worst-TOTAL 92 joint 14 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/rows/ravus_wail.r.f068.jpg

Visibility checks (game camera at 8 azimuths round him + the arm-plane view; or a 7-frame strip round a >45 snap):

- cuts r t=1.00 [INV az 131] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/turn/ravus_cuts.r.f060.turn.jpg
- cuts r t=0.65 [snap 88] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/turn/ravus_cuts.r.f039.strip.jpg
- gallows r t=0.95 [INV az 180] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/turn/ravus_gallows.r.f057.turn.jpg
- mist r t=0.83 [INV az 120] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/turn/ravus_mist.r.f050.turn.jpg
- cuts r t=0.65 [worst total 147] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/turn/ravus_cuts.r.f039.turn.jpg
- nooses r t=1.27 [worst total 95] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/turn/ravus_nooses.r.f076.turn.jpg

Data: https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/ravus_table.txt, https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/ravus_audit.json, per-frame CSVs https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/ravus/frames/<clip>.<arm>.csv
Tools: handoff/tools/arm_audit/ (arm_audit.py, pick_frames.py, arm_rend.py, arm_turn.py, sheet.py, turnsheet.py).

# Arm audit phase 1 (read-only): isaac

Worker arm_b, 2026-12-23. Source: origin/tripo-rigs ec8a6c43, `assets/characters/guardians/isaac/isaac_clips.glb` + `_tripo.glb` (the clips the game loads).

## Verdict: **MINOR (close-up only)**

8/28 clip-arms fail. Staff hand R: total roll vs the forearm 140 (roar 1.30 s), 131 (sermon 0.78), 123 (ray 0.77), 114 (pages); deviation 31-34 in the attacks. Rosary L: brimstone total 106, ring dev 33. Elbow: roar R wrap 72 over idle at flex 116 (43 frames). Snaps: sermon 1 frame at 15. No inverted elbows. The long coat sleeve hides the forearm; only the turned hand / thin wrist at the cuff shows, and only in close-up.

## Phase-2 fix plan

- forearm_twist pass on R (roar/sermon/ray/pages): carry the hand roll into the twist band so the total drops under 85 and the roar wrap under 60
- small hand re-key (deviation) in the attacks; L rosary brimstone total 106 via the same twist pass
- no mesh work (Isaac's raw coat armhole is on the leave-as-is list)

## Rig

- arm layout: {'l': 'sibling', 'r': 'sibling'}; twist bone used for the wrist JOINT roll: {'l': 'wrist.l', 'r': 'wrist.r'}
- idle wrap baseline (max skin-band roll step in isaac_idle): l 2.0, r 10.8
- held props: isaac_staff.glb on handslot.r, isaac_rosary.glb on handslot.l
- rules: elbow flex>110: wrapb<=60, |lowerarm own twist|<=60, band step<=15/frame (elbow_gate); flex>60: |az|<=90 (not inverted), az step<=30/frame (no pop); |az|>45 counted (k19 info); wrist held hand: |joint vs twist bone|<=30, |total|<=85, |flex|<=40, |dev|<=25; snaps hand vs lowerarm turn <=15/frame outside [hit-0.30,hit+0.12], <=30 inside, never >45
- 2H = an empty hand within 30 cm of the other hand's prop slot (on the same haft): gated as a held hand.

## Table (every clip x arm, every 60 fps frame)

Elbow: fail frames at flex>110 (wrap-idle>60 / own twist>60 / band step>15), worst; INV = elbow cap inverted (bend >90 deg off the natural hinge at flex>60), POP = bend direction jumps >30/frame. Wrist: fail frames (held hands only), worst joint / total / flex / dev. Snaps: frames over 15 (30 in strike windows), >45 count, max. Wrap: max (wrap - idle) over the clip.

| clip | arm | hand | flex max | elbow | INV / POP | wrist | joint | total | flex | dev | snaps | wrap-idle max | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| block | l | empty | 80 | ok | - | empty (0) | 0@0.60 | 6@0.00 | 10 | 5 | ok max 0@0.08 | 1@0.22 | PASS |
| block | r | staff | 71 | ok | - | ok | 6@0.60 | 36@0.00 | 2 | 17 | ok max 7@0.08 | 10@0.33 | PASS |
| brimstone | l | rosary | 110 | ok | - | **97** | 26@0.52 | 106@0.52 | 28 | 33 | ok max 20@0.63 | 30@0.52 | **FAIL** |
| brimstone | r | empty | 92 | ok | - | empty (0) | 0@1.60 | 4@0.00 | 10 | 5 | ok max 0@0.23 | 10@0.95 | PASS |
| death | l | empty | 93 | ok | - | empty (0) | 0@0.87 | 29@1.38 | 11 | 5 | ok max 4@1.28 | 9@1.38 | PASS |
| death | r | staff | 84 | ok | - | ok | 8@0.27 | 41@0.27 | 12 | 24 | ok max 3@0.45 | 11@1.45 | PASS |
| hit | l | empty | 86 | ok | - | empty (0) | 0@0.45 | 6@0.00 | 10 | 5 | ok max 0@0.05 | 1@0.18 | PASS |
| hit | r | staff | 79 | ok | - | ok | 8@0.10 | 47@0.12 | 2 | 17 | ok max 2@0.05 | 3@0.12 | PASS |
| idle | l | empty | 59 | ok | - | empty (0) | 0@0.05 | 6@0.68 | 10 | 5 | ok max 0@1.12 | 1@1.90 | PASS |
| idle | r | staff | 77 | ok | - | ok | 7@3.35 | 38@2.55 | 2 | 23 | ok max 0@3.92 | 1@1.48 | PASS |
| pages | l | empty | 60 | ok | - | empty (0) | 0@0.00 | 6@0.38 | 10 | 5 | ok max 1@0.50 | 2@0.62 | PASS |
| pages | r | staff | 71 | ok | - | **36** | 34@0.42 | 114@0.40 | 12 | 34 | ok max 29@0.50 | 27@0.40 | **FAIL** |
| rapture | l | empty | 102 | ok | - | empty (0) | 0@1.60 | 6@0.00 | 10 | 5 | ok max 0@0.17 | 2@1.17 | PASS |
| rapture | r | staff | 85 | ok | - | **46** | 36@1.60 | 96@1.60 | 10 | 31 | ok max 2@0.52 | 27@1.60 | **FAIL** |
| ray | l | empty | 79 | ok | - | empty (0) | 0@4.00 | 6@2.97 | 10 | 5 | ok max 0@1.85 | 2@1.20 | PASS |
| ray | r | staff | 126 | ok | - | **217** | 50@0.75 | 123@0.78 | 11 | 33 | ok max 6@1.02 | 40@0.75 | **FAIL** |
| ring | l | rosary | 90 | ok | - | **44** | 5@1.50 | 19@1.50 | 23 | 33 | ok max 7@0.58 | 4@1.50 | **FAIL** |
| ring | r | empty | 80 | ok | - | empty (0) | 0@1.50 | 4@1.50 | 10 | 5 | ok max 1@0.58 | 11@1.02 | PASS |
| roar | l | empty | 96 | ok | - | empty (0) | 0@0.00 | 6@2.20 | 10 | 5 | ok max 0@1.97 | 1@1.70 | PASS |
| roar | r | staff | 117 | **43** (wrap 72@1.30, step 4) | - | **91** | 88@1.30 | 140@1.30 | 12 | 32 | ok max 9@0.58 | 72@1.30 | **FAIL** |
| run | l | empty | 5 | ok | - | empty (0) | 0@0.53 | 0@0.60 | 10 | 5 | ok max 0@0.48 | 2@0.28 | PASS |
| run | r | staff | 77 | ok | - | ok | 7@0.22 | 46@0.23 | 0 | 4 | ok max 0@0.37 | 2@0.25 | PASS |
| sermon | l | empty | 98 | ok | - | empty (0) | 0@2.40 | 6@0.00 | 10 | 5 | ok max 0@2.27 | 2@1.30 | PASS |
| sermon | r | staff | 114 | ok | - | **52** | 58@0.80 | 131@0.78 | 12 | 33 | **1** (in 0 / out 1, >45: 0) max 15@0.93 | 48@0.80 | **FAIL** |
| sunburst | l | empty | 73 | ok | - | empty (0) | 0@0.00 | 6@0.00 | 10 | 5 | ok max 1@0.62 | 2@0.98 | PASS |
| sunburst | r | staff | 87 | ok | - | **47** | 31@0.93 | 84@0.98 | 12 | 33 | ok max 24@0.62 | 22@0.95 | **FAIL** |
| walk | l | empty | 5 | ok | - | empty (0) | 0@0.53 | 0@1.15 | 10 | 5 | ok max 0@0.13 | 2@0.50 | PASS |
| walk | r | staff | 84 | ok | - | ok | 7@0.45 | 43@0.43 | 2 | 18 | ok max 0@0.65 | 1@0.43 | PASS |

clip-arms failing: 8 / 28

## Renders

Each row image: close-up A (full 1024 px, forearm + wrist, real texture), close-up B (turned 90 deg round the forearm), the numbers at that frame, and the game camera (38 deg pitch, ortho 8/scale, the z8 view) facing him and 45 deg to the arm side, cropped at NATIVE pixels (what the player sees).

- overview (all rows at 1/4): https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/isaac_overview.jpg
- brimstone l t=0.52: wrist joint -26 total -106 flex 28 dev 26; wrist worst-TOTAL -106 joint -26 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_brimstone.l.f031.jpg
- pages r t=0.40: wrist joint 34 total 114 flex 8 dev 29; wrist worst-TOTAL 114 joint 34 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_pages.r.f024.jpg
- rapture r t=1.60: wrist joint 36 total 96 flex 10 dev -30; wrist worst-TOTAL 96 joint 36 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_rapture.r.f096.jpg
- ray r t=0.77: wrist joint 50 total 123 flex 10 dev -28; wrist worst-TOTAL 123 joint 50 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_ray.r.f046.jpg
- ring l t=0.48: wrist joint 3 total 10 flex 20 dev 33 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_ring.l.f029.jpg
- ring l t=0.00: wrist worst-TOTAL -19 joint -5 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_ring.l.f000.jpg
- roar r t=1.30: elbow wrapb 72 step 0 flex 116; wrist joint 88 total 140 flex 10 dev -30; wrist worst-TOTAL 140 joint 88 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_roar.r.f078.jpg
- sermon r t=0.78: wrist joint 58 total 131 flex 12 dev -32; wrist worst-TOTAL 131 joint 58 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_sermon.r.f047.jpg
- sermon r t=0.93: hand snap 15/frame (limit 15) -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_sermon.r.f056.jpg
- sunburst r t=0.63: wrist joint 21 total 80 flex 9 dev -33 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_sunburst.r.f038.jpg
- sunburst r t=0.97: wrist worst-TOTAL 84 joint 31 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/rows/isaac_sunburst.r.f058.jpg

Visibility checks (game camera at 8 azimuths round him + the arm-plane view; or a 7-frame strip round a >45 snap):

- roar r t=1.30 [wrap 72] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/turn/isaac_roar.r.f078.turn.jpg
- sermon r t=0.78 [worst total 131] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/turn/isaac_sermon.r.f047.turn.jpg

Data: https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/isaac_table.txt, https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/isaac_audit.json, per-frame CSVs https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/isaac/frames/<clip>.<arm>.csv
Tools: handoff/tools/arm_audit/ (arm_audit.py, pick_frames.py, arm_rend.py, arm_turn.py, sheet.py, turnsheet.py).

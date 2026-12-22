# Arm audit phase 1 (read-only): olivier

Worker arm_b, 2026-12-23. Source: origin/tripo-rigs ec8a6c43, `assets/characters/guardians/olivier/olivier_clips.glb` + `_tripo.glb` (the clips the game loads).

## Verdict: **MINOR (close-up only)**

23/46 clip-arms fail, almost all wrist deviation. Balance R: dev 25-46 in most clips (audit, garnish, hook, twinpans, wings 46), total up to 99 (ledger 2.33). Ledger L: slam total 102 / dev 40, interest dev 42. No elbow fails, no inverted elbows, no snaps. Renders: audit R 1.03 the hand bends sideways out of the cuff in close-up; the wide robe sleeve hides it at the game camera. Two-hand contact: ledger l 8 frames, tithe r 2 frames.

## Phase-2 fix plan

- hand re-key of the R deviation (rotate the balance hand about hand Z back under 25 in audit/garnish/hook/twinpans/wings/bankrupt/coins/sweep/judgement)
- L slam/interest: small re-key; ledger R total 99: forearm_twist pass (the wrist bone carries the far-forearm skin)

## Rig

- arm layout: {'l': 'sibling', 'r': 'sibling'}; twist bone used for the wrist JOINT roll: {'l': 'wrist.l', 'r': 'wrist.r'}
- idle wrap baseline (max skin-band roll step in olivier_idle): l 0.0, r 16.3
- held props: olivier_balance.glb on handslot.r, olivier_ledger.glb on handslot.l, olivier_ledger_open.glb on handslot.l, olivier_quill.glb on handslot.r, olivier_ledger.glb on chest
- rules: elbow flex>110: wrapb<=60, |lowerarm own twist|<=60, band step<=15/frame (elbow_gate); flex>60: |az|<=90 (not inverted), az step<=30/frame (no pop); |az|>45 counted (k19 info); wrist held hand: |joint vs twist bone|<=30, |total|<=85, |flex|<=40, |dev|<=25; snaps hand vs lowerarm turn <=15/frame outside [hit-0.30,hit+0.12], <=30 inside, never >45
- 2H = an empty hand within 30 cm of the other hand's prop slot (on the same haft): gated as a held hand.

## Table (every clip x arm, every 60 fps frame)

Elbow: fail frames at flex>110 (wrap-idle>60 / own twist>60 / band step>15), worst; INV = elbow cap inverted (bend >90 deg off the natural hinge at flex>60), POP = bend direction jumps >30/frame. Wrist: fail frames (held hands only), worst joint / total / flex / dev. Snaps: frames over 15 (30 in strike windows), >45 count, max. Wrap: max (wrap - idle) over the clip.

| clip | arm | hand | flex max | elbow | INV / POP | wrist | joint | total | flex | dev | snaps | wrap-idle max | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| audit | l | ledger | 90 | ok | - | ok | 0@1.52 | 0@1.52 | 4 | 14 | ok max 0@1.60 | 0@1.52 | PASS |
| audit | r | balance | 77 | ok | - | **82** | 28@0.90 | 84@1.00 | 25 | 46 | ok max 12@1.05 | 8@0.98 | **FAIL** |
| bankrupt | l | ledger | 90 | ok | - | ok | 0@0.50 | 0@0.50 | 3 | 14 | ok max 0@0.75 | 0@0.93 | PASS |
| bankrupt | r | balance | 88 | ok | - | **110** | 2@3.00 | 43@0.25 | 3 | 32 | ok max 1@0.13 | 2@0.27 | **FAIL** |
| coins | l | ledger | 90 | ok | - | ok | 0@0.30 | 0@0.30 | 4 | 14 | ok max 0@0.45 | 0@0.63 | PASS |
| coins | r | balance | 73 | ok | - | **79** | 26@1.30 | 50@0.32 | 5 | 33 | ok max 5@1.28 | 16@1.17 | **FAIL** |
| death | l | ledger | 92 | ok | - | ok | 0@0.52 | 0@0.52 | 14 | 22 | ok max 3@1.47 | 4@2.53 | PASS |
| death | r | balance | 76 | ok | - | **8** | 2@0.23 | 44@0.23 | 15 | 26 | ok max 3@0.48 | 16@1.17 | **FAIL** |
| foreclose | l | ledger | 90 | ok | - | ok | 0@0.35 | 0@0.35 | 3 | 14 | ok max 0@1.53 | 0@1.63 | PASS |
| foreclose | r | balance | 88 | ok | - | **75** | 2@0.23 | 43@0.22 | 3 | 32 | ok max 1@0.53 | 2@0.22 | **FAIL** |
| garnish | l | ledger | 90 | ok | - | ok | 0@1.18 | 0@1.18 | 4 | 14 | ok max 0@1.02 | 0@1.18 | PASS |
| garnish | r | balance | 78 | ok | - | **84** | 27@1.07 | 69@1.70 | 30 | 46 | ok max 11@1.02 | 7@1.55 | **FAIL** |
| glide | l | ledger | 91 | ok | - | ok | 0@0.43 | 0@0.43 | 4 | 14 | ok max 0@0.28 | 0@0.08 | PASS |
| glide | r | balance | 73 | ok | - | **5** | 2@0.08 | 42@0.08 | 2 | 25 | ok max 1@0.28 | 0@0.42 | **FAIL** |
| hit | l | ledger | 88 | ok | - | ok | 0@0.50 | 0@0.00 | 3 | 14 | ok max 0@0.07 | 0@0.13 | PASS |
| hit | r | balance | 80 | ok | - | ok | 5@0.13 | 42@0.00 | 2 | 25 | ok max 2@0.07 | 4@0.13 | PASS |
| hook | l | ledger | 90 | ok | - | ok | 0@1.22 | 0@1.22 | 4 | 14 | ok max 0@1.02 | 0@1.22 | PASS |
| hook | r | balance | 78 | ok | - | **82** | 27@1.07 | 69@1.68 | 30 | 46 | ok max 11@1.62 | 7@1.52 | **FAIL** |
| idle | l | ledger | 89 | ok | - | ok | 0@2.22 | 0@2.22 | 4 | 14 | ok max 0@2.82 | 0@3.28 | PASS |
| idle | r | balance | 74 | ok | - | **98** | 2@2.25 | 42@2.25 | 2 | 26 | ok max 0@1.70 | 0@1.35 | **FAIL** |
| interest | l | ledger | 112 | ok | - | **89** | 12@0.63 | 60@0.63 | 9 | 42 | ok max 12@0.52 | 19@1.83 | **FAIL** |
| interest | r | balance | 102 | ok | - | **26** | 26@2.12 | 82@2.10 | 4 | 40 | ok max 12@1.98 | 13@0.50 | **FAIL** |
| judgement | l | ledger | 88 | ok | - | ok | 0@0.00 | 0@3.20 | 3 | 14 | ok max 0@0.48 | 0@0.00 | PASS |
| judgement | r | balance | 73 | ok | - | **115** | 27@0.50 | 54@0.55 | 10 | 27 | ok max 1@2.97 | 5@0.17 | **FAIL** |
| ledger | l | ledger 2H 8f | 88 | ok | - | ok | 27@2.33 | 83@2.33 | 3 | 14 | ok max 13@2.13 | 23@2.37 | PASS |
| ledger | r | balance/quill | 109 | ok | - | **8** | 23@0.38 | 99@2.33 | 19 | 25 | ok max 10@2.47 | 16@0.00 | **FAIL** |
| phase | l | ledger | 88 | ok | - | ok | 0@1.12 | 0@1.12 | 4 | 14 | ok max 0@0.93 | 0@0.82 | PASS |
| phase | r | balance | 77 | ok | - | ok | 2@1.12 | 42@1.12 | 2 | 25 | ok max 0@0.93 | 0@0.97 | PASS |
| slam | l | ledger | 90 | ok | - | **53** | 28@1.62 | 102@0.37 | 6 | 40 | ok max 11@1.78 | 30@0.37 | **FAIL** |
| slam | r | balance | 107 | ok | - | **6** | 29@1.77 | 88@1.77 | 3 | 27 | ok max 12@0.27 | 15@0.23 | **FAIL** |
| stagger | l | ledger | 90 | ok | - | ok | 0@0.00 | 0@1.60 | 3 | 14 | ok max 0@0.08 | 0@0.25 | PASS |
| stagger | r | balance | 82 | ok | - | ok | 27@0.57 | 81@0.63 | 12 | 25 | ok max 5@0.95 | 10@1.22 | PASS |
| sweep | l | ledger | 90 | ok | - | ok | 0@1.33 | 0@1.33 | 4 | 14 | ok max 0@1.28 | 0@1.08 | PASS |
| sweep | r | balance | 73 | ok | - | **69** | 28@0.73 | 54@0.35 | 10 | 32 | ok max 11@0.62 | 16@1.10 | **FAIL** |
| tithe | l | ledger/ledger_open | 88 | ok | - | **4** | 2@0.83 | 51@0.00 | 4 | 29 | ok max 4@1.07 | 20@0.00 | **FAIL** |
| tithe | r | balance/quill 2H 2f | 109 | ok | - | **36** | 28@0.53 | 47@0.32 | 13 | 29 | ok max 10@0.60 | 16@0.00 | **FAIL** |
| toll | l | ledger | 90 | ok | - | ok | 0@0.23 | 0@0.23 | 3 | 14 | ok max 0@0.37 | 0@0.45 | PASS |
| toll | r | balance | 88 | ok | - | **25** | 2@0.15 | 43@0.13 | 2 | 32 | ok max 1@0.08 | 2@0.15 | **FAIL** |
| turn | l | ledger | 88 | ok | - | ok | 0@0.55 | 0@0.55 | 4 | 14 | ok max 0@0.68 | 0@0.10 | PASS |
| turn | r | balance | 73 | ok | - | **40** | 2@0.55 | 42@0.55 | 2 | 27 | ok max 0@0.68 | 0@0.10 | **FAIL** |
| twinpans | l | ledger | 90 | ok | - | ok | 0@2.05 | 0@2.05 | 4 | 14 | ok max 0@1.97 | 0@0.43 | PASS |
| twinpans | r | balance | 76 | ok | - | **77** | 27@0.70 | 79@1.48 | 28 | 46 | ok max 12@2.25 | 16@1.00 | **FAIL** |
| walk | l | ledger | 89 | ok | - | ok | 0@0.00 | 0@0.00 | 4 | 14 | ok max 0@0.42 | 0@0.75 | PASS |
| walk | r | balance | 74 | ok | - | **35** | 2@0.75 | 42@0.75 | 2 | 25 | ok max 0@0.42 | 0@1.48 | **FAIL** |
| wings | l | ledger | 90 | ok | - | ok | 0@3.05 | 0@3.05 | 4 | 14 | ok max 0@3.17 | 0@3.05 | PASS |
| wings | r | balance | 78 | ok | - | **79** | 27@2.92 | 85@2.25 | 30 | 46 | ok max 10@3.17 | 8@2.25 | **FAIL** |

clip-arms failing: 23 / 46

## Renders

Each row image: close-up A (full 1024 px, forearm + wrist, real texture), close-up B (turned 90 deg round the forearm), the numbers at that frame, and the game camera (38 deg pitch, ortho 8/scale, the z8 view) facing him and 45 deg to the arm side, cropped at NATIVE pixels (what the player sees).

- overview (all rows at 1/4): https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/olivier_overview.jpg
- audit r t=1.03: wrist joint 25 total 66 flex 2 dev -46; wrist worst-TOTAL 84 joint 25 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_audit.r.f062.jpg
- bankrupt r t=0.33: wrist joint -2 total 43 flex -2 dev -32 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_bankrupt.r.f020.jpg
- bankrupt r t=0.23: wrist worst-TOTAL 43 joint -2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_bankrupt.r.f014.jpg
- coins r t=0.70: wrist joint 26 total 46 flex -1 dev -33 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_coins.r.f042.jpg
- coins r t=0.32: wrist worst-TOTAL 50 joint 26 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_coins.r.f019.jpg
- death r t=0.23: wrist joint 2 total 44 flex 2 dev -26; wrist worst-TOTAL 44 joint 2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_death.r.f014.jpg
- foreclose r t=0.28: wrist joint -1 total 43 flex -2 dev -32 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_foreclose.r.f017.jpg
- foreclose r t=0.20: wrist worst-TOTAL 43 joint -2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_foreclose.r.f012.jpg
- garnish r t=0.62: wrist joint 25 total 61 flex -1 dev -46 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_garnish.r.f037.jpg
- garnish r t=1.70: wrist worst-TOTAL 69 joint 25 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_garnish.r.f102.jpg
- glide r t=0.07: wrist joint 2 total 42 flex 2 dev -25; wrist worst-TOTAL 42 joint 2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_glide.r.f004.jpg
- hook r t=0.62: wrist joint 25 total 61 flex -1 dev -46 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_hook.r.f037.jpg
- hook r t=1.68: wrist worst-TOTAL 69 joint 25 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_hook.r.f101.jpg
- idle r t=0.42: wrist joint 2 total 42 flex 2 dev -26 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_idle.r.f025.jpg
- idle r t=0.20: wrist worst-TOTAL 42 joint 2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_idle.r.f012.jpg
- interest l t=0.63: wrist joint 12 total 60 flex 3 dev 42; wrist worst-TOTAL 60 joint 12 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_interest.l.f038.jpg
- interest r t=0.32: wrist joint 25 total 61 flex 3 dev -40 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_interest.r.f019.jpg
- interest r t=2.10: wrist worst-TOTAL 82 joint 26 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_interest.r.f126.jpg
- judgement r t=1.70: wrist joint 26 total 48 flex 5 dev -27 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_judgement.r.f102.jpg
- judgement r t=0.52: wrist worst-TOTAL 54 joint 27 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_judgement.r.f031.jpg
- ledger r t=2.33: wrist joint 20 total 99 flex 1 dev -8; wrist worst-TOTAL 99 joint 20 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_ledger.r.f140.jpg
- slam l t=0.37: wrist joint 26 total 102 flex 1 dev 21; wrist worst-TOTAL 102 joint 26 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_slam.l.f022.jpg
- slam r t=1.77: wrist joint 29 total 88 flex 3 dev -12; wrist worst-TOTAL 88 joint 29 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_slam.r.f106.jpg
- sweep r t=1.60: wrist joint 26 total 41 flex -3 dev -32 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_sweep.r.f096.jpg
- sweep r t=0.35: wrist worst-TOTAL 54 joint 27 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_sweep.r.f021.jpg
- tithe l t=0.00: wrist joint -1 total -51 flex 1 dev 29; wrist worst-TOTAL -51 joint -1 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_tithe.l.f000.jpg
- tithe r t=0.92: wrist joint 21 total 21 flex 13 dev 29 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_tithe.r.f055.jpg
- tithe r t=0.32: wrist worst-TOTAL 47 joint 28 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_tithe.r.f019.jpg
- toll r t=0.17: wrist joint -2 total 43 flex -2 dev -32; wrist worst-TOTAL 43 joint -2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_toll.r.f010.jpg
- turn r t=0.50: wrist joint 2 total 42 flex 2 dev -27 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_turn.r.f030.jpg
- turn r t=0.00: wrist worst-TOTAL 42 joint 2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_turn.r.f000.jpg
- twinpans r t=1.43: wrist joint 25 total 68 flex 4 dev -46; wrist worst-TOTAL 79 joint 25 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_twinpans.r.f086.jpg
- walk r t=0.00: wrist joint 2 total 42 flex 2 dev -25 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_walk.r.f000.jpg
- walk r t=0.30: wrist worst-TOTAL 42 joint 2 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_walk.r.f018.jpg
- wings r t=2.35: wrist joint 25 total 64 flex 1 dev -46 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_wings.r.f141.jpg
- wings r t=2.25: wrist worst-TOTAL 85 joint 25 -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/rows/olivier_wings.r.f135.jpg

Visibility checks (game camera at 8 azimuths round him + the arm-plane view; or a 7-frame strip round a >45 snap):

- slam l t=0.37 [worst total 102] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/turn/olivier_slam.l.f022.turn.jpg
- ledger r t=2.33 [worst total 99] -> https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/turn/olivier_ledger.r.f140.turn.jpg

Data: https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/olivier_table.txt, https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/olivier_audit.json, per-frame CSVs https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/olivier/frames/<clip>.<arm>.csv
Tools: handoff/tools/arm_audit/ (arm_audit.py, pick_frames.py, arm_rend.py, arm_turn.py, sheet.py, turnsheet.py).

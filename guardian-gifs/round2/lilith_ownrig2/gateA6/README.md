# Lilith gate A6: the full sheet set on r137, her final rig

r137 is in assets on tripo-rigs `4e88e0d`, pushed. It has the short torn sleeve as her default, and two more fixes on top
of r131.

## The two fixes since r131

### r136: shards by the left forearm, seen from behind
- With the short sleeve, the kept hem is now lined whole: every sleeve face of the tube below the elbow, plus 4 rings of
  faces round the cut, counting only the sleeve's own cloth.
- Lined patches under 12 faces now stay one-sided, so no lone lined triangle is left anywhere.
- The audit now catches this class of fault. `lining_audit.py <dump> <gid> glb=<rig.glb>` splits the lining into
  islands, and counts every marker pixel on an island under 12 triangles as a shard fault, inside or outside an opening
  and inside the cuff box too.
  - r131: 71,135 shard px.
  - r136 and r137: 0.
- Pages:
  - `back_spots_r131_vs_r136.jpg`: the two spots asked for, sleeve page out 85 back and spine side -15 back.
  - `back_hem_r131_vs_r137.jpg`: the 12 back tiles that changed most. The hem now reads as one piece of cloth.

### r137: thin dark strokes floating off the left shoulder
- These were a leaf of the shoulder twig. The twig is four loose pieces. A 36-vertex leaf rode the upper arm whole while
  the stem rode half the deltoid, so the leaf left the stem as the arm moved.
- The leaf already sits about 3.5 cm off the mantle in the raw Tripo model; that part is the model, not debris.
- New switch `twig_cluster`: loose pieces by the shoulder that lie within 2 cm of each other share the weights of the
  biggest piece (3 pieces moved).
- `twig_r136_vs_r137_3x.jpg` shows rest, fwd 90 and up 85, front and game, at 3x, r136 | r137. In fwd 90 game and up 85
  game the leaf now stays on its stem. The twig itself still sticks out from the cap, as it does in the raw model.

## The sheet set

`sheets_r137/` holds all 27 sheets:
- 00-21, one per bone;
- 90 and 91, the wrists;
- 99_zz_combined;
- 95_sleevepage and 96_shoulderpage.

Tiles are 700 px, back faces culled, rows front/back/side/game. Each header names the build and its gate_switches, read
from the glb.

## Diff against r98 and r110

r98 (`cd9cd0d`) and r110 (`1373f16`) were rendered with the same gate_a.py, so the framing is identical. gate_a's
`AREA_MASK` marks everything her left arm moves (book included), so each change can be split into "on the left arm" and
"elsewhere".

- `diff_<sheet>.jpg`: the r137 tiles, framed red when changed versus r110 outside the arm, orange when changed only on
  the arm. Below them, the heat versus r98 and versus r110.
- `diff_table.md` and `.json`: every tile, with changed pixels split into arm and elsewhere.

| r137 | changed tiles (of 692) | changed outside the left arm |
|---|---|---|
| vs r110 | 488 | 32 |
| vs r98 | 559 | 120 |

- `outside_arm/outside_arm_r137_vs_r110_NN.jpg` (4 pages) and `outside_arm_r137_vs_r98_NN.jpg` (12 pages) show every
  one of those tiles: before | r137 | changed pixels in red. Each is labelled with sheet, pose and view, and the r98 pages
  also say which build step changed it.

## What changed outside the arm, and why

**Versus r110 (all 32).** I checked all of these in the crop sheets.
- The left sleeve's long flap is gone (short_sleeve), and with it pieces of the flap or its shadow just past the arm mask.
  These are the back views of spine, chest, upper arm, hand, fingers and sleeve page.
- The sleeve's back panel and the robe behind the armpit (elbow_panel, under_drape, under_tip, under_fix).
- The hem's lining is now whole (r136).
- Nothing changed on the right arm, the legs or the head.

**Versus r98: proved by rebuilding the history.** I rebuilt from the commits' own code: cd9cd0d (r98 again), 8cac8ee
(r99), 859f6a4 (r100) and f311d13 (r101). I rendered each with the same gate, then diffed every one of the 120 tiles
step by step, outside the arm area (`r98_attribution.json`).

| step (≥ 50 px changed in that step) | tiles |
|---|---|
| r98 → its own rebuild | 0: the rebuild is identical, so the steps are clean |
| 8cac8ee (r99) only | 74 |
| 8cac8ee (r99) and later r110 → r137 | 6 |
| f311d13 (r101) only | 3 |
| f311d13 and r110 → r137 | 1 |
| r110 → r137 only | 25 |
| spread, no single step ≥ 50 px | 11: r99 plus r101 or r110-r137 (the per-step pixels are in the table) |
| 859f6a4 (r100) | 0: changed nothing outside the arm |

**Correction to my earlier reading.** The 80 r99 tiles are 8cac8ee, but that commit carries two changes, not only
"lining off small pieces":
- **Lining kept off small pieces and torn rims.** This is the slivers on the edges of the belt's herb leaves and on torn
  robe and hair rims. It covers all the right-side sheets: 11, 12, 13, 91, and 18 side/game.
- **The sleeve tube lined to the cuff, and the sleeve hem's drape.** This is the left hem beside the forearm, for
  example hips c3 side and sleeve page c8 game.

`r98_to_r99_samples.jpg` has 8 random r99 tiles, r98 | r99 | diff, showing both kinds.

## Lining audit on r137

Views front/back/side/lside/game/top.

| set | outside openings | shard px |
|---|---|---|
| full set, 936 tiles | 0 px | 0 |
| shoulder + sleeve pages, 102 tiles | 0 px | 0 |

There are no lining islands under 12 triangles in the rig (17 islands in all).

## Tests

All nine pass with r137 in assets.

## Still wrong

- **fwd 90, armpit and chest:**
  - the front-armpit edge (x7.5), behind the book;
  - the mid-chest collar seam (about x6), under the hair;
  - the robe in the hollow under the arm (x6.2).
- **The hem's inside:** from behind, the inside of the short hem is now one continuous piece of lining. From the left
  side at rest it reads as a darker purple wedge inside the hem.
- **Out of range:**
  - up 140 side: the left mantle is jagged (her left raise cap is 85);
  - elbow 140 back: the pink forearm sliver.
- **The shoulder twig** still stands out from the cap, as it does in the raw model.

## Tiles changed outside her left arm vs r110 (32)

| sheet | view (row) | pose (column) | changed px outside the arm |
|---|---|---|---|
| 01_spine.jpg | back | side -15 (c4) | 101 |
| 02_chest.jpg | back | side -15 (c4) | 112 |
| 05_upperarm_l.jpg | back | fwd 60 (c1) | 137 |
| 05_upperarm_l.jpg | back | fwd 90 (c2) | 234 |
| 05_upperarm_l.jpg | back | fwd 110 (c4) | 265 |
| 05_upperarm_l.jpg | back | up 140 (c6) | 182 |
| 05_upperarm_l.jpg | back | up 110 bent (c9) | 265 |
| 05_upperarm_l.jpg | back | twist out 40 (c11) | 52 |
| 07_hand_l.jpg | back | rest (c0) | 146 |
| 07_hand_l.jpg | back | flex 35 (c1) | 160 |
| 07_hand_l.jpg | back | extend 35 (c2) | 160 |
| 07_hand_l.jpg | back | side -30 (c4) | 160 |
| 08_fingers_l.jpg | back | rest (c0) | 299 |
| 08_fingers_l.jpg | back | fist (c1) | 299 |
| 08_fingers_l.jpg | back | thumb curl (c2) | 299 |
| 08_fingers_l.jpg | back | index curl (c3) | 299 |
| 08_fingers_l.jpg | back | middle curl (c4) | 299 |
| 08_fingers_l.jpg | back | ring curl (c5) | 299 |
| 08_fingers_l.jpg | back | pinky curl (c6) | 299 |
| 08_fingers_l.jpg | back | open (c7) | 299 |
| 12_hand_r.jpg | game | rest (c0) | 54 |
| 12_hand_r.jpg | game | flex 35 (c1) | 54 |
| 12_hand_r.jpg | game | extend 35 (c2) | 54 |
| 12_hand_r.jpg | game | side 30 (c3) | 54 |
| 12_hand_r.jpg | game | side -30 (c4) | 54 |
| 91_wrist_r.jpg | game | elbow 140 (c8) | 165 |
| 95_sleevepage_l.jpg | back | elbow 45 (c1) | 174 |
| 95_sleevepage_l.jpg | back | elbow 90 (c2) | 174 |
| 95_sleevepage_l.jpg | back | elbow 120 (c3) | 174 |
| 95_sleevepage_l.jpg | back | elbow 140 (c4) | 174 |
| 95_sleevepage_l.jpg | back | fwd 60, elbow 90 (reading) (c7) | 67 |
| 95_sleevepage_l.jpg | back | up 85, elbow 90 (c8) | 108 |

## Tiles changed outside her left arm vs r98 (120), and the build step that changed each

| sheet | view (row) | pose (column) | px vs r98 | changed at (step >= 50 px; otherwise the per-step px) |
|---|---|---|---|---|
| 00_hips.jpg | front | tilt fwd 20 (c1) | 52 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 00_hips.jpg | side | twist 25 (c3) | 171 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 00_hips.jpg | back | twist -25 (c4) | 135 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 00_hips.jpg | game | twist -25 (c4) | 148 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 01_spine.jpg | game | rest (c0) | 54 | spread: 8cac8ee 48, r110 6 |
| 01_spine.jpg | game | bend back 15 (c2) | 52 | spread: 8cac8ee 47, r110 5 |
| 01_spine.jpg | back | side -15 (c4) | 120 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 01_spine.jpg | game | side -15 (c4) | 125 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 01_spine.jpg | side | twist 25 (c5) | 217 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 01_spine.jpg | game | twist -25 (c6) | 183 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 02_chest.jpg | game | rest (c0) | 62 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 02_chest.jpg | back | bend fwd 25 (c1) | 55 | spread: 8cac8ee 22, f311d13 33 |
| 02_chest.jpg | game | bend back 15 (c2) | 61 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 02_chest.jpg | front | side -15 (c4) | 69 | spread: 8cac8ee 25, f311d13 46 |
| 02_chest.jpg | back | side -15 (c4) | 202 | f311d13 (r101): front_hair / pit_back; r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 02_chest.jpg | game | side -15 (c4) | 138 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 02_chest.jpg | side | twist 25 (c5) | 274 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 02_chest.jpg | front | twist -25 (c6) | 91 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 02_chest.jpg | back | twist -25 (c6) | 54 | spread: 8cac8ee 22, f311d13 19 |
| 02_chest.jpg | game | twist -25 (c6) | 221 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 03_head.jpg | game | rest (c0) | 169 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 03_head.jpg | game | nod 25 (c1) | 164 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 03_head.jpg | game | up 25 (c2) | 171 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 03_head.jpg | game | turn 45 (c3) | 162 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 03_head.jpg | game | turn -45 (c4) | 169 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 03_head.jpg | game | tilt 15 (c5) | 171 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 04_shoulder_l.jpg | game | rest (c0) | 150 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 04_shoulder_l.jpg | game | lift 25 (c1) | 150 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 04_shoulder_l.jpg | game | forward 15 (c2) | 150 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 04_shoulder_l.jpg | game | back 10 (c3) | 151 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 04_shoulder_l.jpg | game | drop 8 (c4) | 150 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 05_upperarm_l.jpg | back | fwd 60 (c1) | 138 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 05_upperarm_l.jpg | game | fwd 60 (c1) | 117 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 05_upperarm_l.jpg | back | fwd 90 (c2) | 239 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 05_upperarm_l.jpg | back | fwd 110 (c4) | 266 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 05_upperarm_l.jpg | back | up 140 (c6) | 182 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 05_upperarm_l.jpg | back | across 30 (c8) | 94 | f311d13 (r101): front_hair / pit_back |
| 05_upperarm_l.jpg | back | up 110 bent (c9) | 266 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 05_upperarm_l.jpg | back | twist out 40 (c11) | 52 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 07_hand_l.jpg | back | rest (c0) | 146 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 07_hand_l.jpg | back | flex 35 (c1) | 160 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 07_hand_l.jpg | back | extend 35 (c2) | 160 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 07_hand_l.jpg | back | side -30 (c4) | 160 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 08_fingers_l.jpg | back | rest (c0) | 299 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 08_fingers_l.jpg | back | fist (c1) | 299 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 08_fingers_l.jpg | back | thumb curl (c2) | 299 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 08_fingers_l.jpg | back | index curl (c3) | 299 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 08_fingers_l.jpg | back | middle curl (c4) | 299 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 08_fingers_l.jpg | back | ring curl (c5) | 299 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 08_fingers_l.jpg | back | pinky curl (c6) | 299 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 08_fingers_l.jpg | back | open (c7) | 299 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 09_shoulder_r.jpg | game | rest (c0) | 149 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 09_shoulder_r.jpg | game | forward 15 (c2) | 146 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 09_shoulder_r.jpg | game | back 10 (c3) | 156 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 09_shoulder_r.jpg | game | drop 8 (c4) | 86 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 10_upperarm_r.jpg | game | rest (c0) | 150 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 10_upperarm_r.jpg | game | out 90 (c3) | 54 | spread: 8cac8ee 19, r110 34 |
| 10_upperarm_r.jpg | game | out 110 (c5) | 56 | spread: 8cac8ee 19, r110 37 |
| 10_upperarm_r.jpg | game | twist out 40 (c11) | 54 | spread: 8cac8ee 18, r110 36 |
| 11_lowerarm_r.jpg | front | rest (c0) | 94 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | back | rest (c0) | 53 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | side | rest (c0) | 164 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | game | rest (c0) | 197 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | front | elbow 90 (c1) | 71 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | back | elbow 90 (c1) | 61 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | side | elbow 90 (c1) | 195 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | game | elbow 90 (c1) | 50 | spread: 8cac8ee 21, r110 29 |
| 11_lowerarm_r.jpg | front | elbow 140 (c2) | 93 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | back | elbow 140 (c2) | 57 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | side | elbow 140 (c2) | 195 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | game | elbow 140 (c2) | 154 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | front | roll +80 (c3) | 93 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | back | roll +80 (c3) | 57 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | side | roll +80 (c3) | 195 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | game | roll +80 (c3) | 50 | spread: 8cac8ee 21, r110 29 |
| 11_lowerarm_r.jpg | front | roll -80 (c4) | 93 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | back | roll -80 (c4) | 57 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 11_lowerarm_r.jpg | side | roll -80 (c4) | 195 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 12_hand_r.jpg | side | rest (c0) | 390 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 12_hand_r.jpg | game | rest (c0) | 241 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape; r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 12_hand_r.jpg | side | flex 35 (c1) | 390 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 12_hand_r.jpg | game | flex 35 (c1) | 241 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape; r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 12_hand_r.jpg | side | extend 35 (c2) | 390 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 12_hand_r.jpg | game | extend 35 (c2) | 241 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape; r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 12_hand_r.jpg | side | side 30 (c3) | 390 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 12_hand_r.jpg | game | side 30 (c3) | 241 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape; r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 12_hand_r.jpg | side | side -30 (c4) | 390 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 12_hand_r.jpg | game | side -30 (c4) | 241 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape; r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 13_fingers_r.jpg | side | rest (c0) | 648 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 13_fingers_r.jpg | side | fist (c1) | 648 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 13_fingers_r.jpg | side | thumb curl (c2) | 648 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 13_fingers_r.jpg | side | index curl (c3) | 648 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 13_fingers_r.jpg | side | middle curl (c4) | 648 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 13_fingers_r.jpg | side | ring curl (c5) | 648 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 13_fingers_r.jpg | side | pinky curl (c6) | 648 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 13_fingers_r.jpg | side | open (c7) | 648 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 18_upperleg_r.jpg | side | back 25 (c3) | 50 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 18_upperleg_r.jpg | game | back 25 (c3) | 64 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 18_upperleg_r.jpg | side | out 25 (c4) | 55 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 18_upperleg_r.jpg | game | out 25 (c4) | 63 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 18_upperleg_r.jpg | side | twist 25 (c5) | 77 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 18_upperleg_r.jpg | front | twist -25 (c6) | 102 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 91_wrist_r.jpg | side | rest (c0) | 210 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 91_wrist_r.jpg | side | flex 35 (c1) | 301 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 91_wrist_r.jpg | side | extend 35 (c2) | 226 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 91_wrist_r.jpg | side | side +30 (c3) | 130 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 91_wrist_r.jpg | side | side -30 (c4) | 331 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 91_wrist_r.jpg | game | elbow 140 (c8) | 1340 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape; r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 95_sleevepage_l.jpg | back | elbow 45 (c1) | 174 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 95_sleevepage_l.jpg | back | elbow 90 (c2) | 174 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 95_sleevepage_l.jpg | back | elbow 120 (c3) | 174 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 95_sleevepage_l.jpg | back | elbow 140 (c4) | 174 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 95_sleevepage_l.jpg | back | across 30 (c6) | 56 | f311d13 (r101): front_hair / pit_back |
| 95_sleevepage_l.jpg | back | fwd 60, elbow 90 (reading) (c7) | 68 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 95_sleevepage_l.jpg | game | fwd 60, elbow 90 (reading) (c7) | 72 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 95_sleevepage_l.jpg | back | up 85, elbow 90 (c8) | 107 | r110->r137: short_sleeve, elbow_panel, under_drape, under_tip, under_fix, hem lining (r136), twig_cluster (r137) |
| 95_sleevepage_l.jpg | game | up 85, elbow 90 (c8) | 109 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |
| 96_shoulderpage_l.jpg | back | across 30 (c4) | 446 | f311d13 (r101): front_hair / pit_back |
| 96_shoulderpage_l.jpg | game | across 30 (c4) | 61 | spread: r110 38, r110 24 |
| 99_zz_combined.jpg | side | twist + reach (c7) | 79 | 8cac8ee (r99): lining kept off small pieces and torn rims; the sleeve tube lined to the cuff and the sleeve hem's drape |

(Folders left from the first pass on r131: sheets_r131/ and checks/. They are kept for reference; the r137 pages above replace them.)

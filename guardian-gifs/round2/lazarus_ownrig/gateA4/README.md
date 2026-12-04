# Lazarus, gate A4 (rig p23, branch `tripo-rigs-lazarus`)

**Plain status.** This pass answers the A3 review ("the A3 cap cuts make him stiff; fix the causes").
- Elbow, knee, shoulder, across, hip forward and the trunk all have higher caps, each from a fix in the rig, not a cut.
- Two clip rules remain (elbow with the arm hanging; the axe hand past elbow 100).
- **Re-rendered after the worker's own 3x pass.** All sheets and pages were rendered again from the same committed rig after gate changes made in the 3x pass. The shield is now hidden in every view where it covered the subject, and the right shoulder page has a mirrored game view. See "Worker's 3x pass".
- **Not everything is clean.** "Still wrong" at the end lists it plainly. Read it before signing off.

## How to read the pages

- Every page comes from `gate_a.py` on the final rig (the installed `lazarus_tripo.glb`), 700 px tiles, back faces culled, JPG q90.
- Tile references are `page, column c (0 = rest), row r` in the views order printed on the page.
- Full sheets: `00`–`30`, `90`/`91` (wrists), `95`–`98` (every cap in the glb), `99` (combined).
- Close-ups (PAGE=): `hands_*_3x`, `shoulder_*_3x`, `skull_2x`, `trunk_2x`, `skirt_*_leg`, `knee_ankle_*_3x`, `noose`, `elbow_*_3x`, `hip_*_3x`, `props_head_clearance`.
- Extra wide proofs (same rig, `look.py`): `elbow_135_wide_rfwd.jpg`, `elbow_135_wide_rout.jpg`, `shoulders_150_back.jpg`.
- Views: `hisleft` / `hisright` are from his left / right whatever the sheet. In A4 these were named `lside` / `rside`; `lside` now keeps `tripo-rigs`' meaning, the sheet's inner side. The directions on Lazarus's pages are unchanged; only the labels changed.
- **The shield is hidden in the views where it covered the subject.** The label says `(shield hidden: it blocks this view)` in each case.
  - Every view: trunk sheets (`00`, `09`, `10`, `11`), leg sheets (`25`–`30`, `96`, `98`) and the knee, hip, skirt, trunk and skull pages.
  - Front and side: left-arm sheets (`12`, `13`, `95`) and the left shoulder page. Back and game still show the shield for prop contact, which is also measured in `props_probe.txt`.
  - Side, game and front: left-hand pages.
  - From his left: right-hand pages.
- `shoulder_r_3x` has an extra `game_mirror` row (r4). In the game view his skull hides the right shoulder.
- Numbers:
  - `props_probe.txt`: props against the body and the skull, as in A3. Its last two blocks are the axe-hand roll sweeps at elbow 135.
  - `joints_probe.txt`: triangle-pair overlaps between rigid pieces in each pose. Pairs: femur/tibia, kneecap/femur, humerus/forearm, forearm/ribs, humerus/girdle, girdle/chest, rope/arm. The A3 rig's humerus/chest at the same raises is at the bottom.
  - `godot_tests.log`: the Godot run.
- **Before/after pages**: `before_after_1`–`8`. Top row is A3 (`gateA3_out`), bottom row is A4. Each pair uses the same page and the same view, and the label names the tile. Where a cap changed, the A3 tile is at the A3 cap and the A4 tile at the A4 cap, and the label says so.

## Joint caps (in the glb)

| Joint | A3 | A4 | How |
|---|---|---|---|
| elbow (measured) | 100 | **135** | + `elbow_low` 100: the elbow while the upper arm is under 20 off his side and the forearm is not swung out |
| knee (measured) | 95 | **120** | knee pivot on the posterior condyles, kneecap on the half-angle helper |
| shoulder raise / out | 120 | **150** | shoulder girdle cut out and driven (rhythm) |
| arm in (across) | 30 | **50** | the shirt is off the rope chain, the knot is flatter, the girdle protracts |
| hip forward | 45 | **70** | the apron off the rope chain, panels to 80 with drape, lining behind the belt |
| trunk bend (chest on hips) | none | **30** | new measure plus cap |
| trunk twist | none | **30** | new measure plus cap |

Unchanged: shoulder back 35, hip back 35, hip out 40, wrist 60, forearm roll 130, head turn (Malakar's default).

## Item by item

### 1. Elbow 135

**What I did.**
- Cap 135, with the clip rule as data. `helpers_drive.measure` gains `elbow_low.s` (add-only): it equals the elbow when the upper arm is under 20° off his side and the forearm is under 20° out of his sagittal plane, else 0.
- The glb caps it at 100 (`elbow_low`). So the elbow past 100 needs the upper arm 20 forward or out, or the forearm swung out. `check()` enforces it in every clip.
- Ends rounded: the humerus's lower end and both forearm ends are cut once more, smoothed and smooth-shaded (`round_ends`).

**Numbers (`joints_probe.txt`).**
- Forearm on ribs: 0 at 135 with the upper arm fwd 20, out 20, and hanging with the forearm swung out, both sides.
- With the arm hanging the right forearm reaches his ribs at 135 (33 overlaps). That is why `elbow_low` stays 100.
- Humerus/forearm overlap: rest 192–194, 135 at 224–303, 145 at 438–511. So 145 is where the joint itself breaks.

**Props (`props_probe.txt`).**
- Shield: 0 overlaps and ≥ 0.13 m off the skull to 135 in every variant.
- Axe: past elbow 100 the blade comes within 0.3–4.5 cm of his skull, and at out 20 it enters his body (45–99 overlaps).
- **Clip rule for the axe hand: elbow past 100 only with the forearm rolled −90 to −120.** That gives 0 overlaps and 0.16–0.30 m off the skull. See the last two blocks of `props_probe.txt`: −60 is not enough at 135.

**Proof.**
- `elbow_r_3x`: c4, c5 (120 and 135, upper arm fwd 20, roll −90), c6 (135, out 20), c7 (135, hanging, forearm swung out 35), all rows.
- `elbow_l_3x`: c4–c7, with the shield on.
- `elbow_135_wide_rfwd` / `_rout`: both elbows at 135 measured, front, both sides and game. The ribs are clear.
- `95_capsarm_l` and `97_capsarm_r` c5.
- `props_head_clearance`: c11 (right, under the rule) and c12 (left).
- `before_after_1_elbow`.

### 2. Knee 120

**What I did.**
- **Knee pivot.** It is now at the centre of a circle fitted, in side view, to the femur's posterior condyles: (0.158, 0.030, 0.655), 4.7 cm behind and 1 cm above A3's. I searched the pivot over a grid, testing femur/tibia overlap from 0 to 130. Only this one stays at 0 overlaps throughout. The tibia rolls round the condyles.
- **Joint gap.** `knee_gap` pushes the tibia's top 6 mm off the condyles at rest (11 vertices a side). The femur is never split between thigh and shin any more: a leg bone stays one piece (`rigid_pieces`).
- **Kneecap.** It now rides `knee_h` (the existing half-angle helper, already keyed by the clips). `knee_h` is re-pivoted at the trochlea's centre (`JOINTS["patella_pivot"]`), so the patella slides down the femur's groove.

**Numbers.**
- Femur/tibia: 0 at every angle 0–130, both sides.
- Kneecap/femur: 36–53 at every angle, against 48 at rest (it sits in the groove as at rest). Kneecap/tibia: 0.

**Proof.**
- `knee_ankle_l_3x` and `knee_ankle_r_3x`: c2 (100), c3 (120), c4 (120 with the thigh at 80, a crouch), front r0 and side r2.
- `96`/`98_capsleg` c4.
- `skirt_*_leg` c8 (squat), c9 (kneel).
- `before_after_2_knee`.

### 3. Shoulder 150, with shoulder-girdle rhythm

**What I did.**
- The collarbone, acromion and shoulder blade are cut out of the fused trunk piece onto `shoulder.s` (`girdle_piece`, 326/327 vertices). Each side keeps its largest connected part; `cut_pieces` caps the cut.
- `shoulder.s` now pivots at the collarbone's inner end on the breastbone, (0.075, −0.025, 1.915). That is where the cut is, so the joint's caps turn in place: girdle/chest overlap is 14–28 through 150, against 22 at rest.
- `clav_fixed` is gone. The rig carries `clav_rhythm` = from 90, 1 degree per 2 of arm, at most 30, protraction up to 12. `helpers_drive.clavicle` reads it, and other rigs keep their constants.
- So 150 is 120 at the shoulder joint plus 30 at the girdle. The same applies out to the side.

**Numbers (`joints_probe.txt`).**
- Humerus against the girdle at 150: 51–52 (fwd and out, both sides); at 160: 72.
- The A3 rig, at its accepted cap of 120, had 103–109 humerus/trunk overlaps, and 142 at 150. **A4 at 150 is cleaner than A3 was at 120.**
- 160 is shown as "past cap". It grows to 72–97 and the acromion closes over the head (`shoulder_*_3x` c5, c9).

**Proof.**
- `shoulder_l_3x` and `shoulder_r_3x`: c3/c4 (raise 140/150), c7/c8 (out 140/150), all rows.
- `shoulders_150_back.jpg`: both shoulder blades turned up under the shirt.
- `95`/`97_capsarm` c1, c2.
- `before_after_3_shoulder`.

### 4. Across 50 (the noose)

**What I did.**
- **The root cause was a rope-chain bug.** `rope_chain` picked the rope's piece by the nearest vertex. That vertex was on the **shirt + apron + belt piece** (3,492 vertices fused with the knot). So the whole shirt and apron rode `spring_rope_n_*`: on the chest in Blender, and swung by the springs in the game. `noose_press` also pushed that whole piece up to 18 cm back. That is why the apron's bib sat inside his ribs in A3: compare the A3 and A4 rows of `before_after_6_trunk`.
- Now only pieces under 1,500 vertices are taken: the knot and the tail, 430 vertices.
- The knot and tail are pressed flatter, to 0.6 of their depth toward their own back (`flat`).
- The girdle protracts with a reach forward.
- I did not need to change `helpers_drive.rope`'s early return. With the arm over him, the knot stays under the forearm.

**Numbers.**
- Rope/arm at across 50: right 3, left 88. The left is the torn sleeve rag on the back of his upper arm brushing over the knot, not bone.
- Shield and axe: 0 overlaps to across 60.

**Proof.**
- `noose`: c2 (left across 50), c4 (right across 50), c5 (both 50), all rows. The knot lies under the forearms.
- `95`/`97_capsarm` c4.
- `before_after_4_noose`.

### 5. Hip forward 70

**What I did.**
- **The apron.** It is a kilt panel again, which follows from the fix in item 4.
- **Panels.** The panel cap is 80. `kilt_drive.drape` (new; Malakar's rig doesn't carry it) lets each panel's lower half hang back from its middle hinge as far as the leg allows. The panels keep their two segments.
- **Lining.** `belt_lining` copies the kilt's cloth from z 1.20 to 1.44 as a lining 6 mm inside, wholly on the hips (294 faces). With a panel swung out over the thigh, you now see cloth behind the belt, not a hole.

**Proof.**
- `hip_l_3x` and `hip_r_3x` c2 (fwd 70), side r2 and game r3.
- `skirt_*_leg` c3 (fwd 70), c8 (squat), c9 (kneel).
- `96`/`98_capsleg` c1.
- `before_after_5_hip_skirt`.

### 6. Trunk

**What I did.**
- `measure` gains `trunk_bend` and `trunk_twist` (chest against hips, add-only). Caps are 30/30.
- The bib in front of his belly is graded hips → spine → chest from z 1.36 to 1.64 (`front_grade`). It eases into the old short grade round his sides (y ±0.04).
- Max stretch: bend 30 went 4.65 → 2.75 and bend + twist 30 went 7.83 → 3.73 over the iterations.

**Proof.**
- `trunk_2x`: c1 (bend 30), c3/c4 (twist ±30), c7 (bend 30 + twist 30), all rows.
- `09_spine`, `10_chest`.
- `before_after_6_trunk`.

### 7. Smaller items

**Thumbs.**
- I moved the thumb's base toward the palm's middle (`thumb_cmc` (0.028, 0.030, 0.020)) and lengthened `thumb_1` to 0.054. I then refitted both grips (`fit_grip`; `data/grips.json` and `data/mob_models.json`).
- The thumb tip now lies 2.37 cm (right) and 2.24 cm (left) from the index's middle bone, centre to centre. That is a bone's width (2.2 cm); A3 was 3.7 cm.
- Proof: `hands_*_3x` c1 (grip), rows 1 and 4; `before_after_8_hands`.

**Wrist roll 130.**
- The forearm-wrap strands past the bones' end and their ends more than 7 cm off the forearm's line are trimmed (39 vertices, right forearm).
- Proof: `hands_r_3x` c8, c9; `before_after_8_hands`. See "Still wrong" 4.

**Forearm and humerus ends.** Subdivided, smoothed and smooth-shaded (`round_ends`). Proof: `before_after_7_jaw_ends` (the two right-hand pairs).

**Jaw hinge at turn 45.**
- The head's faces are copied, turned inward and set 2 mm inside (`inner_shell`). Through the slit between the mandible and the arch you now see bone, not his culled back faces.
- Proof: `skull_2x` c3, c4; `before_after_7_jaw_ends` (the two left-hand pairs). Partial: see "Still wrong" 6.

**Strands.** A strand hanging off his right hip that rode the femur, 15 cm from it, is now on the hips (`strand_off`). Otherwise strands are unchanged.

### Gate changes

- **Shoulder page:** 140, the cap, and cap + 10 ("past cap").
- **Elbow page:** the props are on, and it shows the clip-rule variants; the right hand is rolled −90 in the 120 and 135 columns.
- **Knee page:** a crouch column.
- **Trunk page:** the caps and bend + twist.
- **Hip page:** fwd 45 and the cap.
- **Caps page:** the elbow column is drawn under its rule.
- **Props page:** two elbow-135 columns.

## Clip rules (for the clips pass)

1. Elbow past 100 only with the upper arm 20 or more forward or out, or the forearm swung out of his ribs. `check()` enforces this through `elbow_low`.
2. Right (axe) hand: elbow past 100 only with the forearm roll −90 to −120.
3. From A3, still true: never both arms up-and-in together (axe/shield 569 overlaps).

## Worker's 3x pass (every page, looked at by the worker, after the re-render)

Each entry names the tiles looked at at full tile size (700 px) and what was seen. New faults are added to "Still wrong" (items 11 onward).

- **`shoulder_l_3x`** (c0–c11, r0–r3).
  - Raise / out 110–150: the humerus head stays under the acromion, the collarbone and blade turn, and the head's underside cap is dark but round.
  - Raise / out 150 game (c4, c8 r3): the shirt over the blade frays into thin sheets (Still wrong 1).
  - Across 50 side (c10 r2): the humerus head reads as one coarse, faceted lump in front of the girdle; this is the Tripo head (Still wrong 11).
  - Back 35: clean.
- **`shoulder_r_3x`** (same columns, plus r4 `game_mirror`).
  - Raise / out 150 back (c4, c8 r1): the blade's spine runs across the back of the humerus head and looks to enter it (Still wrong 12).
  - The game row (r3) shows only his skull; the shoulder is read on r4.
  - Across 50 side (c10 r2): the same faceted head as on the left.
- **`elbow_l_3x` / `elbow_r_3x`** (c1–c7).
  - The forearm folds against the humerus with a joint gap at 120 and 135 with the upper arm forward or out 20, both sides.
  - The distal humerus seam shows as a line at 3x (Still wrong 9).
  - Right c7 r3 (game): the axe blade crosses the elbow along the line of sight; `props_probe.txt` has it clear of the body.
- **`knee_ankle_l_3x` / `_r_3x`** (c1–c9).
  - Knee 60/100/120 front, back, side: clean, apart from the gap in Still wrong 3.
  - Knee 120 with the thigh forward 80 (c4 r2): the tibia sits well clear of the condyles, a 4–6 cm open gap in side view. That is larger than item 3 says (Still wrong 13).
  - The right game view at knee 120 (c3 r3) is filled by the apron (Still wrong 14).
  - Ankle toes up / down / roll: the foot turns whole on the talus and nothing melts.
- **`hip_l_3x` / `hip_r_3x`.**
  - Fwd 70 front: the apron lifts as one plate and the pelvis and thigh show under it, with the thin black line above the belt (Still wrong 5, 7).
  - Back 35 and out 40: clean.
- **`skirt_l_leg` / `skirt_r_leg`** (c1–c9, all five views).
  - Fwd 70, squat and kneel: as Still wrong 5.
  - Kneel, from his right (c9 r2): a long thin skirt shard sticks out horizontally behind the thigh. In squat from both sides (c8 r2/r3) the side panels make pointed sheets toward the front (Still wrong 15).
- **`trunk_2x`.**
  - Bend 30, twist ±30 and bend + twist 30: the bib stays on the chest and the ribs show at its edges.
  - The thin dark gap between the bib's bottom and the belt shows at the sides (c1 r2, c3 r2) as well as the front (Still wrong 7).
- **`noose`** (c1–c5): at across 50, each arm and both, the knot and tail lie under the forearms in front and game views. Clean.
- **`skull_2x`.**
  - Turn ±45 front (c3, c4): the small jaw triangle (Still wrong 6).
  - Back views: hair cards as at rest (asset).
- **`hands_l_3x` / `hands_r_3x`** (c1–c16).
  - Grips: four fingers round the haft and the bar, with the thumb toward the index.
  - Roll ±130 front (c8, c9 r0, right): strands at the wrist's outline (Still wrong 4).
  - Curls: the phalanges stay chained.
  - The right grip's view from his left (c1 r4) now shows the hand; before the re-render it showed shield planks.
- **`props_head_clearance`** (c1–c12).
  - The flagged poses are clear in the top view.
  - The rule poses (c7–c12) show the axe and shield away from the skull in the top view.
  - In the game view the props sit over the skull along the line of sight, as accepted in A3.
- **Full sheets.**
  - `00`–`11`: before the re-render the side row was covered by the shield; it now shows the trunk.
  - `13_upperarm_l` c8 r0 (across 30, front): the shield covered the tile; it is now hidden.
  - `22`–`24` springs: they swing. Swing back 30 on link 1 (`22` c2) stretches 34 edges ×2.9 where the rope blends into the collar, and the tail tips into the ribs (Still wrong 16).
  - `25`–`30` legs, `90`/`91` wrists, `14`–`16`, `19`–`21` hands and fingers: nothing new beyond Still wrong 3, 4 and 9.
- **Caps `95`–`98` and `99_zz_combined`.**
  - `95` c5 r3 and `97` c5 r3 (elbow 135, game): the shield and the axe cover the face along the line of sight; `props_probe.txt` has them clear.
  - `99` both up-and-in and elbows 140 (hanging) are outside the clip rules.
- **Extra pages.** `elbow_135_wide_rfwd` from his left: a black hole shows through the apron/bib below the ribs, at the waist behind the arm (Still wrong 17).
- **Before/after `1`–`8`.**
  - Same page, view and tile on both rows.
  - `1` elbow, `2` knee, `3` shoulder and `4` noose compare cap with cap (A3's cap against A4's), and the labels say so. They are not the same angle.
  - `5`–`8` compare the same poses.

## Still wrong (plainly)

1. **The shirt over the shoulder blades stretches at high raises.**
   - The blade turns up to 30, and the shirt over it takes 0.4 of that turn (`girdle_cloth`); the rest stays on the chest.
   - At raise/out 150 a few edges stretch ×3.6–7.6: 5–10 edges on the left, by the blade's inner edge (0.09, 0.22, 1.65).
   - Fully on the blade, the rag was drawn into a 12 cm sheet. That is fixed (`shoulders_150_back`), but the remaining stretch is real.
2. **The clips are not rebuilt.** `lazarus_clips.glb` was keyed on the A3 rig. In the game the girdle won't turn and the caps don't apply until the clips pass re-keys them. Bone names are unchanged, so the tests pass.
3. **The knee at 120 opens a visible gap at the front** between femur and tibia, about 2–3 cm in side view (`knee_ankle_*_3x` c4 r2). It is a roll with no glide; the back keeps 8–15 mm.
4. **Wrist roll ±130 from the front.** Seen along the forearm, the forearm wrap's remaining strands still show round the hand's silhouette (`hands_r_3x` c8, c9 r0). In side and top views they are not in the palm.
5. **The skirt reads as boards.**
   - At hip forward 70, squat and kneel, the front apron lies over the raised thigh as one plate. It spans both thighs, so the whole apron lifts, and the pelvis shows under it.
   - 11–14 edges stretch ×3.5–3.9 at the front/right panel seam at the belt (−0.17, −0.10, 1.24).
   - I did not split the side panels into a third segment. The drape on the lower halves is the only change there.
6. **Jaw.** The slit under the zygomatic arch is lighter, but a small black triangle remains at turn ±45 (`skull_2x` c3/c4, `before_after_7`).
7. **A thin black line remains above the belt rope at the front** at hip forward 70 and bend + twist 30 (`hip_*_3x` c2 r0, `trunk_2x` c7 r3).
8. **The 12/17 `shoulder_*` full sheets show their raw collarbone poses as rest.** The drive now sets the collarbone from the arm, so those raw turns are overwritten. The rhythm is shown on the shoulder pages instead.
9. **The distal humerus seam band** is softer but still visible at 3x (`before_after_7`). The other leg-wrap, shirt-tatter and hair strands are as in A3.
10. **The apron's bib is back on his chest** (it was pushed inside his ribs in A3 by the rope bug). That is the Tripo model as authored, but it is a visible change for the reviewer.

11. **The humerus head at across 50** (side view) reads as one coarse, faceted lump in front of the girdle (`shoulder_*_3x` c10 r2). It is Tripo's low-poly head.
12. **At raise / out 150, back view, the shoulder blade's spine runs across the back of the humerus head** and looks to enter it (`shoulder_r_3x` c4, c8 r1; the left is milder).
13. **Knee 120 with the thigh forward 80:** the tibia stands 4–6 cm clear of the condyles in side view (`knee_ankle_*_3x` c4 r2). This is worse than the 2–3 cm in item 3.
14. **`knee_ankle_r_3x` c3 r3 (game, knee 120)** is filled by the apron, so the knee can't be seen from the game camera on that tile.
15. **Skirt shards:** in the kneel, a long thin shard sticks out horizontally behind the thigh (`skirt_l_leg` c9 r2). In the squat the side panels make pointed sheets toward the front (`skirt_*_leg` c8 r2/r3).
16. **The rope spring's backward swing:** at swing back 30 on the first link, 34 edges stretch ×2.9 at the collar and the tail tips into the ribs (`22_spring_rope_n_1` c2). The game's spring range backward should stay under that.
17. **A black hole in the apron/bib below the ribs** shows from his left at elbows 135 (`elbow_135_wide_rfwd`, second tile).
18. **The clips are stale (repeated for the coordinator):** `lazarus_clips.glb` was keyed on the A3 rig and is rebuilt only after A4 passes.

## Tests

- Godot re-import was run, then `--only=guardian_tripo,joint_lock,held_stow,own_clips_only,skinning,mob_models,first_circle_guardians,guardian_clips,clip_events`.
- Result: **ALL TESTS PASSED** (`godot_tests.log`).

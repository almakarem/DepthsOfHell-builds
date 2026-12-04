# Lazarus, gate A5 (branch `tripo-rigs-lazarus`)

**Plain status.** This is a work pass on the reviewer's A4 rejects. Some are fixed, some are improved, and several remain (see "Still wrong"). **It is not a clean pass.**

## How to read the pages

- Every page comes from `gate_a.py` on the installed rig (`lazarus_tripo.glb` = scratch `lz5/x6.glb`), 700 px tiles, JPG q90.
- Tile references are `page, column c (0 = rest), row r`.
- The bone numbering changed. The new bones are `lumbar_1`, `scapula.l/r` and `spring_belt_*`.

| Sheets | What |
|---|---|
| `00`, `14`–`41` | Full bone sheets |
| `90`/`91` | Wrists |
| `95`–`98` | Caps |
| `99` | Combined |
| `29`–`31` | Rope links |
| `32`–`35` | Belt-tail links |

- **Close-ups:** `hands`, `shoulder`, `skull`, `trunk`, `skirt`, `knee`, `noose`, `elbow`, `hip`, `props`.
- **Before/after (`before_after_1`–`8`):** the top row is A4 (`gateA4_out`), the bottom row is A5, same page, tile and view. The shoulder page gained columns: A4 raise 150 is c4, A5 raise 150 is c5; A4 out 150 is c8, A5 out 150 is c10; A4 across 50 is c10, A5 across 50 is c12. Labels give both.
- **Wide pages:** `elbow_135_wide_rfwd` / `_rout` and `shoulders_150_back` are `look.py` renders with the grip re-applied after the pose.
- **Numbers:**
  - `props_probe.txt`: props against the body and the skull, plus the axe roll sweeps.
  - `joints_probe.txt`: triangle overlaps between rigid pieces.
  - `report*.json`: edge stretch.

## Caps (unchanged from A4)

| Joint | Cap |
|---|---|
| Elbow | 135 (`elbow_low` 100) |
| Knee | 120 |
| Shoulder raise / out | 150 |
| Arm across | 50 |
| Hip forward | 70 |
| Hip back / out | 35 / 40 |
| Trunk bend / twist | 30 / 30 |
| Wrist | 60 |
| Forearm roll | 130 |

## Item by item

### Shoulder (earlier A5 requests, and item 9)

**Shoulder blade on its own bone.**
- `scapula.s` sits at the acromioclavicular joint, a child of the collarbone, and carries the arm.
- `clav_rhythm` is now from 80, 1:2, at most 35; the blade takes 0.6 of it as upward rotation about its plane's normal.
- The modelled humerus head is the coordinator's `humerus_head`.

**Shirt over the blade.**
- It is a panel that rides the blade whole, cut free (`scap_panel_cut`), now split off fully, corners included.
- The A4 left-shoulder stretch, 3 edges at ×4–5 at (0.056, 0.206, 1.874) even at raise 60, is gone.
- No shoulder pose has an edge past ×2.2; the noose page has none either (`report_pages.json`).
- Proof: `shoulder_*_3x` c3–c6 and c8–c11 (raise and out 120/135/150, 160 past the cap), row r1 (back); `shoulders_150_back`; `before_after_1_shoulder`.

**Gap from behind.**
- At 150 the acromion lies over the modelled ball, not across it: `shoulder_r_3x` c5 r1, `shoulder_l_3x` c10 r1.
- It touches at the ball's top. There is no clear visible gap; see "Still wrong" 1.

### Item 1: spine

**What I did.**
- The spine bone now turns at the lumbar column's middle (z 1.41).
- The chest bone turns at the ribcage's base (z 1.47); it was mid-ribcage at 1.72, which made the lumbar piece fall out of the column.
- A new `lumbar_1` (z 1.36, under the hips) takes half the spine's turn. It is driven in `helpers_drive.drive` and keyed by the clips through `present()`.
- The column is cut into rigid pieces on hips, `lumbar_1`, spine and chest (`PIECES["column"]`).
- `measure` was not changed.

**Proof.** `trunk_2x` c1, c3, c7, r1 (back) and r2 (side); `before_after_2_spine`. The column keeps its rest spacing; no piece leaves the line.

**Still visible.** The small black gaps between the asset's sparse lumbar vertebrae are there at rest too (`trunk_2x` c0 r1).

### Item 2: hip and belt

**Belt rope tails.**
- Each tail is now a 2-link chain, `spring_belt_1/2_1..2`, from the knot on the hips (`belt_tails`).
- `helpers_drive.hang` lets each link hang toward the ground, tilted the least angle that keeps it 1.5 cm off the thigh and shin capsules.
- In the game, `hero_springs.gd` gives the kind `belt` its own spring settings and leg collisions (added to `LEG_HITS`).
- The knot stays on the hips, so it no longer swings away with the apron (`hip_l_3x` c1 r0).
- Proof: `32`–`35_spring_belt_*`; `hip_l_3x` c1, c2.

**Front strips.**
- The coordinator split the front into strips (`kilt_fl` / `kilt_f` / `kilt_fr`). I made them swing straight out like the old front panel (`PHIS`).
- At hip forward 70 the strip over the thigh now lifts clear of the knee (`hip_l_3x` c2 r0).
- Proof: `before_after_3_hip`.

**Grey sheets.**
- These are not the linings. A PICK on them hits the under-skirt cloth, which is the pale-grey textured under-skirt cut onto `kilt_l` / `kilt_fl`, stretched where the panel swings out over the thigh.
- **Still there:** `hip_l_3x` c2 r2 and r3; "Still wrong" 3.

### Item 3: skirt panels

**What I did.**
- The panels' upper and lower halves now blend over ±6 cm (was ±3 cm; `lo_blend`), so a panel bends at its middle.
- The drape test also checks the panel's middle (t 0.55), so a draped lower half no longer hangs into the thigh.

**Proof.** `skirt_*_leg` c1–c9; `before_after_4_skirt`. Squat (c8 r2) is shorter and less pointed.

**Still wrong.**
- Kneel c9 r2 now shows two thin shards pointing up above the thigh.
- The fwd 45 game view smear (c2 r4) remains.
- Stretch ×3.5–4.7 on 7–15 edges at fwd 70, squat and kneel, at the strip seams by the belt (−0.176, −0.102, 1.27) and a strip's middle (−0.083, −0.179, 0.77).

### Item 4: knee

**What I did.**
- The knee pivot is moved 8 mm forward, to (0.158, 0.022, 0.655), to shorten the front gap.
- Femur/tibia overlap is still 0 from 0 to 120, and 8 at 130 (`joints_probe.txt`).
- The kneecap (the coordinator's modelled one) follows the shin 0.6 of the way: `patella_share`, read in `drive`.
- Kneecap/femur overlap is 50–63, against 50–56 at rest.
- The femur's and tibia's knee ends are smooth-shaded (`round_ends` shade-only). Subdividing them made the ends swell into the gap (54 overlaps at rest), so I dropped that.

**Proof.** `knee_ankle_*_3x` c1–c4, r0 and r2; `before_after_5_knee`.

**Still wrong.**
- The front gap at knee 60 is about 2 cm in side view, and with the thigh at 80 it is still about 4 cm.
- The flat-looking trochlea face above the kneecap, the dark tibia plateau and the rag shard by the kneecap remain.

### Item 5: wrist

**Roll ±130.**
- A PICK on the "cuff" around the carpals in the roll page's front view hits the **forearm wrap near the elbow**, rest z 1.38–1.47, about 25 cm behind the hand.
- That view looks straight down the forearm, so it is a projection, not a cuff on the carpals. Side and top views are clear.
- I also trimmed the wrap 3 cm short of the bones' end (`wrap_trim`).

**Wrist gap at rest.**
- I removed the forearm's wrist-end subdivision (it shrank the ends) and lowered `wrist_gap` from 8 mm to 3 mm.
- Proof: `hands_r_3x` c0 r2, `before_after_6_hands`.
- **Still a visible gap of about 5–8 mm in side view.**

### Item 6: grip at the clip-rule pose

The grip holds. The A4 wide pages were rendered after a `P.rest()` that undid the fingers.
- Re-rendered with the grip re-applied: `elbow_135_wide_rfwd` c0. The fingers are closed round the haft.
- The gate's `97_capsarm_r` c5 applies the grip in `settle()`. There, seen from the back of the hand, the curled fingers read as upright knuckles above the haft.

### Item 7: noose rope

**What I did.**
- `rope_back_clamp` (the coordinator's) now also stops each rope point moving more than 2.5 cm in front of its rest place (`ROPE_FWD`, toward the bib), as well as 4 mm behind it (into the ribs).
- In the game, `hero_springs.gd` `CHEST_HITS` (the coordinator's) adds a chest collider.

**Proof.** `29_spring_rope_n_1` c1 r2 and `31_spring_rope_n_3` c2 r0; `before_after_7_rope`. The A4 link-1 stretch (×2.9 on 34 edges) no longer appears in the reports.

### Item 8: bib and sleeve rag

- **Sleeve crescent at noose l across 30:** gone. It was ×2.9 in A4 and is now under ×2.2 (`noose` c1 r0, `before_after_7`).
- **Bib:** bend 30 + twist 30 has 3 edges at ×2.8, at the back by the lumbar (−0.13, 0.13, 1.39). The `14`/`15` sheets show ×3.2–3.9 on 6–14 edges at bend/twist 25 at the same place, where the back shirt meets the hips/spine grade.

### Item 10: minors

Not done: the ulna/tibia notches, the radius head into the condyle, the jaw triangle (`before_after_8_jaw`: unchanged) and the strand sprays. The coordinator's `waist_lining` covers the black line above the belt at rest; I have not verified it at 3x.

## Worker's 3x pass (looked at by the worker at full tile size)

| Tile | What I saw | Status |
|---|---|---|
| `trunk_2x` c1/c3/c7 r1 (back) | The column pieces stay at their rest spacing through bend 30, twist 30 and bend + twist. One lumbar vertebra still reads as isolated, with black gaps above and below it; the gaps are in the asset at rest too. | Still wrong 1 |
| `trunk_2x` c7 r2 (side) | Bib on the chest, no fragment through it. | Clean |
| `hip_l_3x` c1 r0 / c1 r2 (fwd 45) | Belt knot visible; the rope tails hang. | Clean |
| `hip_l_3x` c2 r3 (fwd 70, game) | Dark grey under-skirt sheets under the lifted strip. | Still wrong 2 |
| `skirt_l_leg` c9 r2 (kneel) | Two cloth shards point up above the thigh. | Still wrong 3 |
| `skirt_r_leg` c2 r4 (fwd 45, game) | Pale smear on the under-skirt beside the thigh. | Still wrong 3 |
| `knee_ankle_l_3x` c2 r0 (knee 100, front) | The modelled kneecap is smooth, but the dark facet on the femur above it remains. | Still wrong 4 |
| `shoulder_l_3x` / `_r_3x` c5 r1 (raise 150, back) | Smooth ball head, no puck. The acromion lies on the ball's top and touches it: no clear gap. | Still wrong 9 |
| `29_spring_rope_n_1` c1 r2 (swing fwd 30, side) | The rope stays in front of the ribs. | Clean |
| `hands_r_3x` c8 r0 (roll +130) | The hand is clear of the forearm; the cuff seen before is the wrap near the elbow, seen along the forearm. | Clean |
| `hands_r_3x` c0 r2 (rest, side) | A 5–8 mm gap between the carpals and the forearm ends. | Still wrong 5 |
| `noose` c5 r0 (both across 50) | Forearms over the rope; no threading. | Clean |
| `elbow_135_wide_rfwd` front | Fingers closed round the haft. | Clean |

## Still wrong (plainly)

1. **The acromion touches the modelled humerus ball at 150 from behind**; I see no clear gap. Girdle/chest overlap at 150 is 55–95 (A4: 14–28): the clavicle's upper shell, with chest faces at (0.14–0.18, 0.02–0.04, 1.94), meets the lifted collarbone. Humerus/chest at across 50 is 252–275 (A4: 104–144), with the new head and its sleeve.
2. **Spine:** the asset's lumbar gaps show black from behind, as at rest.
3. **Pale-grey under-skirt sheets** at hip forward 45/70 and in the squat (side and game).
4. **Kneel:** shards point up above the thigh (`skirt_l_leg` c9 r2).
5. **Knee front gap:** about 2 cm at 60, about 4 cm at 120 with the thigh at 80. The trochlea face and plateau still look flat or dark.
6. **Wrist gap at rest** is about 5–8 mm. The roll-130 front view shows the elbow-end wrap behind the hand (projection).
7. **Black hole in the bib below the ribs**, from his left at elbows 135 (`elbow_135_wide_rfwd` c1). Not fixed.
8. **The jaw triangle** at turn ±45 is unchanged.
9. **Skirt stretch** ×3.5–4.7 at fwd 70, squat and kneel; trunk back ×3.2–3.9 at bend/twist 25.
10. **Clip rule:** with the arm hanging at 135, the right forearm meets the ribs (33 overlaps), so `elbow_low` stays 100. The axe still needs the roll −90 to −120 rule (`props_probe.txt`).
11. **The clips are stale.** `lazarus_clips.glb` was keyed on the A3 rig. It does not key `scapula.*`, `lumbar_1`, `spring_belt_*` or the patella share. I did not touch the clips.
12. **Grips were not refitted.** The hands and fingers are unchanged; only the arm hierarchy changed (`upperarm` now hangs from `scapula`).

## Tests

- Godot re-import was run, then `--only=guardian_tripo,joint_lock,held_stow,own_clips_only,skinning,mob_models,first_circle_guardians,guardian_clips,clip_events`.
- Result: **ALL TESTS PASSED** (337 ok; `godot_tests.log`).

# Isaac gate A6 at AMSA's bar (shipped build b8; reviewed set b1 = b2)

Source: tripo-rigs-isaac f9b4e41 (build b8). Earlier: 44b103c (build b2), and the merge of tripo-rigs 69b4b20 at 94db849. The glb is in assets/characters/guardians/isaac/isaac_tripo.glb.

**Update, build b8:** item 2 (the coat back vent step) is FIXED; see the item table and `proof/vent/`. b8 changes only the coat back. The full pass is in `cols_b8/` (358 images), with `report_*_b8.json` and `brim_check_b8.txt`. b8 was rendered with the merged gate_a. Its full-gate sheets carry a few of Lazarus's clip-rule poses that do not apply to Isaac: upperarm.r "up 110 bent, roll -90 (clip rule 4)", and combined "axe elbow 135 ... shield elbow 60". Ignore those. They should be limited to Lazarus in gate_a before gate B.

The rebuild after the merge (b2) is byte-identical to b1, so these b1 pages show the shipped glb. They were rendered with the pre-merge gate_a (ba220e6, BAR=1). After the merge, gate_a adds a few Lazarus-style page poses (hip fwd 45, measured knee/elbow variants); those are not in this set.

Caps unchanged: shoulder raise 140, out 100, back 30, arm in 15, elbow 130 (brim rule: roll 30 past 80), forearm roll 80, wrist 35, hip forward 30, back 20, out 25, knee 60, head turn 25.

## Pages
- `cols/`: 348 images, one per pose. Each is 10 views laid out 5x2: z12, z8 (game pixels x2.5), up_front, up_game, up_side, up_back, lo_front, lo_game, lo_side, lo_back.
  - The `NN_*` images are the full gate, including CAPS_PAGE, SHOULDER_PAGE, NECK_PAGE and BRIM_CHECK.
  - The `*_3x`, `skirt_*`, `skull_2x` and `trunk_2x` images are the close-up pages, rendered in BAR mode.
- `report_full.json` / `report_pages.json`: stretch per pose.
- `brim_check.txt`: least distance from the staff to the hat, per pose.
- `proof/`: full-resolution tiles for the items below.

All 348 images were read at the bar by four readers, about 87 each, then triaged. Judging was done against the caps: a pose past a cap cannot be keyed by any clip (helpers_drive.check refuses it).

## Items

| # | Item | Verdict |
|---|------|---------|
| 1 | Overhead at the cap, raise 140 L/R (shoulder_*_3x c04, 95/97_capsarm c01): stretch 167 edges > x2.2, capelet bunched at the back | **Passes at the bar.** The shoulder, armpit and sleeve root read whole in the medium close-up (`proof/raise140_*`). The capelet folds read as leather folds, with no tears or holes. |
| 2 | Hip back 20 R (the cap): a hard step at the top of the coat's back vent, visible in lo_back (hip_r_3x c02, 98_capsleg_r c02) | **FIXED in b8.** Cause: the two sides of the vent carried leg shares about 0.1 apart. The robe step evened them, then weld_tiny and shell_weld split them again. The coat back there is also a few 10-15 cm triangles that bend only at their edges. The fix has two steps: (a) `vent_even`, the last weight step after the welds: a KD-tree distance mean across the vent (r 3 cm, 20 passes, \|x\| < 8 cm, z 0.40-0.95, behind the hips' line), env `ISAAC_VENT=off`. On its own it evened the weights (both sides 0.30/0.26), but a lit facet stayed (`proof/vent/2_try_a_vent_even_b7.jpg`). (b) The coat back from the knees to the belt added to the re-mesh regions (`coat_back`, 2.5 cm triangles, own bake), env `ISAAC_REMESH_BACK=off`. Before/after: `proof/vent/1_before_b1_*` vs `3_after_b8_*`; close-ups `closeup_b3/b7/b8.jpg`. Full lower-body pass b8 vs b1 (hip, skirt and knee pages, leg and caps sheets): no new fault. Stretch is unchanged except ±1-10 edges in arm/overhead poses. |
| 3 | Staff through the hat brim (elbow 90/140, up 110 bent, up 140, across) | **Within caps: clear when measured.** Elbow 130 with the brim rule: 11.2 cm. Elbow 90 aim (73 measured): 14.1 cm. Up 140: 45 cm (the overlap is only perspective). Only elbow 140 (past the cap of 130, no roll) touches at 0.2 cm. |
| 4 | Staff head or shaft into the hip pouch, chest or waist in single-bone poses (out 90 R, roll ±80, wrist side 30, twist out 40, trunk twist 25, forward 15) | **NOT FIXED in the rig (gate B).** These are crossings in particular poses of a 2 m staff held in a fist, not deformation. Every clip has to pass the 60 fps prop_gate with 0 crossings; that and the brim rule are where this is enforced. |
| 5 | Pale/pinkish lining inside the open coat front (lo_front on every image; large at squat/kneel, past the caps) | **NOT FIXED, unverified.** Lesson 1 says the studio light makes dark paint read pale. It has not been checked in game yet; do that first at gate B. |
| 6 | Out 120/160, both overhead (out 140), fwd 160: thin sleeve root, capelet bunched, coat drawn up the arm | **Accepted minor:** past the caps (out 100, raise 140). |
| 7 | Knee 100: shin through the coat back. Fwd 45/60: front panel a stretched flat sheet. Back 25/35: vent step larger. Squat/kneel: seat through the coat back, lining at z8 | **Accepted minor:** past the caps (knee 60, hip forward 30, back 20). Gate B note: if a death or kneel clip needs these, the robe must be re-weighted for it (lesson 3). |
| 8 | Stretch numbers x14-23 in trunk/necklace bend and twist poses, nothing visible | **Accepted minor:** not visible at the bar. |
| 9 | Necklace cross partly sunk into the ribs at swing side -25; left fingers into the book at elbow 60; hat brim on the collar at nod -25 | **Accepted minor:** 3x only. |
| 10 | A6 dev items | Judged at the bar on these pages: R elbow 120 pinch, raise 140 sleeve-root hem / dark shard, out 90 capelet lip and overhead sleeve-root flaps are not visible at the bar within caps (accepted minor). Knee hole at squat is past the caps (accepted minor). |

## Tests
- Build b8: Godot import, then the same groups: 389 ok, 0 failed.
- Build b2: Godot import, then `--only=guardian_tripo,joint_lock,held_stow,own_clips_only,skinning,mob_models,first_circle_guardians,guardian_clips,clip_events,guardian_death_props`: 389 ok, 0 failed. The corrective driver picks up all 4 shapes.
- Not run on this build: the final5 extras (stow page, grip pages, rosary_check, stow_check).

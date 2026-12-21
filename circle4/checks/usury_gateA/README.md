# Madame Usury (C4 Guardian, game id madame_usury) - Gate A, Tripo body

Rig: `assets/characters/guardians/madame_usury/madame_usury_tripo.glb` (branch tripo-rigs-usury).
- Build b18, made by `tools/character_fit/rig_a.py`, gid `madame_usury`.
- Source: `tripo-models/characters/c4_madame_usury.glb` (31.3k tris). Now 89k tris, with the CC0 hands, the remeshed gown and sleeves, the modelled legs inside the gown, and the new armpit surfaces.
- In game she is 1.5 (mobs.json) x 0.976 (tripo scale) x 1.23, about 1.8 m.

No game clips are keyed. That waits for the owner's Gate A approval.

## Sheets
The sheets come from gate g18 on b18: `gate_a.py BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 ROBE_PAGE=1 CLEAR_DENSE=1 WEAPON_PAGE=1 WEAPON_SIDE=r WEAPON_UP=15 WEAPON_EL=40`.

**Per-bone sheets:**
- 00-25: one sheet per deforming bone through its range: hips, spine, chest, head, shoulder.l/r (clavicle), upperarm, lowerarm, hand, fingers, upperleg, lowerleg, foot, toes.
- 14-17: the four gown spring bones (spring_robe_bl/br/fl/fr_1).

**Pages:**
- 90/91 wrist, 92 shoulder, 95-98 caps, 99_zz_combined.
- 94_robe_l/r: the gown over the legs.
- 97_zz_gait: walk and run.
- 94_zz_weapon: the scroll in her right hand at her side (shoulder up 15, elbow 40), idle, walk and run.

**Close-ups:**
- 93_hands_closeup: both hands (wrist flex/extend/side, fist, each finger curl, open) from a non-bar gate.
- 93_head_closeup: the head at nod, up, turn ±45 and tilt.
- flank_side_game_normal_and_cull: her left side and the game camera at rest, fwd 90, fwd 110 and up 140.
  - Top two rows are normal shading.
  - Bottom two rows use FORCE_CULL=1, which hides back faces. No pale patches show in the armhole either way.
- force_cull_arms: the upperarm.l/r and shoulder.l sheets with back faces culled.
- **98_legal_stride_after_b18 / 98_legal_stride_before_b16:** the stride she will really use, at g_front, g_fl45, g_fr45 and both sides. It covers a glide (step 15, knee 10) and a walk (contact hip 25, passing knee 30). On b18 nothing black comes through the gown.
- **98_hurry_rejected_b18:** hip 40 / knee 30, tried and rejected. From 45 degrees the rear leg shows behind the bell.
- **flank_before_b16_after_b18 / flank_zoom_before_b16_left_after_b18_right:** the shoulder at fwd 90 and fwd 110, side-on and at the game angle, before and after.
- 93_upperarm_l_closeup: the left upper arm sheet at 700 px tiles (sleeve root after arm_fin).
- 19_knee60_100_shin_share_before_left_after_right: knee 60 and 100, side and back. Left is shin share 0.30 (b14), right is 0.70 (the build).

**Maps, audit and numbers:**
- weightmap_b18: skin coloured by bone share. Arm red, trunk blue, hands magenta, head cyan, legs yellow.
- audit_b18.json + audit_raise130_game_b18: the mesh audit (handoff/tools/mesh_audit/audit.py) with a one-action stand-in clip (raise 130, elbow 90), at the game camera, grey and green backgrounds. No see-through.
- report.json: stretch numbers per pose.

**Gown trials** (run frames only):
- 97_gait_run_chosen_legs_b18: the build's run frames (the run is forbidden, clip rule 1).
- 97_gait_run_trial_legs_sharp: leg_share 1.0, smooth 50.
- 97_gait_run_trial_panels: USURY_KILT=panels, the Tallyman's hinged panels with two hinges each.

## Caps (JOINTS["madame_usury"]["caps"], the Tallyman's)
| Joint | Cap |
|---|---|
| shoulder raise | 140 |
| shoulder back | 30 |
| arm in | 30 |
| arm across | 0 (forbidden) |
| elbow | 130 |
| forearm roll | 80 |
| wrist | 35 |
| hip forward | 45 |
| hip back | 25 |
| hip out | 30 |
| knee | 90 |
| head turn | 30 |

Clip rules:
1. **She glides or walks, never runs or hurries.** Locomotion stays within hip forward 25, hip back 15 and knee 30: the glide and walk on 98_legal_stride_after_b18.
   - At hip 40 (98_hurry_rejected_b18) the rear leg shows behind the bell from 45 degrees.
   - At hip 45 / knee 60 (the gait page's run) the shins kick out of the hem.
   - Single-leg poses up to the hip cap of 45 with a straight leg are clean (capsleg page).
2. Never "both up and in" past the cap, never "elbows 140 hanging", never the arm across the chest. These are the gate's standard never-keyed rows.
3. Keep the scroll at her side or raised outward. In "elbows 140 hanging" it comes within 9 cm of the skull. In "twist + reach" it stays 71 cm off the skull but crosses in front of her face at the game camera.
4. **Scroll arm: elbow at most 100 while the upper arm hangs** (shoulder raise under 30). At elbow 90 the scroll is 38 cm off the skull. At elbow 130 (the cap) with the arm hanging it is 5 cm off and covers her mouth. The elbow cap of 130 stays for the empty left hand and for raised arms.
5. **No overhead raise of the left arm across her face.** At up 140 and up 110 bent, the left glove passes in front of her face at the game camera. Raise the arms outward (out 90-140 is clean), or keep overhead raises short.
6. **Knee at most 90 under the gown** (the cap). At knee 90 the shoe shows at the hem, which is fine. Past it (knee 100) the lifted hem shows its pale inside, side-on.

## Gown: robe "legs" mode, not panels
The brief asked for coat or skirt panels with two hinges, as on the Tallyman. Both were built and compared at the run frames (the 97_gait_run_* files).

Her gown is a closed bell with no slit. Tripo cut the whole bell in 880 vertices.
- **Panels:** the panels split the bell into separate flaps that fan apart and show their pale insides in every stride. That reads far worse.
- **Legs mode** (chosen; the floor-length method of Lilith, the Abbess and Lucia):
  - The gown follows the thighs: hips to thigh share, leg share 0.95, shin 0.70, smooth 150.
  - The gown is remeshed at the end, with weights carried over (remesh_last; region "gown", marked by the new gown_attr).
  - Four spring_robe bones give it follow-through.

## What was fixed (FEAT["madame_usury"], rig_a.py)
- **No legs inside the gown** (gown_legs, new). Tripo modelled only shoes and stocking ends (to z 0.36).
  - Stockinged legs were built from metaball capsules: thigh, knee, shin and a pelvis bridge. They are voxel-remeshed, smoothed and decimated, and use the stocking's own texel.
  - These new legs and the shoe pieces become newleg/lowleg, so the gown never takes them.
- **Proxy heat failed** (b1): the sleeves and gloves were on the trunk.
  - Fix: heat_fill (caps the proxy's holes) and arm_geo 1.6.
  - Since then the heat is symmetric and the weight map matches the chart: deltoid cap on the arm, chest on the trunk.
- **Fused arm and trunk** (b2: up 140 drew the armhole into sheets, x148-264).
  - The puffed sleeve heads and the bodice are one hull from the armpit (z 1.60) to the shoulder.
  - Fix: the Waster's fused_arm split: band x 0.12-0.36, z 1.50-1.90, an inner tube in each upper arm, and a wall in each side of the trunk (wall_inset 0.012).
  - Three additions:
    - cloth_any: her new surfaces take the nearest cloth's texel, since she has no crimson doublet.
    - trim_colour: sleeve-green trunk faces in the band are removed. They hung as ragged green flaps on the armhole once the arm rose.
    - The wall is inset 1.2 cm. Flush, it showed through the brocade as two black patches.
  - Up 140 is now x8.4.
- **A hole in the gown front at rest:** open_tears now keeps gown-to-gown edges closed (tears_keep_gown).
- **Shoe buckles floated beside the shoes in every stride:** they had robe weights (hips to thigh 0.66).
  - shoe_fix: below the hem, the shoes and stockings carry lowerleg, foot and toes only.
  - Before it, open_tears tore 279 faces round the shoes. Now it opens 51 faces, all at the crotch of the inner legs.
- **Head pieces:**
  - A 9-vertex sliver behind her right ear floated beside her face when she nodded. head_bits removes it.
  - Small pieces above z 1.93 (hair-pin crumbs) are bound wholly to the head.
- **Green teeth under the sleeve root** (reviewer flag 4; out 90/110 and twist): inward-facing faces of the arm's old shell, below the sleeve head, hung out of the armhole. arm_fin (new, in fused_arm) removes arm faces in the band below z 1.72 whose normals face into the body (730 faces). The teeth are gone at the game camera; a small fringe remains at out 110 close up.
- **Shin and shoe came out through the back of the gown** at knee 90-100 and in the run's passing frame (reviewer flag 2). The gown's shin share went from 0.30 to 0.70, so the back of the bell now follows the shin, and the shoe shows only below the hem.
- **Gate:** GRIPS "madame_usury" closes the right fist on the scroll.
- **Grip:** data/grips.json "madame_usury" was solved by fit_grip (haft r 0.030). mob_models held pos [0.0171, 0.0067, 0.0425], rot [0, 0, 0].

## Faults that remain (all close-up only unless said)
- **Gown hem fold:** x9 in walk and x12 at the hurry, at the hem front (-0.12, -0.31, 0.24) between the legs. It reads as a fold.
- **Shoulder at fwd 90/110:** a thin seam line side-on, and a mottled brocade-toned notch where the sleeve head lifts.
- **Forearm roll ±80:** x15-20 on about 60 edges at the glove's top rim (0.34, 0.02, 1.39), where the lowerarm and forearm-twist shares step. It does not show in the roll tiles at any view.
- **Upper arm up 140, out 140:** x8.4-8.7 at the high collar's edge over the shoulder (0.09, 0.02, 1.97).
- **The armpit wall shows a thin crease line side-on.** It reads as the bodice's side seam.
- **The sleeve-to-bodice join at the shoulder top shows a small jagged notch.** It is visible at rest in close front view and invisible at the game camera.
- **A ~1 cm dark speck on the gown front** (her right, knee height), at rest. It is not in the raw model. No hole was found there (it is a texel from the gown remesh). Close-up only.
- **Run with knee 60 at hip 45:** the knee shows through the gown, visible at the game camera. Clip rule 1 forbids it.
- **Toes down 35:** x8 on about 50 short edges at the front of the ankle strap (0.135, -0.03, 0.10). The strap and buckle lift slightly off the upper. Close-up only; the hem hides it at the game camera.
- **Toes bend:** the shoe's sole and upper part a little at the bend (reviewer flag 8). Close-up only.
- **Fingertips pass into the scroll's paper** when the fist closes (reviewer flag 9). Close-up only.
- **Squat and half squat** (past the hip cap): the bell sweeps out stiffly like a sail and shows a dark fold on the back. These poses are never keyed.
- **The spring robe bones move the gown only a little** (reviewer flag 7): the four bones only add follow-through to the lower bell, since the legs drive the gown. Their sheets (14-17) show a small swing.
- **Head turn ±45** (past the cap of 30): a crease on the cheek. Close-up only, past the cap.
- **Hair-pin key end beside the bun** at rest: part of the Tripo model, bound to the head.
- **Audit:** 31 cm² of the raw at the throat (0, -0.07, 1.99) is counted as removed. The collar there renders the same as the raw: it is an inner layer re-made by the remesh.
- **Mob scale:** mobs.json scale 1.5 is kept.

## Round 2 (coordinator, on b16)
1. **Legs out of the gown in strides.** A black knee showed through the gown front; in the run the whole leg came out sideways.
   - **Root cause:** the gown in front of the knee was a quarter on the hips and an eighth on the other thigh. The PICK at the blob found the inner leg's knee (0.07, -0.04, 0.67). The gown in front of it had weights hips 0.24 / upperleg.l 0.26 / lowerleg.l 0.24 / upperleg.r 0.13. The 150 edge-smoothing passes and geo_smooth down to z 0.50 had washed out the 0.95 leg share.
   - **Fix (b17):** 25 smoothing passes, geo_smooth only above the knees (z 0.95), mid_blend 0.08, and the robe's front_leg and side_leg options. The same face is now upperleg.l 0.40 and hips 0.16. At hip 40 the knee blob is gone.
   - **Cost:** the gown folds more sharply between the legs. The gate counts x9 at the hem in walk contact (it was x4.4). It reads as a fold.
   - **The stride:** glide and walk (clip rule 1). Proven on 98_legal_stride_after_b18; the hurry was tried and rejected.
2. **Shoulder tear at fwd 90/110.**
   - **Side-on crescent root cause:** the bodice's free front edge at (0.18, -0.03, 1.75) stood about 1.2 cm proud of the inset wall behind it (sections at z 1.66-1.78). Not back faces: the FORCE_CULL render is the same.
   - **Side-on fix:** wall_edge 4 brings the wall's edge rows and columns flush to the trunk. A fully flush wall (b17b) showed grey patches through the bodice and was rejected. The crescent is now a thin seam line close up, not a dark gap.
   - **Game-camera ragged edge, root cause:** the bodice under the sleeve head is painted near black (texel 0.10, against the brocade's 0.45). When the sleeve head lifts it reads as a hole with a torn rim.
   - **Game-camera fix:** dark_fill gives those 286 faces the nearest yoke texel, one per face.
   - **What remains:** a brocade-toned notch, mottled close up. The sleeve top's own cut edge is still uneven close up.

## Independent review (one reviewer subagent, sheets and checklist only)
Verdict on b13: FAIL. Each flag was checked against the sheets; the answers below are for b16.
1. Knee pushes through the gown front in the run (hip 45, knee 60). **Confirmed.** Covered by clip rule 1; the walk (hip 25, knee 40) is clean.
2. Shin and shoe come out of the back of the gown at knee 90-100 and run passing. **Confirmed. Fixed** with shin share 0.70 (see the knee page and the gait pages). Past the cap (knee 100) the hem lifts and shows its inside: clip rule 6.
3. The scroll covers her mouth at elbow 130 with the arm hanging. **Confirmed.** Clip rule 4 (elbow 100 or less while the scroll arm hangs).
4. Green teeth under the right sleeve root, a notch on the left shoulder top, fragments at up 140. **Confirmed. Fixed** with arm_fin for the teeth. The shoulder-top notch and a small fringe at out 110 remain, close-up only.
5. Crack line on the flank, side-on. **Confirmed**, close-up only. It reads as the bodice's side seam at the game camera.
6. The gown sweeps out like a stiff sail at half squat and squat. **Confirmed.** These are past the hip cap and never keyed.
7. The spring robe bones barely move the gown. **Confirmed**, by design: they are follow-through only.
8. The toes split the shoe when bent. **Confirmed**, close-up only.
9. The fingertips pass through the scroll. **Confirmed**, close-up only.
10. Specks on the gown (front, side, back) and a key-pin end by the bun. **Confirmed**, close-up only. They are texels or rest-mesh parts with no holes behind them.
11. Cheek crease at head turn ±45. **Confirmed**, but this is past the cap of 30.
12. The left glove crosses her face at up 140 and up 110 bent, at the game camera. **Confirmed.** Clip rule 5.

## Self-review
- Every sheet above was opened. So were the weight map, the hands and head close-ups, the flank page with and without culling, and the audit crops.
- **Shoulder chart:** the deltoid cap is on the arm and the pec and brocade are on the trunk, with no pec pull. The armpit opens without sheets.
- **Props vs head:** the scroll clears the skull by 64-69 cm in idle, walk and run (weapon page).
- **Legs under the gown:** the walk is clean. The run knee is covered by clip rule 1. With shin share 0.70 the shin no longer leaves the back of the bell at the knee cap.
- **Audit b18:** 88k tris. No see-through on green. The upper arm's 'removed' area rose from 113 to 328 cm² per side. That is the inner shell arm_fin removed, and the sleeves render whole in the close-up and audit crops.

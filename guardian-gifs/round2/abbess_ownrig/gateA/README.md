# abbess (the Drowned Abbess): gate A, rig b12 (answers the b9 review, queue_abbess_b9.md)

Branch tripo-rigs-abbess (DoH_rigs_abbess). Commits 396aac7 + 27c5667 (b10: flank_ride, kilt smooth 150, geo_smooth, gate_a CLEAR_* options) and edac88b (b12: prop-arm caps, shin_back cap, gate fixes, b12 glb installed). Not merged. No clips yet. The b8 README is README_b8.md: rig, weapon, metal and the clip rules there still hold except where this file changes them.

b12 = the b10 mesh and weights (rest vertices identical) + new caps in the glb's joint_caps. b11 was the same with the prop-arm caps only.

## The b9 review items
| # | b9 flag | fix | proof |
|---|---|---|---|
| 1 HIGH | flank opens under the cape and sleeve when an arm lifts; see-through at both up / out 90 | flank_ride (FEAT "flank"): the habit's flank and the cape's side hem under the sleeve ride the trunk, not the arm | compare/b8_vs_b12_95_capsarm_l_c01/c02, 97_capsarm_r_c01, 99_zz_combined_c01/c04 (up_side); Godot side stills ingame/godot_b10_pit10_* |
| 2 HIGH | crozier through veil/hood at elbow 130, through the face in the run | caps on the prop arms (below), run/walk keep the ready arm (gait page GAIT_READY), per-pose prop clearance on every sheet | compare/b8_vs_b12_97_capsarm_r_c05, b8_vs_b12_97_zz_gait_c05; numbers below |
| 3 MEDIUM | pale hard rectangle at her left waist when the left arm rises | same flank_ride + smoothing | compare/b8_vs_b12_95_capsarm_l_c01/c02 (up_front) |
| 4 MEDIUM | pale smear on the inner hem at hip fwd 30-35 | kilt smooth 150 + geo_smooth (0.10, 8, 0.50); hip cap stays 35 | compare/b8_vs_b12_16_upperleg_r_c01, 12_upperleg_l_c01 (lo_game) |

## New caps (rig_a JOINTS abbess, written into the glb; helpers_drive refuses keys past them)
- Crozier (right) arm: elbow 55 (measured) and forearm_rise 10 (the forearm at most 10 deg above level in her chest's frame while the elbow is bent past 30). New add-only measure helpers_drive forearm_rise.
- Bell (left) arm: elbow 90, forearm_rise 85.
- shin_back 40: the shin at most 40 deg behind straight down (new add-only measure). Her bare feet have no shin under the long habit; past this the run's trailing foot left the hem and floated.
- Unchanged: shoulder raise 140, back 30, across 0, arm in 30, forearm roll 80, wrist 35, hip fwd 35 / back 25 / out 30, knee 60, head turn 30.
- Every tile and report pose past a cap is labelled "[past cap: ...]" (gate_a reads the glb's caps), and the caps pages show the caps' corners (elbow at its cap with the forearm at its rise cap; thigh back 25 with the shin back 40).

## Prop clearance (crozier / bell to skull + veil + wimple; CLEAR_DENSE: every 1 cm along every prop edge; standard 8 cm within caps)
- Skull set = head-bone vertices + her veil and wimple boxes (CLEAR_BOX "-0.42,0.42,-0.32,0.35,1.72,2.40;-0.30,0.30,0.0,0.40,1.50,1.72"), now WITHOUT the box vertices that ride the arm (CLEAR_ARMW 0.1: pit, deltoid, upper arm, forearm, hand weights).
  - This was the "frozen" distance the b10 self-review saw: a pit/deltoid vertex inside the box moved with the arm, so the bell read 36.2 cm and the crozier 41.7 cm on every shoulder pose. Fixed. Raise 140 bell now 44.1 cm (veil), twist + reach crozier 65.8 cm.
- Worst within caps (all 177 poses of g12): crozier 8.1 cm (capsarm.r "elbow 55, forearm rise 10", the caps' corner); bell 19.0 cm (capsarm.l elbow 90 hanging).
- Gait page (walk and run with both prop arms in the ready pose, legs held to the caps): crozier 16.2 cm walking, 10.3 cm running; bell 44 cm.
- Weapon page: 16.2 / 10.3 cm (run), bell 43.5 cm.
- Past cap only (never keyed): up 110 bent R 2.1 cm (forearm_rise 84 > 10), elbow 140 R 0.3 cm, combined elbows 140 0.3 cm.
- Crozier to her body (not the head standard): 1.1 cm at elbow 55 hanging (shaft along the habit), 4.4 cm at back 30. Gate B's per-frame prop gate covers body crossings.

## Gate A numbers (g12: BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 GAIT_READY=l,r GAIT_CAPS=1 WEAPON_PAGE=1 WEAPON_BOTH=1 WEAPON_OUT_L=0.35 CLEAR_DENSE=1 CLEAR_MIN=0.08 CLEAR_BOX=...; cols/, report cols/report_b12.json)
| region | worst stretch within caps | where |
|---|---|---|
| upper arm / shoulder | x17.1 (raise 140 R), x14.9 (out 140 L) | 5 mm edges in the armpit inside the bell sleeve (+-0.22, 0.05, 1.58); hidden in every view (b8: x12.9 at the same place) |
| hip / knee / gait | x8.5-19.8 | one 0.5 mm edge at the habit hem (0.313, -0.214, 0.188) going to 7-9 mm: not visible |
| spine twist | x11.8 | one 0.8 mm edge (0.175, -0.135, 1.376) |
| chest / head / wrist / fingers | x5.3 / x2.1 / x5.2 / x7.0 | unchanged from b8 |
The big multipliers are single sub-cm edges; they are listed so nobody has to guess.

## Strut test (strut/strut_b12.png, s12.txt)
- All 177 g12 dumps at yaw 0, +-45, +-70, +-90: 0 fails. Worst: habit 0.193 m (upperleg.l fwd 45, past cap), run within caps 0.186 m; veil 0.081 m; scapular 0.040 m. (b8: habit 0.120 m.)

## Weapon (weapon/abbess_weapon_closeup_crozier_b12.jpg, _bell_b12.jpg)
- Unchanged from b8: crozier upright, crook up, in every ready pose at the 7 angles; fingers round the shaft; bell loop in the left fist, mouth down.

## Self-review (lessons 13): one independent reviewer, sheets only (g11 sheets = b12 minus the shin cap)
Reviewer verdict on g11: NOT READY. Each flag checked by me:
| flag | verdict | fix / evidence |
|---|---|---|
| HIGH: run poses: trailing foot floats behind the hem with no shin (gait c05/c06) | real | shin_back cap 40 + GAIT_CAPS: the foot stays under the hem (cols/97_zz_gait_c05..c08, cols/96/98_capsleg c05 corner, ingame/godot_b12_pit12_05/06) |
| MEDIUM: dark slits in the veil's back in twist 25 / twist + reach (up_back) | not a rig fault | the same tears are there at rest (Tripo's torn veil texture); Godot twist + reach (ingame/godot_b12_pit12_07) reads clean |
| MEDIUM: crozier 8.1 cm at the caps' corner, no margin | accepted | it is the worst corner of two caps; the clip poses (ready arm) are 10-16 cm |
| MEDIUM: crozier shaft over the face at g_fl46 / g_fr20 in the ready poses | not a clash (10-16 cm in depth) | the b8 review approved these 7 angles ("keep the crozier at the 7 angles as they are"); Godot game-close stills ingame/godot_b12_pit12_00-02 show it beside her |
| MEDIUM: faceted pale highlights on the sleeves in the full-res weapon close-ups | Blender specular only | Godot PBR (ingame/godot_b12_pit12_00-02) shows matte sleeves with no facets; the render was not changed |
| MEDIUM: dark hard band across the scapular at hip fwd 35 | Blender only | Godot front/lofront (ingame/godot_b12_pit12_03/04, godot_b10_pit10p_01/02) show no band |
| MEDIUM: big stretch multipliers on the tiles | explained | single sub-cm edges, table above |
| MEDIUM: strut sheet had no pictures | real (viz dir was not created) | strut_b12.png has all 21 panels |
| LOW: hem notch lo_back, sleeve tear spots, crozier 1.1 cm to the habit, out 140 side silhouette, shin sliver at hip fwd 35 | accepted minor | present at rest / texture, or outside the head standard |
My own b10 checks before the reviewer:
- "Frozen" prop distances on shoulder poses: real gate bug (arm-riding box vertices), fixed (above).
- out 140 sleeve "merging into the veil with a dark streak" (side view): in Godot (ingame/godot_b10_pit10p_04-07) the sleeve is in front of the veil, the veil drape is continuous under the arm from the front; the dark is the shaded side of black cloth. Not a fault.
- hip fwd 35 dark smudge over the knee (front): not in Godot PBR (godot_b10_pit10p_01/02). Not a fault.
- chest side 15 bell rim 0.5 cm to the body: unchanged, low; gate B's prop gate covers it.

## Clip rules for gate B (replace the b8 list)
- Crozier arm: elbow <= 55 and its forearm never above level by more than 10 deg (caps, enforced). No "up 110 bent", no arm swing in walk/run: both prop arms keep the ready pose (crozier upper arm ~15 fwd, elbow ~75 aim; bell upper arm 20 fwd, elbow 70, out 0.35).
- Bell arm: elbow <= 90.
- Legs: hip fwd <= 35, back <= 25, knee <= 60, shin_back <= 40 (her run is a short glide; the trailing foot stays under the hem).
- Per-frame prop clearance to skull/veil/wimple >= 8 cm (gate_a CLEAR_* options; prop_gate for every 60 fps frame).

## Tests and in game (b12 installed, imported)
- guardian_tripo, joint_lock, held_stow, skinning, mob_models, second_circle_guardians, second_circle_movesets, guardian_death_props, third_circle_mobs, third_circle_guardians, third_circle_movesets (--retries 0): ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error (b11 too).
- guardian_look floor 7 zoom 8 (ingame/abbess_ingame_zoom8_b12.jpg): 0 SCRIPT ERROR. She still plays the template idle until her own clips exist.
- mob_models.json unchanged since b8 (scale 0.9365, prop metal keys).

# Ragnar, the Infernal Berserker (G5-2): gate A

Rig only. No clips are keyed yet. The build is `b10`, shipped as
`assets/characters/guardians/ragnar/ragnar_tripo.glb` on branch `c5-rig-ragnar` (commit `1d6f677a`).

- Height is 2.4 m and the game scale is 1.0.
- The skeleton is Rig_Medium with 99 joints.
- The glb carries `joint_caps`, `grip_angles` and `thumb_hinge` in the armature extras.
- All rig code lives in `tools/character_fit/rig_c5_ragnar.py`: GID, CFG, HELD, GRIPS, JOINTS, FEAT, and the `weights` and `final` hooks.

**Shared tools.** I made one small edit: `gate_a.py` gained 4 lines so that it reads `GRIPS` from `rig_c5_<gid>.py` when that file exists. That way a body never edits the shared grip table. I also added a `"ragnar"` entry to `data/mob_models.json` and his grip angles to `data/grips.json`.

## Placeholder axes (read this first)
The props worker's two axes (`ragnar_axe_r` / `ragnar_axe_l`, 0.78 m) had not landed. Until they do, each fist holds a stand-in:

- **Stand-in:** `lazarus_axe` at a scale of 0.645 (about 0.8 m), on `handslot.r` and `handslot.l`.
- **Slot rotation:** r `[0, -90, 0]`, l `[0, 90, 0]`. This turns the blade's flat to face the front in the ready stance with the edge out. Before this change both axes were edge-on at yaw 0.
- **Slot position:** solved by `fit_grip` against the closed fist.
- **Finger angles:** in `data/grips.json` and baked into the glb.
- **Stray strip:** `lazarus_axe` has a loose 88-vertex strip about 7.5 cm off its haft (island 38 of its mesh). It floats beside the right fist on the sheets. It belongs to the stand-in axe, not to his body.

**When the real axes land:**
1. Swap the `held` glbs to `res://assets/models/guardian_weapons/fifth/ragnar_axe_{r,l}.glb` at a scale of 1.0.
2. Set each slot's rotation to the props convention: head along the slot's +Y, edge out, flat facing front.
3. Re-run `fit_grip.py -- <glb> ragnar r|l write`.
4. Rebuild, then re-run the weapon and across pages.

## Mesh surgery (before any bone)
I surveyed the raw mesh first: 32,160 tris in 128 islands, with views from the front, back, sides and below, plus numpy x-rays and slices.

| Area | Raw state | What I did |
|---|---|---|
| Hands | Separate claw-pose islands with spread fingers; they cannot grip | Replaced by the CC0 hands (the MB5 setup) |
| Skin shell | Coarse at the shoulder: about 20 vertices per 3 cm slice | Shoulder and upper-arm regions re-meshed after weighting, keeping his own uv |
| Trousers | One coarse shell for both legs, 10-12 vertices per slice at the knee | Knee and thigh regions re-meshed after weighting, keeping his own uv |
| Pelt | Hood plus cape down to the belt, over a whole skin | Rides the skin under it; its back swings on two cape springs |
| Braided beard | Hangs free in front of the throat | Wholly on the head |
| Hair braids and beads | 13 braids, with 3 beads a side | On a three-link spring chain on each side of the head |
| Wrist chains | Every link is its own island: 6 on the left, 8 on the right | Each link sits whole on one of three spring bones a side (`spring_chain_wl/wr_1..3`) |
| Bracers, studs, shackle cuffs | Separate pieces | Whole on the wrist |
| Fur boot cuffs | Separate pieces | Whole on the shin |
| Belt hardware | Separate pieces | On the hips |
| Belt rings and front strap | Separate pieces | Ride the kilt |
| Paws and knot | Separate pieces | On the chest |
| Teeth, eyes, fangs | Separate pieces | On the head |
| Open tears | `open_tears` would cut 343 trouser faces at the knee caps | Turned off; the re-mesh replaces it |

Nothing that should move apart was fused: the chains were free of the legs, and the kilt was free of the trousers.

**Mesh audit** (`audit/audit.json` and the renders, run on b9; b10 changes only cape and trouser weights):
- raw 32,160 tris; now 63,078 tris, of which 13,192 are the hands. Mean alignment to the raw mesh is 2.87 mm.
- Most of the removed raw area is the two old hands: about 1,432 cm² on the left and 1,461 cm² on the right.
- The forearm loss above the wrist is the old hands' wrists: L 158 cm², R 182 cm².
- The other lost faces (751 small faces, 1,239 cm²) lie mostly within 2 cm of the shipped surface, under the pelt where the skin was relaxed or re-meshed. `audit/lost_raw_faces.jpg` shows them in red on the raw mesh. No hole shows in any render.
- Arm coverage at a 140 degree raise is 94-100%, and 100% on the body side.

## Rig
- **Shoulder chain:** chest > collarbone > upper arm. The deltoid and armpit helpers (`deltoid`, `pit`) and the twist bones (`upperarm_tw`, `forearm_tw`, `thigh_tw`) are driven. So are the elbow and knee helpers (`elbow_h`, `knee_h`) and `wrist`.
- **Fingers:** three bones per finger, plus the thumb.
- **Axe sockets:** `handslot.l/r`.
- **Springs**, which the game sways:
  - `spring_hair_l/r_1..3`: braids
  - `spring_chain_wl/wr_1..3`: wrist chains, links rigid (1.00x on every chain sheet)
  - `spring_cape_l/r_1..3`: the pelt's back
- **Weight maps** (`weights/`):
  - `skin_shoulder_l.jpg` (pelt hidden): the deltoid cap is on the arm and fades to the chest; the pec stays on the chest, as in ref1.
  - `pelt_shoulder_l.jpg`: the fur over the deltoid rides the arm only out past the shoulder joint; the trapezius fur stays on the collarbone.
  - `hood.jpg`: the hood is on the head and blends into the chest at the neck.

### Where I departed from the brief, and why
- **Kilt:** it stays in rig_a's `legs` mode (leg_share 0.9 / shin_share 0.5) rather than hinge panels. That mode is proven on 26 bodies, and his hem reads clean at hip fwd 45 and knee 100. Hinge panels are a one-line change if they are wanted.
- **Fur panels:** these are the pelt's back on the two cape spring chains.
- **12 unweighted bones:** `spring_skirt_*` (fit's skirt paint) carry no weight; the kilt pass zeroes them, as on the precedent bodies.

## Joint caps (in the glb)
shoulder_raise 140, shoulder_back 30, elbow 125, forearm_roll 80, wrist 35, hip_forward 45, hip_back 25,
hip_out 30, knee 100, arm_across 30, arm_in 30, head_turn 30.

### Clip rules for gate B, found at gate A
1. **No crossed guard with the fists at the chest.** The axes cross his face: 0.6 cm away with the axes upright, and the haft butts are 4.8 cm from the beard even rolled 60. The legal versions are:
   - the low crossed guard, fists at the belly and rolled 60 (`across_chest`, column 8): axe-skull 9.9 / 9.3 cm;
   - a single forearm across the chest: 13.0 / 13.7 cm.
2. **Elbow above about 100 with the upper arm low: roll the forearm out.** At the 125 cap a bare fold lays the axe back over his shoulder into the hood (0.2 cm on `20_lowerarm_r` "elbow 140", which is clamped at the cap). With the forearms rolled 80 the outcome depends on the direction:
   - rolled out: 21.2 / 22.1 cm (legal);
   - rolled in: 9.2 / 9.3 cm, but the heads cross in front of the chest, so rolling in is not to be keyed.
3. **Forward raise past 90: carry the arm out 20 degrees or more.** Straight forward at 110-140, the right deltoid meets the bear hood's snout, which sits far forward on his head.
4. **Head turn:** no tile shows the 30 cap itself; the sheet's ±45 is past it. Turns stay within 30.

## Every bone
| # | bone | what | cap / range | sheet | worst edge |
|---|---|---|---|---|---|
| 0 | root | root (no skin) | - | - | - |
| 1 | hips | pelvis | gate range: tilt fwd 20 / back 15, twist 25, side 12 | sheets/00_hips.jpg | 1.0x (tilt fwd 20) |
| 2 | spine | trunk | gate range: bend fwd 25 / back 15, side 15, twist 25 | sheets/01_spine.jpg | 7.6x (twist 25) |
| 3 | chest | trunk | gate range: bend fwd 25 / back 15, side 15, twist 25 | sheets/02_chest.jpg | 1.7x (twist 25) |
| 4 | head | head, hood, beard | head_turn 30 (gate: turn 45 past cap, nod) | sheets/03_head.jpg | 19.8x (turn 45) |
| 5 | spring_hair_l_1 | braid spring (game sways it) | spring | sheets/04_spring_hair_l_1.jpg | 1.9x (swing back 30) |
| 6 | spring_hair_l_2 | braid spring (game sways it) | spring | sheets/05_spring_hair_l_2.jpg | 4.6x (swing back 30) |
| 7 | spring_hair_l_3 | braid spring (game sways it) | spring | sheets/06_spring_hair_l_3.jpg | 1.9x (swing back 30) |
| 8 | spring_hair_r_1 | braid spring (game sways it) | spring | sheets/07_spring_hair_r_1.jpg | 1.8x (swing back 30) |
| 9 | spring_hair_r_2 | braid spring (game sways it) | spring | sheets/08_spring_hair_r_2.jpg | 2.8x (swing back 30) |
| 10 | spring_hair_r_3 | braid spring (game sways it) | spring | sheets/09_spring_hair_r_3.jpg | 1.7x (swing back 30) |
| 11 | shoulder.l | collarbone (driven from the arm in clips) | gate range: lift 25, fwd 15, back 10, drop 8 | sheets/10_shoulder_l.jpg | 1.9x (lift 25) |
| 12 | deltoid.l | helper, driven (upperarm sheet) | - | - | - |
| 13 | pit.l | helper, driven (upperarm sheet) | - | - | - |
| 14 | upperarm.l | upper arm | shoulder_raise 140, shoulder_back 30, arm_across 30, arm_in 30 | sheets/11_upperarm_l.jpg | 6.5x (up 140) |
| 15 | elbow_h.l | helper, driven (lowerarm / wrist sheets) | - | - | - |
| 16 | lowerarm.l | forearm | elbow 125, forearm_roll 80 | sheets/12_lowerarm_l.jpg | 2.1x (elbow 140) |
| 17 | forearm_tw.l | helper, driven (lowerarm / wrist sheets) | - | - | - |
| 18 | wrist.l | helper, driven (lowerarm / wrist sheets) | - | sheets/90_wrist_l.jpg | 2.1x (elbow 140) |
| 19 | hand.l | hand (CC0 replacement) | wrist 35 | sheets/13_hand_l.jpg | 1.9x (side 30) |
| 20 | handslot.l | axe socket (no skin) | - | - | - |
| 21 | index_1.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 22 | index_2.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 23 | index_3.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 24 | middle_1.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 25 | middle_2.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 26 | middle_3.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 27 | pinky_1.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 28 | pinky_2.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 29 | pinky_3.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 30 | ring_1.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 31 | ring_2.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 32 | ring_3.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 33 | thumb_1.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 34 | thumb_2.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 35 | thumb_3.l | finger | grip curl (grip_angles in the glb) | sheets/14_fingers_l.jpg | 7.0x (thumb curl) |
| 36 | spring_chain_wl_1 | wrist chain link spring, every link whole on one bone | spring | sheets/15_spring_chain_wl_1.jpg | 1.0x (swing fwd 30 (on the hang)) |
| 37 | spring_chain_wl_2 | wrist chain link spring, every link whole on one bone | spring | sheets/16_spring_chain_wl_2.jpg | 1.0x (swing fwd 30 (on the hang)) |
| 38 | spring_chain_wl_3 | wrist chain link spring, every link whole on one bone | spring | sheets/17_spring_chain_wl_3.jpg | 1.0x (swing fwd 30 (on the hang)) |
| 39 | upperarm_tw.l | helper, driven (upperarm sheet) | - | - | - |
| 40 | shoulder.r | collarbone (driven from the arm in clips) | gate range: lift 25, fwd 15, back 10, drop 8 | sheets/18_shoulder_r.jpg | 2.0x (lift 25) |
| 41 | deltoid.r | helper, driven (upperarm sheet) | - | - | - |
| 42 | pit.r | helper, driven (upperarm sheet) | - | - | - |
| 43 | upperarm.r | upper arm | shoulder_raise 140, shoulder_back 30, arm_across 30, arm_in 30 | sheets/19_upperarm_r.jpg | 7.5x (up 140) |
| 44 | elbow_h.r | helper, driven (lowerarm / wrist sheets) | - | - | - |
| 45 | lowerarm.r | forearm | elbow 125, forearm_roll 80 | sheets/20_lowerarm_r.jpg | 2.0x (elbow 140) |
| 46 | forearm_tw.r | helper, driven (lowerarm / wrist sheets) | - | - | - |
| 47 | wrist.r | helper, driven (lowerarm / wrist sheets) | - | sheets/91_wrist_r.jpg | 2.0x (elbow 140) |
| 48 | hand.r | hand (CC0 replacement) | wrist 35 | sheets/21_hand_r.jpg | 1.9x (side -30) |
| 49 | handslot.r | axe socket (no skin) | - | - | - |
| 50 | index_1.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 51 | index_2.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 52 | index_3.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 53 | middle_1.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 54 | middle_2.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 55 | middle_3.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 56 | pinky_1.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 57 | pinky_2.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 58 | pinky_3.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 59 | ring_1.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 60 | ring_2.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 61 | ring_3.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 62 | thumb_1.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 63 | thumb_2.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 64 | thumb_3.r | finger | grip curl (grip_angles in the glb) | sheets/22_fingers_r.jpg | 7.0x (thumb curl) |
| 65 | spring_chain_wr_1 | wrist chain link spring, every link whole on one bone | spring | sheets/23_spring_chain_wr_1.jpg | 1.0x (swing fwd 30 (on the hang)) |
| 66 | spring_chain_wr_2 | wrist chain link spring, every link whole on one bone | spring | sheets/24_spring_chain_wr_2.jpg | 1.0x (swing fwd 30 (on the hang)) |
| 67 | spring_chain_wr_3 | wrist chain link spring, every link whole on one bone | spring | sheets/25_spring_chain_wr_3.jpg | 1.0x (swing fwd 30 (on the hang)) |
| 68 | upperarm_tw.r | helper, driven (upperarm sheet) | - | - | - |
| 69 | spring_cape_l_1 | pelt back spring | spring | sheets/26_spring_cape_l_1.jpg | 3.4x (swing back 30) |
| 70 | spring_cape_l_2 | pelt back spring | spring | sheets/27_spring_cape_l_2.jpg | 4.2x (swing side 25) |
| 71 | spring_cape_l_3 | pelt back spring | spring | sheets/28_spring_cape_l_3.jpg | 1.9x (swing side -25) |
| 72 | spring_cape_r_1 | pelt back spring | spring | sheets/29_spring_cape_r_1.jpg | 3.4x (swing fwd 30) |
| 73 | spring_cape_r_2 | pelt back spring | spring | sheets/30_spring_cape_r_2.jpg | 3.7x (swing side -25) |
| 74 | spring_cape_r_3 | pelt back spring | spring | sheets/31_spring_cape_r_3.jpg | 1.7x (swing side -25) |
| 75 | spring_skirt_bl_1 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 76 | spring_skirt_bl_2 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 77 | spring_skirt_bl_3 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 78 | spring_skirt_br_1 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 79 | spring_skirt_br_2 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 80 | spring_skirt_br_3 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 81 | spring_skirt_fl_1 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 82 | spring_skirt_fl_2 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 83 | spring_skirt_fl_3 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 84 | spring_skirt_fr_1 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 85 | spring_skirt_fr_2 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 86 | spring_skirt_fr_3 | UNWEIGHTED (fit skirt paint; the kilt pass zeroes it) | - | - | - |
| 87 | upperleg.l | thigh | hip_forward 45, hip_back 25, hip_out 30 | sheets/32_upperleg_l.jpg | 4.5x (fwd 45) |
| 88 | knee_h.l | helper, driven (leg sheets) | - | - | - |
| 89 | lowerleg.l | shin | knee 100 | sheets/33_lowerleg_l.jpg | 3.1x (knee 100) |
| 90 | foot.l | foot | gate range: toes up 25 / down 35, roll 15 | sheets/34_foot_l.jpg | 2.0x (toes up 25) |
| 91 | toes.l | toes | gate range: bend up 35 / down 25 | sheets/35_toes_l.jpg | 1.7x (bend up 35) |
| 92 | thigh_tw.l | helper, driven (leg sheets) | - | - | - |
| 93 | upperleg.r | thigh | hip_forward 45, hip_back 25, hip_out 30 | sheets/36_upperleg_r.jpg | 4.8x (fwd 45) |
| 94 | knee_h.r | helper, driven (leg sheets) | - | - | - |
| 95 | lowerleg.r | shin | knee 100 | sheets/37_lowerleg_r.jpg | 3.8x (knee 100) |
| 96 | foot.r | foot | gate range: toes up 25 / down 35, roll 15 | sheets/38_foot_r.jpg | 2.4x (roll 15) |
| 97 | toes.r | toes | gate range: bend up 35 / down 25 | sheets/39_toes_r.jpg | 1.7x (bend up 35) |
| 98 | thigh_tw.r | helper, driven (leg sheets) | - | - | - |

"Worst edge" is the gate's maximum triangle edge stretch against rest, with the pose it happens in. It is a pointer: the pictures judge.

## Self-review (guardian_lessons §13), and what I fixed
| Check | Result | What I found and fixed |
|---|---|---|
| (a) Props vs head ≥ 8 cm within caps | **Pass** on every bone sheet, the weapon page and the gait page; the two exceptions are covered by clip rules | Weapon page 34-45 cm. Gait run 14-15 cm, the closest being the axe near the hood's snout. Across: level 37-43 cm, single forearm 13.0 / 13.7 cm.<br>The crossed guard at the chest fails: 0.6 cm, and 4.8 cm rolled 60. That is clip rule 1; the low guard passes at 9.9 / 9.3 cm.<br>The bare elbow fold at the 125 cap fails at 0.2 cm. That is clip rule 2; rolled out it passes at 21.2 / 22.1 cm.<br>My own first across probes raised the fists to the face (0.3 cm), so I lowered them to the chest. |
| (b) Holes and dark wedges | No see-through hole | The mesh audit renders show no background coming through.<br>The cape's middle opened when one cape spring swung back 30. **Fixed** in b10: `cape_blend` 0.18, so the halves blend across the whole width (`closeups/cape_tear_before_b9.jpg` vs `cape_after_b10.jpg`).<br>The armpit's baked dark shade shows in the side view of both overhead. That is texture (open fault 2). |
| (c) Spring sheets differ from rest | **Pass** | `SPRING_DEAD_CHECK ok: 18 spring sheets, 0 dead`. Chain links are 1.00x, so every link stays rigid. |
| (d) Faceted or sawtooth shading, hard patches | **Partly fixed** | The left knee had a hard V fold just above the fur cuff (12.6x). **Fixed** in b10: the trousers below the knee go with the shin; now 3.1x (`closeups/knee_l_*`).<br>The right armpit was 23-27x: a ring of 2-5 mm edges at the shoulder re-mesh seam, with 0.15-0.2 jumps in arm share. **Fixed** in b9 with `pit_smooth`; now 7.5x (r) and 6.5x (l) (`closeups/armpit_r_*`).<br>What remains is the asset's own faceting and baked texture (open faults 2-4). |
| (e) Weapon reads at yaw 0 and ±20 | **Pass** since b7 | At b6 both axes were edge-on at yaw 0. The slot rotation turns the flats to face the front (`closeups/weapon_yaw0_*`). |

## Independent review
One independent reviewer was given the sheet paths and the §13 checklist, not my conclusions, and reviewed b9. I verified every flag myself:
| Reviewer flag | My check | Verdict | Done |
|---|---|---|---|
| Crossed guard: axes at the face (0.6 / 4.8 cm) | Seen; measured | Real, for that probe | Clip rule 1. The legal low guard is shown. |
| Elbow "140" (the 125 cap): axe through the hood (0.2 cm) | Seen | Real | Clip rule 2 (forearm rolled out), proved on the across page. |
| Cape swing back 30: the pelt's back opens | Seen; probed: the l/r blend was 12 cm wide | Real | Fixed (b10) |
| L knee V fold above the cuff | Seen; probed: thigh 0.64 below the knee | Real | Fixed (b10) |
| Pale hard triangles on the inner upper arm (fwd 60 / across 30, close-up) | Seen. The uv check shows the faces are not spanning seams; they are Tripo's inner-arm texture islands, hidden at rest | Asset texture | Open fault 2 |
| Dark blotch in the armpit (both overhead, side view) | Seen: the baked armpit shadow | Asset texture | Open fault 2 |
| Inner upper arm becomes a smooth "balloon" when raised, long web to the torso | Seen. It is stretch over the baked dark underarm; there is no tear, and the game view reads as an arm | Partly real | Improved by pit_smooth (23x to 7.5x); the rest is open fault 2 |
| R deltoid fin / notch at the pelt edge (fwd 60-110, close-up) | Seen: the deltoid tucks under the pelt fringe and meets the bear snout | Design collision | Clip rule 3; open fault 3 |
| Pelt flat facets when the cape swings; hood facets at head up 25 | Seen; also visible at rest | Asset geometry | Open fault 4 |
| Floating sliver by the R fist | Measured: not in his mesh. It is island 38 of `lazarus_axe` | Placeholder prop | Goes away with the real axes |
| L axe across the biceps at out 110 | The L axe is hidden in the side views; in front and game views it lies in front of the arm | Not measured | Recheck with the real axes |
| Braid tips sink into the pelt on some swings; one cord sticks out at hair_r_3 | Seen, small, close-up only | Minor | Open fault 5 |
| Squat (past the hip cap): kilt smear; head turn 45 (past cap): hood facets | Past caps | Not keyed | — |

## Open faults (known, not fixed)
1. **Placeholder axes.** The real `ragnar_axe_r/l` are not in yet. When they land: swap the glbs, set the slot rotation, re-run fit_grip, then the weapon and across pages.
2. **Tripo's baked texture under the arms.** The armpit shadow is dark and the inner-arm islands are pale. Both are hidden at rest and show when an arm rises (front and side close-ups). They are geometry-clean. Fixing them means paint, which is not in the rig.
3. **The bear hood's snout sits far forward.** A straight forward raise of 110-140 brings the right deltoid against it, which is why clip rule 3 exists.
4. **The pelt's own faceting.** It shows on the back when the cape swings and on the hood flaps at head up 25. It is visible at rest as well.
5. **Minor items, close-up only:**
   - braid tips sink into the pelt on some spring swings;
   - one braid cord sticks out at hair_r_3 swing;
   - a grey streak on the inner elbow above the bracer;
   - a pale streak inside the bracer at roll ±80.
6. **Worst edge stretch within caps:**
   - head turn 45 (past the 30 cap): 19.8x on the hood back;
   - spine twist 25: 7.6x;
   - upper arm up 140: 7.5x (r) and 6.5x (l);
   - fingers thumb curl: 7.0x.
   All of them read clean at the game camera.

## What I looked at, at full size
- **Shoulders and armpits:**
  - `11/19_upperarm`: up 140, across 30, fwd 60/90/110, game views;
  - `92_shoulderz_l/r`: fwd 140, out 160;
  - both overhead (combined).
  Checked at b6, b7 and b9.
- **Elbows and wrists:** `12/20_lowerarm` elbow 140; `90/91_wrist` (roll ±80, elbow 140).
- **Hands:** `13/14_fingers` (fist, curls) and the weapon page fists.
- **Wrist chains:** `15-17`, `23-25`; braids `04-09`; cape `26-31` (b10 after the fix).
- **Knees:** `33/37_lowerleg`, knee 60/100, front, side and game (b10).
- **Trunk:** spine twist, hips, the across page (b6, b7, b9, b10), the weapon page (b7) and the audit renders.

## Files
- `sheets/`: every gate sheet as jpg q85, plus `report.json` and `report_pages.json`.
  - The joints at full size: shoulder, upper arm, forearm, hand, wrist, shoulderz, leg, chain, head, weapon, gait, combined, across.
  - The rest at 70%.
- `weights/`: the weight maps.
- `audit/`: the mesh audit JSON, its arm renders, and the lost-raw-faces render.
- `closeups/`: the before and after crops named in this README.

## Blender memory (memcap peaks, cap 8 GB)
build 1.7 GB, full gate 1.1-1.2 GB, across page 1.0 GB, mesh audit 3.0 GB, fit_grip 0.4-0.5 GB, Python tools 0.5-0.8 GB (cap 4 GB).

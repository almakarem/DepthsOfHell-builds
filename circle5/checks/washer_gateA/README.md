# The Washer (G5-1) - gate A

Gate A checkpoint for the Washer, Guardian of floor 5-1 (code G5-1, rig id "washer"). She is a hunched washerwoman, 1.9 m tall.
No clips are keyed. This pack waits for the owner's gate A review.

- Rig: `assets/characters/guardians/washer/washer_tripo.glb` on branch `c5-rig-washer` (commit 839723b6). It is built by `tools/character_fit/rig_a.py` with her module `tools/character_fit/rig_c5_washer.py`.
- Raw model: `tripo-models/characters/c5_washer.glb`. It is untouched; every build starts from it.
- Scale: 2.35 rig units equal her 1.9 m. The game scale in mob_models is 0.8085.


## Props

- Beater paddle, right fist: the real prop, beater v1 from the props worker (`E:/doh_work/c5/props/washer_beater.glb`, 0.977 m; in the game at `res://assets/models/guardian_weapons/fifth/washer_beater.glb` on the props branch). Scale 1.2368 (2.35 rig units / 1.9 m).
  - It is held diagonally like a hammer: the slot turns it 25 degrees down from the fist's axis, flat face down at rest (rot -33.9, -70.8, 0).
  - mob_models now has its held entry: bone `handslot.r`, pos (0.0289, 0.0027, 0.0097), rot (-33.9, -70.8, 0), scale 1.2368. The game skips a held glb that does not exist yet, so the entry is safe before the props branch lands.
- Shroud, left fist: still a grey placeholder roll, 0.55 m long with a 4 cm radius. The props notes say to wait for the shroud chain prop v2 before rigging it (names and lengths change). It has no mob_models entry.
  - The placeholder is turned 25 degrees like the beater (rot -33.9, -109.2, 0) so it clears her head in the Beater Slam. The left fist's finger angles were solved on the untilted roll in b6; they will be solved again on shroud v2.

Grips solved by `fit_grip.py` (written in `data/grips.json` and into the glb as `grip_angles`; degrees per finger joint 1-2-3):

| side | index | middle | ring | pinky | thumb |
|---|---|---|---|---|---|
| right (beater) | 6, 18, 84 | 18, 66, 66 | 48, 72, 36 | 78, 6, 42 | 12, 0, 48 |
| left (roll placeholder) | 24, 66, 24 | 30, 48, 48 | 12, 54, 18 | 138, 120, 60 | -18, 30, 42 |

Right thumb gaps to the haft's surface (mid 1, mid 2, mid 3, tip): 6.8, 3.7, 2.1, 2.7 cm. The thumb lies along the top of the handle; from the game camera the fist reads closed on the haft.

## Mesh surgery (before rigging)

- Raw mesh: 21,523 vertices, 31,342 triangles, 50 islands, facing +X.
- Body island (9,385 vertices): trunk, the skirt and apron (one hollow shell down to a ragged hem), arms, her own red hands, face, and the long hair down her back.
- Legs: each leg and foot is its own island, with an open top inside the skirt. They are real legs.
- Hands: not fused. Four fingers part from the palm, and the thumb is on the palm's front edge. She keeps her own hands with her own finger bones (three per finger, thumb CMC-MCP-tip).
- Loose pieces ride whole on the cloth under them (`belt_whole`): the rope belt, the bow and its tails, the clothes-pegs, and the scrubbing brush at her left hip.
  - The belt pieces ride the trunk.
  - The brush hangs below the skirt's hinge, so it rides the skirt panels under it. It never bends.
- The kerchief knot at the back of her head hangs on a two-bone spring chain, `spring_hair_k_1/2`.
- A raw texture glitch remains: a pale/black square patch on the apron front and on the skirt back. It is in the raw texture, not the rig, and is left for the texture pass.

## Skeleton

- Every joint is placed on her own body, and the hunch is kept: the spine rest pose follows her stoop.
- Shoulders: chest > clavicle (`shoulder.*`) > upper arm.
- Helpers on each side: `deltoid`, `pit`, `upperarm_tw`, `elbow_h`, `forearm_tw`, `wrist`, `thigh_tw`, `knee_h`.
- Fingers: index, middle, ring and pinky have `_1.._3`; the thumb has `_1.._3`.
- `handslot.*` sockets carry the props.
- Skirt and apron: seven hinged panels round her waist at z 1.17. Each panel has a second `_lo` hinge halfway down.
  - Panels: `kilt_f`, `kilt_l`, `kilt_lb`, `kilt_bl`, `kilt_b`, `kilt_rb`, `kilt_r`.
  - The skirt is one closed tube. It is not cut into panels; the panels blend round her by angle.

## Fixes made during gate A

Each fix lives in `rig_c5_washer.py` (FEAT or a hook) and is commented there with the build that found the fault.

- b2: her legs and skirt are open one-sided shells, so the heat proxy kept nothing below z 0.86 and the legs got no heat. Fixed by thickening first (`fg.heat_solidify` 0.006).
- b2: the skirt panels took her hanging forearms and hands as cloth, which pulled the side hinges out to x 0.54. Fixed with a kilt exclude box: nothing more than 0.42 from her middle counts as skirt.
- b2: rig_a's `spring_skirt*` chains carried no weight. They are removed from the rig (`drop_skirt_springs`).
- Gate A1: a long dark fin hung from under every raised arm down her side (fwd 90, out 90, up 140, Beater Slam).
  - Cause: below the armpit, the inside of the sleeve lies 3-5 cm off her side, and rig_a's trunk-side rule gave it 30-50 % chest and spine.
  - Fix: the new hook `sleeve_inner` gives the sleeve inside that gap to the arm, eased in along the upper arm, then smooths across the new edge.
  - A2 still showed a short pointed flap at out 90, so the ease-in now starts at 0.30-0.44 of the upper arm.
- Gate A1: the paddle's haft lay under her fingers instead of in her fist. `fit_grip` now solves both fists on the props, and the solved slot positions and finger angles are written into the glb (`grip_angles`).
- Gate A1: at hip forward 30-45 and in the stride, the cut seams between the skirt panels opened into sawtooth slits, and her legs showed through them from the game camera.
  - Fix: the skirt is no longer cut (`cut_top` 5, `tears_keep_cloth`). It is one closed tube whose panels blend round her by angle (25 degrees).
- Gate A2: her thumbs, which hinge on their own local X, swung out sideways off the haft (`fit_grip` found nothing better than thumb -30).
  - Fix: FEAT `thumb_palm`. Each thumb closes toward the middle of the palm (`gmoves.thumb_axis`, as on the CC0-handed Guardians), and `fit_grip` was run again.
- Gate A2: the Beater Slam wind-up read shoulder raise 160, past the 140 cap. The pose now leans back 16 degrees (spine 6 and chest 10, inside their own ranges), with the upper arms at the cap.
- Props: the real beater v1 (c5props, 0.98 m) replaces the paddle placeholder.
- Gate A3: the beater, pointing straight along the fist's axis, stood upright in front of her face at elbow 90 (0.2 cm from the skull) and at "up 110 bent" (5.3 cm). The slot now holds it diagonally (above). Elbow 90 is now 37.6 cm.
- Gate A3: the Beater Slam still read shoulder raise 151, because the gate measures the raise against the hips and the leaned chest did not count. The upper arms now stop at 140 from straight down; no past-cap joint remains in her own poses.
- Gate A4 (the independent reviewer): at hip forward 30-45 and in the stride, the skirt's front panels stood out as one board, with the pale inside of the skirt and a dark hem shard showing under them. Fix: kilt `drape` (helpers_drive.kilt). The lower halves now hang back toward the ground over the thigh as far as the leg capsules allow. The stride's edges past x2.2 went from 257 to 122.
- Gate A4 (the independent reviewer): the shroud roll lay on her kerchief in the Beater Slam (1.6 cm). It was tilted like the beater; it is now 15.6 cm away.

## Self-review (guardian_lessons section 13)

Checked on the final sheets (gateA5), with `clear.py` (prop clearances from the three report.json files) and by eye:

- (a) Props vs head, min 8 cm. Within caps, on every sheet including the gait page, nothing comes nearer than 8 cm.
  - Under 8 cm only in poses past a cap: elbow 140 (cap 130): beater 0.2 cm, roll 0.3 cm.
  - The run frames of the gait page are now clear too. Run is not allowed anyway (clip rules).
- (b) See-through holes and dark wedges in up_side and lo_side. None under the raised arms (bar/21, bar/26, bar/98, bar/99).
  - At hip forward 30-45 (left leg) the shin can show beside the draped lower skirt in close views (open fault 1).
- (c) Springs. Every spring sheet differs from rest; the gate self-check `spring_dead` is empty.
- (d) Faceted or sawtooth shading, hard pale/dark patches on glossy cloth within caps.
  - Arms, trunk and the drive-moved skirt are clean at the game camera.
  - A single kilt panel swung alone shows pale wedges where its blend meets its still neighbours. Panels are never keyed alone; the drive moves them together (clip rules).
  - The pale/black squares on the apron front and the skirt back are in the raw texture.
- (e) The beater reads as a full paddle at the game zoom (z8 and z12) at rest, yaw 0 and +-20 (bar/98, wg/94).
  - It turns edge-on in some swings (the lash, both overhead), as a flat paddle does. The clips roll the wrist to show its face.

Mesh audit (`handoff/tools/mesh_audit`, on the b5 build; later builds changed only poses, grips and the skirt drive, not the mesh or weights):
- Alignment to the raw model: 0.11 mm.
- Raw surface removed: 0 cm2. Nothing lost on the arms; no contact zones.
- Coverage at the test poses: 100 %. Material double-sided.
- Triangles: 51,150 (raw 31,342; the joints are subdivided).
- Close views of the armpits and elbows: clean.

## Independent reviewer

One independent reviewer opened every sheet of gateA4 at full size. It was given the sheets and the checklist, not my conclusions. Its verdict was FAIL on the skirt; the arms, hands, head, springs, feet and props passed.

I checked each flag myself:

1. Critical: the skirt front stands out as a board at hip forward 30-45 and in the stride (pale inside, dark shard at the ankle). **Real.** Fixed with the kilt drape (b7), which is better in the stride and the side views. One residue is open fault 1.
2. Critical: the roll lies on the kerchief in the Beater Slam (1.6 cm). **Real, fixed** (15.6 cm).
3. Critical: the roll touches the brow in the run frames. **Real, but run is not allowed.** Also cleared by the tilt.
4. Critical: in the shroud throw, the beater is seen end-on from the game camera. **True of that pose.** The clip keys the wrist so the paddle reads; not a rig fault.
5. Critical: in the wringing pose the haft crosses the roll. **True:** both fists meet with both props in hand. Clip rule 6.
6. Borderline: the beater is edge-on in the lash and both-overhead poses. **As above,** wrist roll in the clips.
7. Borderline: elbow 140 brings the props to the head. **Past the 130 cap,** never keyed.
8. Borderline: the squat flattens the skirt. **Past the hip cap,** never keyed.
9. Minor: single-panel kilt sheets show pale wedges and slits. **Real, but those poses are never keyed:** the drive moves panels together.
10. Minor: base-asset faults: pale square and slot on the skirt back, a stripe on the side, notches on the back of the left hand. **In the raw texture/mesh at rest.** Left for the texture pass.
11. Minor: stepped wrist outline at flex/extend 35, and a pale square on the back of the right wrist. **Real, close-up only.** Tripo's low-poly wrist; the square is the raw texture. Open fault 3.
12. Minor: hair crosses onto the chest at head turn 45. **Past the 30 cap.**
13. Minor: small kinks at the spring tails. **Seen;** both springs move.
14. Minor: the roll is near the haft at fwd 60, against the hip at back 30, 8.4 cm from the head at up 110 bent. **The placeholder;** re-check on shroud v2.
15. Minor: knee 100 pushes the foot through the back hem. **Past the 90 cap.**
16. Minor: the beater is foreshortened in one weapon-page view. **A viewpoint;** it reads at yaw 0 and +-20.

## Clip rules (from these sheets)

1. Locomotion: walk only, hip forward at most 25 and knee at most 40-60 (the walk frames of the gait page are clean). No run: the skirt back flies up.
2. Knee at most 90, elbow at most 130 (at 140 the props reach her head), head turn at most 30, shoulder raise at most 140.
3. Arm across the chest is forbidden (cap 0). The "both up and in" stress pose is never keyed.
4. Kilt panels move only through the drive (helpers_drive.kilt from the thighs), never keyed one by one.
5. The squat is never keyed (past the 45 hip cap; the skirt lies on the floor).
6. Two-handed work (Beater Slam, wringing) keys the props apart: in the slam the left hand comes to the haft and the shroud is stowed (HeldStow), and wringing works the shroud with the beater out to her right or stowed.
7. The wrist rolls the beater's face toward the camera in swings where it would be edge-on (the lash, the throw).

## Open faults

1. Skirt at hip forward 30-45, left leg: with the drape, the shin can show in front of the draped lower skirt at mid-height in the close game view (30_upperleg_l fwd 30/45, game). The right leg and the walk frames (hip 25) are clean, and at the game zoom the stride reads as a skirt. Clip rule 1 keeps locomotion at 25. A real fix is a chain skirt (the Lazarus A7 strips) or a drape clearance tuned against the actual mesh.
2. The shroud is a placeholder. Its prop v2, its grip and its clearances wait for the props worker.
3. Close-up only: a stepped wrist outline at flex/extend 35 (Tripo's low-poly wrist); the thumbs lie along the haft rather than wrapped round it.
4. Raw texture glitches (squares on the apron front and skirt back, a pale patch on the forearm), left for the texture pass.

## What I looked at myself (full size)

At full size, on gateA3, gateA4 and gateA5:
- Shoulders and armpits: up 140, out 90, fwd 90 and the Beater Slam, in up_front, up_side, up_back and up_game. The out 90 flap has shrunk to a small notch; no fins.
- Elbows: 90 and 140 both arms; the cuff ring holds.
- Hands: both fists, thumb curl, the right fist on the real beater in front, back, side and game views; the left fist at rest.
- Knees and hips: knee 60 and 100, hip forward 30 and 45 both legs. The skirt hem at the stride (z8, lo_front, lo_game, lo_side), compared before and after the drape.
- The walk frames of the gait page, before and after the drape.
- Her own poses at full size: Beater Slam up, the strike, wringing, scrubbing.
- The weapon page and the gait page.
- The mesh audit's armpit, elbow and forearm close-ups.
- The reviewer's crops, for every flag above.

## Every deforming bone (82), its sheet and the gate's worst edge stretch over its poses

| bone | sheet | worst stretch | edges past 2.2 | past cap |
|---|---|---|---|---|
| hips | 00_hips.jpg | 1.00 | 0 | - |
| kilt_b | 01_kilt_b.jpg | 5.15 | 256 | - |
| kilt_b_lo | 02_kilt_b_lo.jpg | 3.24 | 55 | - |
| kilt_bl | 03_kilt_bl.jpg | 5.20 | 237 | - |
| kilt_bl_lo | 04_kilt_bl_lo.jpg | 3.24 | 34 | - |
| kilt_f | 05_kilt_f.jpg | 4.85 | 579 | - |
| kilt_f_lo | 06_kilt_f_lo.jpg | 3.14 | 101 | - |
| kilt_l | 07_kilt_l.jpg | 4.67 | 419 | - |
| kilt_l_lo | 08_kilt_l_lo.jpg | 2.96 | 61 | - |
| kilt_lb | 09_kilt_lb.jpg | 3.95 | 270 | - |
| kilt_lb_lo | 10_kilt_lb_lo.jpg | 2.56 | 27 | - |
| kilt_r | 11_kilt_r.jpg | 4.45 | 443 | - |
| kilt_r_lo | 12_kilt_r_lo.jpg | 2.84 | 79 | - |
| kilt_rb | 13_kilt_rb.jpg | 5.33 | 292 | - |
| kilt_rb_lo | 14_kilt_rb_lo.jpg | 3.36 | 37 | - |
| spine | 15_spine.jpg | 1.57 | 0 | - |
| chest | 16_chest.jpg | 3.22 | 29 | - |
| head | 17_head.jpg | 6.67 | 1177 | head_turn 45>30 |
| spring_hair_k_1 | 18_spring_hair_k_1.jpg | 1.77 | 0 | - |
| spring_hair_k_2 | 19_spring_hair_k_2.jpg | 2.34 | 2 | - |
| shoulder.l | 20_shoulder_l.jpg | 6.17 | 42 | - |
| deltoid.l | driven: on 21_upperarm_l.jpg | - | - | - |
| pit.l | driven: on 21_upperarm_l.jpg | - | - | - |
| upperarm.l | 21_upperarm_l.jpg | 36.59 | 1855 | - |
| elbow_h.l | driven: on 22_lowerarm_l.jpg | - | - | - |
| lowerarm.l | 22_lowerarm_l.jpg | 2.76 | 17 | - |
| forearm_tw.l | driven: on 22_lowerarm_l.jpg | - | - | - |
| wrist.l | 90_wrist_l.jpg | 2.76 | 30 | - |
| hand.l | 23_hand_l.jpg | 2.45 | 13 | - |
| index_1.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| index_2.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| index_3.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| middle_1.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| middle_2.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| middle_3.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| pinky_1.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| pinky_2.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| pinky_3.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| ring_1.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| ring_2.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| ring_3.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| thumb_1.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| thumb_2.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| thumb_3.l | 24_fingers_l.jpg (fingers page) | 4.23 | 12 | - |
| upperarm_tw.l | driven: on 21_upperarm_l.jpg | - | - | - |
| shoulder.r | 25_shoulder_r.jpg | 5.50 | 51 | - |
| deltoid.r | driven: on 26_upperarm_r.jpg | - | - | - |
| pit.r | driven: on 26_upperarm_r.jpg | - | - | - |
| upperarm.r | 26_upperarm_r.jpg | 33.78 | 1881 | - |
| elbow_h.r | driven: on 27_lowerarm_r.jpg | - | - | - |
| lowerarm.r | 27_lowerarm_r.jpg | 2.76 | 19 | - |
| forearm_tw.r | driven: on 27_lowerarm_r.jpg | - | - | - |
| wrist.r | 91_wrist_r.jpg | 2.76 | 30 | - |
| hand.r | 28_hand_r.jpg | 2.40 | 11 | - |
| index_1.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| index_2.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| index_3.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| middle_1.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| middle_2.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| middle_3.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| pinky_1.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| pinky_2.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| pinky_3.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| ring_1.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| ring_2.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| ring_3.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| thumb_1.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| thumb_2.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| thumb_3.r | 29_fingers_r.jpg (fingers page) | 4.21 | 14 | - |
| upperarm_tw.r | driven: on 26_upperarm_r.jpg | - | - | - |
| upperleg.l | 30_upperleg_l.jpg | 4.11 | 442 | - |
| knee_h.l | driven: on 31_lowerleg_l.jpg | - | - | - |
| lowerleg.l | 31_lowerleg_l.jpg | 2.72 | 121 | knee.l 96>90 |
| foot.l | 32_foot_l.jpg | 1.89 | 0 | - |
| toes.l | 33_toes_l.jpg | 1.46 | 0 | - |
| thigh_tw.l | driven: on 30_upperleg_l.jpg | - | - | - |
| upperleg.r | 34_upperleg_r.jpg | 4.01 | 393 | - |
| knee_h.r | driven: on 35_lowerleg_r.jpg | - | - | - |
| lowerleg.r | 35_lowerleg_r.jpg | 2.56 | 19 | knee.r 96>90 |
| foot.r | 36_foot_r.jpg | 1.84 | 0 | - |
| toes.r | 37_toes_r.jpg | 1.43 | 0 | - |
| thigh_tw.r | driven: on 34_upperleg_r.jpg | - | - | - |

## Joint caps written in the glb (armature extras "joint_caps", degrees)

| joint | cap |
|---|---|
| arm_across | 0.0 |
| arm_in | 30.0 |
| elbow | 130.0 |
| forearm_roll | 80.0 |
| head_turn | 30.0 |
| hip_back | 25.0 |
| hip_forward | 45.0 |
| hip_out | 30.0 |
| knee | 90.0 |
| shoulder_back | 30.0 |
| shoulder_raise | 140.0 |
| wrist | 35.0 |

## Sheets

- 00_hips.jpg
- 01_kilt_b.jpg
- 02_kilt_b_lo.jpg
- 03_kilt_bl.jpg
- 04_kilt_bl_lo.jpg
- 05_kilt_f.jpg
- 06_kilt_f_lo.jpg
- 07_kilt_l.jpg
- 08_kilt_l_lo.jpg
- 09_kilt_lb.jpg
- 10_kilt_lb_lo.jpg
- 11_kilt_r.jpg
- 12_kilt_r_lo.jpg
- 13_kilt_rb.jpg
- 14_kilt_rb_lo.jpg
- 15_spine.jpg
- 16_chest.jpg
- 17_head.jpg
- 18_spring_hair_k_1.jpg
- 19_spring_hair_k_2.jpg
- 20_shoulder_l.jpg
- 21_upperarm_l.jpg
- 22_lowerarm_l.jpg
- 23_hand_l.jpg
- 24_fingers_l.jpg
- 25_shoulder_r.jpg
- 26_upperarm_r.jpg
- 27_lowerarm_r.jpg
- 28_hand_r.jpg
- 29_fingers_r.jpg
- 30_upperleg_l.jpg
- 31_lowerleg_l.jpg
- 32_foot_l.jpg
- 33_toes_l.jpg
- 34_upperleg_r.jpg
- 35_lowerleg_r.jpg
- 36_foot_r.jpg
- 37_toes_r.jpg
- 90_wrist_l.jpg
- 91_wrist_r.jpg
- 98_zz_washer.jpg
- 99_zz_combined.jpg
- bar__21_upperarm_l.jpg
- bar__26_upperarm_r.jpg
- bar__98_zz_washer.jpg
- bar__99_zz_combined.jpg
- wg__94_zz_weapon.jpg
- wg__97_zz_gait.jpg

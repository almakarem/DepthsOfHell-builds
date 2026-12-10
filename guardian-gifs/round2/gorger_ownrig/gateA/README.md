# gorger (the Gorger, Guardian miniboss): gate A, own rig b8 (answers the b6 review)

Branch tripo-rigs-gorger (DoH_rigs_gorger). b6 = 3ea9591 (not passed); b8 = 4df66f4. Not merged. The b6 README is kept as README_b6.md; cols/ and weapon/ now hold b8.
He already plays his own clips (gorger_idle, gorger_walk, gorger_rats and others; own_clips_only checks them).

## What changed since b6 (queue_gorger_b7.md)
1. **Robe shading** (cmp/gorger_robe_b6_vs_b8.jpg). Measured first: the weights had no hard steps (largest change under 0.1 per cm at the 99th percentile in all three zones).
   - **Under a raised arm:** the pale wedge was the robe front below the armpit (|x| 0.30-0.42) carrying 0.4-0.86 arm share, which rose with the arm. New rig_a robe_soften (FEAT key, GORGER_SOFTEN=off skips) halves that share, fading back to full near the crease and the armhole top. It then smooths the cloth under the arms, the back and the lower robe along edges and by distance, so layers and torn lips move together.
   - **Raised-arm stretch:** up 140 is x7-8 at the armhole front top (b6 x4.8), with no visible tear.
   - **Twist back:** softer.
   - **Back-hem dark blotch:** Tripo's texture (visible at rest). The pale triangles under the hem at hip back 25 show only from the low rear camera (lo_back); clean at z8, up_game, lo_game and lo_side.
2. **Cleaver into the face** (cmp/gorger_cleaver_face_b7_vs_b8.jpg).
   - The gate's right elbow-cap pose (elbow cap + upper arm fwd 20 + roll -120) put the blade 7.1 cm from the head. Elbow cap 130 -> 120 for him: now 11.7 cm.
   - Every other pose within caps: 21 cm or more, including the gait page (22.6) and the weapon page.
   - Past caps: elbow 140, 6.5 cm.
   - The meat at the elbow cap was 1.5 cm from his face (b6). The meat grip is flipped (rot [180, 0, 0]: the lump trails behind the fist): 16 cm at elbow 130, 27 cm at 140.
   - **Gate B check:** tests/run_tests.gd _gorger_cleaver_clear() (in own_clips_only) samples every own clip of his (9 samples each, death left out) for the cleaver vs every head-weighted vertex (face, skull, crown), min 8 cm. On his current own clips: with the b8 grip the cleaver came to 0.065 m in gorger_rats at 0.45 s (0.085 with rot -20). Sliding the cleaver 3 cm along the fist axis (pos [0, 0.03, 0], grip still in the fist: weapon/gorger_weapon_closeup_r_b8.jpg) brought it to 0.090 m: passes. Rolls of -45 to -60 and +105 to +120 also failed (0.066-0.075).
   - CLIP RULES: cleaver-on-shoulder keeps the blade behind and outside the head; forearm roll within +-60 when the elbow is above 110.
3. **Cleaver edge-on at g_front** (cmp/gorger_cleaver_roll_b6_vs_b8.jpg). The grip is rolled about the fist axis: mob_models cleaver rot [0, -75, 0], pos [0, 0.03, 0].
   - Trials at -10, -20, -30, -45, -60, -75, -90, +20, +35 and +60: no 15-25 degree roll shows the flat at both +20 and -20.
   - At -75 it reads as a full blade at g_front, g_fl20, g_fr20 and g_fl45, partly at g_fr45, and edge-on only from the sides.
   - It stays up and ready in every ready pose.

## Self-review (lessons section 13) and what it fixed
An independent reviewer subagent was given the b7 sheets and the checklist only. Its flags, checked by me:
- (a) Cleaver 7.1 cm at the right elbow-cap pose: REAL, fixed (elbow cap 120, above).
- (e) Cleaver edge-on at g_fr20 (b7 used rot -20) and thin at g_front: REAL, fixed (rot -75).
- Pan and ladle on his hip swallowed by the robe when the thigh lifts (upperleg fwd 30, hip fwd 45, knee 90-100): REAL.
  - New rig_a ride_robe (GORGER_RIDE=off skips): the pieces pinned to the hips ride the robe vertex nearest their middle as one rigid group.
  - The pan now shows and swings with the thigh (cmp/gorger_pan_b7_vs_b8.jpg).
  - The ladle bowl is still partly behind the robe at hip fwd 30-45 and knee 90-100 lo_game (minor; the gait page is fine).
- (d) Pale angular patches on the right chest under a raised right arm (out 110-140), and a pale chevron on the upper back at chest bend 25: REAL but minor.
  - The torn shoulder-cape edge rides up with the arm and shows the cloth that was under it.
  - Reduced from b6; small at z8.
  - Left as is.
- Across 30 (past his across cap 0): armhole front x11, no visible tear.
- Meat near the body (0.4-0.9 cm at chest side 15 / twist -25, resting on the pan): touching, not through.
- (b) No see-through holes under raised arms or at hem moves. (c) No spring or chain sheets on him.
- Head turn 45 (past cap 30): stretch x26 on a jaw/hood sliver, not visible at the game camera.

## Gate A numbers (b8, BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 WEAPON_PAGE=1; cols/, report_b8.json)
- **Head:** x13.9 (nod 25), a jaw/hood sliver.
- **Shoulder / arm:** up 140 x7-8 and fwd 120 x9 at the armhole front top.
- **Hands and limbs:** fingers fist x7; elbow 120-140 x2.6; hip back 25 x2.9.
- **Gait:** run x4.2.
- **Combined:** both fwd 90 x8.7.
- Belly holds in every trunk pose; the crown rides the head whole.

## Strut test (strut/strut_b8.png)
- 0 fails at 0.25 m (yaw 0, +-45, +-70, +-90).
- Worst: robe 0.149 m (run), crown 0.138 m, bib 0.075 m.

## Weapon / edge-on (weapon/)
- The weapon pages (full and right-hand close-up) and the gait page.
- In all ready poses at the 7 game angles the cleaver is up and ready, the grip is in the fist, and no blade goes through the forearm.
- The meat is held behind the fist. Nothing reads as a blade or a pole.
- Trade-off: in game the flipped meat reads smaller (it trails behind the forearm): ingame/gorger_ingame_zoom8_b6_vs_b8.jpg.

## Metal
Cleaver metallic 0.45, roughness 0.55 (unchanged from b6); grimy steel in game.

## Tests
- Godot import, then guardian_tripo, joint_lock, held_stow, skinning, mob_models, guardian_death_props, third_circle_guardians, third_circle_movesets and own_clips_only (--retries 0, on a lock slot): ALL TESTS PASSED, 394 checks, 0 SCRIPT ERROR / Parse Error in the logs.
- In game (guardian_look, floor 7, zoom 8) with no SCRIPT ERROR: ingame/gorger_ingame_zoom8_b8.jpg, ingame/gorger_ingame_zoom8_b6_vs_b8.jpg (his old Slice hold, raised arm).

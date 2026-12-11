# gideon (Gideon, fight 1 form): gate A, rig b8

This package is on branch tripo-rigs-gideon in the DoH_rigs_gd worktree, cut from 3652da6f (the Lucia merge). It is not merged.
- Commits: 83333319 (WIP 1: his own rig, cape springs, the two weapons, gate tooling), 6ed6192e (b8 installed, weapon fixes, mob_models) and 7e394130 (.import files and extracted textures of his new body and weapons only).
- No clips yet.
- **Gideon is not in the game data.** He has no entry in data/mobs.json, no moves, no weapon slots and no codex entry. The only entry is the mob_models "gideon" model entry: a top-level "tripo" with no top-level "glb", the same as the other unwired Guardians.
- The body is tripo-models/front_Armored_knight_with_a_sun_emblem_Tripo_P2_Game_Ready_a84df4a9.glb. It is NOT _82d08ece, which is the Hand of Heaven form (G2), kept for later.

## Rig (summary; details in rig_a.py JOINTS/FEAT "gideon")
- **Method.** This is Evelyn's method (the same kind of plate knight) at his sizes. Scale 2.262, 77 joints, 56,809 vertices and 62,746 triangles.
- **Caps.** Shoulder raise 140, back 30. Elbow 130, roll 80, wrist 35. Hip forward 45, back 25, out 30. Knee 90. Arm in 30. Head turn 30.
- **Twist and helper bones.** Twist bones are upperarm_tw, forearm_tw and thigh_tw. Helper bones are deltoid, pit, elbow_h and knee_h.
- **Hands.** The CC0 hands are in his gauntlet steel (hand_steel). Each finger has 3 bones, plus a thumb. The gauntlet cuffs are kept whole on the wrist (keep_cuffs, with t_min -0.10 so the pauldron and rerebrace aren't taken as cuffs). There are handslot.l and handslot.r.
- **Cape.** The cape hangs on cloak.l and cloak.r hinges driven by the legs (cloak_drive: back 1.2, forward 0.25, side 0.5).
  - NEW: cape_springs adds spring_cape_l_1..3 and spring_cape_r_1..3, chained under each hinge. Each side's half is cut into 3 bands from z 1.15 to 0.30, with a soft blend at the centre seam.
  - The game's HeroSprings "cape" kind sways them.
- **Tabard and mail skirt.** These are kilt in legs mode: leg share 0.9, shin share 0.5.
- **Armature extras.** joint_caps and cloak_drive.
- **Weight fixes in this round** (the gate numbers are below):
  1. fg heat_min_island 400. The heat proxy was skipping every island, so the whole body got no heat weights at all ("31259 of 31259 vertices unweighted" in the log).
  2. late_arm_islands: arm_islands run again after the hands. A loose vambrace piece was half wrist and half spine, giving x100 at the inner elbow.
  3. ev_arm_clean "upper": the flank under the arm no longer holds the upper arm's share (below z 1.60, faded out from 17 to 20 cm off the upper arm's line). That flank gave x77-88 with the arm raised.
  4. ev_arm_clean pit_t: the armpit helper fades into the upper arm down the arm. Stray pit-held vertices on the back of the arm tore x48.
  5. neck_band hc_min 0.9: the gorget-side vertices are blended too. The x31 at head turn is now x9.

## Gate A numbers (b8, BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 WEAPON_PAGE=1 WEAPON_BOTH=1; cols/, cols/report_b8.json)
| region | worst stretch | where / seen |
|---|---|---|
| upper arm, shoulder (raise / fwd 140, the cap) | x6.8 | shoulder top, front and back views clean; before: x77-88 (flank), x48 (pit) |
| shoulder past the cap (fwd 160) | x7.4 | |
| elbow 130 (cap) / 140 | x8.5 / x10.0 | inside of the couter (0.37, 0.18, 1.45) |
| forearm roll +-80 | x7.7 | couter front |
| spine twist 25 | x7.8 | flank under the arm (0.21, 0.04, 1.40) |
| head turn 45 (past the cap 30) / tilt 15 | x8.9 / x5 | gorget back, not seen on the sheets |
| fingers | x7.0 (thumb curl) | |
| cape springs | x2.6-3.0 | centre hem |
| hip / knee (caps) | x3.3 | |
| gait walk / run | x5 / x9.1 | the cape (run) |
| combined | x7.2 (both up and in, never keyed) | |
- SPRING_DEAD_CHECK ok: 6 spring sheets, 0 dead.

## Weapons (weapon/)
Both weapons were modelled in Blender from concept-art "G weapons.jpeg" (tools/weapon_models/guardian_weapons.py gideon_sword / gideon_shield). Each has a 1024 PBR bake (colour, ORM, normal) from weapon_kit's palette.

- **Dawnbreaker** (gideon_sword.glb, 10,198 tris, 1.30 m), held in the RIGHT hand (handslot.r):
  - a broad fullered steel longsword blade;
  - a gold sun spike and sun half-ring with rays;
  - a straight crossguard with diamond ends and round bosses, and gold rings;
  - a dark leather upper wrap, a linen lower wrap and a faceted gold pommel.
- **Tower shield** (gideon_shield.glb, 13,744 tris, 1.12 m), on the LEFT forearm (handslot.l):
  - front: a white painted face, a riveted steel rim (28 rivets), stepped plates at the top corners and the gold sun in relief;
  - back: wooden planks, two leather bands, a buckled diagonal arm strap, grip plates and a wrapped handle.
- 4 views of each: gideon_sword_4views.jpg and gideon_shield_4views.jpg.
- **mob_models gideon held entries:**
  - sword: rot [0, -50, 0] (the blade's flat faces the game camera), metallic 0.5;
  - shield: rot [0, -60, 0] (faces forward in guard), metallic 0.4, roughness 0.6;
  - metal maps: sword 33% of texels > 0.8 metal, shield 17%. Lesson 10; no global probe.
- **gideon_weapon_ready_game_angles_final.jpg** (WEAPON_PAGE, WEAPON_BOTH):
  - shows rest, then sword-ready idle / walk contact L / walk passing L / walk contact R / run passing L, at the 7 game angles;
  - the shield arm is in guard: WEAPON_UP_L 25, WEAPON_OUT_L 0.45, WEAPON_FORE_L "0.05,-0.98,0.15";
  - the sword is up and ready in every pose at every angle and never tips to the floor;
  - the grip is in the fist and the shield is upright facing forward;
  - sword to skull is 30-41 cm and shield to skull is 47-49 cm.
- The bare rest pose holds the blade forward and down, and the shield diagonal (arms hanging). This is not changed in the rig; see the CLIP RULES.
- gideon_weapon_ready_game_angles_b8_old_thin_blade.jpg is the page before the reviewer fixes: a needle blade, seen edge-on from the front.

## CLIP RULES (for gate B)
1. Every clip (idle, walk, run, dash, hit, roar) keeps the sword forearm raised (upper arm about 15 forward, elbow about 75) and the shield in guard (as on the final weapon page). Keep the shield left of his centre line, so the sword stays in view at yaw 0.
2. Shield arm: elbow no more than 100 while the shield is held. At the elbow cap (130, upper arm forward 20) the shield rim reaches his face: shield to skull 0.4 cm (capsarm_l c05, reviewer flag 1).
3. Arms out or raised past 90 only at attack peaks. At out 110-140 and raise 140 the side view shows the dark inside of his breastplate under the arm (see "Accepted minor").
4. Run: rear knee no more than 60 with the thigh back no more than 25. The cape's leg-driven hinge lifts the trailing half into a flat sheet when the heel kicks up (gait run tiles, reviewer flag 2). Knee 90 / hip back 25 alone push the sabaton through the cape from behind (reviewer flag 3). The two pull against each other (Evelyn Judged needed back 1.5 for knee 90); 1.2 is kept.
5. Never keyed: both arms up and in, elbows 140 hanging, shoulder 160.

## Strut test (strut/)
- strut_gideon.py is Lucia's strut gate with the cape as the part. It checks the silhouette at the game pitch (38 down, ortho) from yaw 0, +-45, +-70 and +-90, with an 8 cm opening; the gate is 0.25 m.
- Loco + weapon poses (loco.json, strut_loco_b8.png): 0 fails; the worst is 0.185 m.
- Every gate pose (all.json): 0 fails; the worst is 0.198 m (cape spring swings).

## Self-review and the independent reviewer (lesson 13)
- **My own checks:**
  - (a) Props to the head stay at 8 cm or more in every in-cap pose except the shield at the elbow cap (clip rule 2). Gait page minimum 11.2 cm.
  - (b) Side holes under raised arms (see below).
  - (c) The springs are live.
  - (d) No faceting on the plate.
  - (e) The weapon read: fixed.
- **Reviewer flags (one subagent, given the sheets and the checklist only), and what I did:**
  1. Shield at the face at the elbow cap: clip rule 2.
  2. Cape kicks out as a flat sheet in run poses: clip rule 4. Not changed: lowering the drive makes flag 3 worse.
  3. Sabaton through the cape at knee 90 / hip back 25 (lo_back): clip rule 4.
  4. Dark holes or wedges in the side view under arms raised past 110: accepted minor, clip rule 3.
  5. Pauldron and rerebrace bunch up at raise 140: accepted minor (cap pose; stretch only x6.8).
  6. **FIXED.** The sword nearly vanished at game zoom from the front. The blade is now the concept's broad longsword (twice the width, near-parallel edges, a wider fuller). Its flat is turned to the camera (rot y -50), and the guard pose leaves the sword side clear. See the final weapon page.
  7. Sword grazes the body at the right elbow cap or at back 30 (body clearance 0.2-0.5 cm, skull 10 cm or more): minor, cap poses.
  8. Lowest cape springs barely move on swing back 30: minor. They move the hem a few cm, and the dead check passes.
  9. Cape hem crease at a one-sided swing (x2.6-3.0): minor.
  10. **FIXED.** A stray knob at the shield's top-left corner: the rim sweep was an open path ending at that corner. It is now a closed loop.
  11. Shield back simpler than the concept, and no scorch or gouges on the face: known differences (MINOR).
- The reviewer's numbers came from report_b8.json. Its stretch figures for spine twist and head turn were not visible on the sheets.

## Accepted minor
- The side view under an arm raised past 110 shows the dark inside of the Tripo breastplate and the pauldron's open end. Front, game and back views are clean.
- At raise 140 the pauldron folds over itself (up_front close-up).
- The cape is hard-edged at the centre hem on one-sided spring swings.

## Godot (ingame/)
- Import: 0 SCRIPT ERROR / Parse Error. The tests guardian_tripo, joint_lock, held_stow, skinning, mob_models and guardian_death_props all pass: ALL TESTS PASSED (193 ok, 0 FAIL, 0 SCRIPT ERROR / Parse Error in the log). These tests don't cover Gideon, because he is not in mobs.json.
- ingame/gideon_godot_pitshots_b8.jpg: the Godot render (tools/pit_shots, --mob=gideon) of the gate's poses, dressed as MobModels dresses him:
  - the sword-ready idle at the game camera and close up from both sides;
  - walk contact L;
  - right arm up 140 / out 110 from the side;
  - fwd 90.
- What it shows:
  - the sword is in the fist and up; the shield is on the left forearm;
  - the steel reads pale grey (metal keys applied);
  - the fills and caps hold: under the raised arm, Godot's double-sided PBR shows the breastplate's side and no see-through hole.
- No in-game guardian_look still: he has no mobs.json entry, so the game cannot spawn him.

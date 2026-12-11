# gideon_hoh (Gideon, fight 2: the Hand of Heaven): gate A, rig b6

This package is on branch tripo-rigs-gideon-hoh in the DoH_rigs_gh worktree, cut from origin/tripo-rigs-gideon (7e394130, fight 1's gate A). It is not merged.
- Commits: 788a1a62 (his own rig b6, the G2 weapons and the halo, mob_models) and e815be4b (the gate measures the halo on its own, halo placement, weapons turned flat to the camera, .import files and extracted textures of his body and weapons only).
- No clips yet. **He is not in the game data**: no data/mobs.json entry, no moves. The only entry is mob_models "gideon_hoh" (a top-level "tripo", like the other unwired Guardians). Fight 1's "gideon" entry, rig and files are untouched.
- Body: tripo-models/front_Armored_knight_with_a_sun_emblem_Tripo_P2_Game_Ready_82d08ece.glb (G2: hooded, gold spike crown kept).

## Rig (summary; details in rig_a.py JOINTS/FEAT "gideon_hoh")
- **Method.** Fight 1's (Evelyn's method), FEAT copied from "gideon": scale 2.262, 77 bones, 64,912 vertices, 73,672 triangles. Twist bones (upperarm_tw, forearm_tw, thigh_tw), helpers (deltoid, pit, elbow_h, knee_h), CC0 hands in his gauntlet steel with handslot.l/r, joint_caps, cloak hinges with cloak_drive, cape_springs spring_cape_l/r_1..3, tabard and mail skirt as kilt in legs mode, ev_arm_clean, neck_band, late_arm_islands, fg heat_min_island 400.
- **His own joints** (read off his x-rays): elbow (0.48, 0.04, 1.46), wrist (0.565, -0.07, 1.165), knuckle, knee 0.58 (his poleyn sits 8 cm lower), top of head 2.28 (under the crown).
- **His own FEAT changes:**
  1. keep_cuffs t_min -0.16. b1: at fight 1's wrist (z 1.24) his vambraces were taken as the old hands and deleted.
  2. rigid_to head: the crown's twisted band and spikes ride the head whole (6 pieces, 658 vertices).
  3. cape_springs side_blend 0.14 (the centre seam blended wider).
  4. NEW rig_a option contact_cut "x_max" 0.43: arm/body contact faces further out than 43 cm are not opened. b3 had square black holes cut in the back of both couters (heat weights half trunk there). rig/couter_backs_b6_bind.jpg is after the fix.
- Tried and dropped: rigid_to / whole_pieces boxes for the strip under the arm (0 pieces matched: the rig mesh's islands are welded across the glb's UV seams); "x_whole" (b7, x37) and box_whole (b9, x54-63). Both options are left in rig_a.py, unused.

## Gate A numbers (b6, BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 WEAPON_PAGE=1 WEAPON_BOTH=1; cols/, cols/report_b6.json)
| region | worst stretch | where / seen |
|---|---|---|
| upper arm raise 140 / up 110 bent (caps) | x16.5 R / x15.0 L | a thin inner-sleeve strip between the upper arm and the flank, under the cloak (-0.38, 0.13, 1.47); see Accepted |
| shoulder past the cap (fwd 160) | x17.2 | same strip |
| forearm roll +-80 | x13.4 L / x11.4 R | the couter's inner wing by his side (0.36, 0.0, 1.32) |
| elbow 140 | x8.2 | couter inside |
| spine / chest twist 25 | x7.1 / x4.8 | cloak edge behind the arm |
| head turn 45 (past the cap 30) / up 25 | x7.0 / x3.4 | cowl front |
| fingers | x7.0 (thumb curl) | |
| cape springs | x2.0-3.2 | centre hem |
| hip / knee (caps) | x5.8 / x4.4 | cloak behind the hip |
| gait walk / run | x8.3 / x13.8 | the cloak (run, rear leg knee 85: past clip rule 4) |
| combined | x16.8 (both up and in, never keyed) | the sleeve strip |
- SPRING_DEAD_CHECK ok: 6 spring sheets, 0 dead.
- Fight 1's rig reached x6.8 at the upper arm; this body's inner sleeve strip did not respond to the same method (see Accepted).

## Weapons and halo (weapon/)
Built in Blender from concept-art "G2 weapons.jpeg" (tools/weapon_models/guardian_weapons.py gideon_hoh_*), each with a 1024 PBR bake (colour, normal, ORM) from weapon_kit's palette. 4 views of each (front, back, side, three-quarter; md5 of all 4 views checked distinct): weapon/*_4views.jpg.
| model | tris | length | in mob_models |
|---|---|---|---|
| lightning hammer (gideon_hoh_hammer.glb): steel head with gold bands and sun stars, back pick, top spike, linen-wrapped haft with cord, faceted gold pommel | 12,104 | 1.25 m (in game 1.19) | handslot.r, rot [0, 75, 0], metallic 0.5 |
| holy great shield (gideon_hoh_shield.glb): white face, gold rim and 26 rivets, gold sun in relief, steel back rim, gold corner caps; back: wood boards, bands, buckled strap, hand loop | 19,248 | 1.16 m (1.09) | handslot.l, rot [0, -60, 0], metallic 0.4, roughness 0.6 |
| holy sword (gideon_hoh_sword.glb): steel blade, langet, gold guard, wrapped grip, disc pommel with suns | 8,176 | 1.30 m | built, not carried (the clips decide); read at rot [0, 75, 0] |
| lightning spear (gideon_hoh_spear.glb): leaf head with gold leaf, cross bar, rings, sleeve, butt spike | 8,120 | 2.0 m | built, not carried; read at rot [0, 75, 0] |
| **halo** (gideon_hoh_halo.glb): a SOLID heavy gold ring, square-edged, an incised line round each face, jagged cracks cut by booleans from both faces. NO glow, NO emission | 13,034 | 0.65 m across (in game 0.50) | bone "head", pos [0, 0.24, -0.3], scale 0.77, metallic 0.5, roughness 0.45 |
- held_sizes SHARE: hammer 0.52, shield 0.48, sword 0.55, spear 0.85, halo 0.22 of his height. prop_gate PROPS has gideon_hoh (the halo is left out of the grip checks).
- **Ready reads at the 7 game angles** (WEAPON_PAGE, WEAPON_BOTH; the shield in guard): weapon/gideon_hoh_hammer_shield_ready_game_angles.jpg, ..._sword_..., ..._spear_... (the sword and spear through the new gate_a env GATE_HELD). Every weapon is up and ready in idle, walk and run, never tipping to the floor; the flat (the hammer's starred face) faces the camera at front, front-left and front-right.
- Clearances on that page: hammer to skull 39-43 cm, shield to skull 31-35 cm, hammer to halo 77-84 cm, halo to body 13.6 cm.

## CLIP RULES (for gate B)
1. Every clip keeps the weapon forearm raised (upper arm about 15 forward, elbow about 75) and the shield in guard, as on the weapon pages. The bare gait page swings the arms with the hammer hanging head down: that is not a clip pose (reviewer flag 6).
2. Shield arm: elbow no more than 100 while the shield is held (at the elbow cap 130 the shield is 2.7 cm off the skull).
3. Arms raised or out past 90 only at attack peaks (the sleeve strip under the arm, x15-16, and the dark inside of the breastplate in side view).
4. Hammer: no overhead pose with the elbow bent past 90 behind the head (up 110 bent: hammer 3.3 cm off the halo; elbow 140: 0.3 cm).
5. Head: tilt back (up) no more than 15 (at up 25 the halo is 4.6 cm off the cloak's collar). Head turn stays within the cap 30.
6. Run: rear knee no more than 60 with the thigh back no more than 25 (fight 1's rule 4: the leg-driven cape lifts into a flat sheet, and the sabaton comes through the cape at knee 90 / hip back 25).
7. Never keyed: both arms up and in, elbows 140 hanging, shoulder 160.

## Strut test (strut/)
strut_gideon.py (fight 1's, the cape as the part) at the game pitch from yaw 0, +-45, +-70, +-90, 8 cm opening, gate 0.25 m:
- every gate pose (all.json): 0 fails, worst 0.207 m (spring_cape_l_1 swing back 30, yaw -45);
- loco + weapon poses (loco.json): 0 fails, worst 0.178 m (run).

## Godot (ingame/)
- Import: 0 SCRIPT ERROR / Parse Error (the first import run crashed in Godot's reimport; the second finished). Godot's rewrites of other characters' .import files were reverted, not committed.
- Tests guardian_tripo, joint_lock, held_stow, skinning, mob_models, guardian_death_props: ALL TESTS PASSED, 0 SCRIPT ERROR. They don't cover him (not in mobs.json).
- ingame/gideon_hoh_godot_pitshots_b6.jpg: tools/pit_shots --mob=gideon_hoh, dressed by MobModels (hammer, shield, halo): fwd 60 at the game camera and close from both sides, up 140 and out 110 from the side, fwd 90. Steel reads pale grey (metal keys), the halo stands behind his head (edge-on from the side, as built), the fills hold under the raised arm (no see-through).

## Self-review and the independent reviewer (lesson 13)
One reviewer subagent was given only the sheets and the checklist (on the first full set, g10). Its flags and what I did:
1. Shield 2.7 cm off the skull at the elbow cap 130: clip rule 2 (fight 1 has the same rule).
2. **FIXED (gate tooling).** "axe-skull 18 cm in every pose" was the halo: gate_a put every held prop that is not on .l into the "axe". The halo now has its own list; the tiles show hand props to the halo and the halo to the body. The real hammer-to-skull minimum is 11.5 cm (elbow cap, upper arm forward 20).
3. Helm and hood shear at head turn +-45: past the cap 30 (rule 5); x7.0.
4. **FIXED.** The halo sank into the hood and cloak at head up 25 (0.2 cm): now smaller (0.50 m) and 30 cm behind the head bone, 13.6 cm off the body at rest, 8.6-10.2 at turn +-45, 4.6 at up 25 (rule 5).
5. **FIXED.** Sword and spear edge-on at the front and front-right: turned rot y 75 (swept 45 / 75 / -75 / -105 at the front, fr45 and fr20 views); the hammer turned the same way so its starred face reads at the front.
6. Hammer hanging head down on the gait page: rule 1 (the gait page is not a weapon pose).
7. Hammer haft over the crown at twist + reach / across 30: measured, hammer to skull 86 / 49 cm and to the halo 115 / 100 cm: in front of him, not through him. Up 110 bent brings the hammer within 3.3 cm of the halo: rule 4.
8. Strand under the raised right arm and dark smear in up_side at raise / out 140: the inner sleeve strip (x16.5). Rule 3; see Accepted.
9. Cape shard / greave showing at spring swing back 30 (lo_back close-up): minor; strut 0.207 m < 0.25.
10. Legs through the cape at hip back 25 / knee 90: rule 6.
11. Cape flat plank in run (knee 85): rule 6.
12. Pale sliver at the left hip at arm out 140 / across 30: minor, cap poses.
13. Couter wedge and sliver at bind (close-up only): minor (the b3 square holes are fixed).
14-15. Run hammer over the face (in front, not a clip); shield back at rest/walk (rest is not a clip pose): minor.
16. Hammer head plain grey, no lightning motif on the hammer or spear: known difference; the lightning is left to the VFX.
17. Past-cap numbers: informational.
- My own checklist: (a) hand props to skull >= 11.5 cm within caps (shield excepted at the elbow cap: rule 2), hand props to halo >= 14.7 cm within caps except up 110 bent (3.3 cm, rule 4), halo to body >= 13.6 cm in arm and leg poses; (b) see Accepted; (c) springs live, 0 dead; (d) no faceting on the plate at the game camera; (e) fixed (5).

## Accepted minor
- The inner sleeve strip between the upper arm and the flank (an 82-vertex glb island, upper arm 0.51 / chest / spine) is drawn out at raise past 110 (x15-16). It is under the cloak and behind the arm; with the arm raised it shows as a thin dark line in up_back and up_front close-ups.
- The side view under an arm raised past 110 shows the dark inside of the breastplate (as fight 1).
- The couter's inner wing at forearm roll +-80 (x11-13).
- Small dark notch at the back of each couter (close-up only).

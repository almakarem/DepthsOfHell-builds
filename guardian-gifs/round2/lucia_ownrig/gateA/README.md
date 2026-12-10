# lucia (Lucia the Fallen Star): gate A, rig b15

Branch tripo-rigs-lucia (DoH_rigs_lu, from tripo-rigs-aria 8d3afbe). Rig commits 1934194, a410e0a (WIP 1-2), e2b5a37 (palm plate), 4ad174f (gate_a DUMP_CO for the strut gate), 7588916 (install: b15 glb + mob_models). Not merged. No clips yet: the game still plays her old template clips, retargeted (they cross her arms; see "Weapon" below).

## Rig (summary; details in rig_a.py FEAT/JOINTS "lucia")
- Tripo M9, scale 2.262. Caps: shoulder raise 140, back 30, elbow 130, roll 80, wrist 35, hip fwd 35, back 25, out 30, knee 60 (her ankle-length robe), arm in 30, head turn 30.
- CC0 hands in her pale vambrace steel (hand_steel), gauntlet cuffs kept whole on the wrist, tasset plates by her hips kept.
- Wings: wing.l/.r (the game's flap bones) + wing_hand.l/.r, fan_near root fade, loose feathers take the nearest wing vertex's weights.
- Hair: one island, hair_off_arms + springs_hair_only. Halo rigid on the head. Arm plates carry no trunk weight; rerebrace lames rigid on the upper arm; armpit cut + backing.
- Robe: kilt legs mode, leg share 0.95, shin share 0.30. Sabaton soles on the legs (foot_strays). Cuff flare under each palm dropped.
- NEW in b15: drop_late removes the old hand's inner scrap under each palm (15-20 vertices wholly on the forearm). It stood under the right palm as a flat plate in the sword-ready pose (weapon/lucia_palm_plate_b14_vs_b15.jpg).

## Gate A numbers (b15, BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1; cols/)
| region | worst stretch | where / seen |
|---|---|---|
| hips | x1.0 | |
| spine / chest | x5.7 / x6.8 (twist -25 / bend fwd 25) | hair strands at mid back (-0.18, 0.22, 1.29) |
| head | x11.8 (nod 25) | the same hair strands |
| hair springs | x13.7 (swing fwd 30) | the same hair strands; clean at every view on the sheets |
| left shoulder / upper arm | x15.2 (up 140), x15.7 (fwd 160, past cap) | left armpit (0.23, 0.04, 1.51); front, game and back views clean |
| right upper arm | x7.7 (up 140) | right armpit |
| forearm roll +-80 | x15.0 / x14.5 | couter front (0.39, -0.06, 1.42); clean at every view of the sheets |
| elbow 130-140 | x6.2 | |
| fingers | x7.0 (thumb curl) | |
| wings | x4.8 (wing_hand fold 40) | wing root |
| hip / knee | x5.8 hip fwd 35, x4.3 knee 60 (caps) | robe back at the calf |
| gait | x7.4 walk; x9.8 run thigh 45 (past cap 35) | robe |
| combined | x15.8 (both up and in, never keyed) | left armpit |
- These match g8 (b8) and g14 (b14): the palm-plate fix changed nothing else.

## Weapon (weapon/)
- WEAPON_PAGE=1: rest + sword-ready idle / walk contact L / walk passing L / walk contact R / run passing L (upper arm 15 fwd, elbow 75) at the 7 game angles (front, fl/fr 45, fl/fr 20, both sides). Full figure and close-ups (WEAPON_FOCUS=head:hand.r).
- In every sword-ready pose the blade is up and ready at every angle; never tips to the floor. Grip inside the fist (pos [0.025, 0, 0]).
- The bare rest pose holds the blade about 25 deg forward and down (arm hanging). Not changed in the rig: CLIP RULE, every clip (idle, walk, run, dash, hit, roar) keeps the sword forearm raised (elbow about 75, upper arm about 15 forward) as on this page. The gait page swings the arm as a bare walk does and shows the tip low: that is the bare test swing, not a clip.
- ingame/lucia_godot_sword_ready_pitshots.jpg: Godot (tools/pit_shots) with the gate's sword-ready poses: sword up, grip in the fist, pale steel.

## Edge-on check (weapon/, cols/97_zz_gait_*)
- Robe openings, the front strip, wing feathers and fingers seen at the 7 game angles in rest, walk, run and sword-ready: nothing reads as a blade or a pole. The front strip's gold trim reads as trim; the robe slit stays with the robe.

## Strut test (strut/)
- strut_lucia.py (after Aria's strut_gate.py thin mode, for feathered wings, hair and robe): her silhouette at the game pitch (38 down, ortho) from yaw 0, +-45, +-70, +-90; what an opening with a 5 cm disc removes is the thin stuff; every thin run of a part is measured by how far it reaches off her mass. Gate 0.25 m.
- Rest, walk, run (within caps) and the five sword-ready poses: 0 fails. Worst: wing 0.130 m, robe 0.219 m, hair 0.124 m (strut_loco_b15.png). With an 8 cm disc (single long primary feathers count as thin) the wing reaches 0.27 m (rest alone 0.24: her design's long primaries).
- Every gate A pose (strut_all_b15.png): fails only at cap extremes: wing_hand fold 40 (0.25-0.35), wing_hand curl 30 (0.38-0.48 edge-on at yaw +-70/90), trunk bend fwd 25 or twist 25 (0.25-0.42 at yaw +-90, the wing seen edge-on), run past the hip cap (robe 0.27).
- CLIP RULES for the wings: wing_hand fold <= 20 and curl <= 15; when the trunk leans forward more than 10 deg, tilt the wings down with it (wing.l/.r x -20 brought bend fwd 25 to 0.11 m).

## Sword metal (ingame/lucia_sword_metal_before_after_zoom8.jpg)
- lucia_sword.glb: ORM map, 40% of texels > 0.8 metal, roughness mean 0.33. mob_models lucia_sword "metallic": 0.5 (roughness map kept), as Evelyn's sword. No global change, no reflection probe.
- In game at zoom 8 (floor 7 room) the blade went from black to the grey of her armour. That room lights her lilac-blue (her texture is beige; Godot pit shots show her pale).

## Accepted minor
- Armpit backing: at full raise the crease faces stay on the chest as a grey steel dome; from her side (up_side, medium close-up) it shows as a darker plate with Tripo's black paint cracks. Front, game and back views clean.
- Hair strands at mid back stretch on spine/head/hair-spring poses (x12-14): thin locks, not seen at the game camera.
- Forearm roll +-80 at the couter front: not visible on the sheets.
- Robe side: Tripo's baked dark patch where the old hand hung (texture).
- Run past the hip cap (thigh 45): the robe opens at the calf.

## Tests
- Godot import, then guardian_tripo, joint_lock, held_stow, skinning, mob_models, second_circle_guardians, second_circle_movesets, guardian_death_props (--retries 0): ALL TESTS PASSED (270 checks), 0 SCRIPT ERROR / Parse Error in the log.
- The game loads her with no SCRIPT ERROR (guardian_look, floor 7, zoom 8: ingame/lucia_ingame_zoom8_after.jpg).
- mob_models lucia tripo scale 2.5082 -> 1.1088 (in-game height unchanged), sword scale 0.2627 -> 0.5942, pos [0.025, 0, 0], metallic 0.5.

## Files
- cols/: every gate sheet, one jpg per pose column (z12, z8, upper body front/game/side/back, lower body front/game/side/back).
- weapon/: lucia_weapon_full_b15.jpg, lucia_weapon_closeup_b15.jpg, lucia_palm_plate_b14_vs_b15.jpg.
- strut/: strut_loco_b15.png, strut_all_b15.png, the numbers (s15_*.txt) and the scripts.
- ingame/: sword metal before/after, the in-game still, the Godot sword-ready pit shots.

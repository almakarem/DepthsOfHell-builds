# abbess (the Drowned Abbess): gate A, rig b8

Branch tripo-rigs-abbess (DoH_rigs_abbess, from e2b5a37). Rig commits 170f7fe (WIP), a49c1ca (b7 rig + gate_a WEAPON_BOTH / DUMP_CO), 0622e8d (install: b8 glb, mob_models, drop_late). Not merged. No clips yet: the game still plays her old template clips (see "Clip rules").

## Rig (details in rig_a.py JOINTS/FEAT "abbess")
- Tripo M12, scale 2.262 (2.35 rig units tall). Ravus's coat method, adapted.
- Caps: shoulder raise 140, back 30, across 0, arm in 30, elbow 130, forearm roll 80, wrist 35, hip fwd 35, back 25, out 30, knee 60 (the long habit), head turn 30.
- Hands: CC0 hands under the bell sleeves (cc0_cuff; cuff_hand_max 2500, Tripo's hand pieces were 815 vertices after subdivision).
- Bone heat on a 5 mm voxel proxy with twig shells dropped (heat_min_island 400): without it heat failed on every bone.
- Habit: robe "legs" mode (leg share 0.95, shin 0.30), habit re-meshed (L 0.025) and kilt geo smoothing, so the black habit no longer cuts through the scapular at hip back 25 / twist 25.
- Bell sleeves: sleeve_pure with x_abs 0.19 / r_min 0.245 / reach 2.6: the sleeve back by the belt was on the spine and pulled a sheet from arm to hip.
- Veil: veil_ride, the veil island from head (above z 2.02) to chest (below 1.86), smoothed along its own edges; it shears smoothly at head turn and trunk twist.
- Wimple and face on the head; the cross (106 vertices) rigid on the chest, rides whole.
- Cuff twigs (85 and 182 vertices) rigid on the right forearm; two 6-vertex flecks by the cuffs removed (drop_late): they floated 7 cm off in the ready poses.
- Held: crozier on handslot.r (scale 1.0267), bell on handslot.l (scale 0.7408, pos [0, 0.015, 0] so the handle loop sits in the fist).

## Gate A numbers (b8: BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 WEAPON_PAGE=1 WEAPON_BOTH=1; cols/, every bone incl. feet and toes)
| region | worst stretch | where / seen |
|---|---|---|
| hips / spine / chest | x1.0 / x1.8 / x2.0 | clean |
| head | x4.2 (turn 45) | veil side by the cheek; smooth on the sheets |
| upper arm / shoulder | x12.3-12.9 (up 140, up 110 bent, fwd 160 past cap) | inside the bell sleeve at the armpit (+-0.241, 0.036, 1.503); front, game, side and back views clean |
| elbow / forearm roll | x5.0 (elbow 90), x5.2 (roll 80) | inner sleeve; not visible |
| wrist / hand | x1.7 | clean |
| fingers | x7.0 (ring curl) | knuckle; fist reads well |
| hip / knee (caps) | x3.6 hip fwd 45, x3.0 hip fwd 35, x2.2 knee 60 | habit hem; no tearing, no legs through cloth |
| foot / toes | x1.8 / x1.4 | clean |
| gait | x3.3 walk; x5.5 run thigh 45 (past cap 35) | armpit inside sleeve (arm swing) |
| combined | x13.0 both up and in (never keyed) | armpit inside sleeve |

## Weapon (weapon/, ingame/abbess_godot_ready_pitshots_b8.jpg)
- WEAPON_PAGE with WEAPON_BOTH=1 (new gate_a option, default off: the bell arm is posed too, upper arm 20 fwd, elbow 70, out 0.35): rest + idle / walk contact L / walk passing L / walk contact R / run passing L at the 7 game angles (front, fl/fr 45, fl/fr 20, both sides). Full figure and close-ups of each hand.
- Crozier: upright, crook up, in every ready pose at every angle; never tips to the floor. Fingers wrap the shaft; no float, no shaft through the forearm.
- Bell: handle loop inside the left fist, bell mouth down below the hand, clear of the body at every angle (from the sides it overlaps the crozier shaft in projection only).
- Godot (tools/pit_shots, the gate's ready poses, b8 + metal): the same, gilded crozier upright, bell in the fist.
- The bare rest (A-pose) holds the crozier level forward: that is the bind pose, never shown.

## Clip rules (for gate B)
- The game's old template idle holds the crozier upside down (ferrule up, crook by the hem; ingame/abbess_ingame_zoom8_after.jpg). Her own clips must keep the crozier forearm raised (elbow about 75, upper arm about 15 forward) as on the weapon page, and the bell arm at upper arm 20 / elbow 70.
- Keep the arms inside the caps (raise 140, across 0): the armpit stretch inside the sleeve grows past them.
- Run thigh <= 35 (hip cap).

## Edge-on check (weapon/, cols/97_zz_gait_*, cols/94_zz_weapon_*)
- Veil, habit edges, scapular strip and fingers at the 7 game angles in rest, walk, run and the ready poses: nothing reads as a blade or a pole. The veil keeps its hood volume from both sides; the scapular stays on the habit.

## Strut test (strut/)
- strut_abb.py (Lucia's strut_lucia.py with parts veil / scapular / habit; strut_parts_abb.py classifies them): her silhouette at the game pitch (38 down, ortho) from yaw 0, +-45, +-70, +-90, 8 cm opening, gate 0.25 m.
- All 173 gate-A poses (gate_a DUMP_CO): 0 fails. Worst: habit 0.120 m (run thigh 45, the twig tatters), veil 0.081 m (arm back 30), scapular 0.025 m (strut_b8.png, s8.txt).

## Prop metal (ingame/abbess_prop_metal_before_after_zoom8.jpg)
- Per prop in mob_models (MobModels._tune_metal), not global, no reflection probe:
  - abbess_crozier: metallic 0.55, roughness 0.35, albedo 1.6
  - abbess_bell: metallic 0.5, roughness 0.4, albedo 1.6
- In game at zoom 8 (floor 7 room) the crozier went from black to gilded; the bell reads bronze-gold in the pit shots (in the room shot the template idle hides it behind her).

## Accepted minor
- Pale spots on the sleeve fronts: Tripo holes in the sleeve; the sleeve lining shows through. Small at the game camera.
- Twig tatters on the habit lift up to 2 cm in the walk.
- Armpit stretch inside the bell sleeve at full raise (numbers above): hidden by the sleeve at every view.

## Tests
- Godot import, then guardian_tripo, joint_lock, held_stow, skinning, mob_models, second_circle_guardians, second_circle_movesets, guardian_death_props, plus her circle's third_circle_mobs, third_circle_guardians, third_circle_movesets (--retries 0): ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error.
- guardian_look floor 7 zoom 8 with b8: no SCRIPT ERROR (ingame/abbess_ingame_zoom8_after.jpg).
- mob_models abbess tripo scale 2.1184 -> 0.9365 (in-game height unchanged), crozier 0.4539 -> 1.0267, bell 0.3275 -> 0.7408.

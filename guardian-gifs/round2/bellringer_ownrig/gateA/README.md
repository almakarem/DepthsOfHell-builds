# bell_ringer (the Bell Ringer): gate A, rig b15

Branch tripo-rigs-bellringer (DoH_rigs_bellringer, from 4ad174f). Rig + install commit: 90b3317 (rig_a/gate_a/prop_gate edits, mob_models, rig b15 glb). Not merged. Gate A only: no clips yet (the game still plays his old template clips).

## Rig (summary; details in rig_a.py JOINTS/FEAT "bell_ringer")
- Tripo M15 on Rig_Large, FEAT scale 0.7411 (2.35 rig units tall). Caps: shoulder raise 140, back 30, elbow 130, roll 80, wrist 35, hip fwd 45, back 25, out 30, knee 90, arm in 30, arm across 0, head turn 30.
- Joints measured on the mesh: shoulder (0.426, 0.027, 1.738) inside the deltoid, elbow (0.576, 0.044, 1.392), wrist (0.69, -0.085, 1.065); hunched spine (hips 1.109, spine 1.312, chest 1.525), neck (0, -0.195, 1.827) far forward of the hump, head top (0, -0.426, 2.306).
- Hump: rides chest/spine (no bone of its own), no stretch or collapse on the spine/chest sheets (worst x3.9).
- Hood: the face opening rides the head (rigid_to box, z >= 1.72 in front of the neck). NEW hood_back: behind the neck the head's share fades to 35% (rest to the chest), then distance smoothing over the cowl. Before, the cowl's back was head 1.0 above z 1.94 and chest 1.0 below 1.78: at turn 45 the whole cowl wrung over the hump (x7.3). Now x5.2 and the back reads as cloth.
- Rope-wrapped forearms: NEW bell_ropes (rig_a): the fit's rope/robe springs dropped; the wrist ropes' hanging tails are chains spring_chain_ra/rb/la/lb_1..3 on forearm_tw, the belt tassels spring_belt_1..3_1..2 on hips (helpers_drive hangs them clear of arms and legs); frayed rope ends absorbed. Wraps stay on the forearm through roll +-80 (x8.3 / x6.7).
- Hands: CC0 bare hands (cc0_bare + wrist_join), all old-finger shards cut (hand_cut_all 1.4) with the ropes protected (rope_keep), skin from his forearm texels (warm_pale skin rule, hand_cols_near_patch: no mottle), hand_thick 1.25.
- Shoulders (the main fix): his short ragged sleeve and mantle fanned into dark shards under every raise (x43-75 at fwd 60-140). NEW arm_islands (his loose arm pieces carry only the arm's bones), sleeves 0.20, mantle on both shoulders with his own reach (mantle_cfg), and distance smoothing (geo_smooth_box) over both shoulder zones: up 140 now x10-12, fwd 90 x9.
- Rags/robe: kilt legs mode (leg share 0.95, shin 0.30): the trouser rags follow each leg, nothing through the legs on the leg and gait sheets.

## Gate A numbers (b15, BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1; cols/)
| region | b6 (first) | b15 | where / seen |
|---|---|---|---|
| hips | x2.9 | x2.9 | |
| spine / chest | x3.6 / x18 | x3.8 / x3.9 | |
| head (turn 45, past cap 30) | x14 | x5.2 | cowl back over the hump, reads as cloth |
| shoulder lift 25 | x13.9 | x2.5 | |
| upper arm up 140 | x75 | x11.9 (l) / x10.1 (r) | armpit back (0.27, 0.38, 1.63); front, game and back views clean |
| forearm roll +-80 | x13 | x8.3 | under the rope wraps; clean on the sheets |
| hand / wrist side 30 | x10.5 | x10.5 (l), x2.1 (r) | a few tiny edges at the left wrist join; clean at every view |
| fingers (thumb curl) | x7.3 | x7.3 | |
| rope chains / belt tassels | x1.0 / x1.5 | x1.0 / x1.5 | |
| legs (hip fwd 45, knee 100) | x4.4 | x4.4 | |
| gait (walk / run) | x34 | x6.4 | |
| combined (both up and in, never keyed) | x76 | x10.1 | |

## Weapon (weapon/)
- The concept: he carries the great bronze bell hanging from his right fist by its crown loop. mob_models held bell on handslot.r: pos [0, 0, 0] (the crown loop in the fist), rot [0, 0, 73] (the bell's up along the forearm, hanging straight down with a slight forward tip, out from the leg), scale 0.5787.
- WEAPON_PAGE=1 (WEAPON_UP 15, WEAPON_EL 25: the bell arm carried, forearm near vertical) at the 7 game angles (front, fl/fr 45, fl/fr 20, both sides) in rest, idle, walk contact L/R, walk passing, run passing: the bell hangs from the fist at shin height, mouth clear of the floor, clear of the thigh and the robe in every pose and angle, the fist closed on the crown (no floating grip).
- CLIP RULE: the bell arm stays carried (forearm near vertical) in idle and locomotion. The gait page swings the bare arm forward in run and the rigid bell swings out to horizontal with it: that is the bare test swing, not a clip.

## Edge-on check (cols/97_zz_gait_full.jpg, weapon/)
- Hood rim, cowl edges, sleeve and hem rags, rope tails and fingers at the 7 game angles in rest, walk, run and carried-bell poses: nothing reads as a blade or a pole. The dark sleeve shards that did (b6-b9, side views of every raise) are gone.

## Strut test (strut/)
- strut_bell.py / strut_bparts.py / strut_bsheet.py (Lucia's strut gate, parts: rope = spring_chain/spring_belt tails, robe = cloth below the belt on hips/legs, rags = everything above the belt). Game pitch 38 deg, ortho, yaw 0, +-45, +-70, +-90; 8 cm opening; gate 0.25 m. 34 poses (rest, gait, carried-bell, leg sheets, rope and belt swings).
- rags: max 0.067 m, 0 fails. robe: max 0.18 m at yaw 0/-45/-70/-90; at yaw +45..+90 with the left thigh forward 30-45 a 2.5 cm fringe tip near the left foot measures 0.30-0.35 m off his mass (a speck, not a strut). rope: walk and rest 0 fails; in run poses (and belt sway fwd 45) the left wrist rope tail hanging below the swung arm measures 0.26-0.45 m. It hangs down under the hand as in the concept, not a pole; cutting it would change his look. Left for the manager.

## Bell metal (ingame/)
- bell_ringer_bell.glb ORM map: 21% of its texels > 0.8 metallic (mean metallic 0.32, roughness 0.64, albedo luminance 0.26). Not one of the heavy props (abbess_crozier 59%, ravus_sabre 51%).
- mob_models bell_ringer bell "metallic": 0.4 (the Judged shield's value; roughness map kept): it caps the few full-metal texels. No global change, no reflection probe.
- In game at zoom 8 (guardian_look, floor 7): before and after both show the bell as blue-green bronze patina, not black (ingame/bellringer_bell_metal_before_after_zoom8.jpg; the room lights everything violet). Godot pit shots with the gate's carried-bell poses (ingame/bellringer_godot_bell_carried_pitshots.jpg): the green bronze in the fist, hanging as on the weapon page.
- In the floor-7 still the bell stands up behind his right shoulder and his arms are hidden: the game still plays his OLD template clips (idle swings the arms back). The pit shots show the hold itself is right; the clip pass must keep the bell arm carried (see the weapon CLIP RULE).

## Accepted minor
- Pale sheen on the inner trouser faces under the back hem in the gate's light (flat texture shows dark cloth), and a small hole in the source mesh between the legs (Tripo, in the raw model).
- Upper-arm raise past 110: a few torn sleeve flaps still lift off the arm in the side view at close range; clean at the game camera.
- Left wrist join edges (hand side 30, x10.5): not visible on the sheets.

## Tests
- Godot import (0 SCRIPT ERROR / Parse Error), then guardian_tripo, joint_lock, held_stow, skinning, mob_models, guardian_death_props, third_circle_guardians, third_circle_movesets, third_circle_mobs (--retries 0): ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error in the log.
- The game loads him with no SCRIPT ERROR (guardian_look, floor 7, zoom 8: ingame/bellringer_ingame_zoom8_after.jpg).
- mob_models bell_ringer tripo scale 0.7163 -> 0.9665 (in-game height unchanged, 2.27 m), bell scale 0.7808 -> 0.5787, rot [0, 0, 73], metallic 0.4.

# gorger (the Gorger, Guardian miniboss): gate A, own rig b6

Branch tripo-rigs-gorger (DoH_rigs_gorger, from e2b5a37). Rig commits 9c966a7 (WIP), 3ea9591 (install: b6 glb, mob_models cleaver metal, rig_a hand size, gate_a MESH_DUMP). Not merged. No clips yet: the game still plays his old template clips, retargeted.

## Rig (summary; details in rig_a.py FEAT/JOINTS "gorger")
- Tripo M13, scale 1.0 (height 2.819 m, the same as the old glb, so mob scale stays 0.8337). Rig_Large, 81 joints, 8 weights.
- Caps: shoulder raise 140, back 30, elbow 130, roll 80, wrist 35, hip fwd 45, back 25, out 30, knee 90, arm in 30, arm across 0, head turn 30.
- Pivots measured on his mesh: shoulder (0.45, 0.10, 2.07) inside the deltoid, hips 1.35, knee 0.72, ankle 0.14.
- Hands: CC0 hands (cc0_cuff) under his forearm wraps, scaled to his size: hand_scale 1.25, thickness 1.25/1.0/1.35 (the measured size came out a slim human hand on his huge forearm). Fist grips in both hands (handslot.r cleaver, handslot.l meat).
- Belly and bib: heat weights on a 6 mm voxel proxy (5 mm failed heat). The belly stays on hips/spine/chest; it holds its round shape in bend, twist and side poses, with no cave-in and no pull on the arms or thighs.
- Robe: kilt legs mode (hinge 1.42, leg share 0.95, shin share 0.55). The sleeveless armholes use coat_armhole (the trunk field around each arm). The new fore_core option keeps the forearm skin out of the trunk field, which took away black bars on the forearms.
- Rigid parts: the cutlery crown and head box ride the head whole. The pot, ladle and belt island stay on the hips. The torn wrap strip on the left forearm rides forearm_tw: it had been 62% on the hips and stretched x60.

## Gate A numbers (b6, BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 WEAPON_PAGE=1; cols/, report_b6.json)
| region | worst stretch | where / seen |
|---|---|---|
| hips / spine / chest | x1.0 / x1.8 / x3.7 (twist 25) | robe back at the chest; belly holds |
| head | x12-14 at nod/up 25; x26 at turn 45 (past cap 30) | a sliver at the jaw/hood join (0.14, -0.02, 2.39); clean on the z8 and up views |
| shoulder up 140 | x4.7-4.8 | robe back near the armpit (+-0.29, 0.31, 1.53) |
| elbow 90-130 | x2.1 | |
| wrist 35 | x2.2 | |
| fingers fist / thumb curl | x7.0 / x7.3 | thumb base; looks right |
| hip fwd 45 / knee | x2.9 / x2.1 | robe hem |
| gait | x2.8 walk, x4.3 run (thigh 45) | robe front at the shin |
| combined | x4.1 twist + reach, x3.4 both overhead | robe sides |

## Weapon (weapon/)
- WEAPON_PAGE=1 at the 7 game angles: rest, plus the ready idle, walk contact L, walk passing L, walk contact R and run passing L poses. Full figure, a right-hand close-up, and upper and lower body close-ups.
- In every ready pose the cleaver is up and ready at every angle and never tips to the floor. The grip sits in the fist; no blade goes through the forearm.
- The meat is held by its bone in the left fist and never goes through the body.
- In the bare rest A-pose the cleaver points forward and down. CLIP RULE: every clip keeps the cleaver forearm raised, as on the ready poses.
- CLIP NOTE: when the left arm swings far back, the meat passes close to the hanging pot.

## Edge-on check (weapon/gorger_edgeon_*.jpg, weapon pages, gait page)
- Checked at the 7 game angles in rest, walk, run and ready: the bib, rag edges, cutlery spikes and fingers.
- Nothing reads as a blade or a pole. The crown's forks and spoons stay short spikes on the band. The bib reads as cloth from the side.

## Strut test (strut/)
- strut_g.py (Lucia's strut_lucia.py with his parts): bib, crown and robe (classes in strut_parts_g.py).
- Run on 88 poses: every gate A pose, the gait page and the weapon page. Yaw 0, +-45, +-70, +-90; gate 0.25 m.
- 0 fails. Worst: crown 0.138 m (head up 25), robe 0.111 m (arm fwd 60 at yaw +90), bib 0.075 m (chest twist -25 at yaw +90).

## Cleaver metal (ingame/gorger_cleaver_metal_before_after_zoom8.jpg)
- gorger_cleaver.glb: 38% of texels > 0.8 metal, metal mean 0.45, roughness mean 0.44; it read black in game.
- mob_models gorger_cleaver: "metallic": 0.45, "roughness": 0.55, which is grimy steel.
- The meat has no metal. The body material (crown included) has metallicFactor 0, so the crown needs no key.

## Accepted minor (game camera bar)
- Both arms raised past about 110 together (both overhead / both out 90): the sleeveless robe's sides lift into wide panels toward the arms (weapon/gorger_both_arms_raised_b6.jpg). At z8 it reads as a wide silhouette. CLIP RULE: never raise both arms past 110 at once. A one-arm overhead chop is fine.
- Hip fwd 45: pale jagged slivers at the front robe hem, barely seen at z8.
- In run poses the robe rides up at the shin.
- Elbow 140 with roll +80 puts the meat against the belly. CLIP RULE: keep the meat arm out from the belly.
- Head jaw/hood sliver on nod and turn: not seen at the game camera.

## Tests
- Godot import, then guardian_tripo, joint_lock, held_stow, skinning, mob_models, guardian_death_props, third_circle_guardians, third_circle_movesets (--retries 0, one at a time on a lock slot): ALL TESTS PASSED (276 checks), 0 SCRIPT ERROR / Parse Error in the logs.
- The game loads him with no SCRIPT ERROR: guardian_look, floor 7, zoom 8 (ingame/gorger_ingame_zoom8_b6.jpg, plus held old-clip poses in the idle still and the metal before/after).
- mob_models: gorger tripo scale 0.8337 (unchanged), cleaver scale 0.9225, meat 1.1407, rot 0; cleaver metallic 0.45, roughness 0.55.

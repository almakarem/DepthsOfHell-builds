# bell_ringer (the Bell Ringer): gate A, rig b16

Branch tripo-rigs-bellringer (DoH_rigs_bellringer, from 4ad174f). b15: 90b3317. b16: 4c41a48 (live wrist-rope sheets + SPRING_DEAD_CHECK) and de74573 (rig_a b16 passes, bell_gate_b.py, rig b16 glb installed). Not merged. Gate A only: no clips yet (the game still plays his old template clips).

## b16 (the reviewer's b16 list on b15)
1. Dead wrist ropes (HIGH): fixed in 4c41a48. helpers_drive.chain reset and re-hung every spring_chain_ link each pose, wiping the gate's turn; gate_a now swings the links after the hang (CHAIN_POST, on for bell_ringer). New SPRING_DEAD_CHECK (default on): a spring sheet whose posed column equals rest fails and is named. b16: "SPRING_DEAD_CHECK ok: 18 spring sheets, 0 dead"; the rope tails swing link by link (stretch x1.1-2.2).
2. Rope strut: the wrist-rope tail hangs down as rope (strut/strut_b16.*): the live spring_chain_ra_1 swings now register 0.28-0.29 m (the b15 sheet had them dead); gait/run numbers unchanged from b15 (max 0.445 m run, right leg fwd 45). Accepted per the reviewer (moves like rope, not a rod).
3a. Armpit hole at out 120-140: two causes. (i) The robe's side panel under the arm carried a patchy 0.05-0.85 arm share from the heat: NEW pit_side smooths it by distance among its own cloth (r 0.09, 14 passes; the arm's skin not mixed in). (ii) The "pale block / dark gap" was the side view looking THROUGH his hollow trunk to the inside (backface) of the far shoulder (ray-cast: hits at x -0.53 from the left side). NEW gusset (Evelyn judged's armpit_gusset with an ellipse footprint): a shallow bowl in his robe's own brown (atlas px 512,1392-632,1512) inside each armhole at |x| 0.29-0.335, z 1.46-1.94, rigid on the chest. b15 vs b16: cmp/armpit_up_side_b15_top_b16_bottom.jpg, cmp/92_shoulderz_l_c07, 95_capsarm_l_c02, 97_capsarm_r_c02. Godot still: ingame/bellringer_godot_armpit_b16.jpg (pit shots, out 120 / fwd 90 / fwd 140 from the side, out 120 close game view): the side under the arm reads as cloth, no hole.
3b. Right sleeve flat on the torso side from fwd 60: NEW sleeve_hem (the sleeve rims by his side take the weights of the nearest wholly-arm vertex, then smoothed) plus pit_side. The side now folds as cloth instead of crumpled pale shards (cmp/16_upperarm_r c01/c04/c06/c08, 97_capsarm_r_c04, 92_shoulderz_r c01/c02). Small glossy streaks remain at fwd 140 / out 140 up_side (accepted minor, see the self-review).
3c. Hem holes near the right shin: a torn "eye" in the hem's front between his shins (x 0, z 0.37, 3 x 7 cm, its lips closed by two fringe teeth, so no boundary loop to fill) showed the background once the shin moved. NEW hem_patch: a backing patch of the panel's own texel 4 mm behind it, one blended weight set (per-vertex nearest weights drew it out between the legs: x25-43 in a first try, fixed). cmp/36_upperleg_r c04/c05, 32_upperleg_l_c04: closed.
4. Gate B clip rules: below (Gate B clip rules), with tools/character_fit/bell_gate_b.py.

## Self-review (lessons section 13; one independent reviewer on the b16 sheets, checklist a-e)
| flag | verified | action |
|---|---|---|
| (a) bell at the skull/hood 0.2 cm in 97_capsarm_r_c05 "elbow 130, upper arm fwd 20, roll -120" | real; a gate A cap sweep of the bell arm (bell unchanged since b15, same numbers) | gate B rule: the bell arm never takes elbow > 110 with the forearm rolled, bell_gate_b.py fails any frame < 8 cm |
| (a) 6.6 cm at "across 30" (16_upperarm_r_c08, 97_capsarm_r_c04) | real; cap sweep, bell in front of the face | gate B rule: the bell arm never goes across; per-frame check |
| (a) 4.6 cm at elbow 140 (17_lowerarm_r_c02, 99_zz_combined_c05) | past the elbow cap 130 / never keyed | none (out of caps) |
| (a) bell against the leg at "back 30" (axe-body 0.2 cm), 3.9 cm at "twist in 40" | real, cap sweeps | gate B rule: bell arm back <= 15 while carried (weapon page carry: 55.8-60.4 cm to the skull, clear of the leg) |
| (b/d) right out 110-140 up_side: pale-grey streaks and small dark wedges below the armpit | partly: the b15 ragged hole is closed (gusset + pit_side), glossy streak highlights of the folded panel remain at the side close-up; Godot pit shots clean | accepted minor (studio light on folds; out 140 is the cap) |
| (b/d) left out 110-140 up_side: a small pale crescent at the armpit seam | real: the inside (backface) of the left sleeve, smaller than b15's pale block; also at head turn 45 (past the cap 30) in b15 already | accepted minor |
| (d) both out 90 (99_zz_combined_c04): pale streaks on both shoulder caps | sheen on the shoulder folds in the gate light; single-arm out 90 clean | accepted minor (both arms out 90 together is a combined page pose) |
| strut: rope 0.445 m, robe 0.351 m | same as b15 (+ the now-live rope swings) | rope accepted (item 2); robe: the 2.5 cm left fringe tip at yaw +45..+90, as b15, left for the manager |
| (c) all 18 spring sheets differ from rest | confirmed (SPRING_DEAD_CHECK ok) | - |
| (e) the bell reads whole at yaw 0 / +-20, zoom 8 | confirmed | - |


## Rig (summary; details in rig_a.py JOINTS/FEAT "bell_ringer")
- Tripo M15 on Rig_Large, FEAT scale 0.7411 (2.35 rig units tall). Caps: shoulder raise 140, back 30, elbow 130, roll 80, wrist 35, hip fwd 45, back 25, out 30, knee 90, arm in 30, arm across 0, head turn 30.
- Joints measured on the mesh: shoulder (0.426, 0.027, 1.738) inside the deltoid, elbow (0.576, 0.044, 1.392), wrist (0.69, -0.085, 1.065); hunched spine (hips 1.109, spine 1.312, chest 1.525), neck (0, -0.195, 1.827) far forward of the hump, head top (0, -0.426, 2.306).
- Hump: rides chest/spine (no bone of its own), no stretch or collapse on the spine/chest sheets (worst x3.9).
- Hood: the face opening rides the head (rigid_to box, z >= 1.72 in front of the neck). NEW hood_back: behind the neck the head's share fades to 35% (rest to the chest), then distance smoothing over the cowl. Before, the cowl's back was head 1.0 above z 1.94 and chest 1.0 below 1.78: at turn 45 the whole cowl wrung over the hump (x7.3). Now x5.2 and the back reads as cloth.
- Rope-wrapped forearms: NEW bell_ropes (rig_a): the fit's rope/robe springs dropped; the wrist ropes' hanging tails are chains spring_chain_ra/rb/la/lb_1..3 on forearm_tw, the belt tassels spring_belt_1..3_1..2 on hips (helpers_drive hangs them clear of arms and legs); frayed rope ends absorbed. Wraps stay on the forearm through roll +-80 (x8.3 / x6.7).
- Hands: CC0 bare hands (cc0_bare + wrist_join), all old-finger shards cut (hand_cut_all 1.4) with the ropes protected (rope_keep), skin from his forearm texels (warm_pale skin rule, hand_cols_near_patch: no mottle), hand_thick 1.25.
- Shoulders (the main fix): his short ragged sleeve and mantle fanned into dark shards under every raise (x43-75 at fwd 60-140). NEW arm_islands (his loose arm pieces carry only the arm's bones), sleeves 0.20, mantle on both shoulders with his own reach (mantle_cfg), and distance smoothing (geo_smooth_box) over both shoulder zones: up 140 now x10-12, fwd 90 x9.
- Rags/robe: kilt legs mode (leg share 0.95, shin 0.30): the trouser rags follow each leg, nothing through the legs on the leg and gait sheets.

## Gate A numbers (b16, BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1; cols/ are b16, cmp/ b15 above b16)
| region | b6 (first) | b15 | b16 | where / seen |
|---|---|---|---|---|
| hips | x2.9 | x2.9 | x2.9 | |
| spine / chest | x3.6 / x18 | x3.8 / x3.9 | x3.9 / x3.9 | |
| head (turn 45, past cap 30) | x14 | x5.2 | x5.2 | cowl back over the hump, reads as cloth |
| shoulder lift 25 | x13.9 | x2.5 | x2.2 (l) / x3.0 (r) | |
| upper arm up 140 | x75 | x11.9 (l) / x10.1 (r) | x11.9 (l) / x10.6 (r) | armpit back (0.27, 0.38, 1.63); front, game and back views clean |
| forearm roll +-80 | x13 | x8.3 | x8.3 | under the rope wraps; clean on the sheets |
| hand / wrist side 30 | x10.5 | x10.5 (l), x2.1 (r) | same | a few tiny edges at the left wrist join; clean at every view |
| fingers (thumb curl) | x7.3 | x7.3 | x7.3 | |
| rope chains / belt tassels | x1.0 / x1.5 (dead sheets) | x2.2 / x1.5 (live) | x1.0 / x1.5 | |
| legs (hip fwd 45, knee 100) | x4.4 | x4.4 | x4.4 | |
| gait (walk / run) | x34 | x6.4 | x6.4 | |
| combined (both up and in, never keyed) | x76 | x10.1 | x11.6 (twist + reach) | |

## Weapon (weapon/; b16: bellringer_weapon_full_b16.jpg, bell to skull 55.8-60.4 cm in every carried pose)
- The concept: he carries the great bronze bell hanging from his right fist by its crown loop. mob_models held bell on handslot.r: pos [0, 0, 0] (the crown loop in the fist), rot [0, 0, 73] (the bell's up along the forearm, hanging straight down with a slight forward tip, out from the leg), scale 0.5787.
- WEAPON_PAGE=1 (WEAPON_UP 15, WEAPON_EL 25: the bell arm carried, forearm near vertical) at the 7 game angles (front, fl/fr 45, fl/fr 20, both sides) in rest, idle, walk contact L/R, walk passing, run passing: the bell hangs from the fist at shin height, mouth clear of the floor, clear of the thigh and the robe in every pose and angle, the fist closed on the crown (no floating grip).
- CLIP RULE: the bell arm stays carried (forearm near vertical) in idle and locomotion. The gait page swings the bare arm forward in run and the rigid bell swings out to horizontal with it: that is the bare test swing, not a clip.

## Gate B clip rules (his clips must keep these; check every frame with bell_gate_b.py)
- The bell arm stays carried in idle and locomotion: lowerarm.r near vertical (the weapon page's WEAPON_UP 15 / WEAPON_EL 25 carry; bell at shin height is fine).
- elbow.r at most 130; |forearm roll| within 60 whenever elbow.r is above 110.
- The bell arm never goes across his body (across 30 puts the bell 6.6 cm from his face) and never back past 15 while carrying (back 30 = bell on the leg).
- Per-frame clearance: the bell (every 2nd vertex) to his skull (head share > 0.95) and to his hood (head share 0.05-0.95 above the neck) at least 8 cm on EVERY 60 fps frame, as Lucia's lugate clearance: `blender -b --factory-startup -P tools/character_fit/bell_gate_b.py -- <rig.glb> <clips.glb> <out.json> [clip,clip]` prints per clip skull/hood minimum, bell lowest z, the bell forearm's angle off vertical, elbow max, the roll-rule frames, and "BELL_GATE_B ok/FAIL". Smoke test on the installed rig with his OLD template clips (to be replaced in gate B): climb (228 frames) and drop (20) put the bell at the skull/hood and fail; idle/walk carry the forearm 85-90 deg off vertical; the checker works.
- Gate A sheet note: the per-pose "axe-skull" on the sheets is the bell; cap sweeps of the bell arm (elbow 130 rolled, across 30) are the only poses under 8 cm (see the self-review).

## Edge-on check (cols/97_zz_gait_full.jpg, weapon/)
- Hood rim, cowl edges, sleeve and hem rags, rope tails and fingers at the 7 game angles in rest, walk, run and carried-bell poses: nothing reads as a blade or a pole. The dark sleeve shards that did (b6-b9, side views of every raise) are gone.

## Strut test (strut/; b16: strut_b16.*, b15: strut_b15.*)
- strut_bell.py / strut_bparts.py / strut_bsheet.py (Lucia's strut gate, parts: rope = spring_chain/spring_belt tails, robe = cloth below the belt on hips/legs, rags = everything above the belt). Game pitch 38 deg, ortho, yaw 0, +-45, +-70, +-90; 8 cm opening; gate 0.25 m. 34 poses (rest, gait, carried-bell, leg sheets, rope and belt swings).
- rags: max 0.067 m, 0 fails. robe: max 0.18 m at yaw 0/-45/-70/-90; at yaw +45..+90 with the left thigh forward 30-45 a 2.5 cm fringe tip near the left foot measures 0.30-0.35 m off his mass (a speck, not a strut). rope: walk and rest 0 fails; in run poses (and belt sway fwd 45) the left wrist rope tail hanging below the swung arm measures 0.26-0.45 m. It hangs down under the hand as in the concept, not a pole; cutting it would change his look. Left for the manager.

## Bell metal (ingame/)
- bell_ringer_bell.glb ORM map: 21% of its texels > 0.8 metallic (mean metallic 0.32, roughness 0.64, albedo luminance 0.26). Not one of the heavy props (abbess_crozier 59%, ravus_sabre 51%).
- mob_models bell_ringer bell "metallic": 0.4 (the Judged shield's value; roughness map kept): it caps the few full-metal texels. No global change, no reflection probe.
- In game at zoom 8 (guardian_look, floor 7): before and after both show the bell as blue-green bronze patina, not black (ingame/bellringer_bell_metal_before_after_zoom8.jpg; the room lights everything violet). Godot pit shots with the gate's carried-bell poses (ingame/bellringer_godot_bell_carried_pitshots.jpg): the green bronze in the fist, hanging as on the weapon page.
- In the floor-7 still the bell stands up behind his right shoulder and his arms are hidden: the game still plays his OLD template clips (idle swings the arms back). The pit shots show the hold itself is right; the clip pass must keep the bell arm carried (see the weapon CLIP RULE).

## Accepted minor
- Pale sheen on the inner trouser faces under the back hem in the gate's light (flat texture shows dark cloth). (b16: the hole between the legs is backed by hem_patch.)
- b16 armpit: glossy streaks on the folded side panel at out/fwd 140 up_side, a small pale crescent (the left sleeve's inside) at out 110-140 up_side; Godot pit shots clean.
- Upper-arm raise past 110: a few torn sleeve flaps still lift off the arm in the side view at close range; clean at the game camera.
- Left wrist join edges (hand side 30, x10.5): not visible on the sheets.

## Tests
- b16 (installed de74573): Godot import 0 SCRIPT ERROR / Parse Error; the 9 groups (--retries 0): ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error; in game at zoom 8 (floor 7) he loads with no SCRIPT ERROR (ingame/bellringer_ingame_zoom8_b16.jpg; still the old template clips).
- b15: Godot import (0 SCRIPT ERROR / Parse Error), then guardian_tripo, joint_lock, held_stow, skinning, mob_models, guardian_death_props, third_circle_guardians, third_circle_movesets, third_circle_mobs (--retries 0): ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error in the log.
- The game loads him with no SCRIPT ERROR (guardian_look, floor 7, zoom 8: ingame/bellringer_ingame_zoom8_after.jpg).
- mob_models bell_ringer tripo scale 0.7163 -> 0.9665 (in-game height unchanged, 2.27 m), bell scale 0.7808 -> 0.5787, rot [0, 0, 73], metallic 0.4.

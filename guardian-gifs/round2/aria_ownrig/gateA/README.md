# aria (Aria Nightshade, succubus): gate A, rig b18

Branch tripo-rigs-aria (from tripo-rigs 9c826e9), commits 6890ae1 (rig) and 66a9a73 (gate turnaround views). Rig b18 is installed as assets/characters/guardians/aria/aria_tripo.glb. Not merged. No clips (the game still plays her old clips, retargeted).

## What she is
- Tripo M8: horns, long black hair, bare lavender arms, a gold band on her left upper arm, leather bracers, a corset, a long skirt with a high slit over each thigh and a front panel between them, thigh-high boots.
- Bat wings (separate pieces) and one spade tail that curls round her left side to the front. Tripo also modelled a second tail hanging straight down her back to her heels; it is dropped.
- No weapon (claws and spells): held [], no ready rest pose needed. Prop gate: no props, 0 crossings.
- Not see-through (no alpha in her entry).

## Rig decisions
- Joints measured on her mesh (JOINTS["aria"]), scale 2.262 (2.35 rig units). Caps as Ravus: shoulder raise 140, back 30, elbow 130, roll 80, wrist 35, hip fwd 45, back 25, out 30, knee 90, arm across 0, arm in 30, head turn 30.
- Bone heat on the default 8 mm voxel proxy (5 mm failed), heat_min_island 400.
- Hands: CC0 bare hands with the wrist join, three bones a finger. The hand texture uses only the forearm texels near her plain skin; her bracers reach the wrist and had mottled it. Her Tripo rings went with the old hands.
- Skin rule "pale" for her lavender skin (the warm rule took the corset for skin).
- Wings: wing.l/.r (the bones the game's flap beats) plus wing_hand.l/.r for the membrane's outer fan. Wing pieces are wholly on the wing bones, with the membrane split by angle round the wrist.
- Tail: four-link spring chain spring_tail_c_1..4 from the hips, weighted by arc length. The template's robe springs were removed.
- Skirt on the legs (kilt "legs" mode, leg share 0.95). Before rider_max 400, the 650-vertex skirt shell was treated as a rider and went wholly onto the right thigh.
- Slit edges: Ravus's front_band (b12, 89c3200) was ported; it takes a list, one band per edge. The front panel's edges and the side panels' edges ride the hips at share 0.6, eased off by distance.
- limb_core takes trunk weight off her arms. Before it, the wrist join inherited hips weight and stretched x48-336.
- Boot heels, soles and buckles take their leg's weights (leg_fill). Before, they stayed at her ankles in a stride.
- Hair pieces carry no arm weight. Strands welded into the skin shell keep the skin's weights.
- The gold band rides the left upper arm whole (rigid_to).

## Gate A numbers (b18, g18; BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1)
| region | worst stretch | where |
|---|---|---|
| trunk | x1.9 | |
| head | x11.2 (turn 45, past the cap of 30) | hair at the nape |
| hair springs | x8.5 | strand behind the right upper arm |
| shoulder / upper arm | x18.7 / x17.9 (fwd 160 / up 140) | the same strand (back of the right arm) |
| elbow, forearm, wrist | x7.7 (elbow 140, past cap) | |
| fingers | x7.0 (curl) | |
| wings | x5.2 (fold 40) | membrane at the wrist |
| tail | x1.1 | |
| hip/thigh | x6.2 (fwd 45) | |
| knee | x12.5 (knee 100, past cap; x12.6 at the cap of 90) | back of the right knee, boot top |
| foot | x2.8 | |
| gait (walk/run test poses) | x11.1 (run, thigh 45 knee 60) | back of the right knee |
| combined | x18.4 (both up and in, never keyed) | back of the right arm |
- CAPWARN 0. Prop gate: no props, 0 crossings.
- Walk and run test poses from the front, front-left and front-right at 45 and 20 degrees (game pitch 38 down), and from both sides: 97_zz_gait in cols, plus the turnarounds.

## Cloth-edge check
- The slit edges seen edge-on in walk contact (front, fl/fr 20, fl/fr 45, sides) stay with the skirt: no blade-like edge swings out.
- The pale jagged shapes at the thigh tops are the Tripo boot tops' scallops. They show at rest too; they are not a tear.

## Accepted minors
- Head turn 45 (past the cap of 30): the long hair at the nape stretches.
- A hair strand welded into the skin behind the right upper arm stretches at full raise. Not seen from the game camera.
- Back of the knee at knee 90-100: the boot top's back edge creases.
- Run, thigh 45: the cloth of the side panel meets the raised thigh at the slit.
- Faint dark marks under the gold band at full raise.
- Her rings are gone with the old hands.

## Tests
- Godot import, then guardian_tripo, joint_lock, held_stow, skinning and mob_models: ALL TESTS PASSED, no SCRIPT ERROR or Parse Error.
- mob_models aria tripo scale changed from 2.3915 to 1.0572, so the in-game height is unchanged at 2.48. Flap kept.

## Files
- cols/: every gate sheet, one jpg per pose.
- report.json: the gate's numbers.
- turnaround_rest.jpg: the rest pose turned round her every 45 degrees, at 10 and 38 degrees down.
- turnaround_testposes_level.jpg / _game.jpg: rest plus the walk and run test poses at 8 angles.

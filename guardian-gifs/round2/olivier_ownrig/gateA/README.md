# olivier (Olivier, the four-winged angel): gate A, rig b11

Branch tripo-rigs-olivier (DoH_rigs_ol, from tripo-rigs 3652da6f), commit aa1d174. Not merged. No clips yet.
Olivier is not in the game's data (no "olivier" in data/*.json or scripts/): no moves, no stats, nothing to read for gameplay. The mob_models entry only places his Tripo body and props.

Art used: concept-art/olivier/O turnaround.jpg (joints, rig), O weapons.jpg (the Balance, the ledger closed/open/edge-on, the quill), O concept.jpg (hold: Balance right hand, ledger left). O props.jpg (arena props) and the O-M1/O-M2 minions are for later (no O-M1/O-M2 turnarounds yet). Body: Tripo P2 "Majestic angel in ornate robe and wings" (front_..._ff581d2d.glb).

## Rig (rig_a.py FEAT/JOINTS "olivier")
- Tripo P2, 48177 verts, scale 2.262, 25724 verts after the joint subdivide. 83 joints: hips/spine/chest/head, clavicle-shoulder chain with deltoid + pit helpers, upperarm_tw, elbow_h, forearm_tw, wrist, hand, handslot, 3x5 finger bones per side, legs with thigh_tw + knee_h, 2 hair springs, sleeve drape bones, FOUR wings.
- Caps: shoulder raise 140, back 30, elbow 130, roll 80, wrist 35, hip fwd 35, back 25, out 30, knee 60 (ankle-length robe), arm in 30, head turn 30.
- Wings: upper pair wing.l/.r + wing_hand.l/.r (the game's flap bones) from the shoulder blades; NEW lower pair wing_low.l/.r + wing_low_hand.l/.r from the lower back (own_appendages "wing2", split at z 1.30). Loose feathers and the coin chains on the wings take the nearest wing vertex's weights. mob_models flap null (four wings: the clips will beat them).
- Hands: CC0 hands under the old cuff (cc0_cuff; cc0_bare had no forearm skin under the bell sleeve to sample).
- Bell sleeves (NEW bell_sleeve): the wide sleeve's pieces, and its back that Tripo modelled as one surface with the robe body, sit on the arm's line (upper arm above the elbow band, lowerarm below, no roll and no wrist), run before the contact cut; the hanging mouth leans toward the ground on Lilith's sleeve drape bone (half its fall).
- Hair: head island + ponytail; the ponytail is weighted down the spring chain by height (head / spring_hair_b_1 / spring_hair_b_2), the back yoke under it excluded.
- Robe: kilt legs mode (leg share 0.95, shin 0.30). Belt pouches, keys and brass weights ride the hips (rigid).
- Joint caps written in the rig's extras; Godot tests pass.

## Gate A numbers (b11, BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 WEAPON_PAGE=1; cols/, gateA_numbers_b11.txt)
| region | worst stretch | where / seen |
|---|---|---|
| hips / spine / chest | x1.0 / x4.5 (twist 25) / x1.6 | |
| head | x10.6 (turn 45) | the ponytail's tie at the head (small edges); clean at the game camera |
| hair springs | x4.0 (b_1 swing fwd 30), x1.8 (b_2) | the ponytail swings visibly (ponytail_springs_b11_back_side.jpg) |
| upper arms | x5.7 (up 110 bent), x3.5 (fwd 120, shoulder page) | armpit |
| elbow 140 / roll 80 | x6.4 / x6.3 | bell sleeve at the elbow's back |
| fingers | x7.0 (ring curl) | |
| wings | x1.0 (upper and lower wing bones), x3.0 (wing_hand fold 40), x1.7 (wing_low_hand fold 40) | wing root |
| legs | x4.4 hip fwd 45, x4.7 knee 100 (past cap), x3.7 knee 60 (cap) | robe at the ankle |
| caps pages | x7.2 elbow 130 | armpit |
| gait / combined | x5.7 run / x6.6 squat past the hip cap | |
- Springs: none dead (spring_dead {}). Prop to skull in every sword-ready pose 0.24-0.26 m (Balance), 0.10-0.46 m (ledger).

## Weapon (weapon/olivier_weapon_ready_b11.jpg)
- Balance in the right hand, ledger in the left (Lilith's book mount). Rest + ready idle / walk / run at the game angles (front, fl/fr 45, fl/fr 20, both sides): pole up, crossbar across his front so both pans read at yaw 0 and +-20; never tips to the floor.
- Reviewer flag fixed: the crossbar pointed at the camera (front-back); turned 90 on the pole (mob_models rot [0, 90, 0]).
- CLIP RULES: keep the Balance forearm raised as on the page (bare rest and the bare gait swing hold it forward and down); elbow 140 (past the cap) brings the crossbar past his face; arms up 110 bent puts the ledger over his face.

## Props (props/; tools/weapon_models/guardian_weapons.py)
| prop | tris | notes |
|---|---|---|
| olivier_balance | 22212 | as drawn: spear-point finial, neck ring, turned vase, flattened diamond boss with gem, collar rings, crossbar drooping to upturned hooks with bead and curl scrollwork, hanger loops and rings, 2 shallow pans with rolled rims on 4 chains each of real interlocking links (32 mm links), long pole, ferrule, spiked foot. 1.95 m. Brass (mob_models metallic 0.5) |
| olivier_ledger | 8084 | closed: oxblood boards, rounded spine with 5 raised bands, page block, brass corner pieces with rivets on both boards, brown strap with brass buckle, keeper and holes, the quill tucked under the strap past the corner |
| olivier_ledger_open | 2876 | open: boards with brass corners, bowed page blocks carrying the sheet's own ruled columns of names and sums (image texture from O weapons.jpg), lifted leaves |
| olivier_quill | 1544 | split nib, shaft, two ragged vanes, fluff |
- Each baked to 3 maps (color, normal, ORM) by bake_export. The open ledger and the quill are not held yet (no mob_models entry): ready for the clips.

## Strut test (strut/)
- strut_lucia.py (5 cm disc, gate 0.25 m) at the game pitch from yaw 0, +-45, +-70, +-90. Hair max 0.007 m, robe max 0.166 m: 0 fails.
- Wings: yaw 0 / +-45 max 0.11-0.21 m (0 fails: no plank from any 3/4 view). At exact side (+-90) the lower wings' longest primary feather tips reach 0.256-0.266 m in rest (strut_rest_wing_side.jpg: single long pointed feathers, his design), and the run gait at +-70 reaches 0.257 m. Accepted as Lucia's long primaries.

## Independent reviewer (fresh subagent, sheets + checklist only) and fixes
- Ponytail dead (springs moved < 300 px): FIXED (ponytail on the spring chain; head x41.6 -> x10.6, spring x28 -> x4).
- Balance crossbar front-back in the ready poses: FIXED (turned 90 on the pole).
- Balance past the face at elbow 140, ledger over the face at up 110 bent: past caps / combined; CLIP RULES above.
- Legs out of the robe at knee 100 and the run gait (thigh 45, knee 90): past the knee cap 60 and hip cap 35. CLIP RULE: knee <= 60, hip fwd <= 35.
- Sleeve at "up 110 bent" a horizontal funnel: combined extreme; accepted.
- Left "fist" open: the left hand's grip is the book hold (the ledger hangs in the open hand as Lilith's book).
- Upper wing tips rise above his head at the game camera: as designed (concept).
- Close-up only: chest backface gashes at twist + reach, elbow-back sleeve lumps, a front hair lock at head up 25.

## Accepted minor
- Wing tips at exact side view (above). Ponytail tie at the head at turn 45 (x10, small edges). Bell sleeve back at elbow 140 (past cap).

## Tests
- Godot import (glock), then guardian_tripo, joint_lock, held_stow, skinning, mob_models, second_circle_guardians, second_circle_movesets, guardian_death_props (--retries 0): ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error.
- No in-game still: Olivier is not spawnable (not in the game's data).

# inquisitor (the Inquisitor): gate A, rig b9

Branch tripo-rigs-inquisitor (DoH_rigs_inquisitor, from e2b5a37). Commits: 7dade20 (rig_a/gate_a/prop_gate/helpers_drive: his JOINTS/FEAT and tools), 0f567fd (install: b9 glb + mob_models). Not merged. No clips yet: the game still plays his old template clips (inquisitor_clips.glb).

## The model is not the brief's look
Tripo M14 is not a crimson robe with a tall pointed hood. He is a gaunt old priest: wide-brim black hat, black cassock to the ankles with a shoulder capelet and turned-back cuffs, white collar and bands, a torn leather apron, a red sash with two tails over his right thigh, belt chains. The "hood point" rules were applied to the hat (rigid on the head). The mob_models note still says "crimson robe, tall pointed hood"; left as is.

## Rig (details in rig_a.py JOINTS/FEAT "inquisitor")
- Scale 2.262, Rig_Medium. Caps: shoulder raise 140, out 110 (at 140 the sleeve swept through the brim), back 30, elbow 130, roll 80, wrist 35, hip fwd 35, back 25, out 30, knee 60 (ankle-length cassock), arm in 30, head turn 30.
- CC0 hands (cc0_cuff) in the cuffs; hand slots handslot.r (brand) and handslot.l (shackle).
- Hat (crown, band, brim and bits under it) rigid on the head. Collar, bands, chest strips and buttons rigid on the chest.
- Cuffs: the right turn-back cuff is its own island, rigid on forearm_tw.r; the left one is fused into the coat and is faded onto forearm_tw.l (sleeve_cuff, 660 vertices). Before: a dark bat-wing sheet when the arm rose, and the left cuff stayed at the hip as a tube when the elbow bent.
- Cassock, apron and sash: kilt "legs" mode, leg share 0.95, shin share 0.55 (at 0.30 the boot came out of the cassock's back at knee 60), sleeves 0.13 (the kilt had taken the left cuff onto the hips). Robe front buttons ride the robe. No remesh: Ravus's remesh drew pale torn bands down the forearms.
- Chains: the left hanging chain is on its own spring bones (spring_chain_cl_1..3 off the hips). Its links were one fused Tripo piece that swung whole; it is now cut between the bones at the narrowest neck (hang_chains "split"). Chain collision has thigh and shin capsules (chain_body "leg") so it hangs over the thigh, not through it. The right hip loop and belt strands are belt bits on the trunk.

## Gate A numbers (b9, BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 WEAPON_PAGE=1 WEAPON_SIDE=lr; cols/)
| region | worst stretch | where / seen |
|---|---|---|
| hips / head | x1.0 / x1.7 | |
| spine | x9.7 (twist 25), x9.0 (bend fwd 25) | 6-9 faces at the front belt centre (0.00, -0.22, 1.44), under the sash knot; clean at every view |
| chest | x4.1 (twist 25) | capelet edge at the armpit |
| upper arm | x16.4 (up 140), x11.3 (fwd 90), x10.3 (across 30) | back of the armpit (±0.29, 0.16, 1.57), under the capelet; front, game and back views clean; a dark capelet fold at raise 140 seen from the side |
| elbow | x3.0 (90), x11 (140, past cap 130) | |
| forearm roll ±80 | x3.4-3.7 | |
| fingers | x4.7 fist, x7.0 ring curl | CC0 hand creases |
| hip / knee | x7.7 hip fwd 35 (boot shows through the front slit of the cassock, as cloth would), x4.7 knee 60 | |
| gait | x6.1 walk, x10.0 run (left leg fwd 45, past cap) | cassock front slit |
| chain springs | x1.0 | links whole; hangs, no stretch |
| robe template spring (spring_robe_bl_1) | x1.06 | |
| combined | x16.9 both up and in (never keyed) | armpit |
- The capelet's pale shards on the shoulders are in the Tripo texture at rest.

## Weapon (weapon/)
- Brand (right): rot [20,0,0], scale 0.7281. Up and ready in idle, walk contact L/R, walk passing, run passing at front, ±20, ±45 and both sides; leans out to the side, 14-24 cm skull clearance, never tips to the floor. The grip sits in the fist (inquisitor_grip_brand_side_b9.jpg).
- Shackle (left): scale 0.6150. Held in the left fist, its chain hanging down to the ring beside the leg, never through the body.
- In the rest A-pose the brand is horizontal at hip height (rest only, not a game pose).

## Edge-on and strut (strut/)
- Strut gate (Lucia's thin-mode strut_gate, game pitch 38, yaw 0, ±45, ±70, ±90, all 189 dumped gate poses): 0 over 25 cm. Worst: robe 0.168 m (run passing, yaw -90, cassock hem corner), chain 0.132 m (hips tilt fwd 20, yaw +90), brim 0.161 m (head up 25, yaw 0: the brim near edge-on).
- Edge-on: the brim reads as a disc from the game camera in every pose but a raised head (up 25), where it thins to a line at yaw 0 (16 cm off his mass, under the bar). Apron, cassock edges, sash tails, chains and fingers stay inside his mass.

## Dark props (props/)
- metal.py reads each prop's ORM metallic channel. inquisitor_brand: 0.0% of texels above 0.8 (mean 0.29, max 0.75). inquisitor_shackle: 0.0% above 0.8 (mean 0.36, max 0.75). For reference ravus_sabre has 51% above 0.8.
- No change: nothing to darken, no metallic/roughness set, no reflection probe.

## In game (ingame/)
- guardian_look, --mobs=inquisitor --floor=13 --zoom=8 --solo: inquisitor_ingame_z8_b9.jpg (his own rig b9), inquisitor_ingame_z8_classic.jpg (--old, his classic model), crop side by side. Import and both stills: 0 SCRIPT ERROR / Parse Error.
- He stands at full height (2.16 m) with the hat, collar, apron and sash reading clearly.
- KNOWN, for gate B: the game still plays his OLD template idle (inquisitor_clips.glb). That idle holds the brand head-down by his left hip and the shackle ring up past the hat. The props are set for the gate's ready pose (brand up, shackle hanging), which his own clips will be keyed to. It is the same as Lucia's state before her clips.

## Tests
- `--retries 0`, 0 SCRIPT ERROR / Parse Error, ALL TESTS PASSED in both runs:
  - guardian_tripo, joint_lock, held_stow, skinning, mob_models, guardian_death_props
  - third_circle_floors, third_circle_mobs, third_circle_guardians, third_circle_rain, third_circle_movesets, third_circle_way

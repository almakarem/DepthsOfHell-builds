# lazarus_chained (Lazarus, Second Circle Form): gate A, rig b7

Branch tripo-rigs-lazchained, commit 13f3de3 (rig b7 installed as assets/characters/guardians/lazarus_chained/lazarus_chained_tripo.glb).
Not merged into tripo-rigs. Clips are NOT re-keyed (next round): the game still plays his old template clips, retargeted.

## What was done
- His own Tripo body (M6) rigged with rig_a on Lazarus's pattern: a new FEAT spec "lazarus_chained" built from Lazarus's FEAT.
  It uses the same method and settings: rigid bone pieces, bony hands, humerus heads, kneecap balls, radius roll, modelled lumbar column, clavicle rhythm, joint_clear and round_ends.
  The torn skirt is re-meshed to 2.5 cm (lesson 2) and hung on five-link strips that follow the thighs (LAZ_FOLLOW 0.6, kneecap balls).
  The noose tail and the belt's rope tail hang on their own chains.
- Joints were measured on his own bone pieces (humerus, forearm, femur and tibia ends on both meshes). Each joint sits where Lazarus's sits relative to the same bone's ends.
  His lumbar column runs 4 cm lower than Lazarus's (z 1.30-1.44), so the trunk cut, column, grades and lumbar_model levels were moved down 4 cm.
- Left out: Lazarus's shirt features. He has no shirt (bare ribcage), so sleeves, waist lining, back bands, belt line paint and paint_dark are dropped.
- mob_models: scale 1.0994 (his in-game height is unchanged at 2.58 m). He uses Lazarus's held mounts (axe, shield) and Lazarus's grip angles (data/grips.json).

## Chains and shackles
- Rigid iron rides its bone whole (rigid_to):
  - wrist shackles: on forearm_tw, so they turn with the radius roll;
  - upper-arm bands: upperarm;
  - shin coils: lowerleg;
  - left thigh band: upperleg;
  - chest X: chest;
  - belt chains: hips.
- Hanging runs: four chains on three spring bones each, each link whole on one bone, so the chain bends only between links.
  - spring_chain_al_* / ar_*: the chains from the upper-arm bands (2-3 links).
  - spring_chain_wl_* / wr_*: the chains from the wrist shackles (4 links left, 6 links right).
- Clips helper: helpers_drive.chain hangs each run clear of the body in every pose. Its body capsules are now per rig ("chain_body" on the glb).
  Lazarus-sized capsules would count the links as inside his bare bones and swing them out flat. His values: arm 6.5/5.5/6 cm, ribcage 24 cm, head 17 cm.
- Game: HeroSprings kind "chain" (stiffness 0.6, drag 0.3, gravity 0.8) swings them.
  JumpGuard "carry" is NOT used. In the in-game walk/approach take the chains hang and swing and do not trail flat (ingame/).
- Gate A: every hanging chain hangs toward the ground from its band or shackle in every arm pose, including out 90/110/150, raise 150, up 140 and both overhead.
  No chain sticks out, floats, or runs through a bone. No band or shackle separates from its limb. The spring_chain_* sheets swing each run ±25-30 degrees cleanly.

## Caps
- Lazarus's caps (same skeleton, joints at the bone ends' centres): shoulder raise 150, back 35, arm in 50, arm across 12, elbow 135 (elbow_low 100), forearm roll 130, wrist 60, hip back 35, hip out 40, knee 120, trunk bend/twist 30.
- Changed: hip forward 45 (Lazarus 70). Why: his skirt is one long torn sheet hanging to mid-shin, while Lazarus's strips end above the knee.
  At hip forward 70 and in the squat, the thigh and knee came through its front strips. That was still true with the strips following the thigh at 0.9 and a bigger knee ball (tried, no visible gain).
  At 45 the knee comes out below the hem.

## Items (readers at AMSA's bar, plus my own full-size checks; every fix followed by a full pass)
- FIXED (b2 -> b3): a huge pale ball at each shoulder.
  His shoulder blade (a piece of its own) was split by nearest bone. Its upper-arm half widened the modelled humerus head's neck to 10 cm radius. Now the blade is wholly on scapula.
- FIXED (b3 -> b4): the right humerus head was still wide. A thin strand by the right collarbone rode the upper arm; it is now on the chest.
- FIXED (b4 -> b6): skirt torn apart and strips standing out like boards at hip forward 46 and when a thigh moved.
  The belt chains wrapped round his hips rode the back skirt panels as riders. They pulled both back hinges to the middle (kilt_lb hinge at x -0.08, width 0.24).
  Now they are iron on the hips (kilt belt_iron), and the panels sit at his sides.
- FIXED by cap (b7): hip forward 70 and squat, thigh/knee through the front strips (see Caps). The squat is now labelled past his hip cap.
- Accepted minor:
  - hip out 40: strips pushed aside and slightly stiff over the abducted thigh;
  - hip back 35: rear strips trail thin;
  - knee 100: one strip tip stands forward by the knee;
  - out 25: pale inside faces of the skirt. This is the review renderer's studio light on dark paint (lesson 1);
  - hips twist: a pale sawtooth at the skirt's top edge (the modelled torn hem);
  - wrist flex/side: a few edges x2-3 in the numbers, nothing visible;
  - right wrist roll ±130: the axe haft lies across the belt, close but not through.
- PAST-CAP / clip rules (the same as Lazarus's; the clips must keep them, enforced by the prop gate in the clips round):
  - "up 110 bent" shield arm and "elbow 135 fwd 20": the shield board reaches the skull (rule 5);
  - shield forearm roll ±80/±130 with the elbow at his side: the board lies across the belt/skirt (rule 6);
  - elbows 140 hanging: never keyed (rules 1-2);
  - both up and in: never keyed (rule 3).
- NOT FIXED: none at the bar.

## Tests
- Godot import, then the guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss and spring_jumps groups: ALL TESTS PASSED, with no expectation changes (godot_tests_b7.log).

## Files
- cols/: every gate sheet as one image per pose (z12 | z8 | up_front | up_game | up_side / up_back | lo_front | lo_game | lo_side | lo_back), BAR=1 at zoom 12 and 8 plus medium close-ups, every bone through its range, the caps pages (95-98) and the combined poses (99).
- report.json: the gate's per-pose numbers.
- ingame/: contact.jpg (12 frames of the in-game walk-in and fight at zoom 8) and closeup.jpg (crops of the same take).

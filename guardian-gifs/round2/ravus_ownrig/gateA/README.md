# ravus (Guardian of 2-2, the Vengeful Specter): gate A, rig b11

Branch tripo-rigs-ravus, commit c969b57. Rig b11 is installed as assets/characters/guardians/ravus/ravus_tripo.glb.
It is not merged into tripo-rigs. Clips are NOT re-keyed (next round): the game still plays his old template clips, retargeted.

## What was done
- His own Tripo body (M7: hat, scarf over the face, noose rope on the chest, long open coat with big turned-back cuffs, belt with keys and a lantern, boots) rigged with rig_a: new JOINTS/FEAT "ravus".
  - Joints measured on his mesh (front and side x-rays with a 5 cm grid).
  - Scale 2.172: 2.35 rig units to the hat's crown. Bone heat on a 5 mm voxel proxy.
  - Isaac's coat method (his is the other long-coat Guardian): CC0 hands in the cuffs (his Tripo hands are loose pieces up inside the cuffs), the coat skirt on the thighs (robe "legs" mode, leg share 0.95), coat smoothing at shoulder/elbow/neck, correctives at the elbow and the raise.
- Mesh prep (lesson 2): the coarse bend regions re-meshed to 2.5 cm before weighting (remesh_regions): sleeves (shoulder to wrist), the shoulder caps, the knees; texture baked for the new faces (material ravus_remesh).
- New rig_a features (each has an env switch to turn it off):
  - sleeve_pure (RAVUS_SLEEVE): past 45-70% of the upper arm and on the forearm, the sleeve is the arm's alone. The armpit test read the back of his sleeve as half the trunk (spine 0.58, pit 0.54 at the elbow): up 140 drew a sheet from the elbow to the hip, x33. Sleeve vertices with no arm weight take the nearest arm vertex's; the inner face of the cuff is freed from the coat-skirt mask.
  - belt_bits (RAVUS_BELT): the loose hooks, rings, keys and the lantern on the belt ride the trunk whole (two belt hooks held half the pit helper and floated off his waist when an arm rose).
  - back_free (RAVUS_BACKFREE): the arm's and pit helper's weights faded out of the middle of his back (the torn notches there opened into pale triangles when an arm rose).
  - geo_smooth_box (RAVUS_BACK): the upper back smoothed by distance (3 cm KD mean), so both lips of a tear keep the same shares.
  - ride_bits (RAVUS_RIDE): a 1.5 cm loose fleck of the torn shoulder seam (it floated off the raised right arm) folded into the coat under it.
- Hands: CC0 hands, his skin colour, fist grip on the sabre. Sabre mount moved so the fist closes on the red grip under the knuckle bow (pos [0, 0.085, 0]).
- No spring bones: he has no hanging chains. The noose rope is fused to his scarf and chest and rides the chest; the lantern rides the hips whole. A HeroSprings rope can be added in the clips round if wanted.
- mob_models "ravus" tripo: rig "Rig", scale 1.0681 (in-game height unchanged at 2.51 m), sabre scale 0.5957 (0.45 of his height, held_sizes share), pos [0, 0.085, 0], metallic 0.5.

## Sabre metallic
- ravus_sabre's metal map is 51% fully metallic; with no reflection probe the blade drew near-black.
- Set "metallic": 0.5 on the sabre's held entry (MobModels._tune_metal, Evelyn's sword value; roughness map kept).
- Checked in Godot, floor 7 (his floor), zoom 8: metal_ba.jpg (left: no key, the blade near-black; right: 0.5, the blade reads as steel under his pale ghost tint).

## Caps (rig extras; the gate's caps pages 95-98 sit on them)
- Arms: shoulder raise 140, shoulder back 30; arm across 0, arm in 30; elbow 130, forearm roll 80, wrist 35.
- Legs: hip forward 45, hip back 25, hip out 30, knee 90.
- Head turn 30.
- Why these values:
  - Raise 140 / out 140 / fwd 160: the sleeve and armpit read clean (x7.2). Kept at 140 like the other coat Guardians; at fwd 160 the hat brim grazes the raised left arm.
  - Elbow 130: at 140 the sabre arm lays the blade through the hat and head, and the left sleeve crumples into a spike at the inside of the elbow. Both clean at 130.
  - Hip forward 45 and knee 90: the open coat follows the thighs; the boot comes out under the back hem, never through it.
  - Hip back 25, hip out 30: clean (the coat's front panel swings out with the thigh at out 25-30, a little flat, accepted).
  - Head turn 30: 45 is also clean on the head sheet (x3.7, scarf and collar hold); 30 kept for the hat brim near the raised arms.

## Gate numbers (b11, g11 report.json)
- Prop gate: 0 crossings. Smallest clearance: sabre 0.2 cm from skull and body at elbow 140 (past the cap, clip rule 1).
- CAPWARN: 0 (gate run with CAPWARN=1).
- Stretch:
  - arms up 140: x7.2 both sides, out 140: x6.6 left / x6.2 right, both overhead x6.6 (all at the back of the armpit, coat seam);
  - elbow 130 (cap page): x10.1 left / x7.2 right (behind the elbow, sleeve fold);
  - forearm roll 80: x6.5; fingers fist x5.0;
  - legs: hip fwd 45 x4.2, knee 90 x3.8;
  - head turn 45: x3.7.
- Builds: b1 (first) ... b6 (sleeve fix), b8 (belt bits, back), b10 (shoulder fleck), b11 (lantern whole on the hips, final).

## Items (four readers over all 204 columns of g6, again over all 204 of g8, plus my own full-size checks on g10/g11)
- FIXED:
  - (b1 -> b6) raised arm drew a sheet of sleeve from the elbow to the hip (x33 -> x7.2): sleeve_pure.
  - (b4 -> b6) bits of the cuff's inner face left floating by the hip when the arm rose: the cuff freed from the coat-skirt mask.
  - (b6 -> b7) a small dark hook floated off the waist on either side when an arm rose (readers MUST-FIX, every raise): belt_bits.
  - (b7 -> b8) pale triangles opening in the coat's back notches when the right arm rose (readers MUST-FIX): back_free.
  - (b8 -> b10) a 1.5 cm fleck floating off the raised right shoulder (readers MUST-FIX small): ride_bits.
  - (b10 -> b11) the lantern was split between the hips and the left thigh: now whole on the hips.
  - Sabre grip: the fist sat on the guard; the mount slid so the fist closes round the grip under the knuckle bow.
- Accepted minor:
  - the coat's front panel swings out as a flat ragged flap at hip out 25-30 (it stays on the leg);
  - at knee 90 the shin and boot come out under the lifted back hem (natural, nothing through);
  - up 140: a faint light streak on the left lapel at full raise (zoom only);
  - light grey patches on the coat's back and shoulders: they are in his paint at rest;
  - forearm roll +80: a thin crease on the left sleeve behind the elbow;
  - up 110 bent / fwd 160: the hat brim's tip meets the raised left sleeve (no pierce).
- PAST-CAP / clip rules (the clips must keep them):
  1. Sabre arm: no elbow past 130, and no elbow 130 with the forearm rolled past -80 (roll -120): the blade goes through the hat brim and the head.
  2. Sabre roll -80 with the elbow at his side lays the blade flat across the belt's front: keep it in passing only.
  3. Left elbow past 130: the sleeve crumples into a spike inside the elbow.
  4. Both arms up and in, and elbows 140 hanging: never keyed (blade through the hat).
  5. Squat past the hip cap: the coat's back panel opens dark holes below the belt.
  6. Raise past 140: the hat brim reaches the raised arm.
  7. No helper bones beyond the standard set: helpers_drive drives deltoid, pit, elbow, twist and knee helpers as for every own rig; the coat skirt follows the thighs by weights (no cloak hinges, no springs).
- NOT FIXED: none at the bar.

## Tests
- Godot import, then guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss, spring_jumps, second_circle_guardians and second_circle_movesets: ALL TESTS PASSED, 542 checks (t2 on c969b57; the chain also fails on SCRIPT ERROR / Parse Error: none).

## Files
- cols/: every gate sheet as one image per pose (z12 | z8 | up_front | up_game | up_side / up_back | lo_front | lo_game | lo_side | lo_back), BAR=1 TILE=600 at zoom 12 and 8 plus medium close-ups. Every bone through its range (00-23), wrists (90-91), shoulder sweeps (92), the caps pages (95-98) and the combined stress poses (99).
- report.json: the gate's per-pose numbers.
- metal_ba.jpg: the sabre in game at zoom 8, without and with metallic 0.5.

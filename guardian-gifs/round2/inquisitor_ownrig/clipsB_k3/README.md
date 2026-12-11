# Inquisitor clips k3 - WORK IN PROGRESS, NOT READY (bake k3l, tripo-rigs-inquisitor ebcf9c2)

Fixes queue_inquisitor_k3 against k2k. Targeted round: only chains, confess, heat, pyre, roar and verdict changed. idle, walk, run, hit, brand, shackle, splash and death are bone-for-bone identical to k2k (max difference 0.00000 m on every bone and frame). 60 fps, smooth_clips + stance_lock, own clips only. hero_springs.gd and dropped_props.gd were not touched, so the rosary and 9-Guardian checks from k2 still hold.

Views: "yaw 0" means he faces the game camera. "yaw 45" means the camera is at his front-left (Blender sheets, and Godot `--turns=-45`). The game camera is pitch 38, ortho, zoom 8.

## Brief items
| item | what changed | evidence |
|---|---|---|
| 1 brand / confess / verdict | **brand** is kept (lunge, iron low at his front-left, f58). **confess** is a one-handed spear THRUST: the haft is level (elevation 9-13 deg) and driven forward and out to his right at chest height (head at 1.55 m, 1.6 m in front), the body lunging and the shackle arm out at his left. **verdict**: overhead gavel windup (f21-58), slam, then the iron comes back UP with the bounce; at f99 it is raised beside his right shoulder (head 2.27 m). None of the three puts the iron on the floor at f58/f99. | items/item1_brand_confess_verdict.jpg, attack_page/ |
| 1 verdict floor time | the iron head is within 0.15 m of the floor only f66-78 (0.20 s), then it lifts | tables/iqgate.txt (iron low 0.081 @ f66), sheets/gB_verdict_* |
| 1 verdict longest hold | holds.py: verdict's longest hold is f21-58 (37 frames, key f39), the overhead gavel windup. Both fists are on the haft above his head (fists 2.0-2.2 m, head bone 1.92 m) and the iron clears the hat/brim by 0.18 m or more (3D) | tables/holds.txt, items/item1 (f39 column) |
| 2 pyre | both hands on the iron, raised straight up high (fists in front of the face, iron head 3.30 m, 0.9 m over the crown, fists 2.26-2.37 m). The shackle chain is thrown up and whirled OVERHEAD: a cone opening 65 deg up from the left fist at head height, swept 45 deg per 0.025 s through 630 deg (1.75 turns), then flung out at his left as the left hand leaves the haft. In Godot the chain stays taut and up the whole whirl (angle from hanging 113-121 deg, t 2.02-2.90 s). 45 deg a step: HeroSprings restarts a chain that turns more than 50 deg in one frame, and a 60-deg step made the chain drop at 2.1-2.2 s. The upper body (both arms up on the haft) is unlike chains (iron one-handed up, shackle out at the side) | items/item2_pyre_whirl.jpg, ingame/pyre_whirl_take.jpg, tables/pyre_whirl_rows.txt |
| 3 heat | guard (shackle) forearm across the front of his chest at chest height. The iron is held out level (haft elevation -2 deg at the f77 hold) at shoulder/face height out to his right-front from a shoulder-height fist (1.81 m): iron head 1.78 m high, 0.9 m in front. 2D gap from the iron head to the hat at the game camera: 1.48 m (yaw 0), 1.34 m (yaw 45). It differs from splash (splash's iron stands upright overhead) and from idle (idle's iron is a long diagonal from a hip-height fist; heat's is a level bar from a shoulder-height fist) | items/item3_heat.jpg |
| 4 roar | the iron is low at his right side, its head below the hip and the shaft pointing down and back behind the hip (f85: iron head at (-1.18 right, +0.23 behind, 0.45 m up), haft 47 deg down; iron low 0.23 m at f63) | items/item4_roar.jpg |
| 5 windups | confess windup: the iron is drawn back LOW behind his right hip, its head trailing by his right foot (iron low 0.12 m at f48). verdict windup: both fists on the haft over his head (the left hand grips 0.24 m below the right), reading two-handed at the game camera | items/item5_windups.jpg, attack_page/ (verdict hold) |
| 6 chains | the shackle fist sweeps a full horizontal arc at shoulder height (-16 -> 105 deg; fist 1.70 m, 0.04 m under the shoulder at the f88 hold), the chain run straight out from it, tipped up 0.22 | items/item6_chains.jpg |
| 7 death iron | in Godot (yaw 0 and -90) the dropped iron lies beside him on the floor; no iron end shows under his hip | ingame/death_iron_beside_him.jpg |

## Numbers (k3l, every frame)
| check | worst |
|---|---|
| CAPWARN | 0 |
| prop_gate crossings | 0 faces, every clip |
| prop_gate floor | 0 frames |
| props to head + hat + brim (>= 0.08) | 0.117 pyre shackle (whirl), 0.181 verdict iron, 0.181 splash iron, 0.224 heat iron |
| shackle hand above shoulder | never outside the two-handed overhead holds; chains -0.013 m. verdict +0.125 and pyre +0.490 are the left fist ON the haft overhead (exempt) |
| chain -> head | 0.130 m pyre whirl (Blender straight-chain proxy), every other clip >= 0.348 |
| pops | 0.068 death, 0.066 run, 0.059 shackle (all unchanged clips); changed clips <= 0.036 (confess) |
| slide | one-shots 0, death 3.0 cm; run/walk treadmill as k2 |
| limb | 1849 pair-frames (k2 2004), shallow sleeve-on-cassock contacts, worst 3.8 cm run f0 |
| strut | 13, all the belt chain in death f90-94 at yaw +45 (unchanged from k2; a spring in game) |
| silhouette IoU | tables/sil_iou.txt |
| Godot tests (16 groups, --retries 0) | NOT RUN on k3l (the Godot slots stayed taken for over 30 min); the k3l .glb is not Godot-imported yet |

## Pages
- attack_page/attack_page.jpg: Godot, the game camera, ONE Inquisitor per shot, each cropped round him. Rows are attacks; columns are hit 0.42 at yaw 0 and 45, then the longest hold at yaw 0 and 45. The floor scenery is the game's own random level.
- silhouettes/silhouettes_hit042.jpg (0.42) and silhouettes_hold.jpg (the longest hold of each clip): flat dark (rows 1-2) and textured (rows 3-4), yaw 45 and yaw 0.
- sheets/: every 60 fps frame of the six changed clips at the game camera, plus a side view.
- items/: one page per brief item.

## Self-review
One fresh reviewer (the images and the checklist only). It passed: brand kept, brand/confess/verdict f58/f99/f99 distinct at both yaws and none on the floor, verdict floor time (about 16 frames), the confess thrust at yaw 45, the windups, the death iron, and one figure per tile. My check of each FAIL flag against the numbers:

| flag | real? | numbers / note |
|---|---|---|
| verdict gavel hold: hands at face/brim height, haft crosses the hat on screen at yaw 0 | REAL (reading) | fists 1.96 / 2.17 m against a 2.33 m hat top; 3D clearance 0.21 m, 2D 0.20 m at yaw 45. Needs the fists above the hat or the haft laid off to the side (a try laying it over his right shoulder crossed the left arm) |
| pyre: reads one-handed at chest, left hand at the mouth, haft through the brim | PARTLY | both fists ARE on the haft (2.37 / 2.26 m, hat top 2.39 m), but at the game camera they sit in front of the face, so it reads as hand-at-mouth. Needs the grip higher / further out |
| look-alikes: heat f55/splash f50 (hit), pyre f85/verdict f39 (yaw 0 hold, IoU 0.81), heat f77/confess f99 (yaw 45) | REAL | tables/sil_iou.txt |
| heat guard at the waist | PARTLY | the guard fist is at 1.48-1.51 m (chest), the forearm across, but the hanging shackle makes it read low; raise it toward the face |
| chains arc at hip height mid-sweep | REAL at f60 | shackle fist 1.52 m (0.16 under the shoulder) at f60, 1.70 m (shoulder) only by the f88 hold |
| splash hold f32 iron at the brim (yaw 0) | not this round | splash is a PASSED, untouched clip; 3D clearance 0.181 m |
| roar hit at yaw 45: altar + prompt over him | REAL | random level scenery; reshoot |
| roar iron not back behind the hip | PARTLY | head 0.23 m behind his centre, haft 47 deg down: low at the side, only a little back |
| confess f59-63 haft kick | REAL | the WIDE mid key (0.385) that keeps the butt out of his legs; needs a gentler mid key |
| brand f58 at yaw 0 merges with the robe | not this round | brand is the PASSED clip to keep |
| confess thrust reads low at yaw 0 | camera | a forward iron foreshortens at pitch 38 (head 1.55 m high in 3D) |


## Known limits
- At yaw 0 every forward-pointing iron (confess thrust, heat) foreshortens toward the camera and reads lower on screen than it is (pitch 38). The yaw 45 views show the true height.
- The pyre hold and the verdict windup share "iron up over the head in both hands", because the brief asks for both. At yaw 0 their flat silhouettes are close (IoU 0.81). In game, pyre's whirling chain overhead tells them apart; verdict's iron leans back over his left shoulder.
- Silhouette IoU is dominated by the cassock (any two poses score >= 0.3), so it is a pointer only.

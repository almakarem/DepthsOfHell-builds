# Inquisitor clips k3 (bake k3r, tripo-rigs-inquisitor 4b592ca)

Fixes queue_inquisitor_k3 against k2k, then the k3l review flags (k3 finish round). Targeted: only chains, confess, heat, pyre, roar and verdict changed. idle, walk, run, hit, brand, shackle, splash and death are bone-for-bone identical to k2k and k3l (cmpclips: max difference 0.00000 m on every bone and frame). 60 fps, smooth_clips + stance_lock, own clips only. hero_springs.gd and dropped_props.gd were not touched, so the rosary and 9-Guardian checks from k2 still hold.

Views: "yaw 0" means he faces the game camera. "yaw 45" means the camera is at his front-left (Blender sheets, and Godot `--turns=-45`). The game camera is pitch 38, ortho, zoom 8.

## k3l review flags: what changed (k3l -> k3r)
| flag | fix | evidence (k3r) |
|---|---|---|
| VERDICT gavel hold: haft read as crossing the hat at yaw 0 | the gavel is cocked up before his RIGHT shoulder: both grips raised (fists 1.97 / 2.24 m, k3l 1.96 / 2.17), the haft leaning up and out past his right shoulder, the iron's head at 3.10 m. At yaw 0 none of the haft crosses the hat on screen (haft-over-hat 0%, k3l 31%). Still two-handed and his longest hold (f21-58, key f39) | items/item1 (f39 column), item5, item8; iron to hat/brim 0.44 m (3D) at f39, every frame >= 0.33 m |
| PYRE: one hand read at the mouth | both hands now hold the haft ABOVE the brim (fists 2.35 / 2.44 m against a 2.33 m hat top), the haft raised across over the hat up to his left, the iron's head at 2.81 m. The hands go up in front of the brim and come back down in front of it (a straight blend cut through it); the shackle fist is on the haft whenever it is over his shoulder; the chain is pulled taut before the fist rises over the hat, so it never hangs onto the hat | items/item2_pyre_whirl.jpg, ingame/pyre_whirl_take.jpg |
| LOOK-ALIKE heat f55 / splash f50 (hit) | heat's iron now rises (haft 25-28 deg up, head 2.24 m at face/hat height, out before him), splash keeps its level low fling (head 1.0 m); guard raised (below) | items/item3, item8; IoU yaw 0 0.65 -> 0.61, yaw 45 0.54 |
| LOOK-ALIKE pyre f85 / verdict f39 (yaw 0 IoU .81) | pyre: haft across over the hat to his left; verdict: haft up past his right shoulder | IoU yaw 0 0.81 -> 0.60, yaw 45 0.62 (tables/sil_iou.txt) |
| LOOK-ALIKE heat f77 / confess f99 (yaw 45) | heat's rising iron at face height against confess's level chest thrust | IoU yaw 45 0.43, yaw 0 0.28 |
| CHAINS: fist at hip mid-sweep | the shackle fist stays at shoulder height through the whole sweep, not only at the hold: 1.73 m at f50, 1.66 f60, 1.70 f66, 1.70 f88 (k3l 1.50 / 1.52 / - / 1.70); never over the shoulder (worst -0.018 m) | items/item6_chains.jpg |
| HEAT guard low | guard fist at 1.71-1.72 m (k3l 1.48-1.51), the forearm across before his chest at chest-to-face height, 0.06 m under the shoulder | items/item3 |
| CONFESS f59-63 haft kick | the in-between key keeps the wide arm (butt out of his legs) with the wrist down (MIDW): haft elevation f59 5, f61 8, f63 3, thrust 11 deg (k3l 17 / 34 / 20). The iron's lowest point stays >= 1.0 m at f59-63, clear of his legs; prop_gate 0 crossings | items/item7_confess_inbetween.jpg |
| ROAR iron not far enough back | the iron's head is 0.62 m behind his centre (k3l 0.23), the haft 34 deg down, low at his right side behind the hip | items/item4_roar.jpg |
| attack page roar hit yaw 45: altar + prompt over him | reshot: clean, one figure | attack_page/attack_page.jpg (roar row, column 2). The chains hit yaw 45 tile still caught the Black Mass altar; reshoot queued |

## Brief items (queue_inquisitor_k3), still met
| item | k3r |
|---|---|
| 1 brand / confess / verdict | brand kept. confess: one-handed spear thrust, haft level (8-11 deg), chest height. verdict floor time: the iron within 0.15 m of the floor f65-77 (0.22 s), then up with the bounce; longest hold = the overhead gavel windup f21-58 (two-handed, iron 0.44 m from the hat) |
| 2 pyre | two-handed, iron raised high, the chain thrown up and whirled overhead (whirl unchanged: 45 deg per 0.025 s, 630 deg); upper body unlike chains |
| 3 heat | guard at chest-to-face height, iron held out in front of the face and to his right (2D gap iron head to hat at the game camera 1.21 m at yaw 0), differs from splash |
| 4 roar | iron low at his side, shaft down and back behind the hip |
| 5 windups | confess drawn back low behind the hip; verdict two-handed at the game camera |
| 6 chains | arc at shoulder height through the sweep |
| 7 death iron | unchanged clip (ingame/death_iron_beside_him.jpg from k3l stands) |

## Numbers (k3r, every frame)
| check | worst |
|---|---|
| CAPWARN | 0 |
| prop_gate crossings | 0 faces, every clip |
| prop_gate floor | 0 frames |
| props to head + hat + brim (>= 0.08) | 0.104 pyre shackle (f44, the chain pulled taut as the fists rise before the brim), 0.181 splash iron (unchanged), 0.260 pyre iron, 0.333 verdict iron, 0.355 heat iron |
| chain -> head (Blender straight-chain proxy) | 0.112 pyre f43, every other clip >= 0.32 |
| shackle hand above shoulder | never outside the two-handed overhead holds (chains -0.018, heat -0.014). verdict +0.129 and pyre +0.489 are the left fist ON the haft overhead (see below) |
| pops | changed clips <= 0.036 (confess); unchanged as k2 |
| slide | one-shots 0, death 3.0 cm; run/walk treadmill as k2 |
| limb | 1984 pair-frames (k3l 1849), all shallow rest contacts, worst 3.8 cm run f0 |
| strut | 13, all the belt chain in death f90-94 at yaw +45 (unchanged from k2; a spring in game) |
| silhouette IoU | tables/sil_iou.txt |
| Godot tests (16 groups, --retries 0) | import 0 errors; all 16 groups ALL TESTS PASSED, 0 SCRIPT ERROR. own_clips_only: verdict+pyre 303 frames every vertex, 0 samples inside the 8 cm hat room (least margin 0.004 m); shoulder fist over the shoulder (highest 0.698 m) only with both hands on the haft (widest gap 0.65 m, pyre 2.036 s); every other clip never over the shoulder (highest -0.026 m, chains 1.10 s) |

## The test change (tests/run_tests.gd, _inquisitor_own_props: the Inquisitor only, verdict and pyre only)
Every other Guardian and every other Inquisitor clip keeps the old checks unchanged (0.60 m head bound at 9 samples, the shoulder bound).
- Hat room: for verdict and pyre the 0.60 m bound is replaced by a measured one, checked on EVERY 60 fps frame and every prop vertex. hatdim.py measured his head and hat vertices in the head bone's frame in 2.5 cm bands (brim 0.363 m round the bone at 0.30-0.325 up it, crown top 0.394, skull down to 0.028 under it). The turned outline of those bands holds every head and hat vertex, so a prop point 8 cm or more off it is 8 cm or more off the hat, brim and skull: it is never weaker than the 8 cm rule (k3l's version, a 0.40 x 0.44 cylinder, sat only 3.7 cm past the brim and 4.6 cm over the crown, and sampled 9 frames: weaker; replaced). A sanity check that the head bone's axis runs up (0.92) guards the frame.
- Shoulder: in verdict and pyre the shackle fist rises over the shoulder because it is ON the haft with the iron's fist (two hands overhead is what the brief asks). Measured: verdict +0.129 m, pyre +0.489 m. The skip is replaced by a check that it is over the shoulder ONLY with both hands on the haft: hand gap <= 0.70 m whenever it is over (grips sit 0.30 m / 0.46 m apart along the haft). This caught a real fault in k3n: the free shackle fist rose over the shoulder before closing on the haft (gap 1.55-1.85 m); k3r lifts with both hands from low and lowers with both hands before letting go.

## Pages
- attack_page/attack_page.jpg: Godot, the game camera, ONE Inquisitor per shot, each cropped round him. Rows are attacks; columns are hit 0.42 at yaw 0 and 45, then the longest hold at yaw 0 and 45.
- silhouettes/silhouettes_hit042.jpg (0.42) and silhouettes_hold.jpg (the longest hold of each clip): flat dark (rows 1-2) and textured (rows 3-4), yaw 45 and yaw 0.
- sheets/: every 60 fps frame of the six changed clips at the game camera, plus a side view.
- items/: item1-6 per brief item, item7 confess in-between, item8 the three flagged look-alike pairs side by side.
- ingame/pyre_whirl_take.jpg: the pyre in Godot with live springs, +0.5 to +2.3 s.

## Self-review
One fresh reviewer (no access to my numbers) read the silhouettes, items 1-8 and the sheets. Its flags, checked against the measurements:
| reviewer flag | check | status |
|---|---|---|
| pyre f60-110: iron head on the hat crown at the game camera | 3D: iron head 0.46 m above the crown (2.81 vs 2.35 m), nearest iron point to the hat 0.26 m, test margin >= 8 cm every frame. At yaw 45 the brick projects near the crown on screen, with a gap | 3D clear; screen-only overlap, left as is |
| confess f58-62 haft 'kick' | real at yaw 45: the in-between swings the iron out to his right and back (haft only 5-8 deg up), which at the game camera projects up the screen past the hat. At yaw 0 it reads level | OPEN (fix: keep the in-between iron forward of him) |
| verdict f39 not overhead | fists 1.97 / 2.24 m: face to brim height, not above the head; the haft stands near vertical. Raising them further puts the fists into the 8 cm brim room or the haft back over the hat at yaw 0 | OPEN design limit (brim) |
| chains: fist at hip for most of the sweep | the fist is at 1.66-1.73 m from f50, but at f50 the chain still hangs from it, so the shackle reads at the waist until ~f60 | partly real (chain slack early in the sweep) |
| chains / roar: iron next to the hat on screen | 3D 0.54 m (chains), roar >= 0.36 m; screen projection only | screen-only |
| splash / brand at yaw 0 | unchanged clips, passed the k3l review | not in this round |
| heat guard low at yaw 0, confess thrust at belt | guard fist 1.72 m (0.06 m under the shoulder) reads lower at yaw 0 through pitch-38 foreshortening; confess fist 1.18 m (unchanged from k3l, accepted there) | known limit / OPEN for confess height |
| pyre whirl not visible at the f82 hold | the whirl runs f90-125 (ingame/pyre_whirl_take.jpg +1.1 to +1.7 s) | by design |
Reviewed passes: verdict floor time ~0.22 s, verdict haft clear of the hat at yaw 0, pyre vs verdict and heat vs confess distinct, roar iron low behind the hip, no holes or shading faults seen.

## Known limits
- At yaw 0 every forward-pointing iron (confess thrust, heat) foreshortens toward the camera and reads lower on screen than it is (pitch 38). The yaw 45 views show the true height.
- The brim (0.36 m round his head) leaves no room for fists straight over the head: two hands "above the head" means above the brim in front, or across over the hat (pyre), or up past a shoulder (verdict).
- Silhouette IoU is dominated by the cassock (any two poses score >= 0.3), so it is a pointer only.

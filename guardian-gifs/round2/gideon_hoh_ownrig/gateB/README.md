# Gideon, Hand of Heaven (fight 2), gate B: 21 clips on rig b10

Game: branch tripo-rigs-gideon-hoh, commit d3c78848. The commit changes `assets/characters/guardians/gideon_hoh/gideon_hoh_clips.glb`
and the `gideon_hoh_own` maker in tools/character_fit/gmoves_c1.py. The clips are bake k12, sampled at 60 fps. There is no gameplay wiring yet.
The cape-hem keys come from a second pass: `gates/hemfix.py` runs on the exported clips and writes a json, and the maker's `hem_pass` keys that json when `GD_HEMFIX=<json>` is set. A re-bake without the json drops that fix.

## Clips (hit times as clip fractions)
idle 3.6 loop, walk 1.3 loop, run 0.8 loop, combo 2.4 (0.32 / 0.68), throw 2.0 (0.47), catch 1.4 (0.3), parry 1.2 loop (0.5),
shieldthrow 1.8 (0.38), swordcombo 2.6 (0.26 / 0.48 / 0.74), heaven 3.6 (0.74), lunge 1.6 (0.45), javelin 1.8 (0.5), rain 3.0 (0.45),
thunderstep 1.4 (0.55), groundstorm 3.2 (0.22 / 0.72), empty 2.2 loop, prayer 4.4 (0.6), rapture 4.0 (0.6), hit 0.5, stagger 1.6, death 2.6.

## Gates: every 60 fps frame (gates/)
| gate | k8 (before) | k12 (now) |
|---|---|---|
| prop_gate crossings (pgs.txt, xr.txt) | throw: hammer through torso 695 faces and head 419 faces (f51-55). Groundstorm: hammer x hand_l | Throw 0. Only groundstorm hammer x hand_l is left, and it is the grip detector flickering (see residuals) |
| face hidden by a weapon | combo 0.29 (f54-55), javelin 0.34 (f52-54), groundstorm 0.17 (front) | Front view only: javelin 0.23 (f48), groundstorm 0.17 (f190). Game camera: none |
| CAPWARN joint caps (caps.txt) | 10 | 10, the same items: combo shoulder_back.l 33 > 30 (x3); heaven arm_across.l 6 (x1); groundstorm arm_across.l 5-6 (x6) |
| wrist/arm flip per frame (flip.txt) | combo 86, swordcombo 43, javelin 35, groundstorm 35, shieldthrow 31, throw 27 | swordcombo 43 (f40), groundstorm 35 (f129), shieldthrow 31 (f22); combo, javelin 30; throw 27 |
| rules (rules.txt) | javelin raise 142 (f42-48); tipDown swordcombo 53-57, groundstorm, heaven; raise heaven, rain | Javelin raise 93. Left: swordcombo tipDown f53-57. Deliberate: groundstorm and heaven tipDown; heaven and rain raise 124-127 |
| floor, exported mesh (floor.txt, floorq.txt) | cape hem under the floor in about 10 clips (lunge -7.1 cm, stagger -5.7, groundstorm -5.1, prayer -20) | Prayer kneel -10.8 cm (cape on the floor behind his knees); death toes -1.1 cm (2 frames); thunderstep -0.7 cm. Every other clip: 0 |
| limb (limb.txt; baseline = bind + idle f0) | lunge/javelin arm_r>trunk 6.0 cm (573 verts); prayer hand_l>legs 5.6 cm; javelin hand_r>trunk 4.5 cm | Lunge/javelin arm_r>trunk 5.6 cm (177 verts, ready pose). The prayer and javelin hand items are gone. The rest is 3.7-4 cm armour-plate nesting |
| halo (halo.txt) | (halo gate was broken: halo prop not matched) | Halo-to-body at least 8.4 cm in every clip except death, where it falls on purpose. Closest props: hammer 15.8 cm (throw f40), spear 2.3 cm (javelin f45, cock behind the head, no contact) |
| strut (strut_k11.txt) | - | STRUT_FAILS 0. Run on k11, which matches k12 in every clip except javelin, whose change is arm keys only |
| slide (slide.txt) | - | Attacks 0-0.9 cm. Parry loop 5.9 / 5.4 cm (the guard sway over the loop). Catch l 3.0 cm, run loop stride 3.6 cm |
| pop (pop.txt) | - | Largest per-frame foot moves are steps and falls: death 13.8 cm, stagger 10.3, lunge 9.1, groundstorm 8.4. Hips at most 3.3 cm per frame |
| silhouette IoU (silhouette_iou.txt) | - | Highest pair in any view 0.73 (sword1/javelin at yaw -90). Highest mean pair 0.68 (catch/sword2). No pair is above 0.85 |
| Godot 4.7 import + tests (godot_import.log, godot_tests.log) | not run | Import: 0 errors. Tests: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props. ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error |

## Pages
- sheets/: every 60 fps frame of every clip, game camera zoom 8 plus game pitch at yaw 90. The idle sheets are the k11 render, whose idle clip is bit-identical to k12 (cmpclips max diff 0).
- silhouettes_hit.jpg: each attack at its hit frame beside idle, from 5 yaws plus colour.
- godot_hits.jpg and godot/: Godot renders at the game camera (pit_shots), each attack held at its hit frame, right and left.

## What gate B part 4 changed (k8 -> k12)
- Throw: added an arc key out wide of his right shoulder (0.43) and an in-between key from the load to the arc (0.405). Added a forward key (0.455) that brings the fist through in front of his head, solved on the arc's arm branch. Result: 0 crossings and wrist flips of 27 or less.
- Combo: the hit fist is lower (face hide). Added a rise in-between (0.395). The smash is solved fresh, because otherwise the chain moved it onto a branch that crossed his legs. Result: 0 crossings, flip 86 -> 30.
- Javelin: the cock key is lower, with the spear tip slightly down so the butt clears the pauldron. The release is lower. The lift is solved fresh. Result: 0 crossings, raise 142 -> 93, flip 35 -> 30.
- Cape hem: hemfix.py measures the exported clips (glTF skinning, 4 weights a vertex). It turns spring_cape_* and cloak.* bones a few degrees at a time until the hem clears the floor, and the maker keys the result. The bake's own floor pass measured the bake mesh and missed these dips.
- Spear ready pose: fist moved out from -0.36 to -0.43 (arm_r>trunk 573 -> 177 verts). Prayer hands raised (hand_l>legs gone).
- halo_gate.py: now matches the halo prop, whose glTF node is named "halo".

## Deliberate (design, checked against gate A)
- Groundstorm: he kneels and hauls a hammer that is planted head-down on the floor. The tipDown flag at f39-128 is that attack.
- Heaven: the sword is driven point-down (tipDown f159-179). The sky hold (f58-124) and rain's raise (f59-74, f95-139) go past the 120 clip rule at 124-127 deg. Both are inside gate A's upper-arm raise cap of 140, with no CAPWARN on the shoulder.
- Props leave by scaling into the light, not by a set-down: the hammer in shieldthrow (sr_dismiss, 0.04-0.14), the shield in heaven and groundstorm (both hands on one weapon), both props in prayer (hands clasped) and in empty. Throw and javelin end empty-handed because the weapon flies. Catch brings the hammer back.

## Independent review (sheets, stills and silhouettes only) and what was done
- HIGH "shieldthrow f9-11: the hammer vanishes from his right hand": this is deliberate. The hammer is dismissed into light (SCALE r 0.04-0.14) so he can throw the shield with both arms free, and he stays empty-handed. It should get a light VFX at the dismissal. It is flagged here for the manager; the clip was not changed.
- MED "shieldthrow ends with no props": the same as above. The game has to restore the props after it, as it does after throw with catch.
- MED "props blink in and out by scale" (heaven and groundstorm shield, prayer both props): this is the design above. A light or flash VFX is suggested.
- MED "parry reads close to idle/catch": reported, not changed (silhouette IoU idle/parry 0.59, under the 0.85 limit). The motion is a design call for the manager.
- LOW throw f53->f54 snap: this is on the release (the forward key), and the wrist flip is 27 deg or less. Kept.
- LOW swordcombo f60-66, the blade behind his head on the wind-up: prop_gate shows 0 crossings, and halo clearance is 30 cm or more for the sword. Kept.
- LOW rapture's long raised hold, and the death halo rolling away: intended.
- LOW the idle sheet says "k11": confirmed to be the same clip as k12 (diff 0).
- No visible weapon passes through the body, no tearing, no cape hem through the floor, no wrist spins, and the halo stays on in every clip but death.

## Residuals and limits
- Groundstorm hammer x hand_l (f39, f125-138, f156-157): the left fist is on the haft (0-1 mm). prop_gate's grip test (slot within 2.5 cm of the haft line) flickers on the two-hand frames, and f39 and f156 are the hand arriving on the grip and leaving it. Denser keys and an off-grip approach key were tried (k9k) and made no difference.
- Wrist flips over 30: swordcombo 43 (f40, the first cut's swing), groundstorm 35 (f129, two-hand haul to level), shieldthrow 31 (f22, shield arm wind-up).
- Swordcombo tipDown f53-57: the cut's follow-through sweeps the blade down past his right leg on its way round to the low guard.
- CAPWARN 10: combo shoulder_back.l 33 against a cap of 30 (the shield arm, 3 frames); arm_across.l 5-6 against a cap of 0 in the two-hand grips of heaven and groundstorm (the left hand reaching to a weapon at his right).
- Lunge/javelin arm_r>trunk 5.6 cm (177 verts) in the spear ready pose. Moving the fist further out (-0.5) clears it (4.4 cm, 13 verts), but the torso turns and the shield arm then nests 5.4 cm (94 verts), so -0.43 was kept.
- Prayer: the cape lies up to 10.8 cm under the floor behind his knees while he kneels. The cape has 3 links and cannot fold on the floor.
- Parry loop: the feet slide 5.9 cm over the loop.
- Halo vs spear 2.3 cm (javelin f45): close but not touching.

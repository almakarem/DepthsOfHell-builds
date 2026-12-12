# Gideon (secret boss), gate B: fight-1 clips on rig b8

Game: branch tripo-rigs-gideon, commit dcbf1685. It adds `assets/characters/guardians/gideon/gideon_clips.glb` (+ .import),
the `gideon_own` maker in tools/character_fit/gmoves_c1.py and the "gideon" spec in guardian_events.py.
Clips only, no gameplay wiring. Bake k17. 60 fps.

## Clips (seconds; hit times as clip fractions)
| clip | len | hits |
|---|---|---|
| gideon_idle | 3.2 loop | |
| gideon_walk | 1.2 loop | |
| gideon_run | 0.76 loop | |
| gideon_turn | 0.9 loop | |
| gideon_block | 1.0 loop | |
| gideon_parry | 0.8 | 0.30 |
| gideon_riposte | 0.9 | 0.34 |
| gideon_oath (Oath Combo) | 2.6 | 0.30 / 0.52 / 0.80 (heavy) |
| gideon_charge (Shield Charge run) | 0.62 loop | |
| gideon_charge_hit | 1.1 | 0.25 |
| gideon_dawnarc | 2.0 | 0.48 |
| gideon_consecrate | 2.6 | 0.42 |
| gideon_lance (Lance of Light) | 2.0 | 0.55 |
| gideon_lastrites | 3.2 | 0.24 / 0.48 |
| gideon_judgement (Final Judgement) | 4.4 | shield plant 0.22, hit 0.40 |
| gideon_hit | 0.5 | |
| gideon_stagger | 1.6 | |
| gideon_kneel (fall to knee and pray) | 4.0 | shield laid down |

## Every-frame gates (gates/)
- CAPWARN (joint caps, every frame): CAPSCAN_TOTAL 0 (caps.txt)
- prop_gate: 0 crossings in all 18 clips (pgs.txt). Head clearance min: sword 9.9 cm (dawnarc f50, kneel f185), shield 11.4 cm (judgement f210)
- floor: FLOOR_TOTAL 0 (floor.txt)
- slide: max 2.5 cm (walk r, a loop stride); turn 0.02 cm, block 0, every attack 0 (slide.txt)
- pops: largest per-frame foot moves are airborne steps (z > 0.2 m): consecrate l 13 cm, stagger r 12 cm, lance r 10 cm; hips max 4 cm/frame (pop.txt)
- limb: arm>trunk 3-6 cm in every frame including idle f0 and the rest pose. This is plate nesting in the guard pose (baseline), not a crossing. One extra: lastrites f138 hand_r>trunk 3.7 cm, 1 frame (limb.txt)
- strut: STRUT_FAILS 0 (strut.txt)
- Godot import + tests (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props): 0 SCRIPT ERROR / Parse Error, ALL TESTS PASSED (godot_tests.log)

## Pages
- sheets/: every 60 fps frame of every clip, game camera zoom 8 + game pitch yaw 90
- silhouettes_hit.jpg: every attack's key pose at hit time in 5 views, IoU in gates/silhouette_iou.txt. Highest mean pairs: riposte/oath2 0.71, oath2/lance 0.67, riposte/lance 0.64; vs idle highest charge_hit 0.61
- weapon_read.jpg: idle/walk/run/turn/block/charge at game pitch, yaw 0/-45/45; the blade's flat shows at front and front-right
- closeups.jpg: up_front/up_side/lo_side/lo_front at key frames
- godot/: Godot 4.7 renders at the game camera (zoom 8), each clip held at its hit time (godot_hits.jpg is the page). For the render only, data/mobs.json got a temporary miniboss "gideon" (Evelyn's def under his id) so GuardianClips loaded his own clips; the file was restored and nothing of it is committed
- gideon_events.json: guardian_events output (hits, grunts, casts, shield drop, weapon, chains, cloak)

## Independent review (lesson 13) and what was done
Reviewer subagent got only the sheets and the checklist. Its flags, each checked:
- judgement f239->f240 and consecrate f59->f60 "one-frame pops": false. Those are sheet-page boundaries; the frames are continuous (checked side by side) and the pop gate shows hips <= 4 cm/frame.
- blade "at the face" in judgement hold, charge couch, lance windup, stagger: the measured minimum blade-to-head distance in those clips is 28.7 / 59 / 46.7 / 61 cm. The closeups show the blade in front of the face in depth, not touching. All clips stay >= 9.9 cm (rule 8 cm).
- brief blade passes near the head (consecrate, parry, riposte, dawnarc, oath3 shield): measured >= 9.9 cm sword, >= 11.4 cm shield. Pass.
- weapon read: the sword foreshortens in thrusts aimed at the camera (riposte, charge, charge_hit) and at yaw -45 (his back side) in idle/walk/run. At yaw 0 and +45 the flat shows. Kept.
- dawnarc windup: the sword is low behind his right leg for about 35 frames. This is the anticipation of the rising arc (low to high). Kept, a design call for the manager.
- silhouettes: riposte vs oath2 is the closest pair (0.71 mean IoU). Reported, not changed.
- hit react is small (0.5 s flinch); stagger carries the big reaction. lastrites end f179->f180 is continuous (hips <= 2.4 cm/frame).
- kneel: the shield is laid on the floor on purpose (guardian_events drops handslot.l -> shield).
- Checklist (b) holes, (c) cape moves, (d) shading, (g) free arm, joints, grips, feet: reviewer found nothing.

## Fixes made during gate B (before the review)
- Export was sampled at 24 fps (gideon is not in gmoves.load's 60 fps list), giving elbow spikes. Fixed: the maker sets scene fps 60.
- Prop crossings (consecrate, dawnarc, kneel shield, lastrites, oath) rerouted. prop_clear pass added (shoulder/wrist turns, cap-checked, eased).
- Slides in turn, block and lastrites fixed. lastrites shoulder_back cap fixed.

## Notes for wiring (not done here)
- turn and block are loops, but the game's looping list does not have them yet.
- data/guardian_events/gideon.json is not in the game: with gideon not wired, the clip_events test fails on it. Copy gideon_events.json there when he is wired.
- The spring_cape bones are not keyed (springs run in game); the cloak hinge is keyed.

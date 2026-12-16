# Tripo mobs: progress log (manager)

Game branch `tripo-mobs` in DepthsOfHell. A model is merged only after the coordinator's pass. Nothing goes into `tripo-rigs` without AMSA's approval.

| Code | Mob(s) | State | Game commit merged | Builds folder |
|---|---|---|---|---|
| MB3 | Madeleine (nun) | passed, merged | 7f207396 (round 3) | MB3/ |
| MB4 | soldier, knight | passed, merged; face-occlusion fix round open (spear shaft) | in 689c4f69 | MB4/ |
| MB5 | Fallen Reaver | passed (skin was the review key light), merged | 689c4f69 | MB5/ |
| MB6 | tormentor, huntsman, oathbreaker | passed, merged; floor variants merged; Rend re-key + one-shot floor pass merged; Huntsman Volley/Death face exceptions named | 47fc2f5c, 347cb148 (variants), 1345c3c3 (Rend) | MB6/, MB6/rend/ |
| MB7 | lost_soul, gloom, rain_wraith | passed, merged; lost_soul held opaque under ghost alpha | 8d276da7 | MB7/ |
| MB8 | (see MB8/) | passed, merged | in 2cc13dbb | MB8/ |
| MB9 | larder_rat | passed, merged | 86441ce2 | MB9/ |
| MB10 | imp | passed, merged | 25e2f595 | MB10/ |
| MB11 | harpy | passed, merged | 8c7d72e8 | MB11/ |
| O-M1 | olivier_collector, olivier_miser | passed, merged (1.2 m fix) | 50b9b929 | O_M1/ |
| O-M2 | olivier_beggar, olivier_waster | passed, merged; height fix in its own branch | 224f942b | O_M2/ |
| X4 | glutton | round 3 passed, merged | d62279d9 | X4/ |
| X5 | executor | round 3 passed (Sweep f100 accepted minor), merged | 016fdb20 | X5/ |
| X9 | possessed | passed, merged (ghost alpha) | 80396421 | X9/ |
| MB2 | cultist, druid, candle_bearer, confessor, drowned_monk | round 2 passed (sleeves, recolours, censer, face fixes), merged | c82bf381 | MB2/, MB2/sleeves_r2/ |
| MB1 | skel_minion, skel_warrior, skel_rogue, ossuary_swarm | round 2 passed, merged; skeletons x1.15 (swarm kept small) | 87b5e252, f4d87594 | MB1/, MB1/round2/ |
| X1 | maw | passed, merged; rat test made self-contained | be8d33a6, 7b435b01 | X1/ |
| X8 | mired_soul | round 2 passed, sink check fixed, merged (Godot bone probe re-run owed) | b969a3dd | X8/ |
| X3 | watcher | passed, merged; float take clean | 980e4ac5, 49ad413a | X3/, X3/ingame/float/ |
| X6 | flagellant | round 2 passed (stiff death pose accepted minor), merged | 8d39d6ca | X6/ |
| X2, X7 | mimic, cherub | not started (waiting on RAM) | | |

Shared work: 60 fps clip import (fps60/), height audit (heights/), face_occlusion.py (shields excluded).
Known standing test failure: Olivier's Hook chain test "a miss: the chain drops slack onto the floor" (in Olivier's kit, not a mob).

tripo-mobs pushed at 7b435b01 (2026-12-16): full wave test ALL PASSED, 519 ok, 0 errors, 0 track warnings. Heights (x1.15 humanoids, reaver 1.30, glutton 1.40, executor 1.40) in tripo-mobs-heights, not merged yet.

# Tripo mobs: progress log (manager)

Game branch `tripo-mobs` in DepthsOfHell. A model is merged only after the coordinator's pass. Nothing goes into `tripo-rigs` without AMSA's approval.

| Code | Mob(s) | State | Game commit merged | Builds folder |
|---|---|---|---|---|
| MB3 | Madeleine (nun) | passed, merged | 7f207396 (round 3) | MB3/ |
| MB4 | soldier, knight | passed, merged; face-occlusion round passed; knight Bash/Slash snap fix passed (0 snaps); shield-upright tweak passed (taken locally as 4806cab3, pushes with the rat fix) | in 689c4f69, b88a1c6c (face), fe393b46 (snaps) | MB4/, MB4/snaps/, MB4/snaps/r2/ |
| MB5 | Fallen Reaver | passed (skin was the review key light), merged | 689c4f69 | MB5/ |
| MB6 | tormentor, huntsman, oathbreaker | passed, merged; floor variants merged; Rend re-key + one-shot floor pass merged; Huntsman Volley/Death face exceptions named; Death right fist on the floor (heights round); shared-texture round in progress | 47fc2f5c, 347cb148 (variants), 1345c3c3 (Rend), 836e5195 | MB6/, MB6/rend/ |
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
| X8 | mired_soul | round 2 passed, sink check fixed, merged (Godot bone probe re-run owed; Rise dark square near the hand open) | b969a3dd | X8/ |
| X3 | watcher | passed, merged; float take clean | 980e4ac5, 49ad413a | X3/, X3/ingame/float/ |
| X6 | flagellant | round 2 passed (stiff death pose accepted minor), merged | 8d39d6ca | X6/ |
| X2 | reliquary_mimic | round 2 passed (1.4 m, warmer paint, Pounce/Snap silhouettes; Idle/Walk/Hit alike accepted minor; classic reliquary gems amber), merged | 04a799da | X2/, X2/r2/ |
| X7 | hollow_cherub | round 2 passed (Triple/Light silhouettes by the wings; weak arm read at z8 accepted minor, shoulder cap kept at 90), merged | 1d39e072 | X7/, X7/r2/ |

Shared work: 60 fps clip import (fps60/), height audit (heights/), face_occlusion.py (shields excluded).
Known standing test failure: Olivier's Hook chain test "a miss: the chain drops slack onto the floor" (in Olivier's kit, not a mob).

tripo-mobs pushed at 7b435b01 (2026-12-16): full wave test ALL PASSED, 519 ok, 0 errors, 0 track warnings. Heights (x1.15 humanoids, reaver 1.30, glutton 1.40, executor 1.40) in tripo-mobs-heights, not merged yet.

tripo-mobs pushed at 1d39e072 (2026-12-16): heights 836e5195, X2 04a799da, MB4 snaps fe393b46, X7 1d39e072. Last run ALL PASSED, 437 ok, 0 errors, 0 track warnings.
All 34 regular mobs in mobs.json have a New body under Mob look; none is left on classic. Olivier's adds: beggar and waster on O-M2, collector and miser on O-M1.

Since then (2026-12-16..21), all passed by the coordinator:
- Larder Rat arrive/eat fix fa909003; MB6 shared textures 846aa270; polish merge 3189f0a5 (MB10 tail, ghost shadows/lift, X6 classic hood, X8 Rise plug); X8 probe and X4 clean shot (e0dd22d).
- Olivier P2 hitch: MobModels.warm() for his adds 4da3b8a3. Game-wide warm-up 65562117: each floor loads every mob it can spawn (tables, room events, ability summons, Guardian/boss adds) under the fade.
- tripo-rigs fast-forwarded (AMSA's merge card): 4da3b8a3, then 65562117.
- Floor variants wiring 6455716c ("floors" block keyed c<N>/<circle>-<floor>, paint, held_tint, held_add); share_tex for MB7/MB2 481b6247 (-19.8 MB); mob_tex_shared guard fad2574a.
- C2 floor variants 7299ab3f (floor_variants/c2/, lineup r2): skel_warrior/skel_rogue slate bone + collar, knight ink tabard, cultist ink robe + scroll, drowned lost_soul 2-3, soldier court and 2-5 verdict tabards; MB1/MB4 textures shared. tripo-rigs d63ee2e7 (AMSA's C2 card), with the olivier_collateral test holding the Collectors still during the coin-mint wait.
- C3 floor variants (floor_variants/c3/): tormentor 3-1 mud + rigid oilcloth hood, lost_soul 3-1 mire mud + dried band. Merged into tripo-mobs; tripo-rigs = tripo-mobs = 1fbd6f0c (AMSA's C3 card; gate run 1241 ok, 3 two-tree flakes). The floor-variant batch is complete.

Open:
- Optional: Infinite threaded segment prefetch (segments build and spawn on one frame; Guardian adds and lair bosses are already warmed).
- Collector SackSwing clip unwired (olivier_pusher.gd needs a move).
- rain_wraith dark on floor 8 (accepted).
- Known two-tree flakes: Abbess water crook (0.058 m), "the vaults stand apart", olivier_worth gold-half/plate checks.

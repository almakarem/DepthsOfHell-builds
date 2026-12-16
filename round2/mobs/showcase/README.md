# Mob showcase: the new mob bodies in game (Mob look: New)

Four in-game takes, 60 fps, at the game camera (zoom 8; a few close passes at zoom 5), under each floor's own lamps (no review key light). Shot with main.gd `--scenario=mob_showcase` (branch tripo-mobs-showcase), Godot --write-movie --fixed-fps 60, encoded H.264 yuv420p CRF 20. Each mob: idle, walk, run (if it has one), each attack through the fight's own _begin_attack (its game rate, telegraph, dash/leap/dive), a heavy hit (HitReact) and its death (a killing blow). A caption names the mob (name and id), the step, and in [brackets] the clip the AnimationPlayer is playing at that frame. Pairs (a+b) play side by side to keep the Third Circle reel short.

## First Circle mobs: `c1_mobs.mp4`

- Floor: index 3 (1-4), the floor's biggest room. Duration 1:43, 88 MB (full, 1280x720 CRF 20) / 16 MB (`c1_mobs_small.mp4`, CRF 29).
- Scale shots: Ajvar beside Damned Minion, Oathless Knight, Fallen Reaver, Imp; then Fanatical Cultist, Damned Huntsman, Blighted Druid, Lost Soul. Close passes (zoom 5): knight, cultist.
- Contact sheet: `c1_mobs_contact.jpg` (one frame per step).

| time | mob | step | clip |
|---|---|---|---|
| 0:00.1 | scale | skel_minion,knight,reaver,imp |  |
| 0:03.1 | scale | cultist,huntsman,druid,lost_soul |  |
| 0:06.1 | skel_minion | idle (Idle_Combat) | own/Idle |
| 0:07.1 | skel_minion | walk 0.76 m/s | own/Walk |
| 0:08.4 | skel_minion | run 3.24 m/s | own/Run |
| 0:09.6 | skel_minion | attack 'slash' (1H_Melee_Attack_Slice_Diagonal) | own/Slash |
| 0:11.0 | skel_minion | hit (Hit_B) | own/Hit |
| 0:11.7 | skel_minion | death (Death_C_Skeletons) | own/Death |
| 0:14.2 | skel_warrior | idle (Idle_Combat) | own/Idle |
| 0:15.2 | skel_warrior | walk 0.86 m/s | own/Walk |
| 0:16.5 | skel_warrior | run 3.63 m/s | own/Run |
| 0:17.7 | skel_warrior | attack 'chop' (1H_Melee_Attack_Chop) | own/Chop |
| 0:19.4 | skel_warrior | attack 'jump_chop' (1H_Melee_Attack_Jump_Chop) | own/JumpChop |
| 0:21.2 | skel_warrior | hit (Hit_B) | own/Hit |
| 0:21.9 | skel_warrior | death (Death_C_Skeletons) | own/Death |
| 0:24.4 | skel_rogue | idle (Idle_Combat) | own/Idle |
| 0:25.4 | skel_rogue | walk 0.76 m/s | own/Walk |
| 0:26.8 | skel_rogue | run 3.24 m/s | own/Run |
| 0:28.0 | skel_rogue | attack 'lunge' (Dualwield_Melee_Attack_Stab) | own/Lunge |
| 0:29.3 | skel_rogue | attack 'cut' (Dualwield_Melee_Attack_Slice) | own/Cut |
| 0:30.4 | skel_rogue | hit (Hit_B) | own/Hit |
| 0:31.1 | skel_rogue | death (Death_C_Skeletons) | own/Death |
| 0:33.6 | huntsman | idle (Idle) | own/Idle |
| 0:34.6 | huntsman | walk 0.92 m/s | own/Walk |
| 0:36.0 | huntsman | run 3.57 m/s | own/Run |
| 0:37.2 | huntsman | attack 'arrow' (1H_Ranged_Shoot) | own/Shoot |
| 0:38.6 | huntsman | attack 'volley' (1H_Ranged_Shoot) | own/Volley |
| 0:40.4 | huntsman | hit (Hit_B) | own/Hit |
| 0:41.1 | huntsman | death (Death_B) | own/Death |
| 0:43.4 | reaver | idle (2H_Melee_Idle) | own/Idle |
| 0:44.4 | reaver | walk 0.76 m/s | own/Walk |
| 0:45.7 | reaver | run 2.49 m/s | own/Run |
| 0:47.0 | reaver | attack 'cleave' (2H_Melee_Attack_Chop) | own/Cleave |
| 0:48.9 | reaver | attack 'rush' (Running_A) | own/Rush |
| 0:50.5 | reaver | hit (Hit_B) | own/Hit |
| 0:51.2 | reaver | death (Death_B) | own/Death |
| 0:54.1 | imp | idle (Idle_Combat) | own/Idle |
| 0:55.1 | imp | walk 0.30 m/s | own/Walk |
| 0:56.4 | imp | run 0.30 m/s | own/Run |
| 0:57.7 | imp | attack 'spit' (Throw) | own/Spit |
| 0:58.8 | imp | attack 'claw' (Unarmed_Melee_Attack_Punch_A) | own/Claw |
| 0:59.8 | imp | hit (Hit_B) | own/Hit |
| 1:00.5 | imp | death (Death_A) | own/Death |
| 1:03.4 | knight | idle (Idle) | own/Idle |
| 1:04.4 | knight | walk 0.75 m/s | own/Walk |
| 1:05.7 | knight | run 2.09 m/s | own/Run |
| 1:07.0 | knight | attack 'slash' (1H_Melee_Attack_Slice_Diagonal) | own/Slash |
| 1:08.4 | knight | attack 'bash' (Block_Attack) | own/Bash |
| 1:09.5 | knight | hit (Hit_B) | own/Hit |
| 1:10.2 | knight | death (Death_A) | own/Death |
| 1:13.2 | cultist | idle (Idle) | own/Idle |
| 1:14.2 | cultist | walk 0.53 m/s | own/Walk |
| 1:15.5 | cultist | run 1.45 m/s | own/Run |
| 1:16.7 | cultist | attack 'bolt' (Spellcast_Shoot) | own/CastShoot |
| 1:18.0 | cultist | attack 'hellfire' (Spellcast_Raise) | own/CastRaise |
| 1:19.8 | cultist | hit (Hit_B) | own/Hit |
| 1:20.5 | cultist | death (Death_A) | own/Death |
| 1:23.4 | druid | idle (Idle) | own/Idle |
| 1:24.4 | druid | walk 0.53 m/s | own/Walk |
| 1:25.7 | druid | run 1.45 m/s | own/Run |
| 1:27.0 | druid | attack 'mend' (Spellcast_Raise) | own/CastRaise |
| 1:28.6 | druid | attack 'bramble' (Spellcast_Long) | own/CastLong |
| 1:30.4 | druid | hit (Hit_B) | own/Hit |
| 1:31.1 | druid | death (Death_A) | own/Death |
| 1:34.0 | lost_soul | idle (Idle_B) | own/Float |
| 1:35.0 | lost_soul | walk 1.00 m/s | own/Float_Drift |
| 1:36.3 | lost_soul | run 3.00 m/s | own/Float_Fast |
| 1:37.5 | lost_soul | attack 'wail' (Spellcast_Summon) | own/Wail |
| 1:39.0 | lost_soul | hit (Hit_B) | own/Hit |
| 1:39.8 | lost_soul | death (Death_A) | own/Death |

## Second Circle mobs: `c2_mobs.mp4`

- Floor: index 7 (2-2), the floor's biggest room (the storm's lightning flashes are the floor's own). Duration 1:16, 81 MB (full, 1280x720 CRF 20) / 15 MB (`c2_mobs_small.mp4`, CRF 29).
- Scale shots: Ajvar beside Soldier of the Law, Tormentor, Executor of Sentences, Gloom; then Watcher of the Law, Oathbreaker, Storm Harpy (at her hover height). Close passes (zoom 5): watcher, executor.
- Contact sheet: `c2_mobs_contact.jpg` (one frame per step).

| time | mob | step | clip |
|---|---|---|---|
| 0:00.1 | scale | soldier,tormentor,executor,gloom |  |
| 0:03.1 | scale | watcher,oathbreaker,harpy |  |
| 0:06.1 | soldier | idle (Idle) | own/Idle |
| 0:07.1 | soldier | walk 0.72 m/s | own/Walk |
| 0:08.4 | soldier | run 1.99 m/s | own/Run |
| 0:09.6 | soldier | attack 'thrust' (1H_Melee_Attack_Stab) | own/Thrust |
| 0:10.9 | soldier | attack 'shove' (Block_Attack) | own/Shove |
| 0:12.2 | soldier | hit (Hit_B) | own/Hit |
| 0:12.8 | soldier | death (Death_A) | own/Death |
| 0:15.8 | tormentor | idle (Idle) | own/IdleT |
| 0:16.8 | tormentor | walk 0.92 m/s | own/WalkT |
| 0:18.1 | tormentor | run 3.57 m/s | own/RunT |
| 0:19.3 | tormentor | attack 'hook' (Throw) | own/HookThrow |
| 0:21.1 | tormentor | attack 'lash' (1H_Melee_Attack_Slice_Diagonal) | own/Lash |
| 0:22.3 | tormentor | hit (Hit_B) | own/HitT |
| 0:23.0 | tormentor | death (Death_A) | own/Death |
| 0:25.3 | oathbreaker | idle (Idle_B) | own/Idle |
| 0:26.3 | oathbreaker | walk 0.92 m/s | own/Walk |
| 0:27.6 | oathbreaker | run 3.57 m/s | own/Run |
| 0:28.9 | oathbreaker | attack 'rend' (1H_Melee_Attack_Chop) | own/Rend |
| 0:30.2 | oathbreaker | hit (Hit_B) | own/Hit |
| 0:30.9 | oathbreaker | death (Death_A) | own/Death |
| 0:33.2 | watcher | idle (Idle) | own/Idle |
| 0:34.2 | watcher | walk 3.38 m/s | own/Drift |
| 0:35.5 | watcher | attack 'edict' (Spellcast_Raise) | own/Edict |
| 0:37.3 | watcher | attack 'stare' (Spellcast_Shoot) | own/Stare |
| 0:38.6 | watcher | hit (Hit_B) | own/Hit |
| 0:39.7 | watcher | death (Death_A) | own/Death |
| 0:43.2 | gloom | idle (Idle) | own/Float |
| 0:44.2 | gloom | walk 1.00 m/s | own/Float_Drift |
| 0:45.5 | gloom | run 3.00 m/s | own/Float_Fast |
| 0:46.7 | gloom | attack 'brush' (Unarmed_Melee_Attack_Punch_A) | own/Claw |
| 0:47.9 | gloom | hit (Hit_B) | own/Hit |
| 0:48.7 | gloom | death (Death_A) | own/Death |
| 0:51.8 | harpy | idle (Idle) | own/Hover |
| 0:52.8 | harpy | fly 3.00 m/s | own/Fly |
| 0:54.2 | harpy | attack 'dive' (Jump_Full_Long) | own/Fly |
| 0:56.1 | harpy | attack 'rake' (1H_Melee_Attack_Slice_Horizontal) | own/Rake |
| 0:57.1 | harpy | walk 0.69 m/s | own/Walk |
| 0:58.9 | harpy | hit (Hit_B) | own/Hit |
| 0:59.6 | harpy | death (Death_A) | own/Death |
| 1:02.3 | executor | idle (2H_Melee_Idle) | own/Idle |
| 1:03.3 | executor | walk 0.57 m/s | own/Walk |
| 1:04.6 | executor | run 1.91 m/s | own/Run |
| 1:05.9 | executor | attack 'behead' (2H_Melee_Attack_Chop) | own/Behead |
| 1:08.8 | executor | attack 'sweep' (2H_Melee_Attack_Slice) | own/Sweep |
| 1:11.3 | executor | hit (Hit_B) | own/Hit |
| 1:12.2 | executor | death (Death_B) | own/Death |

## Third Circle mobs: `c3_mobs.mp4`

- Floor: index 13 (3-2), the floor's biggest room. Duration 2:02, 83 MB (full, 1280x720 CRF 20) / 17 MB (`c3_mobs_small.mp4`, CRF 29).
- Scale shots: Ajvar beside Glutton, Penitent Sister, Maw, Larder Rat; then Swill Hound, Hollow Cherub, Flagellant, Confessor. Pairs a+b play side by side (captions left/right). Close passes (zoom 5): flagellant+glutton, madeleine+penitent_sister_summon.
- Contact sheet: `c3_mobs_contact.jpg` (one frame per step).

| time | mob | step | clip |
|---|---|---|---|
| 0:00.1 | scale | glutton,penitent_sister,maw,larder_rat |  |
| 0:03.1 | scale | swill_hound,hollow_cherub,flagellant,confessor |  |
| 0:06.1 | mired_soul | sunk |  |
| 0:06.1 | rain_wraith | idle (Idle) | own/Float |
| 0:06.6 | mired_soul | rise (Spawn_Ground) | own/Rise |
| 0:07.1 | rain_wraith | walk 1.00 m/s | own/Float_Drift |
| 0:07.9 | mired_soul | idle (Idle) | own/Idle |
| 0:08.4 | rain_wraith | run 3.00 m/s | own/Float_Fast |
| 0:08.9 | mired_soul | walk 2.07 m/s | own/Drift |
| 0:09.6 | rain_wraith | attack 'sleet' (Spellcast_Shoot) | own/Cast |
| 0:10.0 | mired_soul | run 3.45 m/s | own/Drift |
| 0:11.1 | rain_wraith | attack 'touch' (Unarmed_Melee_Attack_Punch_A) | own/Claw |
| 0:11.2 | mired_soul | attack 'grasp' (Spellcast_Raise) | own/Grasp |
| 0:12.2 | rain_wraith | hit (Hit_B) | own/Hit |
| 0:13.1 | rain_wraith | death (Death_A) | own/Death_Low |
| 0:13.1 | mired_soul | attack 'claw' (Unarmed_Melee_Attack_Punch_A) | own/Claw |
| 0:14.3 | mired_soul | hit (Hit_B) | own/Hit |
| 0:15.2 | mired_soul | death (Death_B) | own/Death |
| 0:18.4 | swill_hound | idle (Idle) | own/Idle |
| 0:19.4 | swill_hound | walk 2.22 m/s | own/Walk |
| 0:20.4 | swill_hound | run 5.74 m/s | own/Run |
| 0:21.5 | swill_hound | attack 'lunge' (Running_A) | own/Lunge |
| 0:22.9 | swill_hound | attack 'bite' (Unarmed_Melee_Attack_Punch_A) | own/Bite |
| 0:24.0 | swill_hound | hit (Hit_B) | own/Hit |
| 0:24.8 | swill_hound | death (Death_A) | own/Death |
| 0:27.4 | penitent_sister | idle (Idle) | own/Idle |
| 0:28.4 | penitent_sister | walk 0.46 m/s | own/Walk |
| 0:29.8 | penitent_sister | run 1.59 m/s | own/Run |
| 0:31.0 | penitent_sister | attack 'charge' (Running_A) | own/Run_Charge |
| 0:32.4 | penitent_sister | attack 'claw' (1H_Melee_Attack_Slice_Diagonal) | own/Claw |
| 0:33.8 | penitent_sister | hit (Hit_B) | own/Hit |
| 0:34.5 | penitent_sister | death (Death_B) | own/Death |
| 0:37.4 | flagellant | idle (Idle) | own/Idle |
| 0:37.4 | glutton | idle (Idle) | own/Idle |
| 0:38.4 | flagellant | walk 0.64 m/s | own/Walk |
| 0:38.4 | glutton | walk 0.51 m/s | own/Walk |
| 0:39.7 | flagellant | run 2.82 m/s | own/Run |
| 0:39.7 | glutton | run 1.61 m/s | own/Run |
| 0:40.9 | flagellant | attack 'scourge' (1H_Melee_Attack_Chop) | own/Scourge |
| 0:40.9 | glutton | attack 'belly' (2H_Melee_Attack_Chop) | own/Belly |
| 0:42.8 | flagellant | attack 'whip' (1H_Melee_Attack_Slice_Horizontal) | own/Whip |
| 0:42.8 | glutton | attack 'maul' (2H_Melee_Attack_Slice) | own/Maul |
| 0:44.1 | flagellant | hit (Hit_B) | own/Hit |
| 0:44.4 | glutton | hit (Hit_B) | own/Hit |
| 0:44.9 | flagellant | death (Death_A) | own/Death |
| 0:45.1 | glutton | death (Death_A) | own/Death |
| 0:48.2 | larder_rat | idle (Idle) | own/Idle |
| 0:48.2 | ossuary_swarm | idle (Idle) | own/Idle |
| 0:49.2 | larder_rat | walk 0.52 m/s | own/Walk |
| 0:49.2 | ossuary_swarm | walk 0.37 m/s | own/Walk |
| 0:50.5 | larder_rat | run 7.97 m/s | own/Run |
| 0:50.5 | ossuary_swarm | run 1.55 m/s | own/Run |
| 0:51.6 | larder_rat | attack 'nibble' (Unarmed_Melee_Attack_Punch_A) | own/Bite |
| 0:51.8 | ossuary_swarm | attack 'rattle' (Unarmed_Melee_Attack_Punch_A) | own/Slash |
| 0:52.5 | larder_rat | hit (Hit_B) | own/Hit |
| 0:52.8 | ossuary_swarm | hit (Hit_B) | own/Hit |
| 0:53.2 | larder_rat | death (Death_A) | own/Death |
| 0:53.5 | ossuary_swarm | death (Death_A) | own/Death |
| 0:56.0 | maw | idle (Idle) | own/Idle |
| 0:56.0 | hollow_cherub | idle (Idle) | own/Hover |
| 0:57.0 | hollow_cherub | walk 1.00 m/s | own/Fly |
| 0:57.4 | maw | attack 'swallow' (Spellcast_Long) | own/Swallow |
| 0:58.7 | hollow_cherub | attack 'triple' (Spellcast_Shoot) | own/Triple |
| 0:59.4 | maw | attack 'snap' (Unarmed_Melee_Attack_Punch_A) | own/Snap |
| 1:00.3 | hollow_cherub | attack 'light' (Spellcast_Shoot) | own/Light |
| 1:00.7 | maw | hit (Hit_B) | own/Hit |
| 1:01.5 | hollow_cherub | hit (Hit_B) | own/Hit |
| 1:01.6 | maw | death (Death_A) | own/Death |
| 1:02.4 | hollow_cherub | death (Death_A) | own/Death |
| 1:05.3 | candle_bearer | idle (Idle) | own/Idle |
| 1:05.3 | confessor | idle (Idle) | own/Idle |
| 1:06.3 | candle_bearer | walk 0.53 m/s | own/Walk |
| 1:06.3 | confessor | walk 0.53 m/s | own/Walk |
| 1:07.6 | candle_bearer | run 1.45 m/s | own/Run |
| 1:07.6 | confessor | run 1.45 m/s | own/Run |
| 1:08.8 | candle_bearer | attack 'kindle' (Spellcast_Raise) | own/CastRaise |
| 1:08.8 | confessor | attack 'confess' (Spellcast_Long) | own/CastLong |
| 1:10.4 | candle_bearer | attack 'candle' (1H_Melee_Attack_Chop) | own/Chop |
| 1:10.8 | confessor | attack 'rod' (1H_Melee_Attack_Chop) | own/Chop |
| 1:11.5 | candle_bearer | hit (Hit_B) | own/Hit |
| 1:11.9 | confessor | hit (Hit_B) | own/Hit |
| 1:12.2 | candle_bearer | death (Death_A) | own/Death |
| 1:12.6 | confessor | death (Death_A) | own/Death |
| 1:15.5 | reliquary_mimic | disguised |  |
| 1:16.5 | reliquary_mimic | wake (Jump_Land) | own/Wake |
| 1:17.4 | reliquary_mimic | idle (Idle) | own/Idle |
| 1:18.4 | reliquary_mimic | walk 0.98 m/s | own/Walk |
| 1:19.7 | reliquary_mimic | run 5.46 m/s | own/Run |
| 1:20.7 | reliquary_mimic | attack 'pounce' (Jump_Full_Long) | own/Pounce |
| 1:22.9 | reliquary_mimic | attack 'snap' (Unarmed_Melee_Attack_Punch_A) | own/Snap |
| 1:24.5 | reliquary_mimic | hit (Hit_B) | own/Hit |
| 1:25.3 | reliquary_mimic | death (Death_A) | own/Death |
| 1:28.5 | drowned_monk | sunk |  |
| 1:28.5 | possessed | idle (Idle) | own/Float |
| 1:29.0 | drowned_monk | rise (Spawn_Ground) |  |
| 1:29.5 | possessed | walk 2.95 m/s | own/Drift |
| 1:30.1 | drowned_monk | idle (Idle) | own/Idle |
| 1:30.5 | possessed | run 4.70 m/s | own/Drift |
| 1:31.1 | drowned_monk | walk 0.58 m/s | own/Walk |
| 1:31.5 | possessed | attack 'shade' (Spellcast_Shoot) | own/Shade |
| 1:32.4 | drowned_monk | run 1.60 m/s | own/Run |
| 1:33.0 | possessed | attack 'touch' (Unarmed_Melee_Attack_Punch_A) | own/Touch |
| 1:33.6 | drowned_monk | attack 'drown' (Spellcast_Raise) | own/CastRaise |
| 1:34.2 | possessed | hit (Hit_B) | own/Hit |
| 1:35.0 | possessed | death (Death_A) | own/Death |
| 1:35.4 | drowned_monk | attack 'censer' (2H_Melee_Attack_Chop) | own/CenserSwing |
| 1:36.8 | drowned_monk | hit (Hit_B) | own/Hit |
| 1:37.5 | drowned_monk | death (Death_B) | own/Death |
| 1:40.5 | madeleine | idle (Nun_Idle) | own/Nun_Idle |
| 1:40.5 | penitent_sister_summon | idle (Idle) | own/Idle |
| 1:41.5 | madeleine | walk 1.00 m/s | own/Nun_Glide |
| 1:41.5 | penitent_sister_summon | walk 0.44 m/s | own/Walk |
| 1:42.8 | penitent_sister_summon | run 1.52 m/s | own/Run |
| 1:43.1 | madeleine | attack 'censer_swing' (Censer_Swing) | own/Censer_Swing |
| 1:44.0 | penitent_sister_summon | hit (Hit_B) | own/Hit |
| 1:44.7 | penitent_sister_summon | death (Death_A) | own/Death |
| 1:44.9 | madeleine | attack 'censer_spin' (Censer_Spin_Start) | own/Censer_Spin_Start |
| 1:46.3 | madeleine | attack 'censer_spin' (Censer_Spin_Start) spinning | own/Censer_Spin |
| 1:47.2 | madeleine | attack 'rosary' (Rosary_Cast) | own/Rosary_Cast |
| 1:49.4 | madeleine | attack 'hymn' (Hymn_Sing) | own/Hymn_Sing |
| 1:52.0 | madeleine | attack 'choir' (Pray) | own/Pray |
| 1:55.7 | madeleine | attack 'incense' (Incense_Wave) | own/Incense_Wave |
| 1:58.3 | madeleine | hit (Hit_B) | own/Nun_Reel |
| 1:59.8 | madeleine | death (Lie_Death) | own/Lie_Death |

## Olivier's adds: `olivier_adds.mp4`

- Floor: index 1 (1-2): Olivier has no floor yet, so his adds are shot on the First Circle floor the O-M takes used (an unseen Olivier test spawn is their master). Duration 0:41, 32 MB (full, 1280x720 CRF 20) / 6 MB (`olivier_adds_small.mp4`, CRF 29).
- Scale shot (zoom 6): Ajvar beside Beggar Soul, Waster, Miser, Debt Collector. Close passes (zoom 5): miser, collector. Their own moves are played as their scripts play them (Plead + IdlePlead, Fling, Push, Grab); the Collector's SackSwing is shown too but is not played by the game yet (captioned so).
- Contact sheet: `olivier_adds_contact.jpg` (one frame per step).

| time | mob | step | clip |
|---|---|---|---|
| 0:00.1 | scale | olivier_beggar,olivier_waster,olivier_miser,olivier_collector |  |
| 0:03.1 | olivier_beggar | idle (Idle) | own/Idle |
| 0:04.1 | olivier_beggar | walk 0.38 m/s | own/Walk |
| 0:05.7 | olivier_beggar | move | own/Plead |
| 0:07.6 | olivier_beggar | plead loop | own/IdlePlead |
| 0:09.5 | olivier_beggar | hit (Hit_B) | own/Hit |
| 0:10.3 | olivier_beggar | death (Death_A) | own/Death |
| 0:13.2 | olivier_waster | idle (Idle) | own/Idle |
| 0:14.2 | olivier_waster | walk 0.38 m/s | own/Walk |
| 0:15.5 | olivier_waster | run 1.71 m/s | own/Run |
| 0:16.8 | olivier_waster | move | own/Fling |
| 0:18.4 | olivier_waster | hit (Hit_B) | own/Hit |
| 0:19.2 | olivier_waster | death (Death_A) | own/Death |
| 0:22.1 | olivier_miser | idle (Idle) | own/IdleFree |
| 0:23.1 | olivier_miser | walk 0.30 m/s | own/WalkFree |
| 0:24.8 | olivier_miser | move | own/Push |
| 0:26.8 | olivier_miser | hit (Hit_B) | own/Hit |
| 0:27.5 | olivier_miser | death (Death_A) | own/Death |
| 0:30.4 | olivier_collector | idle (Idle) | own/Idle |
| 0:31.4 | olivier_collector | walk 0.30 m/s | own/Walk |
| 0:32.7 | olivier_collector | run 0.71 m/s | own/Run |
| 0:33.9 | olivier_collector | move | own/Grab |
| 0:35.3 | olivier_collector | move (not played in the game yet) | own/SackSwing |
| 0:37.2 | olivier_collector | hit (Hit_B) | own/Hit |
| 0:38.0 | olivier_collector | death (Death_A) | own/Death |
## Notes

- Resolution: the take's window came out 1280x720 (the game draws its 3D view at its 1080p Resolution option and shrinks it to the window). The "small" copies are the same size at a lower bitrate.
- In this repo: the full c1/c2/c3 mp4s are over 50 MB (85/78/80 MB), so only their `_small.mp4` copies are here; `olivier_adds.mp4` (31 MB) is here in full. All full files are in `handoff/mob_showcase/` on the PC.
- Walk and run play each clip at rate 1 and move the mob at the ground speed its mob_models "ground" gives (m/s in the caption), so the feet should not slide; a mob with no "ground" (the ghosts, the Watcher) moves at a fixed 1 / 3 m/s. The walk speed has a 0.3 m/s floor, so the Imp's walk (0.20 m/s true) slides a little.
- Mobs with no attack of their own: penitent_sister_summon (Luvart's summoned sister) gets idle, walk, run, hit, death. Sister Madeleine's six moves run off Luvart's fight, so they are played straight at the rate _begin_attack would set (her censer spin adds a short spin loop), and her death is her Lie_Death clip.
- The Mired Soul and Drowned Monk rise out of the floor first; the Reliquary Mimic sits disguised, then wakes.
- Pairs run their steps at once and independently, so in the timeline the two mobs' rows interleave.

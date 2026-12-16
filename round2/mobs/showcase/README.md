# Mob showcase: the new mob bodies in game (Mob look: New)

**r2 (re-shoot):** 1920x1080 frames (checked before encoding), every mob at zoom 5 with the camera centred on it and following it through walks, runs, dashes, leaps and dives; pairs stand closer. Each video opens with the scale shot(s) at the game's zoom 8 beside the hero Ajvar, then one short pass of a pair at the game's view (zoom 8, captioned "At the game's view": idle, walk, run, first attack). Walk speeds are each mob's own (r1 floored them at 0.3 m/s, so the Imp and the Gloom slid). Olivier's scale shot is on plain floor (r1 had it on the rune circle). The r1 set is kept in handoff/mob_showcase/r1/.

**r2b:** Olivier's adds re-shot on clear floor: the r2 take had a deco bone pile (skulls, a pumpkin-head, a chest) in the lower right of every zoom-5 shot; the new take hides set dressing near the spot for the shot only (`--hide_deco=10`). C1-C3 are unchanged from r2. The four `_1080.mp4` copies are also in handoff/mob_showcase/FINAL/.

**Open wiring item:** the Debt Collector's `own/SackSwing` clip is shown (captioned "not played in the game yet") but no game script plays it; olivier_pusher.gd needs a move that uses it.

Four in-game takes, 60 fps, under each floor's own lamps (no review key light). Shot with main.gd `--scenario=mob_showcase` (branch tripo-mobs-showcase), Godot --write-movie --fixed-fps 60, encoded H.264 yuv420p. Each mob: idle, walk, run (if it has one), each attack through the fight's own _begin_attack (its game rate, telegraph, dash/leap/dive), a heavy hit (HitReact) and its death (a killing blow). A caption names the mob (name and id), the step, and in [brackets] the clip the AnimationPlayer is playing at that frame. Pairs (a+b) play side by side to keep the Third Circle reel short.

## First Circle mobs: `c1_mobs.mp4`

- Floor: index 3 (1-4), the floor's biggest room. Duration 1:51.73. `c1_mobs_1080.mp4`: 1920x1080, 45 MB. `c1_mobs_small.mp4`: 1280x720, 19 MB. The full-quality 1920x1080 copy (214 MB) is in handoff/mob_showcase only (over 50 MB).
- Scale shots (zoom 8): Ajvar beside Damned Minion, Oathless Knight, Fallen Reaver, Imp; then Fanatical Cultist, Damned Huntsman, Blighted Druid, Lost Soul. Game-view pass (zoom 8): skel_warrior + skel_rogue. Then every mob at zoom 5. The Imp walks at its own 0.21 m/s (runs 0.30 m/s).
- Contact sheet: `c1_mobs_contact.jpg` (one frame per step).

| time | mob | step | clip |
|---|---|---|---|
| 0:00.1 | scale | skel_minion,knight,reaver,imp |  |
| 0:03.1 | scale | cultist,huntsman,druid,lost_soul |  |
| 0:06.1 | skel_warrior | game view (z8): idle (Idle_Combat) | own/Idle |
| 0:06.1 | skel_rogue | game view (z8): idle (Idle_Combat) | own/Idle |
| 0:07.1 | skel_warrior | game view (z8): walk 0.86 m/s | own/Walk |
| 0:07.1 | skel_rogue | game view (z8): walk 0.76 m/s | own/Walk |
| 0:08.7 | skel_warrior | game view (z8): run 3.63 m/s | own/Run |
| 0:08.7 | skel_rogue | game view (z8): run 3.24 m/s | own/Run |
| 0:09.9 | skel_warrior | game view (z8): attack 'chop' (1H_Melee_Attack_Chop) | own/Chop |
| 0:09.9 | skel_rogue | game view (z8): attack 'lunge' (Dualwield_Melee_Attack_Stab) | own/Lunge |
| 0:12.1 | skel_minion | idle (Idle_Combat) | own/Idle |
| 0:13.1 | skel_minion | walk 0.76 m/s | own/Walk |
| 0:14.7 | skel_minion | run 3.24 m/s | own/Run |
| 0:15.9 | skel_minion | attack 'slash' (1H_Melee_Attack_Slice_Diagonal) | own/Slash |
| 0:17.3 | skel_minion | hit (Hit_B) | own/Hit |
| 0:18.0 | skel_minion | death (Death_C_Skeletons) | own/Death |
| 0:20.5 | skel_warrior | idle (Idle_Combat) | own/Idle |
| 0:21.5 | skel_warrior | walk 0.86 m/s | own/Walk |
| 0:23.1 | skel_warrior | run 3.63 m/s | own/Run |
| 0:24.3 | skel_warrior | attack 'chop' (1H_Melee_Attack_Chop) | own/Chop |
| 0:26.0 | skel_warrior | attack 'jump_chop' (1H_Melee_Attack_Jump_Chop) | own/JumpChop |
| 0:27.9 | skel_warrior | hit (Hit_B) | own/Hit |
| 0:28.6 | skel_warrior | death (Death_C_Skeletons) | own/Death |
| 0:31.1 | skel_rogue | idle (Idle_Combat) | own/Idle |
| 0:32.1 | skel_rogue | walk 0.76 m/s | own/Walk |
| 0:33.7 | skel_rogue | run 3.24 m/s | own/Run |
| 0:34.9 | skel_rogue | attack 'lunge' (Dualwield_Melee_Attack_Stab) | own/Lunge |
| 0:36.3 | skel_rogue | attack 'cut' (Dualwield_Melee_Attack_Slice) | own/Cut |
| 0:37.4 | skel_rogue | hit (Hit_B) | own/Hit |
| 0:38.1 | skel_rogue | death (Death_C_Skeletons) | own/Death |
| 0:40.6 | huntsman | idle (Idle) | own/Idle |
| 0:41.6 | huntsman | walk 0.92 m/s | own/Walk |
| 0:43.2 | huntsman | run 3.57 m/s | own/Run |
| 0:44.5 | huntsman | attack 'arrow' (1H_Ranged_Shoot) | own/Shoot |
| 0:45.9 | huntsman | attack 'volley' (1H_Ranged_Shoot) | own/Volley |
| 0:47.7 | huntsman | hit (Hit_B) | own/Hit |
| 0:48.4 | huntsman | death (Death_B) | own/Death |
| 0:50.6 | reaver | idle (2H_Melee_Idle) | own/Idle |
| 0:51.6 | reaver | walk 0.76 m/s | own/Walk |
| 0:53.3 | reaver | run 2.49 m/s | own/Run |
| 0:54.5 | reaver | attack 'cleave' (2H_Melee_Attack_Chop) | own/Cleave |
| 0:56.5 | reaver | attack 'rush' (Running_A) | own/Rush |
| 0:58.1 | reaver | hit (Hit_B) | own/Hit |
| 0:58.8 | reaver | death (Death_B) | own/Death |
| 1:01.7 | imp | idle (Idle_Combat) | own/Idle |
| 1:02.7 | imp | walk 0.21 m/s | own/Walk |
| 1:04.3 | imp | run 0.30 m/s | own/Run |
| 1:05.6 | imp | attack 'spit' (Throw) | own/Spit |
| 1:06.7 | imp | attack 'claw' (Unarmed_Melee_Attack_Punch_A) | own/Claw |
| 1:07.7 | imp | hit (Hit_B) | own/Hit |
| 1:08.4 | imp | death (Death_A) | own/Death |
| 1:11.3 | knight | idle (Idle) | own/Idle |
| 1:12.3 | knight | walk 0.75 m/s | own/Walk |
| 1:13.9 | knight | run 2.09 m/s | own/Run |
| 1:15.2 | knight | attack 'slash' (1H_Melee_Attack_Slice_Diagonal) | own/Slash |
| 1:16.6 | knight | attack 'bash' (Block_Attack) | own/Bash |
| 1:17.8 | knight | hit (Hit_B) | own/Hit |
| 1:18.5 | knight | death (Death_A) | own/Death |
| 1:21.3 | cultist | idle (Idle) | own/Idle |
| 1:22.3 | cultist | walk 0.53 m/s | own/Walk |
| 1:24.0 | cultist | run 1.45 m/s | own/Run |
| 1:25.2 | cultist | attack 'bolt' (Spellcast_Shoot) | own/CastShoot |
| 1:26.5 | cultist | attack 'hellfire' (Spellcast_Raise) | own/CastRaise |
| 1:28.3 | cultist | hit (Hit_B) | own/Hit |
| 1:29.0 | cultist | death (Death_A) | own/Death |
| 1:31.9 | druid | idle (Idle) | own/Idle |
| 1:32.9 | druid | walk 0.53 m/s | own/Walk |
| 1:34.5 | druid | run 1.45 m/s | own/Run |
| 1:35.8 | druid | attack 'mend' (Spellcast_Raise) | own/CastRaise |
| 1:37.5 | druid | attack 'bramble' (Spellcast_Long) | own/CastLong |
| 1:39.2 | druid | hit (Hit_B) | own/Hit |
| 1:39.9 | druid | death (Death_A) | own/Death |
| 1:42.8 | lost_soul | idle (Idle_B) | own/Float |
| 1:43.8 | lost_soul | walk 2.63 m/s | own/Float_Drift |
| 1:45.0 | lost_soul | run 5.83 m/s | own/Float_Fast |
| 1:46.1 | lost_soul | attack 'wail' (Spellcast_Summon) | own/Wail |
| 1:47.5 | lost_soul | hit (Hit_B) | own/Hit |
| 1:48.3 | lost_soul | death (Death_A) | own/Death |

## Second Circle mobs: `c2_mobs.mp4`

- Floor: index 7 (2-2), the floor's biggest room (the storm's lightning flashes are the floor's own). Duration 1:22.67. `c2_mobs_1080.mp4`: 1920x1080, 46 MB. `c2_mobs_small.mp4`: 1280x720, 13 MB. The full-quality 1920x1080 copy (132 MB) is in handoff/mob_showcase only (over 50 MB).
- Scale shots (zoom 8): Ajvar beside Soldier of the Law, Tormentor, Executor of Sentences, Gloom; then Watcher of the Law, Oathbreaker, Storm Harpy (at her hover height). Game-view pass (zoom 8): soldier + tormentor. Then every mob at zoom 5. The Gloom (no ground block) drifts at its fight speeds: 2.81 m/s strafe, 6.25 m/s chase.
- Contact sheet: `c2_mobs_contact.jpg` (one frame per step).

| time | mob | step | clip |
|---|---|---|---|
| 0:00.1 | scale | soldier,tormentor,executor,gloom |  |
| 0:03.1 | scale | watcher,oathbreaker,harpy |  |
| 0:06.1 | soldier | game view (z8): idle (Idle) | own/Idle |
| 0:06.1 | tormentor | game view (z8): idle (Idle) | own/IdleT |
| 0:07.1 | soldier | game view (z8): walk 0.72 m/s | own/Walk |
| 0:07.1 | tormentor | game view (z8): walk 0.92 m/s | own/WalkT |
| 0:08.7 | soldier | game view (z8): run 1.99 m/s | own/Run |
| 0:08.7 | tormentor | game view (z8): run 3.57 m/s | own/RunT |
| 0:09.9 | soldier | game view (z8): attack 'thrust' (1H_Melee_Attack_Stab) | own/Thrust |
| 0:09.9 | tormentor | game view (z8): attack 'hook' (Throw) | own/HookThrow |
| 0:12.2 | soldier | idle (Idle) | own/Idle |
| 0:13.2 | soldier | walk 0.72 m/s | own/Walk |
| 0:14.8 | soldier | run 1.99 m/s | own/Run |
| 0:16.1 | soldier | attack 'thrust' (1H_Melee_Attack_Stab) | own/Thrust |
| 0:17.4 | soldier | attack 'shove' (Block_Attack) | own/Shove |
| 0:18.6 | soldier | hit (Hit_B) | own/Hit |
| 0:19.3 | soldier | death (Death_A) | own/Death |
| 0:22.2 | tormentor | idle (Idle) | own/IdleT |
| 0:23.2 | tormentor | walk 0.92 m/s | own/WalkT |
| 0:24.8 | tormentor | run 3.57 m/s | own/RunT |
| 0:26.1 | tormentor | attack 'hook' (Throw) | own/HookThrow |
| 0:27.9 | tormentor | attack 'lash' (1H_Melee_Attack_Slice_Diagonal) | own/Lash |
| 0:29.1 | tormentor | hit (Hit_B) | own/HitT |
| 0:29.8 | tormentor | death (Death_A) | own/Death |
| 0:32.0 | oathbreaker | idle (Idle_B) | own/Idle |
| 0:33.0 | oathbreaker | walk 0.92 m/s | own/Walk |
| 0:34.7 | oathbreaker | run 3.57 m/s | own/Run |
| 0:35.9 | oathbreaker | attack 'rend' (1H_Melee_Attack_Chop) | own/Rend |
| 0:37.3 | oathbreaker | hit (Hit_B) | own/Hit |
| 0:38.0 | oathbreaker | death (Death_A) | own/Death |
| 0:40.2 | watcher | idle (Idle) | own/Idle |
| 0:41.2 | watcher | walk 3.38 m/s | own/Drift |
| 0:42.8 | watcher | attack 'edict' (Spellcast_Raise) | own/Edict |
| 0:44.5 | watcher | attack 'stare' (Spellcast_Shoot) | own/Stare |
| 0:45.9 | watcher | hit (Hit_B) | own/Hit |
| 0:47.0 | watcher | death (Death_A) | own/Death |
| 0:50.5 | gloom | idle (Idle) | own/Float |
| 0:51.5 | gloom | walk 2.81 m/s | own/Float_Drift |
| 0:52.6 | gloom | run 6.25 m/s | own/Float_Fast |
| 0:53.7 | gloom | attack 'brush' (Unarmed_Melee_Attack_Punch_A) | own/Claw |
| 0:54.8 | gloom | hit (Hit_B) | own/Hit |
| 0:55.6 | gloom | death (Death_A) | own/Death |
| 0:58.7 | harpy | idle (Idle) | own/Hover |
| 0:59.7 | harpy | fly 7.29 m/s | own/Fly |
| 1:00.9 | harpy | attack 'dive' (Jump_Full_Long) | own/Fly |
| 1:02.8 | harpy | attack 'rake' (1H_Melee_Attack_Slice_Horizontal) | own/Rake |
| 1:03.9 | harpy | walk 0.69 m/s | own/Walk |
| 1:05.5 | harpy | hit (Hit_B) | own/Hit |
| 1:06.3 | harpy | death (Death_A) | own/Death |
| 1:09.0 | executor | idle (2H_Melee_Idle) | own/Idle |
| 1:10.0 | executor | walk 0.57 m/s | own/Walk |
| 1:11.6 | executor | run 1.91 m/s | own/Run |
| 1:12.9 | executor | attack 'behead' (2H_Melee_Attack_Chop) | own/Behead |
| 1:15.8 | executor | attack 'sweep' (2H_Melee_Attack_Slice) | own/Sweep |
| 1:18.3 | executor | hit (Hit_B) | own/Hit |
| 1:19.2 | executor | death (Death_B) | own/Death |

## Third Circle mobs: `c3_mobs.mp4`

- Floor: index 13 (3-2), the floor's biggest room. Duration 2:10.38. `c3_mobs_1080.mp4`: 1920x1080, 45 MB. `c3_mobs_small.mp4`: 1280x720, 17 MB. The full-quality 1920x1080 copy (172 MB) is in handoff/mob_showcase only (over 50 MB).
- Scale shots (zoom 8): Ajvar beside Glutton, Penitent Sister, Maw, Larder Rat; then Swill Hound, Hollow Cherub, Flagellant, Confessor. Game-view pass (zoom 8): penitent_sister + flagellant. Then every mob at zoom 5; pairs a+b side by side (captions left/right). A mob whose lunge or charge carried it off is set back on its spot before its next blow and its hit (a cut).
- Contact sheet: `c3_mobs_contact.jpg` (one frame per step).

| time | mob | step | clip |
|---|---|---|---|
| 0:00.1 | scale | glutton,penitent_sister,maw,larder_rat |  |
| 0:03.1 | scale | swill_hound,hollow_cherub,flagellant,confessor |  |
| 0:06.1 | penitent_sister | game view (z8): idle (Idle) | own/Idle |
| 0:06.1 | flagellant | game view (z8): idle (Idle) | own/Idle |
| 0:07.1 | penitent_sister | game view (z8): walk 0.46 m/s | own/Walk |
| 0:07.1 | flagellant | game view (z8): walk 0.64 m/s | own/Walk |
| 0:08.7 | penitent_sister | game view (z8): run 1.59 m/s | own/Run |
| 0:08.7 | flagellant | game view (z8): run 2.82 m/s | own/Run |
| 0:09.9 | penitent_sister | game view (z8): attack 'charge' (Running_A) | own/Run_Charge |
| 0:09.9 | flagellant | game view (z8): attack 'scourge' (1H_Melee_Attack_Chop) | own/Scourge |
| 0:12.2 | mired_soul | sunk |  |
| 0:12.2 | rain_wraith | idle (Idle) | own/Float |
| 0:12.8 | mired_soul | rise (Spawn_Ground) | own/Rise |
| 0:13.2 | rain_wraith | walk 2.25 m/s | own/Float_Drift |
| 0:14.1 | mired_soul | idle (Idle) | own/Idle |
| 0:14.4 | rain_wraith | run 5.00 m/s | own/Float_Fast |
| 0:15.1 | mired_soul | walk 2.07 m/s | own/Drift |
| 0:15.5 | rain_wraith | attack 'sleet' (Spellcast_Shoot) | own/Cast |
| 0:16.3 | mired_soul | run 3.45 m/s | own/Drift |
| 0:16.9 | rain_wraith | attack 'touch' (Unarmed_Melee_Attack_Punch_A) | own/Claw |
| 0:17.6 | mired_soul | attack 'grasp' (Spellcast_Raise) | own/Grasp |
| 0:18.1 | rain_wraith | hit (Hit_B) | own/Hit |
| 0:18.9 | rain_wraith | death (Death_A) | own/Death_Low |
| 0:19.4 | mired_soul | attack 'claw' (Unarmed_Melee_Attack_Punch_A) | own/Claw |
| 0:20.6 | mired_soul | hit (Hit_B) | own/Hit |
| 0:21.5 | mired_soul | death (Death_B) | own/Death |
| 0:24.8 | swill_hound | idle (Idle) | own/Idle |
| 0:25.8 | swill_hound | walk 2.22 m/s | own/Walk |
| 0:26.9 | swill_hound | run 5.74 m/s | own/Run |
| 0:28.0 | swill_hound | attack 'lunge' (Running_A) | own/Lunge |
| 0:29.4 | swill_hound | attack 'bite' (Unarmed_Melee_Attack_Punch_A) | own/Bite |
| 0:30.5 | swill_hound | hit (Hit_B) | own/Hit |
| 0:31.2 | swill_hound | death (Death_A) | own/Death |
| 0:34.0 | penitent_sister | idle (Idle) | own/Idle |
| 0:35.0 | penitent_sister | walk 0.46 m/s | own/Walk |
| 0:36.6 | penitent_sister | run 1.59 m/s | own/Run |
| 0:37.8 | penitent_sister | attack 'charge' (Running_A) | own/Run_Charge |
| 0:39.2 | penitent_sister | attack 'claw' (1H_Melee_Attack_Slice_Diagonal) | own/Claw |
| 0:40.6 | penitent_sister | hit (Hit_B) | own/Hit |
| 0:41.3 | penitent_sister | death (Death_B) | own/Death |
| 0:44.2 | flagellant | idle (Idle) | own/Idle |
| 0:44.2 | glutton | idle (Idle) | own/Idle |
| 0:45.2 | flagellant | walk 0.64 m/s | own/Walk |
| 0:45.2 | glutton | walk 0.51 m/s | own/Walk |
| 0:46.8 | flagellant | run 2.82 m/s | own/Run |
| 0:46.8 | glutton | run 1.61 m/s | own/Run |
| 0:48.1 | flagellant | attack 'scourge' (1H_Melee_Attack_Chop) | own/Scourge |
| 0:48.1 | glutton | attack 'belly' (2H_Melee_Attack_Chop) | own/Belly |
| 0:49.9 | flagellant | attack 'whip' (1H_Melee_Attack_Slice_Horizontal) | own/Whip |
| 0:49.9 | glutton | attack 'maul' (2H_Melee_Attack_Slice) | own/Maul |
| 0:51.3 | flagellant | hit (Hit_B) | own/Hit |
| 0:51.5 | glutton | hit (Hit_B) | own/Hit |
| 0:52.0 | flagellant | death (Death_A) | own/Death |
| 0:52.3 | glutton | death (Death_A) | own/Death |
| 0:55.4 | larder_rat | idle (Idle) | own/Idle |
| 0:55.4 | ossuary_swarm | idle (Idle) | own/Idle |
| 0:56.4 | larder_rat | walk 0.52 m/s | own/Walk |
| 0:56.4 | ossuary_swarm | walk 0.37 m/s | own/Walk |
| 0:58.0 | larder_rat | run 7.97 m/s | own/Run |
| 0:58.0 | ossuary_swarm | run 1.55 m/s | own/Run |
| 0:59.0 | larder_rat | attack 'nibble' (Unarmed_Melee_Attack_Punch_A) | own/Bite |
| 0:59.2 | ossuary_swarm | attack 'rattle' (Unarmed_Melee_Attack_Punch_A) | own/Slash |
| 0:59.9 | larder_rat | hit (Hit_B) | own/Hit |
| 1:00.3 | ossuary_swarm | hit (Hit_B) | own/Hit |
| 1:00.6 | larder_rat | death (Death_A) | own/Death |
| 1:01.0 | ossuary_swarm | death (Death_A) | own/Death |
| 1:03.5 | maw | idle (Idle) | own/Idle |
| 1:03.5 | hollow_cherub | idle (Idle) | own/Hover |
| 1:04.5 | hollow_cherub | walk 2.44 m/s | own/Fly |
| 1:04.8 | maw | attack 'swallow' (Spellcast_Long) | own/Swallow |
| 1:06.0 | hollow_cherub | attack 'triple' (Spellcast_Shoot) | own/Triple |
| 1:06.9 | maw | attack 'snap' (Unarmed_Melee_Attack_Punch_A) | own/Snap |
| 1:07.6 | hollow_cherub | attack 'light' (Spellcast_Shoot) | own/Light |
| 1:08.1 | maw | hit (Hit_B) | own/Hit |
| 1:08.9 | hollow_cherub | hit (Hit_B) | own/Hit |
| 1:09.0 | maw | death (Death_A) | own/Death |
| 1:09.7 | hollow_cherub | death (Death_A) | own/Death |
| 1:12.6 | candle_bearer | idle (Idle) | own/Idle |
| 1:12.6 | confessor | idle (Idle) | own/Idle |
| 1:13.6 | candle_bearer | walk 0.53 m/s | own/Walk |
| 1:13.6 | confessor | walk 0.53 m/s | own/Walk |
| 1:15.2 | candle_bearer | run 1.45 m/s | own/Run |
| 1:15.2 | confessor | run 1.45 m/s | own/Run |
| 1:16.5 | candle_bearer | attack 'kindle' (Spellcast_Raise) | own/CastRaise |
| 1:16.5 | confessor | attack 'confess' (Spellcast_Long) | own/CastLong |
| 1:18.0 | candle_bearer | attack 'candle' (1H_Melee_Attack_Chop) | own/Chop |
| 1:18.4 | confessor | attack 'rod' (1H_Melee_Attack_Chop) | own/Chop |
| 1:19.2 | candle_bearer | hit (Hit_B) | own/Hit |
| 1:19.5 | confessor | hit (Hit_B) | own/Hit |
| 1:19.9 | candle_bearer | death (Death_A) | own/Death |
| 1:20.2 | confessor | death (Death_A) | own/Death |
| 1:23.2 | reliquary_mimic | disguised |  |
| 1:24.2 | reliquary_mimic | wake (Jump_Land) | own/Wake |
| 1:25.0 | reliquary_mimic | idle (Idle) | own/Idle |
| 1:26.0 | reliquary_mimic | walk 0.98 m/s | own/Walk |
| 1:27.7 | reliquary_mimic | run 5.46 m/s | own/Run |
| 1:28.7 | reliquary_mimic | attack 'pounce' (Jump_Full_Long) | own/Pounce |
| 1:30.8 | reliquary_mimic | attack 'snap' (Unarmed_Melee_Attack_Punch_A) | own/Snap |
| 1:32.5 | reliquary_mimic | hit (Hit_B) | own/Hit |
| 1:33.3 | reliquary_mimic | death (Death_A) | own/Death |
| 1:36.4 | drowned_monk | sunk |  |
| 1:36.4 | possessed | idle (Idle) | own/Float |
| 1:37.0 | drowned_monk | rise (Spawn_Ground) |  |
| 1:37.4 | possessed | walk 2.95 m/s | own/Drift |
| 1:38.0 | drowned_monk | idle (Idle) | own/Idle |
| 1:38.6 | possessed | run 4.70 m/s | own/Drift |
| 1:39.0 | drowned_monk | walk 0.58 m/s | own/Walk |
| 1:39.7 | possessed | attack 'shade' (Spellcast_Shoot) | own/Shade |
| 1:40.7 | drowned_monk | run 1.60 m/s | own/Run |
| 1:41.2 | possessed | attack 'touch' (Unarmed_Melee_Attack_Punch_A) | own/Touch |
| 1:41.9 | drowned_monk | attack 'drown' (Spellcast_Raise) | own/CastRaise |
| 1:42.3 | possessed | hit (Hit_B) | own/Hit |
| 1:43.2 | possessed | death (Death_A) | own/Death |
| 1:43.7 | drowned_monk | attack 'censer' (2H_Melee_Attack_Chop) | own/CenserSwing |
| 1:45.2 | drowned_monk | hit (Hit_B) | own/Hit |
| 1:45.8 | drowned_monk | death (Death_B) | own/Death |
| 1:48.8 | madeleine | idle (Nun_Idle) | own/Nun_Idle |
| 1:48.8 | penitent_sister_summon | idle (Idle) | own/Idle |
| 1:49.8 | madeleine | walk 2.25 m/s | own/Nun_Glide |
| 1:49.8 | penitent_sister_summon | walk 0.44 m/s | own/Walk |
| 1:51.3 | madeleine | attack 'censer_swing' (Censer_Swing) | own/Censer_Swing |
| 1:51.4 | penitent_sister_summon | run 1.52 m/s | own/Run |
| 1:52.6 | penitent_sister_summon | hit (Hit_B) | own/Hit |
| 1:53.1 | madeleine | attack 'censer_spin' (Censer_Spin_Start) | own/Censer_Spin_Start |
| 1:53.3 | penitent_sister_summon | death (Death_A) | own/Death |
| 1:54.5 | madeleine | attack 'censer_spin' (Censer_Spin_Start) spinning | own/Censer_Spin |
| 1:55.5 | madeleine | attack 'rosary' (Rosary_Cast) | own/Rosary_Cast |
| 1:57.6 | madeleine | attack 'hymn' (Hymn_Sing) | own/Hymn_Sing |
| 2:00.2 | madeleine | attack 'choir' (Pray) | own/Pray |
| 2:03.8 | madeleine | attack 'incense' (Incense_Wave) | own/Incense_Wave |
| 2:06.5 | madeleine | hit (Hit_B) | own/Nun_Reel |
| 2:08.0 | madeleine | death (Lie_Death) | own/Lie_Death |

## Olivier's adds: `olivier_adds.mp4`

- Floor: index 1 (1-2): Olivier has no floor yet, so his adds are shot on the First Circle floor the O-M takes used (an unseen Olivier test spawn is their master). Duration 0:46.73. `olivier_adds_1080.mp4`: 1920x1080, 45 MB. `olivier_adds_small.mp4`: 1280x720, 6 MB. The full-quality 1920x1080 copy (59 MB) is in handoff/mob_showcase only (over 50 MB).
- Scale shot (zoom 6, his 1.2 m adds) on plain floor: Ajvar beside Beggar Soul, Waster, Miser, Debt Collector. Game-view pass (zoom 8): beggar + waster. Then each at zoom 5. Their own moves are played as their scripts play them (Plead + IdlePlead, Fling, Push, Grab); the Collector's SackSwing is shown too (captioned) though no game script plays it yet. Re-shot (r2b) on clear floor with the shot-only `--hide_deco=10`: set dressing (deco props, breakables, chests) within 10 m of the spot is hidden for the take, so no props are in the zoom-5 frames.
- Contact sheet: `olivier_adds_contact.jpg` (one frame per step).

| time | mob | step | clip |
|---|---|---|---|
| 0:00.1 | scale | olivier_beggar,olivier_waster,olivier_miser,olivier_collector |  |
| 0:03.1 | olivier_beggar | game view (z8): idle (Idle) | own/Idle |
| 0:03.1 | olivier_waster | game view (z8): idle (Idle) | own/Idle |
| 0:04.1 | olivier_beggar | game view (z8): walk 0.38 m/s | own/Walk |
| 0:04.1 | olivier_waster | game view (z8): walk 0.38 m/s | own/Walk |
| 0:05.7 | olivier_waster | game view (z8): run 1.71 m/s | own/Run |
| 0:07.4 | olivier_beggar | idle (Idle) | own/Idle |
| 0:08.4 | olivier_beggar | walk 0.38 m/s | own/Walk |
| 0:10.3 | olivier_beggar | move | own/Plead |
| 0:12.2 | olivier_beggar | plead loop | own/IdlePlead |
| 0:14.2 | olivier_beggar | hit (Hit_B) | own/Hit |
| 0:14.9 | olivier_beggar | death (Death_A) | own/Death |
| 0:17.8 | olivier_waster | idle (Idle) | own/Idle |
| 0:18.8 | olivier_waster | walk 0.38 m/s | own/Walk |
| 0:20.4 | olivier_waster | run 1.71 m/s | own/Run |
| 0:21.7 | olivier_waster | move | own/Fling |
| 0:23.4 | olivier_waster | hit (Hit_B) | own/Hit |
| 0:24.2 | olivier_waster | death (Death_A) | own/Death |
| 0:27.1 | olivier_miser | idle (Idle) | own/IdleFree |
| 0:28.1 | olivier_miser | walk 0.17 m/s | own/WalkFree |
| 0:30.0 | olivier_miser | move | own/Push |
| 0:32.0 | olivier_miser | hit (Hit_B) | own/Hit |
| 0:32.8 | olivier_miser | death (Death_A) | own/Death |
| 0:35.6 | olivier_collector | idle (Idle) | own/Idle |
| 0:36.6 | olivier_collector | walk 0.17 m/s | own/Walk |
| 0:38.3 | olivier_collector | run 0.71 m/s | own/Run |
| 0:39.5 | olivier_collector | move | own/Grab |
| 0:40.9 | olivier_collector | move (not played in the game yet) | own/SackSwing |
| 0:42.8 | olivier_collector | hit (Hit_B) | own/Hit |
| 0:43.5 | olivier_collector | death (Death_A) | own/Death |

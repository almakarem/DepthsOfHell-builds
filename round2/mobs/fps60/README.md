# fps60: mob clip glbs imported at animation/fps=60 (worker mob_fps60, 2026-12-16)

Branch `tripo-mobs-fps60` (game repo): 3b8f20e0 (probe tools), 17b89812 (the 15 tracked `assets/characters/mobs/**/*_clips.glb.import`, `animation/fps=60`, otherwise Godot defaults; uids taken from DoH_mobs's untracked copies). Not merged into tripo-mobs.

## What the setting does (Godot 4.7.2, measured)
- The Blender exports are sampled at 60 fps with LINEAR keys. Godot's glTF import re-bakes every position/rotation/scale track at `animation/fps`, so at 30 it keeps every other pose and interpolates between them. The probe's key counts show this: X4 Maul (1.8 s) has 55 keys at 30 and 106 at 60.
- `animation/trimming=false` and `remove_immutable_tracks=true` (both defaults) left unchanged. Neither affects timing: the second only drops tracks that never leave rest. Clip lengths match Blender at both rates.

## Method
`tools/probe/clip_probe.gd` plays each clips glb's own imported AnimationPlayer and seeks every 60 fps frame. For every bone it compares the skeleton-space origin with `tools/probe/clip_probe_blender.py`, which gives Blender's evaluated pose of the same glb at the same frames. The worst distance over all bones and frames is in rig units (≈ m before the mob's game scale). One glock hold: import@30, probe, tests, then fps=60, import@60, probe, tests. Full data: probe_30_vs_60.json.
* = a clip at or over 0.03 at 30 that dropped below a third of that at 60.

| mob | clip | worst @30 (bone, t) | worst @60 (bone, t) |
|---|---|---|---|
| MB4 soldier | Bash | 0.035* (elbow_h.l, 0.12s) | 0.011 (toes.l, 0.83s) |
| MB4 soldier | Death | 0.069* (toes.l, 1.28s) | 0.015 (handslot.r, 0.40s) |
| MB4 soldier | Hit | 0.022 (index_3.l, 0.02s) | 0.002 (toes.l, 0.18s) |
| MB4 soldier | Idle | 0.004 (middle_2.r, 2.12s) | 0.003 (pinky_2.l, 2.05s) |
| MB4 soldier | Run | 0.022 (foot.r, 0.38s) | 0.004 (index_2.r, 0.22s) |
| MB4 soldier | Slash | 0.185* (index_2.r, 0.55s) | 0.002 (middle_2.l, 0.75s) |
| MB4 soldier | Walk | 0.006 (knee_h.r, 0.15s) | 0.005 (index_2.r, 0.33s) |
| MB4 spear | Death | 0.069* (toes.l, 1.28s) | 0.011 (handslot.r, 0.28s) |
| MB4 spear | Hit | 0.006 (pinky_1.r, 0.12s) | 0.002 (toes.l, 0.18s) |
| MB4 spear | Idle | 0.003 (index_2.r, 2.13s) | 0.003 (ring_2.r, 2.13s) |
| MB4 spear | Run | 0.022 (foot.r, 0.38s) | 0.004 (index_2.r, 0.22s) |
| MB4 spear | Shove | 0.019 (toes.l, 0.15s) | 0.002 (index_3.r, 0.15s) |
| MB4 spear | Thrust | 0.029 (lowerleg.r, 0.72s) | 0.011 (index_3.r, 0.72s) |
| MB4 spear | Walk | 0.006 (knee_h.r, 0.15s) | 0.005 (index_2.r, 0.33s) |
| MB5 | Brace | 0.013 (toes.l, 0.15s) | 0.002 (index_2.r, 0.58s) |
| MB5 | Cleave | 0.051* (elbow_h.l, 0.85s) | 0.005 (pinky_2.r, 1.92s) |
| MB5 | Death | 0.061* (knee_h.l, 0.62s) | 0.009 (toes.r, 0.77s) |
| MB5 | Hit | 0.019 (pinky_3.r, 0.12s) | 0.001 (toes.l, 0.03s) |
| MB5 | Idle | 0.004 (pinky_2.l, 2.82s) | 0.004 (pinky_1.l, 0.55s) |
| MB5 | Run | 0.015 (toes.r, 0.35s) | 0.002 (index_2.r, 0.32s) |
| MB5 | Rush | 0.012 (toes.r, 0.78s) | 0.005 (ring_1.l, 0.68s) |
| MB5 | Sweep | 0.053* (pinky_2.l, 1.75s) | 0.004 (index_2.r, 1.28s) |
| MB5 | Walk | 0.006 (knee_h.l, 0.82s) | 0.003 (pinky_1.l, 0.67s) |
| MB6 (crossbow/tormentor/oath) | Death | 0.097* (toes.l, 1.25s) | 0.004 (toes.l, 1.62s) |
| MB6 (crossbow/tormentor/oath) | Hit | 0.032* (index_2.l, 0.08s) | 0.004 (toes.r, 0.12s) |
| MB6 (crossbow/tormentor/oath) | HitT | 0.022 (pinky_2.r, 0.08s) | 0.004 (toes.r, 0.12s) |
| MB6 (crossbow/tormentor/oath) | HookThrow | 0.046* (index_2.r, 0.65s) | 0.003 (index_1.l, 0.82s) |
| MB6 (crossbow/tormentor/oath) | Idle | 0.004 (middle_1.l, 2.67s) | 0.003 (index_1.l, 2.67s) |
| MB6 (crossbow/tormentor/oath) | IdleT | 0.004 (pinky_2.r, 2.67s) | 0.004 (ring_1.l, 0.45s) |
| MB6 (crossbow/tormentor/oath) | Lash | 0.121* (pinky_1.r, 0.35s) | 0.006 (pinky_2.l, 0.18s) |
| MB6 (crossbow/tormentor/oath) | Rend | 0.096* (index_2.r, 0.48s) | 0.004 (middle_3.l, 0.35s) |
| MB6 (crossbow/tormentor/oath) | Run | 0.055* (middle_2.l, 0.35s) | 0.011 (toes.l, 0.13s) |
| MB6 (crossbow/tormentor/oath) | RunT | 0.032* (knee_h.l, 0.32s) | 0.011 (toes.l, 0.13s) |
| MB6 (crossbow/tormentor/oath) | Shoot | 0.017 (thumb_3.l, 0.02s) | 0.004 (index_2.l, 0.93s) |
| MB6 (crossbow/tormentor/oath) | Volley | 0.020 (thumb_3.l, 0.12s) | 0.005 (foot.l, 1.27s) |
| MB6 (crossbow/tormentor/oath) | Walk | 0.021 (pinky_3.l, 0.12s) | 0.006 (index_1.r, 0.83s) |
| MB6 (crossbow/tormentor/oath) | WalkT | 0.010 (hand.l, 0.55s) | 0.007 (index_2.r, 0.85s) |
| MB8 | Bite | 0.011 (fleg_paw.l, 0.95s) | 0.001 (toes.l, 0.87s) |
| MB8 | Death | 0.049* (fleg_paw.r, 1.02s) | 0.004 (handslot.r, 0.98s) |
| MB8 | Hit | 0.018 (fleg_paw.r, 0.15s) | 0.002 (fleg_toes.l, 0.15s) |
| MB8 | Idle | 0.004 (fleg_toes.r, 2.40s) | 0.003 (fleg_toes.l, 0.92s) |
| MB8 | Lunge | 0.067* (toes.l, 0.62s) | 0.004 (spring_tail_4, 1.00s) |
| MB8 | Run | 0.184* (fleg_toes.l, 0.35s) | 0.014 (toes.l, 0.25s) |
| MB8 | Walk | 0.019 (toes.r, 0.25s) | 0.001 (fleg_toes.l, 0.33s) |
| MB9 | Bite | 0.002 (skull, 0.38s) | 0.001 (fleg_fore.l, 0.48s) |
| MB9 | Death | 0.006 (handslot.l, 0.75s) | 0.002 (handslot.l, 0.90s) |
| MB9 | Hit | 0.011 (spring_tail_6, 0.02s) | 0.000 (spring_tail_6, 0.32s) |
| MB9 | Idle | 0.002 (jaw, 0.60s) | 0.002 (upperarm.l, 1.57s) |
| MB9 | Lunge | 0.012 (lowerarm.l, 0.32s) | 0.001 (upperarm.l, 0.98s) |
| MB9 | Run | 0.034 (foot.r, 0.02s) | 0.014 (fleg_toes.l, 0.05s) |
| MB9 | Walk | 0.005 (fleg_paw.l, 0.15s) | 0.000 (toes.r, 0.02s) |
| MB10 | Claw | 0.044* (handslot.r, 0.35s) | 0.003 (wing_hand.l, 0.92s) |
| MB10 | Death | 0.146* (toes.l, 1.75s) | 0.011 (toes.l, 1.05s) |
| MB10 | Hit | 0.012 (handslot.r, 0.12s) | 0.002 (toes.l, 0.17s) |
| MB10 | Idle | 0.002 (spring_tail_c_5, 1.58s) | 0.002 (spring_tail_c_5, 1.58s) |
| MB10 | Run | 0.029 (foot.l, 0.22s) | 0.001 (handslot.r, 0.32s) |
| MB10 | Spit | 0.041* (handslot.r, 0.45s) | 0.004 (wing_hand.r, 1.20s) |
| MB10 | Walk | 0.010 (foot.l, 0.88s) | 0.002 (spring_tail_c_4, 0.70s) |
| MB11 | Death | 0.124* (toes.l, 1.25s) | 0.010 (toes.l, 0.67s) |
| MB11 | Dive | 0.041* (wing_hand.r, 0.85s) | 0.003 (toes.r, 0.90s) |
| MB11 | Fly | 0.006 (wing_hand.r, 0.78s) | 0.003 (handslot.r, 0.35s) |
| MB11 | Hit | 0.017 (handslot.r, 0.12s) | 0.001 (wing_hand.r, 0.22s) |
| MB11 | Hover | 0.007 (wing_hand.r, 0.62s) | 0.004 (wing_hand.r, 0.30s) |
| MB11 | Idle | 0.002 (handslot.r, 2.80s) | 0.003 (handslot.r, 2.80s) |
| MB11 | Land | 0.005 (wing_hand.l, 0.22s) | 0.003 (wing_hand.r, 0.60s) |
| MB11 | Plunge | 0.002 (wing_hand.r, 0.05s) | 0.002 (wing_hand.r, 0.05s) |
| MB11 | Rake | 0.054* (handslot.l, 0.38s) | 0.005 (wing_hand.l, 1.03s) |
| MB11 | Walk | 0.006 (knee_h.l, 0.62s) | 0.003 (handslot.l, 0.83s) |
| X4 (round-2 glb) | Belly | 0.006 (handslot.l, 0.88s) | 0.004 (handslot.r, 1.73s) |
| X4 (round-2 glb) | Death | 0.107* (head, 1.85s) | 0.005 (elbow_h.l, 1.63s) |
| X4 (round-2 glb) | Hit | 0.014 (handslot.r, 0.15s) | 0.002 (hand.r, 0.20s) |
| X4 (round-2 glb) | Idle | 0.002 (handslot.r, 0.47s) | 0.004 (handslot.r, 0.43s) |
| X4 (round-2 glb) | Maul | 0.123* (handslot.l, 0.75s) | 0.008 (elbow_h.r, 0.65s) |
| X4 (round-2 glb) | Run | 0.036* (foot.r, 0.45s) | 0.001 (toes.r, 0.13s) |
| X4 (round-2 glb) | Walk | 0.004 (toes.l, 0.03s) | 0.003 (hand.r, 0.40s) |
| X5 | Behead | 0.093* (pinky_3.l, 1.22s) | 0.003 (index_2.r, 0.52s) |
| X5 | Death | 0.101* (pinky_2.l, 0.02s) | 0.008 (index_3.l, 1.15s) |
| X5 | Hit | 0.019 (head, 0.02s) | 0.002 (pinky_2.l, 0.37s) |
| X5 | Idle | 0.005 (pinky_2.l, 2.30s) | 0.004 (pinky_1.l, 3.17s) |
| X5 | Run | 0.011 (foot.r, 0.42s) | 0.002 (index_2.r, 0.62s) |
| X5 | Sweep | 0.034* (upperarm_tw.l, 2.18s) | 0.004 (pinky_2.l, 0.98s) |
| X5 | Walk | 0.003 (toes.r, 0.18s) | 0.004 (pinky_1.l, 0.37s) |
| MB2 | CastLong | 0.005 (foot.r, 0.65s) | 0.005 (pinky_2.l, 1.37s) |
| MB2 | CastRaise | 0.036* (pinky_3.l, 0.68s) | 0.006 (pinky_3.l, 1.02s) |
| MB2 | CastShoot | 0.038* (pinky_3.l, 0.38s) | 0.002 (ring_2.l, 0.53s) |
| MB2 | Chop | 0.015 (index_2.r, 0.58s) | 0.002 (index_1.r, 0.73s) |
| MB2 | Death | 0.047* (knee_h.l, 0.62s) | 0.003 (toes.l, 2.10s) |
| MB2 | Hit | 0.023 (toes.l, 0.13s) | 0.001 (pinky_1.r, 0.13s) |
| MB2 | Idle | 0.003 (pinky_2.r, 1.37s) | 0.003 (pinky_2.r, 1.32s) |
| MB2 | Run | 0.013 (toes.l, 0.35s) | 0.002 (index_1.r, 0.62s) |
| MB2 | Stab | 0.060* (index_1.r, 0.32s) | 0.002 (toes.l, 0.35s) |
| MB2 | Walk | 0.005 (foot.r, 0.65s) | 0.004 (pinky_1.l, 0.65s) |
| MB3 | Claw | 0.124* (handslot.r, 0.38s) | 0.009 (handslot.r, 0.78s) |
| MB3 | Death | 0.054* (toes.l, 0.62s) | 0.004 (toes.l, 1.90s) |
| MB3 | Hit | 0.038* (handslot.l, 0.08s) | 0.002 (handslot.r, 0.33s) |
| MB3 | Idle | 0.004 (handslot.r, 2.32s) | 0.002 (handslot.r, 2.33s) |
| MB3 | Idle_Ready | 0.002 (handslot.l, 0.20s) | 0.002 (handslot.l, 0.60s) |
| MB3 | Rise | 0.002 (toes.r, 0.47s) | 0.002 (handslot.r, 0.88s) |
| MB3 | Run | 0.025 (elbow_h.l, 0.40s) | 0.008 (elbow_h.l, 0.40s) |
| MB3 | Run_Charge | 0.071* (elbow_h.l, 0.62s) | 0.008 (handslot.r, 0.47s) |
| MB3 | Walk | 0.005 (elbow_h.r, 0.78s) | 0.003 (handslot.r, 0.88s) |
| MB3 Madeleine | Censer_Spin | 0.002 (handslot.r, 0.32s) | 0.003 (handslot.r, 0.33s) |
| MB3 Madeleine | Censer_Spin_Start | 0.005 (handslot.r, 0.02s) | 0.003 (hand.l, 0.80s) |
| MB3 Madeleine | Censer_Swing | 0.041* (handslot.r, 0.28s) | 0.001 (pit.r, 0.27s) |
| MB3 Madeleine | Collapse | 0.006 (handslot.l, 0.72s) | 0.002 (handslot.l, 1.25s) |
| MB3 Madeleine | Crash | 0.051* (handslot.l, 0.02s) | 0.002 (toes.r, 0.55s) |
| MB3 Madeleine | Hymn_Sing | 0.009 (handslot.r, 0.82s) | 0.003 (handslot.r, 0.35s) |
| MB3 Madeleine | Incense_Wave | 0.005 (handslot.r, 0.65s) | 0.002 (handslot.r, 1.05s) |
| MB3 Madeleine | Kneel_Pray | 0.002 (handslot.r, 1.48s) | 0.003 (handslot.r, 1.47s) |
| MB3 Madeleine | Lie_Death | 0.001 (handslot.l, 0.32s) | 0.002 (handslot.l, 0.37s) |
| MB3 Madeleine | Lie_Floor | 0.002 (handslot.l, 2.17s) | 0.002 (handslot.r, 1.98s) |
| MB3 Madeleine | Lifted | 0.002 (hand.l, 1.83s) | 0.002 (hand.l, 1.58s) |
| MB3 Madeleine | Nun_Glide | 0.003 (foot.l, 0.83s) | 0.002 (handslot.l, 0.82s) |
| MB3 Madeleine | Nun_Idle | 0.003 (handslot.r, 1.62s) | 0.003 (handslot.r, 1.60s) |
| MB3 Madeleine | Nun_Reel | 0.043* (handslot.l, 0.12s) | 0.002 (toes.r, 0.45s) |
| MB3 Madeleine | Pray | 0.003 (handslot.r, 1.25s) | 0.002 (handslot.r, 1.25s) |
| MB3 Madeleine | Rosary_Cast | 0.036* (handslot.l, 0.48s) | 0.009 (handslot.l, 0.90s) |
| MB3 Madeleine | Wake_Kneel | 0.004 (toes.r, 0.98s) | 0.002 (handslot.l, 1.02s) |
| MB7 | Cast | 0.011 (spring_robe_bl_3, 0.02s) | 0.006 (handslot.l, 0.85s) |
| MB7 | Claw | 0.042* (handslot.r, 0.35s) | 0.004 (spring_robe_f_4, 0.40s) |
| MB7 | Death | 0.013 (spring_robe_fr_4, 1.17s) | 0.006 (spring_robe_f_4, 2.23s) |
| MB7 | Death_Low | 0.011 (spring_robe_bl_3, 0.02s) | 0.005 (spring_robe_fr_4, 1.40s) |
| MB7 | Float | 0.002 (spring_robe_l_4, 2.37s) | 0.002 (spring_robe_br_4, 2.73s) |
| MB7 | Float_Drift | 0.001 (spring_robe_l_4, 1.23s) | 0.002 (handslot.l, 0.82s) |
| MB7 | Float_Fast | 0.002 (spring_robe_bl_4, 0.63s) | 0.003 (handslot.l, 0.50s) |
| MB7 | Grasp | 0.013 (handslot.l, 0.82s) | 0.005 (handslot.l, 1.30s) |
| MB7 | Hit | 0.139* (handslot.r, 0.02s) | 0.001 (spring_robe_fr_4, 0.57s) |
| MB7 | Rise | 0.010 (spring_robe_bl_3, 0.02s) | 0.003 (handslot.l, 0.60s) |
| MB7 | Wail | 0.014 (handslot.r, 0.75s) | 0.004 (handslot.l, 1.27s) |
| O_M2 | Death | 0.070* (knee_h.l, 0.62s) | 0.003 (toes.l, 2.10s) |
| O_M2 | Fling | 0.063* (foot.r, 0.52s) | 0.002 (handslot.r, 1.18s) |
| O_M2 | Hit | 0.017 (handslot.r, 0.08s) | 0.001 (handslot.r, 0.17s) |
| O_M2 | Idle | 0.003 (handslot.l, 0.47s) | 0.003 (handslot.l, 2.28s) |
| O_M2 | IdlePlead | 0.003 (handslot.l, 0.30s) | 0.003 (elbow_h.l, 2.13s) |
| O_M2 | Plead | 0.003 (pit.r, 0.58s) | 0.004 (toes.r, 0.92s) |
| O_M2 | Run | 0.010 (knee_h.l, 0.35s) | 0.002 (toes.r, 0.55s) |
| O_M2 | Walk | 0.013 (foot.l, 0.87s) | 0.003 (handslot.l, 0.65s) |

| Guardian clips glb | worst @30 (clip) | worst @60 (clip) |
|---|---|---|
| abbess_clips | 0.158 (abbess_death) | 0.028 (abbess_death) |
| aria_clips | 0.135 (aria_tail) | 0.011 (aria_kiss) |
| bell_ringer_clips | 0.163 (bell_ringer_trap) | 0.084 (bell_ringer_death) |
| cerberus_clips | 1.274 (cerberus_death) | 0.029 (cerberus_roar) |
| evelyn_clips | 0.178 (evelyn_death) | 0.016 (evelyn_combo) |
| evelyn_judged_clips | 0.161 (evelyn_judged_verdict) | 0.084 (evelyn_judged_bound) |
| gideon_clips | 0.175 (gideon_oath) | 0.115 (gideon_stagger) |
| gideon_hoh_clips | 0.141 (gideon_hoh_swordcombo) | 0.086 (gideon_hoh_heaven) |
| gorger_clips | 0.153 (gorger_rats) | 0.015 (gorger_rats) |
| inquisitor_clips | 0.195 (inquisitor_verdict) | 0.029 (inquisitor_pyre) |
| isaac_clips | 0.130 (isaac_pages) | 0.043 (isaac_ray) |
| lazarus_chained_clips | 0.292 (lazarus_chained_cyclone) | 0.072 (lazarus_chained_cross) |
| lazarus_clips | 0.411 (lazarus_charge) | 0.092 (lazarus_run) |
| lilith_clips | 0.104 (lilith_death) | 0.024 (lilith_walk) |
| lucia_clips | 0.154 (lucia_starfall) | 0.017 (lucia_starfall) |
| malakar_clips | 0.459 (malakar_block) | 0.161 (malakar_sweep) |
| olivier_clips | 0.110 (olivier_ledger) | 0.025 (olivier_slam) |
| ravus_clips | 0.098 (ravus_death) | 0.038 (ravus_mist) |

## Results
- Every mob clip is at or under 0.015 at 60. At 30 the worst were MB4 Slash 0.185, MB8 Run 0.184, MB10 Death 0.146, MB7 Hit 0.139, MB3 Claw 0.124, X4 Maul 0.123 (handslot.l at the 0.75 s blow; 0.008 at 60), MB11 Death 0.124, MB6 Lash 0.121, X5 Death 0.101, MB6 Rend 0.096, X5 Behead 0.094. MB9 was already small (0.034).
- Tests `--only=guardian_tripo,mob_models,own_clips_only,variety,second_circle_mobs,third_circle_mobs,first_circle`: ALL TESTS PASSED at both rates (402 ok), with 0 SCRIPT ERROR, 0 Parse Error and 0 "couldn't resolve track". Only random-sim numbers moved; the Olivier Hook chain failure did not show in this group set.
- Cost: reimporting the 33 clip glbs (15 mob + 18 Guardian copies) at 60 took 18 s. The imported .scn files grew 1.5x: mob clips 3.77 MB -> 5.68 MB in total (.godot/imported only; the exported game grows by about the same).
- Guardians (report only, nothing changed; tracked copies at 30 untouched, temporary copies probed at 60): they would gain as much or more. Cerberus death 1.27 -> 0.03, Lazarus charge 0.41 -> 0.09, Malakar block 0.46 -> 0.16, Lazarus-chained 0.29 -> 0.07. Several Guardians keep 0.08-0.16 even at 60 (Malakar, Gideon, Gideon HoH, Bell Ringer, Evelyn judged, Lazarus); that residual is something other than the bake rate. Their imported clips would grow 10.7 -> 17.5 MB.

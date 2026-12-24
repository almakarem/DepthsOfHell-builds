# The Warden of the Pit: sound (warden_audio)

Branch warden-audio of the game repo (1d617299). Every file here is a listening copy (MP3 128k) of what the game plays (WAV in assets/audio).

- sfx/: each of his sounds, its takes one after another with 0.5 s between; a loop is played twice through, so the seam is in the middle of each take.
- voice/: his 13 lines as the game plays them (his Hall voice through the Whole Knight's Pit throat at -19 LUFS; the Hall line after the fight with no throat at -16 LUFS).
- vox/: his wordless voice (his Hall voice's efforts through the same throat): grunt, hurt, stagger, roar, kneel.

Made from the game's own sound library by tools/derive_guardian_foley.py (the Warden block); levels are RMS of the sounding 50 ms windows.

## Sounds

| id | takes | length s | level dB | loop |
|---|---|---|---|---|
| wd_mace_whoosh | 3 | 0.95 | -15.3 |  |
| wd_mace_impact | 3 | 1.50 | -12.4 |  |
| wd_quake | 2 | 2.40 | -16.6 |  |
| wd_chain_creak | 2 | 1.80 | -21.6 |  |
| wd_mace_drag | 2 | 2.40 | -19.0 | loop |
| wd_tar_burn | 2 | 3.00 | -27.0 | loop |
| wd_chain_throw | 3 | 0.90 | -15.9 |  |
| wd_chain_catch | 2 | 0.70 | -16.7 |  |
| wd_chain_haul | 2 | 1.10 | -17.8 |  |
| wd_chain_tell | 2 | 0.60 | -24.2 |  |
| wd_chain_lash | 3 | 0.75 | -14.7 |  |
| wd_bind | 2 | 0.90 | -17.6 |  |
| wd_shackles_burst | 2 | 1.30 | -14.8 |  |
| wd_shackles_break | 2 | 0.80 | -15.1 |  |
| wd_cage_fall | 2 | 1.40 | -21.6 |  |
| wd_cage_land | 3 | 1.40 | -12.0 |  |
| wd_cage_break | 2 | 1.00 | -14.0 |  |
| wd_flail_orbit | 2 | 1.20 | -17.0 | loop |
| wd_ember_tell | 2 | 1.30 | -24.5 |  |
| wd_ember_burst | 3 | 1.20 | -14.4 |  |
| wd_trophy_throw | 2 | 1.20 | -15.4 |  |
| wd_trophy_land | 2 | 1.10 | -13.9 |  |
| wd_trophy_hook | 2 | 1.50 | -15.8 |  |
| wd_cleaver_chop | 2 | 0.90 | -13.2 |  |
| wd_edict | 2 | 1.80 | -16.9 |  |
| wd_halo_spin | 2 | 1.50 | -20.0 | loop |
| wd_crater_pull | 2 | 2.00 | -20.0 | loop |
| wd_sink | 2 | 1.30 | -17.9 |  |
| wd_pool | 2 | 1.40 | -26.8 |  |
| wd_rise | 2 | 1.30 | -13.7 |  |
| wd_swallow_rumble | 2 | 4.30 | -16.8 |  |
| wd_swallow_collapse | 2 | 3.20 | -11.7 |  |
| wd_visor_flare | 2 | 1.80 | -14.8 |  |
| wd_floor_drop | 2 | 3.20 | -12.5 |  |
| wd_dark_fall | 2 | 2.60 | -18.8 |  |
| wd_shadow_creep | 2 | 3.00 | -25.0 | loop |
| wd_torch_snuff | 2 | 1.10 | -15.0 |  |
| wd_torch_relight | 2 | 1.20 | -14.9 |  |
| wd_tithe_drink | 2 | 3.00 | -19.0 | loop |
| wd_tithe_break | 2 | 1.10 | -14.1 |  |
| wd_tithe_heal | 2 | 2.20 | -15.8 |  |
| wd_fallen_oath | 2 | 2.20 | -14.0 |  |
| wd_step | 4 | 0.50 | -18.8 |  |
| wd_keys | 3 | 0.60 | -26.1 |  |
| swing_duskbinder | 4 | 0.85 | -15.1 |  |
| wd_iron_gate_on | 2 | 1.60 | -15.5 |  |
| wd_iron_gate_hold | 2 | 0.70 | -15.1 |  |

## The fight's moments (data/sounds.json warden_cues)

The fight code names a moment; each plays its layers together: id, dB, pitch, delay s.

| moment | layers |
|---|---|
| broken_oath_swing | wd_mace_whoosh -3.0 |
| broken_oath_hold | wd_chain_creak 0.0 |
| overhead_swing | wd_mace_whoosh -1.0 0.85 |
| mace_impact | wd_mace_impact -2.0 |
| slam_quake | wd_quake -4.0 |
| dusk_quake | wd_mace_impact -1.0 0.95; wd_quake 0.0 |
| quake_ring | wd_quake -9.0 1.15 |
| pit_charge_start | wd_mace_impact -8.0 1.15; gd_axe_bite -6.0 0.8 |
| chain_hook_throw | wd_chain_throw -1.0 |
| chain_hook_catch | wd_chain_catch -2.0 |
| chain_haul | wd_chain_haul -2.0 |
| binding_chain_tell | wd_chain_tell 0.0 |
| binding_chain_lash | wd_chain_lash -2.0 |
| binding_chain_root | wd_bind -2.0 |
| shackles_burst | wd_shackles_burst -1.0 |
| shackles_lock | wd_bind -3.0 0.9 |
| shackles_break | wd_shackles_break -2.0 |
| iron_rain_fall | wd_cage_fall 0.0 |
| cage_land | wd_cage_land -2.0 |
| cage_break | wd_cage_break -2.0 |
| ember_tell | wd_ember_tell 0.0 |
| ember_burst | wd_ember_burst -3.0 |
| trophy_throw | wd_trophy_throw -2.0 |
| trophy_land | wd_trophy_land -2.0 |
| trophy_hook_back | wd_trophy_hook -2.0 |
| cleaver_chop | wd_cleaver_chop -2.0 |
| sceptre_edict | wd_edict -2.0 |
| scale_land | gd_olivier_slam -3.0; gd_olivier_pans -4.0 |
| scale_sink | ol_floor_sink -4.0 |
| scale_coins | gd_olivier_coins -5.0; ol_coin_bounce -8.0 1.0 0.15 |
| crater_slam | wd_mace_impact -1.0 0.9; impact_void -6.0 0.7 |
| sink_down | wd_sink -2.0 |
| sink_pool | wd_pool 0.0 |
| sink_rise | wd_rise -2.0 |
| pit_swallows_rumble | wd_swallow_rumble 0.0 |
| pit_swallows_collapse | wd_swallow_collapse 0.0 |
| unbound_visor_flare | wd_visor_flare -1.0 |
| unbound_floor_drop | wd_floor_drop 0.0 |
| dark_of_the_pit | wd_dark_fall 0.0 |
| torch_snuffed | wd_torch_snuff -2.0 |
| torch_relit | wd_torch_relight -2.0 |
| tithe_chain_break | wd_tithe_break -2.0 |
| tithe_heal | wd_tithe_heal -2.0 |
| fallen_oath | wd_fallen_oath -1.5 |
| white_tell | gd_shield_parry_ring -10.0 1.25 |
| hunger_feed | aura_soulfire -14.0 0.7 |
| step | wd_step -7.0 |
| keys | wd_keys -10.0 |
| defeat_kneel | gd_body_knees -3.0; gd_drop_heavy -5.0 0.8 0.25; wd_keys -8.0 1.0 0.05 |

## Loops (warden_loops)

| loop | id dB pitch |
|---|---|
| pit_charge_drag | wd_mace_drag -2.0 1.0 |
| tar_burn | wd_tar_burn -2.0 1.0 |
| flail_orbit | wd_flail_orbit -2.0 1.0 |
| trophy_hum | wk_trophy_hum 0.0 0.9 |
| halo_ring | wd_halo_spin -2.0 1.0 |
| crater_pull | wd_crater_pull 0.0 1.0 |
| snuff_creep | wd_shadow_creep 0.0 1.0 |
| tithe_drink | wd_tithe_drink -1.0 1.0 |

## Mix

- His sounds play on the BossSet bus (under World, with the room's reverb and the Effects volume), as the Whole Knight's.
- BossSet ducks 5 dB while he names a phase or a special: Lockdown, Gravity, the trophy line, The Pit Swallows, Unbound, the snuffing, the Tithe, Fallen Oath. His aggro, engage, taunt and defeat lines don't duck.
- His wordless voice plays on World and is never ducked; his lines play on Voice.
- The big ones (mace impact, quake, cage landing, rise, visor flare, Fallen Oath, the Pit Swallows' collapse, the floor dropping) duck the small sounds a moment, as the game's big hits do.
- Iron Gate (the gem he drops): skills iron_gate cast and hold. Duskbinder (the hero's flail): swing_duskbinder_1..4 on the Small bus.

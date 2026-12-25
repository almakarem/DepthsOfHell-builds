# c5gua audio request: Phlegyas, the Boatman (Guardian of 5-3, The Signal Tower)

Worker: c5gua (branch c5g-gua). Speaker: **phlegyas** (the designed voice in data/voice_cast.json; reference only).
The furious old ferryman of the Styx: gravel-voiced, grumbling, resentful, proud of his boat. Tags in [brackets] are
delivery notes, not words.

Wire-in: data/sounds.json `voice_phlegyas_*` (Enemy._shout -> Sfx.say_any("phlegyas_shout_<key>");
`voice_phlegyas_bark` on engage; `voice_mercy_phlegyas` is his plea when he kneels at 12% HP and the spare / finish
card comes, StoryDirector.mercy_voice). SFX ids below fall back to the placeholder named until they land.

All mono, -18 dBFS peak-normalised, dry.

## Voice lines

| line id | text | efforts / notes |
|---|---|---|
| voice_phlegyas_bark | [grumbling, rising to a shout] Who calls the boat? Who lights my fires? You'll pay the crossing in blood. | engage, once |
| voice_phlegyas_shout_sweep_0 | [grumbling] Off my water. | Pole Sweep |
| voice_phlegyas_shout_sweep_1 | [snapping] Back, back! | |
| voice_phlegyas_shout_vault_0 | [grumbling] Hold there. | Pole Vault |
| voice_phlegyas_shout_vault_1 | [grim] I'll come to you. | |
| voice_phlegyas_shout_ram_0 | [grumbling, menace] The fire's lit. Here I come. | Skiff Ram, as the lane's fire flares |
| voice_phlegyas_shout_ram_1 | [grumbling] Watch the lane, wretch. | |
| voice_phlegyas_shout_skiff_ram_go_0 | [shout] Make way! | as the skiff surges off |
| voice_phlegyas_shout_skiff_ram_go_1 | [shout] Out of the water! | |
| voice_phlegyas_shout_tow_0 | [grumbling] In you go. | Tow Hook |
| voice_phlegyas_shout_tow_1 | [grumbling] Into the mud with you. | |
| voice_phlegyas_shout_enrage_0 | [roar] Burn, then! Burn with my boat! | berserk: the skiff burns |
| voice_phlegyas_shout_enrage_1 | [shout] Every crossing ends in fire! | |
| voice_phlegyas_shout_mercy_0 | [grumbling, beaten] Enough... enough. | he kneels |
| voice_phlegyas_shout_mercy_1 | [breathless] Take the crossing. Take it. | |
| voice_mercy_phlegyas | [beaten, then bitter] Enough. ENOUGH. Take your crossing, and leave me my pole. | the plea under the spare / finish card |
| voice_phlegyas_shout_death_0 | [grumbling, dying] Who... rows now... | death (finished) |

## SFX cards

| id | length | what it is | placeholder now |
|---|---|---|---|
| c5_phlegyas_signal_flare | 1.0 s | a brazier on a tower flaring up: a deep whoomp of fire catching, roaring briefly | lantern_ignite + fire_breath |
| c5_phlegyas_skiff_ram | 1.5 s loop | a heavy wooden skiff driven hard through black water: a bow wave rushing, hull creaking | dash + impact_water; seamless loop |
| c5_phlegyas_beach | 0.9 s | the skiff's hull grinding up onto mud: a long wet scrape and a wooden thump | hit_wood |
| c5_phlegyas_pole_plant | 0.4 s | an iron-shod pole stabbed into mud: a thick wet thunk | swing_spear; 2 takes |
| c5_phlegyas_hook_throw | 0.6 s | an iron hook on a rope thrown: a whirr of rope and a clank as it bites | wk_chain_hook |
| c5_phlegyas_dunk | 0.8 s | a body plunged into deep water and hauled up: a heavy splash, a gasp of water | gd_gorger_retch_splash |
| c5_phlegyas_skiff_burn | 2.0 s loop | a wooden boat on fire: crackling timber, a low roar of flame, hissing where it meets water | fire_breath (quiet) |

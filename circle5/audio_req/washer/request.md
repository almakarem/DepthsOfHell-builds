# c5gua audio request: the Washer (Guardian of 5-1, The Fouled Spring)

Worker: c5gua (branch c5g-gua). Speaker: **washer** (the designed voice in data/voice_cast.json, washer;
reference only). A gaunt washerwoman of the damned, sleeves rolled, scrubbing souls like linen: brisk, house-proud,
contemptuous, never shrill. Tags in [brackets] are delivery notes, not words.

Wire-in: voice files are data/sounds.json `voice_washer_*` (Enemy._shout -> Sfx.say_any("washer_shout_<key>")
picks one take at random; `voice_washer_bark` is her engage line). SFX ids below; until they land the game plays the
placeholder named in each row, so nothing breaks.

All mono, -18 dBFS peak-normalised, dry.

## Voice lines

| line id | text | efforts / notes |
|---|---|---|
| voice_washer_bark | [cold, precise] Hold still. You are filthy, and I am not finished. | engage, once |
| voice_washer_shout_lash_0 | [brisk, under her breath] Out, out, out. | Wet Sheet Lash |
| voice_washer_shout_lash_1 | [tutting] Sit still and be scrubbed. | |
| voice_washer_shout_slam_0 | [effort] Beat it clean! | Beater Slam; a short grunt before the words |
| voice_washer_shout_slam_1 | [effort] Down on the stone! | |
| voice_washer_shout_shroud_0 | [flat, almost kind] Wear it. | Shroud Throw |
| voice_washer_shout_shroud_1 | [flat] Your shroud is ready. | |
| voice_washer_shout_boil_0 | [low, pleased] The water's hot. | Boil Over |
| voice_washer_shout_boil_1 | [low] Boil it out of you. | |
| voice_washer_shout_wrap_0 | [coaxing, cruel] Come here, dirty thing. | Shroud Wrap (the grab at full Stain) |
| voice_washer_shout_wrap_1 | [coaxing] Into the wash. | |
| voice_washer_shout_shroud_wrap_hold_0 | [straining, wringing] Wring it out. Wring it ALL out. | while she wrings the hero; effort under it |
| voice_washer_shout_shroud_wrap_hold_1 | [straining] Every stain. Every one. | |
| voice_washer_shout_foul_0 | [spiteful] No clean water for you. | Foul the Water |
| voice_washer_shout_foul_1 | [spiteful, quiet] Muddied. Like you. | |
| voice_washer_shout_enrage_0 | [rising, losing control] All of it. Foul. All of it! | berserk (she fouls every pool) |
| voice_washer_shout_enrage_1 | [shrieking at the end] Nothing here stays clean! | |
| voice_washer_shout_death_0 | [failing, disgusted] Still... dirty... | death |

## SFX cards

| id | length | what it is | placeholder now |
|---|---|---|---|
| c5_washer_sheet_lash | 0.5 s | a soaked linen sheet whipped through the air and cracking, a spray of water off it | swing_whip + impact_water; 2 takes |
| c5_washer_beater_slam | 0.7 s | a heavy wooden laundry beater slammed on wet stone: a deep wooden thock and a slap of water | gd_olivier_slam; 2 takes |
| c5_washer_shroud_throw | 0.8 s | a big wet cloth flung out: a heavy flap and a wet unfurling whoosh | gd_cloth |
| c5_washer_wring | 1.2 s loop | cloth wrung hard: fibres creaking, water squeezed out and pattering | (none: silence); loops while she wrings |
| c5_washer_boil | 1.0 s | dirty water boiling over: a sudden roiling bubble and a scalding steam hiss | gd_inquisitor_iron_hiss |
| c5_washer_foul | 0.9 s | a gob of filth splashing into clean water, the water clouding with a low sullen gurgle | gd_gorger_retch_splash |
| c5_washer_slide | 0.5 s | the shroud slipping off clean wet skin: a slick wet slide | gd_cloth |

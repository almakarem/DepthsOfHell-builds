# c5gub audio request: the Furies (Guardians of 5-5): Alecto, Megaera, Tisiphone

Worker: c5gub (branch c5g-gub). One voice for all three: voice_id `h2RHO3CB6UubSMSb1Oh0` (main 17:21Z; c5flow adds
the voice_cast entries, I only reference them), each sister set apart after by voice_fx pitch:
**Alecto 1.08** (unceasing anger: hot, quick), **Megaera 1.0** (jealous grudge: cold, sneering),
**Tisiphone 0.92** (avenger of murder: low, heavy). Lines marked TOGETHER are the three takes mixed (one line,
the three pitches at once). Tags in [brackets] are delivery notes, not words.

Wire-in: Enemy._shout -> Sfx.say_any("<id>_shout_<key>"), id = furies (Alecto), furies_megaera, furies_tisiphone,
so the files are data/sounds.json `voice_<id>_shout_<key>_<n>`; `voice_<id>_bark` is the engage line. The Medusa call
is Sfx.say_any("furies_shout_medusa").

Voice: mono, -18 dBFS peak-normalised. SFX: mono, dry, -18 dBFS peak, 2 takes where marked.

## Voice lines

| line id | speaker (pitch) | text | efforts / notes |
|---|---|---|---|
| voice_furies_bark | TOGETHER | [cold, overlapping, a hiss at the end] Three of us, and only one of you. Strike, then. Strike any of us. | engage, once |
| voice_furies_shout_alecto_brand_0 | Alecto 1.08 | [snarled] Burn for it! | Brand (torch cone) |
| voice_furies_shout_alecto_brand_1 | Alecto 1.08 | [relentless] Unceasing! | |
| voice_furies_shout_alecto_firethrow_0 | Alecto 1.08 | [shouted, effort] There is no shelter! | Fire Throw |
| voice_furies_shout_alecto_firethrow_1 | Alecto 1.08 | [effort] Burn! | |
| voice_furies_shout_alecto_avenge_0 | Alecto 1.08 | [furious] You struck my sister! | her vengeance |
| voice_furies_shout_alecto_avenge_1 | Alecto 1.08 | [shrieked] Vengeance! | |
| voice_furies_shout_lost_0 | Alecto 1.08 | [anguish turning to rage] Sister! You will pay for her! | a sister falls |
| voice_furies_shout_fallen_0 | Alecto 1.08 | [gasping, on the ground] I am... not... done... | she falls (lies there while a sister fights on) |
| voice_furies_shout_enrage_0 | Alecto 1.08 | [rising] My anger never ends! | berserk |
| voice_furies_shout_medusa_0 | TOGETHER | [chanted, calling down into the water] Sister of the deep! Look upon them! | Medusa rises |
| voice_furies_shout_death_0 | Alecto 1.08 | [dying, a breath] The fire... goes out... | death |
| voice_furies_megaera_bark | Megaera 1.0 | [cold, sneering] I keep every grudge. | (spare: she enters with Alecto) |
| voice_furies_megaera_shout_megaera_lash_0 | Megaera 1.0 | [spiteful] Mine to punish! | Lash (whip) |
| voice_furies_megaera_shout_megaera_lash_1 | Megaera 1.0 | [cold] I never forget! | |
| voice_furies_megaera_shout_megaera_coil_0 | Megaera 1.0 | [whispered, pulling] Closer. Closer. | Coil (whip drag) |
| voice_furies_megaera_shout_megaera_avenge_0 | Megaera 1.0 | [outraged] You dare touch her? | her vengeance |
| voice_furies_megaera_shout_megaera_avenge_1 | Megaera 1.0 | [hissed] I saw that! | |
| voice_furies_megaera_shout_lost_0 | Megaera 1.0 | [cold, quiet] Another grudge. I will keep it. | a sister falls |
| voice_furies_megaera_shout_enrage_0 | Megaera 1.0 | [scornful laugh in it] Jealous? Of you? Never! | berserk |
| voice_furies_megaera_shout_death_0 | Megaera 1.0 | [bitter, fading] I will... remember you... | death |
| voice_furies_tisiphone_bark | Tisiphone 0.92 | [low, heavy] Blood is owed. Blood is always owed. | (spare) |
| voice_furies_tisiphone_shout_tisiphone_reap_0 | Tisiphone 0.92 | [effort] Blood for blood! | Reap (sickle sweep) |
| voice_furies_tisiphone_shout_tisiphone_reap_1 | Tisiphone 0.92 | [grunt] Reap! | |
| voice_furies_tisiphone_shout_tisiphone_leap_0 | Tisiphone 0.92 | [accusing scream] Murderer! | Leap |
| voice_furies_tisiphone_shout_tisiphone_leap_1 | Tisiphone 0.92 | [found you] There you are! | |
| voice_furies_tisiphone_shout_tisiphone_avenge_0 | Tisiphone 0.92 | [grim] Her blood is on you! | her vengeance |
| voice_furies_tisiphone_shout_tisiphone_avenge_1 | Tisiphone 0.92 | [triumphant] Avenged! | |
| voice_furies_tisiphone_shout_lost_0 | Tisiphone 0.92 | [low, shaking] Blood for her blood! | a sister falls |
| voice_furies_tisiphone_shout_enrage_0 | Tisiphone 0.92 | [roar into words] You will bleed for this! | berserk |
| voice_furies_tisiphone_shout_death_0 | Tisiphone 0.92 | [a last command] Avenge... me... | death |

## SFX cards

| id | length | what it is | placeholder now |
|---|---|---|---|
| c5_fury_torch_brand | 0.7 s | a torch swept in an arc: a roaring fire whoosh and crackle | swing_heavy; 2 takes |
| c5_fury_fire_throw | 0.9 s | a ball of fire flung high: a whoomp of ignition and a fluttering flame trailing away | spin |
| c5_fury_fire_land | 0.8 s | fire splashing down on stone: a burst of flame and a hiss of embers | fireball_impact; 2 takes |
| c5_fury_whip_crack | 0.5 s | a long whip cracking, a wet venomous snap at the end | swing_light; 2 takes |
| c5_fury_whip_coil | 0.9 s | a whip wrapping round a body and hauling: leather zip and a tight creak | (none) |
| c5_fury_sickle_reap | 0.6 s | a sickle swept low and fast: a thin keen metal hiss, a blood-wet slice | swing_heavy; 2 takes |
| c5_fury_leap_land | 0.7 s | a body landing hard from a leap: a heavy thud, a splash of shallow water | ground_slam |
| c5_fury_vengeance | 0.8 s | the wrath passing between sisters: a rising whispered hiss of three voices, sharp at the end | (none) |
| c5_fury_isle_sink | 2.5 s | a stone island grinding down into dark water: stone groan, a deep glug, bubbles boiling up | ground_slam |
| c5_medusa_rise | 3.0 s | a giant face of black water rising out of the river: a huge surge, water sheeting off, a deep sucking roar | ground_slam + impact_earth |
| c5_medusa_gaze | 0.8 s | her gaze striking: a cold glassy chime and stone crackling over flesh | impact_earth |
| c5_hero_stone_free | 0.6 s | the stone crust breaking off the hero: a sharp crack and pebbles falling | impact_earth |
| c5_medusa_sink | 2.5 s | the face draining back into the river: a long collapsing gush and gurgle | (none) |

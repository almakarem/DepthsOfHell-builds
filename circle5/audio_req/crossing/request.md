# c5cross audio request: the Crossing of the Styx (end of 5-3)

Worker: c5cross (branch c5g-cross). Two speakers: **phlegyas** (the boatman, the designed voice in data/voice_cast.json,
the same voice as c5gua's fight lines; reference only) and **argenti** (Filippo Argenti, a drowned Florentine knight:
use guardian_male, rougher and wetter, half drowned). Tags in [brackets] are delivery notes, not words.

Wire-in: every line is spoken through main.dialog.bark with voice id `voice_<line id>` (Crossing._say: it plays only when
Sfx.has_sound("voice_<id>")); add them to data/sounds.json under those ids. SFX ids below fall back to the placeholder named
until they land. The Crossing's music (music_crossing) is already in (audio_out/music).

All mono, -18 dBFS peak-normalised, dry (the boatman's lines get no fx; Argenti's a little wet gurgle is fine baked in).

## Voice lines: Phlegyas (spared: he rows the party over, grumbling)

| line id | text | efforts / notes |
|---|---|---|
| crossing_phlegyas_arrive | [grumbling, tired] Who lit my fires? Again. Always again. Well, get down here. | the skiff comes in to the tower's jetty |
| crossing_phlegyas_board | [grumbling] Get in, then. Sit. Do not rock my boat. | the ride starts |
| crossing_phlegyas_grumble_1 | [muttering] Fires, fires. Always fires, and always someone who wants carrying. | every ~9 s through the ride, in order |
| crossing_phlegyas_grumble_2 | [bitter chuckle] You knocked me down, and now I row you. Hah. | |
| crossing_phlegyas_grumble_3 | [irritated] Keep them off the sides. They scratch the paint. | |
| crossing_phlegyas_grumble_4 | [straining at the pole] Heavier than a dead man. Much heavier. | |
| crossing_phlegyas_grumble_5 | [low, grim] The mud wants you. Let it have the next one, not you. | |
| crossing_phlegyas_grumble_6 | [warning, grumbling] Mind the hands. They hold on longer than you'd think. | |
| crossing_phlegyas_grumble_7 | [proud, grumbling] I have rowed this water since before your grandfathers were sinners. | |
| crossing_phlegyas_argenti | [furious shout] Argenti! Get your filthy hands off my boat! | Argenti grabs the side |
| crossing_phlegyas_argenti_off | [nasty laugh] Hah! Let the mud have you, Filippo. | Argenti is torn under |
| crossing_phlegyas_land | [grumbling, dismissive] Out. Out of my boat. And don't light my fires again. | the far bank |

## Voice lines: Filippo Argenti

| line id | text | efforts / notes |
|---|---|---|
| crossing_argenti_grab | [wet, furious, hauling himself up] Who are you, come here before your time? | he climbs out of the mud and grabs the skiff |
| crossing_argenti_off | [panic, screaming] No! Not the mud! NOT THE MUD! | knocked off, the souls take him |
| voice_argenti_effort_1 | [effort, roar] (a heaving roar as he wrenches the boat) | 2 takes, ~1 s each; his heave every 6-9 s |
| voice_argenti_hurt_1 | [pain grunt] (a short wet grunt) | 3 takes, ~0.4 s; when struck |
| voice_argenti_scream_1 | [screaming, drowning] (a long scream torn into gurgles and choking as he is dragged under) | 2 takes, ~2.5 s; the souls tear him apart |

## Voice lines: the wrathful souls

| line id | text | efforts / notes |
|---|---|---|
| crossing_souls_argenti | [a crowd, many voices snarling, chanting] At Filippo Argenti! At him! | 3-6 voices layered; as they rise round him |
| voice_crossing_souls_tear | [a crowd snarling, savage, wet] (no words: snarls, howls, thrashing breath) | ~3 s, under the scream |

## SFX cards

| id | length | what it is | placeholder now |
|---|---|---|---|
| c5_cross_water_lap | 3.0 s loop | black, oily water lapping slowly against a wooden hull moving at walking pace: soft slaps, a thick, sticky gurgle, no splashing | travel_water; seamless loop |
| c5_cross_hull_creak | 1.2 s | an old wooden skiff creaking as it rolls: planks and a wet rope groan | hit_wood (quiet); 3 takes |
| c5_cross_pole_push | 0.9 s | an iron-shod pole pushed into deep mud and pulled back out: a thick wet thunk, then a sucking release | swing_spear; 3 takes |
| c5_cross_climber_haul | 0.8 s | a drowned body hauling itself up a hull side out of black water: wet slapping hands on wood, water streaming off | impact_water; 3 takes |
| c5_cross_climber_splash | 0.7 s | a body knocked back into deep thick water: a heavy, dull splash and a gulping close | impact_water; 3 takes |
| c5_cross_argenti_grab | 1.2 s | a heavy armoured man slamming both hands onto a boat's gunwale and wrenching it: a crack of wood, the boat lurching, water slopping over | hit_wood + boss_roar (quiet) |
| c5_cross_swarm_thrash | 3.0 s | many bodies thrashing in black water around one, tearing at him: churning splashes, ripping cloth, a sink at the end | impact_water x7 (the current stand-in) |
| c5_cross_beach | 1.2 s | a wooden skiff grinding up onto a muddy bank: a long wet scrape and a final wooden thump | hit_wood |
| c5_cross_signal_fire | 1.0 s | a cold iron fire basket catching light: a soft whoomp, a crackle growing | lantern_ignite |

# c5mobs audio request: the Fifth Circle mobs (SFX and efforts)

Worker: c5mobs (branch c5g-mobs). Wire-in: data/sounds.json ids below; the mobs name them in data/mobs.json
"sounds" ({kind: id}, Enemy.mob_sound) and their scripts (scripts/enemies/<id>.gd). Until they land every id falls
back to a placeholder already in the game (impact_water, c4_coin_hound_bite/growl, gd_abbess_water/sink,
gd_inquisitor_iron_hiss, fire_douse, voice_resident_choir) or to silence, so nothing breaks.

All mono, -18 dBFS peak-normalised, dry (the game adds its own space and distance). Mobs are heard many at a time:
keep each short and mid-low, nothing shrill, nothing that tires on the tenth repeat. Make 2 or 3 takes of anything
that repeats (files <id>_1, <id>_2, ...: Sfx picks one at random); one take is fine for the rest.

Efforts (grunts, snarls, gurgles, the hymn) can go on existing voices: suggested voice in the notes column. They are
wordless.

## Shared

| id | length | what it is | notes |
|---|---|---|---|
| c5_mud_splat | 0.5 s | a fist-sized lump of wet swamp mud slapping into the ground and spattering | mud balls landing, a Brawler's slam, a Gnasher landing; 3 takes; thick and wet, not watery |

## Brawler (big mud-caked brute: punches, double-fist slams, a head-down charge)

| id | length | what it is | notes |
|---|---|---|---|
| c5_brawler_roar | 1.2 s | a big man's furious bellow, thick and phlegmy, as he sees you | aggro; guardian_male voice pitched down a little |
| c5_brawler_grunt | 0.4 s | a heaving grunt of effort as he swings | each attack; 3 takes; same voice |
| c5_brawler_death | 1.5 s | a choking, gurgling collapse into mud | same voice + a heavy wet body-fall |

## Gnasher (lean, starved soul that leaps on your back and bites until shaken off)

| id | length | what it is | notes |
|---|---|---|---|
| c5_gnasher_snarl | 0.8 s | a thin, wet, rasping snarl through bared teeth | aggro; a man's voice made animal; quiet-ish |
| c5_gnasher_latch | 0.5 s | it lands on a back and grips: a thump, a clutch of cloth and a hiss | 2 takes |
| c5_gnasher_bite | 0.35 s | teeth sinking into a shoulder: a wet crunch and a growl through it | repeats every 0.75 s while it holds on; 3 takes, keep it short |
| c5_gnasher_death | 1.0 s | a shrill yelp cut off, then a wet fall | |

## Wrath Knight (soot-black armour that glows hotter with each blow until he charges)

| id | length | what it is | notes |
|---|---|---|---|
| c5_wrath_knight_roar | 1.4 s | a muffled roar inside a closed helm, metal ringing with it | aggro; guardian_male voice, helm filter |
| c5_wrath_knight_grunt | 0.4 s | a helmed grunt of effort and the clank of plate | each swing; 3 takes |
| c5_wrath_knight_white_hot | 1.2 s | iron reaching white heat: a rising sizzle and crackle, a low furnace roar under it | the warning that he is about to charge: must read as "danger" from across a room |
| c5_wrath_knight_vent | 1.5 s | red-hot armour doused: a hard steam hiss that falls away, metal ticking as it cools | after his charge |
| c5_wrath_knight_death | 2.0 s | a knight in plate falling into mud: a groan in the helm, armour crashing, steam hissing out | |

## Mud Imp (small spiteful thing that throws mud balls)

| id | length | what it is | notes |
|---|---|---|---|
| c5_mud_imp_cackle | 0.9 s | a small, nasty, gleeful cackle, gurgling with mud | aggro; 2 takes; a small creature voice, not a child |
| c5_mud_imp_throw | 0.35 s | a quick throw: a wet scoop of mud and a little effort squeak | each throw; 3 takes |
| c5_mud_imp_death | 0.8 s | a squeal that ends in a wet plop | |

## Sullen Drowned (rises from black water, grabs and drags you under, sinks and resurfaces)

| id | length | what it is | notes |
|---|---|---|---|
| c5_drowned_gurgle | 1.2 s | a drowned man surfacing: water pouring off, a long wet gurgling breath | aggro, and each time it rises; 2 takes |
| c5_drowned_pull | 0.6 s | a grip dragging a body through black water: a heavy slosh and a sucking pull | repeats every 0.6 s while it holds you; 3 takes |
| c5_drowned_sink | 1.0 s | sinking back under black water: a slow glug and the surface closing | |
| c5_drowned_death | 1.5 s | a long bubbling exhale as it sinks for good | |

## Sullen Cantor (a drowned choir singer, only head and shoulders above the water; its hymn slows you and calls the hands)

| id | length | what it is | notes |
|---|---|---|---|
| c5_cantor_hymn | 2.4 s | one wordless phrase of a slow, mournful hymn sung through water: a deep male drone with gurgling in the throat | the cast; must end on a clear last note (that is when the hands are called); cantor voice with its voice_fx (low-pass + bubbling tremolo); 2 takes in the key of music_sullen_choir if possible |
| c5_cantor_breath | 0.8 s | a wet, rattling intake of breath before singing | aggro; same voice |
| c5_cantor_death | 1.8 s | the hymn breaking off into a long gurgle as it slips under | same voice |

## Mire Leech (a man-long leech that throws itself at you, clamps on and drinks)

| id | length | what it is | notes |
|---|---|---|---|
| c5_leech_hiss | 0.7 s | a low wet hiss and a ripple of slime | aggro; not vocal |
| c5_leech_latch | 0.5 s | a sucker clamping onto skin: a wet slap and a tight suction pop | the lunge landing; 2 takes |
| c5_leech_drain | 1.0 s | slow heavy gulping through a sucker | two gulps a second; plays every second while it drinks; 2 takes |
| c5_leech_death | 1.2 s | a burst, a long deflating squelch | |

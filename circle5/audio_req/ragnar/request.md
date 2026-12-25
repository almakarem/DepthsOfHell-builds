# c5gua audio request: Ragnar, the Infernal Berserker (Guardian of 5-2, The Brawling Flats)

Worker: c5gua (branch c5g-gua). Speaker: **guardian_male** (the existing voice; Ragnar's lines are mostly efforts:
roars, grunts, a few barked words). A huge mud-and-blood berserker with two axes, all rage and lungs. Tags in
[brackets] are delivery notes, not words; lines that are only a tag are wordless efforts.

Wire-in: data/sounds.json `voice_ragnar_*` (Enemy._shout -> Sfx.say_any("ragnar_shout_<key>"); `voice_ragnar_bark`
on engage). SFX ids below fall back to the placeholder named until they land.

All mono, -18 dBFS peak-normalised, dry.

## Voice lines (guardian_male)

| line id | text | efforts / notes |
|---|---|---|
| voice_ragnar_bark | [roar] RAAAGH! Stand and BLEED! | engage, once; a full roar then the words |
| voice_ragnar_shout_whirl_0 | [roar] RAAAH! | Twin Axe Whirl; effort only |
| voice_ragnar_shout_whirl_1 | [bellow] Come! COME! | |
| voice_ragnar_shout_leap_0 | [roar] HAAH! | Leap Smash, as he jumps |
| voice_ragnar_shout_leap_1 | [bellow] Under me! | |
| voice_ragnar_shout_headbutt_0 | [grunt] HRAH! | Headbutt Grab; short |
| voice_ragnar_shout_headbutt_1 | [growl] Closer! | |
| voice_ragnar_shout_soul_throw_0 | [roar] CATCH! | Soul Throw |
| voice_ragnar_shout_soul_throw_1 | [bellow] Take him! | |
| voice_ragnar_shout_frenzy_0 | [roar, long] RAAAAAAGH! | his Rage is full: Frenzy; 2 to 3 s |
| voice_ragnar_shout_frenzy_1 | [roar] BLOOD! BLOOD! | |
| voice_ragnar_shout_enrage_0 | [roar, longest] RAAAAAAAAGH! | berserk: the Frenzy never ends; 3 to 4 s, breaking at the end |
| voice_ragnar_shout_enrage_1 | [roaring words] No end! NO END! | |
| voice_ragnar_shout_death_0 | [grunt, dying] Hhh... more... | death |

## SFX cards

| id | length | what it is | placeholder now |
|---|---|---|---|
| c5_ragnar_axe_whirl | 0.6 s loop | two heavy axes whirling round a body: alternating deep whooshes, a low thrum | swing_axe; seamless loop |
| c5_ragnar_axe_bite | 0.35 s | an axe biting into a body through leather: a wet chop | gd_axe_bite; 3 takes |
| c5_ragnar_leap_land | 1.0 s | a huge armoured man landing from a jump onto mud-caked stone: a thud, stone cracking, mud spattering | ground_slam + impact_earth |
| c5_ragnar_headbutt | 0.4 s | a skull smashed into a face: a dull hard crack | mob_slam; 2 takes |
| c5_ragnar_soul_tear | 0.9 s | a soul torn out of thick mud: a sucking pull and a wet rip, a faint moan in it | gd_gorger_retch_splash |
| c5_ragnar_frenzy | 1.4 s | rage boiling over: a heartbeat that quickens, a blood-rush roar of air rising | miniboss_roar (pitched) |
| c5_ragnar_calm | 1.0 s | the frenzy draining: a long ragged exhale, the heartbeat slowing | (none: silence) |

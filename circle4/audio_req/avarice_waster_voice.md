# The Waster (`avarice_waster`): voice request

The fat Avarice Twin, the Miser's brother (4-2). He is never placed alone: the Miser brings him. Read from DepthsOfHell `origin/tripo-rigs-twins` (scripts/enemies/avarice_twin.gd, data/mobs.json `minibosses.avarice_waster` and the abilities, data/guardian_events/avarice_waster.json, data/guardian_sounds.json `guardians.avarice_waster`) and `origin/circle-four` data/story.json.

Now on the shared Guardian Male voice (voice_cast `"avarice_waster": "=guardian_male"`, voice_fx pitch 1.07 shifted). His efforts borrow the Gorger's (`vox_gorger_*` at pitch 0.92, "a fat, wet, wheezing man").

## 1. Voice

A huge, flushed man in his fifties, the Miser's twin: a loud, fruity, wet baritone that cracks up into giddy giggles, short of breath under his own weight. Bawdy, swaggering tavern English. He talks fast and generously, half-laughing, like a drunk lord throwing coins to a crowd. Reckless, jolly and cruel without noticing, and he wheezes between phrases.

## 2. Lines

Status: **IN GAME** = already spoken by the game (record it again in his own voice). **ON-SCREEN** = shown on screen at this moment but not spoken yet. **PROPOSED** = new text.

For TTS, send the tag, then a space, then the text.

| id | text (exact) | file | tag | status, trigger |
|---|---|---|---|---|
| avarice_waster_bark | Spend it! Spend it all! There is always more! | voice_avarice_waster_bark.mp3 | [booming, giddy] | IN GAME: his bark (mobs.json `bark`) |
| death_avarice_waster_back | Back for more? There's always more! Spend it all! | voice_death_avarice_waster_back.mp3 | [jolly, mocking] | IN GAME: replaces the bark once he has killed you (`after_death` `avarice_waster_back`) |
| avarice_waster_shout_down_0 | Down, not out. | voice_avarice_waster_shout_down_0.mp3 | [wheezing, chuckling] | ON-SCREEN "DOWN, NOT OUT": he is brought down while his brother stands. Needs a code hook (README) |
| avarice_waster_shout_revive_0 | The books don't balance. | voice_avarice_waster_shout_revive_0.mp3 | [laughing, booming] | ON-SCREEN "THE BOOKS DON'T BALANCE": he gets back up at half health. Needs a code hook |
| avarice_waster_shout_enrage_0 | Brother! Oh, get up, get up! | voice_avarice_waster_shout_enrage_0.mp3 | [distraught, bellowing] | PROPOSED: his brother has gone down and he takes up his moves (shout key `enrage`) |
| avarice_waster_shout_enrage_1 | Who'll count it now? | voice_avarice_waster_shout_enrage_1.mp3 | [wailing, furious] | PROPOSED, same moment |
| avarice_waster_shout_gold_hurl_0 | Catch! | voice_avarice_waster_shout_gold_hurl_0.mp3 | [gleeful shout] | PROPOSED: Gold Hurl (`gold_hurl`) |
| avarice_waster_shout_gold_hurl_1 | Keep the change! | voice_avarice_waster_shout_gold_hurl_1.mp3 | [laughing] | PROPOSED, same |
| avarice_waster_shout_coin_spill_0 | Have some more! | voice_avarice_waster_shout_coin_spill_0.mp3 | [generous, booming] | PROPOSED: Coin Spill (`coin_spill`) |
| avarice_waster_shout_coin_spill_1 | Plenty for everyone! | voice_avarice_waster_shout_coin_spill_1.mp3 | [giddy, laughing] | PROPOSED, same |
| avarice_waster_shout_sack_slam_0 | Heavy, isn't it? | voice_avarice_waster_shout_sack_slam_0.mp3 | [grinning, heaving] | PROPOSED: Sack Slam (`sack_slam`) |
| avarice_waster_shout_sack_slam_1 | All of it, on your head! | voice_avarice_waster_shout_sack_slam_1.mp3 | [booming, gleeful] | PROPOSED, same |
| avarice_waster_shout_tug_of_war_0 | Round we go! | voice_avarice_waster_shout_tug_of_war_0.mp3 | [jolly, wheezing] | PROPOSED: Tug of War (`tug_of_war`; it is the Miser's move, so this only plays if the Waster starts it) |
| avarice_waster_shout_twin_hook_0 | Your turn to pay! | voice_avarice_waster_shout_twin_hook_0.mp3 | [mocking, loud] | PROPOSED: Hook Pull, taken up from his brother (`twin_hook`) |
| avarice_waster_shout_twin_rake_0 | Out of my way! | voice_avarice_waster_shout_twin_rake_0.mp3 | [bellowing] | PROPOSED: the rake, taken up (`twin_rake`) |
| avarice_waster_shout_death_0 | All... spent... | voice_avarice_waster_shout_death_0.mp3 | [dying, wheezing] | PROPOSED: his final death. Needs a code hook |

The King's wake lines about him ("The Waster spent your life like the rest of it...", "The Waster threw his gold at you...") are not part of this request.

## 3. Efforts and shouts

Wordless voice for ClipEvents (data/guardian_sounds.json). With more than one take, the game picks one at random. Send the tag, then the sound letters. He is the only Fourth Circle Guardian whose idle breath plays (`idle:breath` is on: the wheeze).

| id | files | guardian_sounds key, clip moment (s) | takes (tag + sound) | seconds | level |
|---|---|---|---|---|---|
| vox_avarice_waster_grunt | vox_avarice_waster_grunt_1..3.wav | `grunt`: rake 0.617, hook 0.75 / 1.30 (taken-up moves) | 1 `[jolly grunt] Hoh!` 2 `[heavy grunt] Hrrgh!` 3 `[wet grunt] Uhhah!` | 0.15–0.9 | -17 |
| vox_avarice_waster_hurl | vox_avarice_waster_hurl_1..3.wav | `hurl:grunt`: hurl 0.80 (Gold Hurl) | 1 `[laughing heave] Ha-ha!` 2 `[gleeful grunt] Hyah!` 3 `[giddy shout] Hoo-hah!` | 0.2–1.0 | -17 |
| vox_avarice_waster_heavy | vox_avarice_waster_heavy_1..3.wav | `slam:grunt`: slam 0.883 (Sack Slam) | 1 `[huge heave] HRRAAGH!` 2 `[belly grunt] HUUMPH!` 3 `[wet heave] Hhurrgh!` | 0.2–1.0 | -16 |
| vox_avarice_waster_hurt | vox_avarice_waster_hurt_1..3.wav | `hit:grunt`: hit 0.033 | 1 `[wet grunt] Oof!` 2 `[wheezing yelp] Ooh!` 3 `[pained huff] Hngh!` | 0.15–0.9 | -17 |
| vox_avarice_waster_roar | vox_avarice_waster_roar_1..2.wav | `roar`: roar 0.867 (brother down, berserk) | 1 `[bellowing roar] RAAAAAAH!` 2 `[furious bellow] HWAAAAAGH!` | 0.9–2.6 | -14 |
| vox_avarice_waster_breath | vox_avarice_waster_breath_1..3.wav | `breath` and `idle:breath`: idle 0.683 / 2.367 | 1 `[wet wheeze] Hhhhh-hhh.` 2 `[heavy panting] Hah... hah.` 3 `[wheezy chuckle] Heh-hhh.` | 0.4–1.6 | -26 |
| vox_avarice_waster_death | vox_avarice_waster_death_1..2.wav | `death:grunt`: death 0.10 (also when he goes down) | 1 `[gurgling groan] Uuuurrgh...` 2 `[wheezing death] Hhuuaaahh...` | 0.7–2.2 | -16 |
| vox_avarice_waster_last_breath | vox_avarice_waster_last_breath.wav | `death:breath` (no breath moment in his death clip yet; optional) | `[fading wheeze] Hhhuuhhh...` | 0.7–2.2 | -22 |

Total: 16 lines (2 in game, 2 on-screen, 12 proposed); 8 effort kinds, 20 takes.

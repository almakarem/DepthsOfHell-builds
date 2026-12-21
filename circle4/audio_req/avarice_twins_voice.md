# The Miser (`avarice_twins`): voice request

The thin Avarice Twin, Guardian of 4-2. The floor places him and he brings his brother the Waster (`avarice_waster`, see avarice_waster_voice.md). Read from DepthsOfHell `origin/tripo-rigs-twins` (scripts/enemies/avarice_twin.gd, data/mobs.json `minibosses.avarice_twins` and the abilities, data/guardian_events/avarice_twins.json, data/guardian_sounds.json `guardians.avarice_twins`) and `origin/circle-four` data/story.json.

Now on the shared Guardian Male voice (voice_cast `"avarice_twins": "=guardian_male"`, voice_fx pitch 0.84 shifted). His efforts borrow the Bell Ringer's (`vox_bell_ringer_*` at pitch 1.12, "a thin old man").

## 1. Voice

A starved, hunched old man of about seventy: a thin, wheezy, high rasp with hissing sibilants and a wet click in the throat. Gutter-English vowels, mean and grasping. He mutters fast, rises to a shrill squeal when anything he owns is touched, and clutches each word like a coin. Suspicious, possessive and whining. He sounds like the same blood as his brother, but starved where his brother is fat.

## 2. Lines

Status: **IN GAME** = already spoken by the game (record it again in his own voice). **ON-SCREEN** = the game shows this text at this moment but does not speak it; the spoken text is the on-screen text in sentence case. **PROPOSED** = new text.

For TTS, send the tag, then a space, then the text.

| id | text (exact) | file | tag | status, trigger |
|---|---|---|---|---|
| avarice_twins_bark | Mine. All of it. And what is his is mine as well. | voice_avarice_twins_bark.mp3 | [greedy, hissing] | IN GAME: intro bark when the fight starts (mobs.json `bark`) |
| death_avarice_twins_back | You again! Mine! Whatever you carry is mine as well. | voice_death_avarice_twins_back.mp3 | [shrill, grasping] | IN GAME: replaces the bark once the twins have killed you (`after_death` `avarice_twins_back`) |
| avarice_twins_shout_down_0 | Down, not out. | voice_avarice_twins_shout_down_0.mp3 | [wheezing, spiteful] | ON-SCREEN "DOWN, NOT OUT": he is brought down while his brother stands. Needs a code hook (README) |
| avarice_twins_shout_revive_0 | The books don't balance. | voice_avarice_twins_shout_revive_0.mp3 | [gleeful, rasping] | ON-SCREEN "THE BOOKS DON'T BALANCE": he gets back up at half health. Needs a code hook |
| avarice_twins_shout_enrage_0 | Get up, brother! Get up, you fool! | voice_avarice_twins_shout_enrage_0.mp3 | [frantic, shrill] | PROPOSED: his brother has gone down and he takes up his moves (take_up calls _enrage, which shouts `enrage`) |
| avarice_twins_shout_enrage_1 | Not him! He owes me! | voice_avarice_twins_shout_enrage_1.mp3 | [panicked, furious] | PROPOSED, same moment |
| avarice_twins_shout_hoard_shield_0 | Hoarded! | voice_avarice_twins_shout_hoard_shield_0.mp3 | [triumphant hiss] | ON-SCREEN "HOARDED": Hoard Shield, the box raised over his brother (`hoard_shield`) |
| avarice_twins_shout_hoard_shield_1 | Behind the box, brother! | voice_avarice_twins_shout_hoard_shield_1.mp3 | [urgent, hissing] | PROPOSED, same |
| avarice_twins_shout_dropped_0 | No! My box! | voice_avarice_twins_shout_dropped_0.mp3 | [anguished squeal] | PROPOSED. On screen the game shows "DROPPED IT" when you break his hoard. Needs a code hook |
| avarice_twins_shout_twin_hook_0 | Come here, come here! | voice_avarice_twins_shout_twin_hook_0.mp3 | [greedy, eager] | PROPOSED: Hook Pull (`twin_hook`) |
| avarice_twins_shout_twin_hook_1 | Mine! | voice_avarice_twins_shout_twin_hook_1.mp3 | [snarling] | PROPOSED, same |
| avarice_twins_shout_twin_rake_0 | Hands off! | voice_avarice_twins_shout_twin_rake_0.mp3 | [snapping, shrill] | PROPOSED: the hook's rake (`twin_rake`) |
| avarice_twins_shout_twin_rake_1 | Thief! Thief! | voice_avarice_twins_shout_twin_rake_1.mp3 | [shrill, accusing] | PROPOSED, same |
| avarice_twins_shout_tug_of_war_0 | Pull, brother! Pull! | voice_avarice_twins_shout_tug_of_war_0.mp3 | [straining, eager] | PROPOSED: Tug of War, the chain spun between them (`tug_of_war`) |
| avarice_twins_shout_gold_hurl_0 | It hurts to throw it! | voice_avarice_twins_shout_gold_hurl_0.mp3 | [pained, grudging] | PROPOSED: Gold Hurl, his brother's move after he takes it up (`gold_hurl`) |
| avarice_twins_shout_coin_spill_0 | Every coin comes back to me! | voice_avarice_twins_shout_coin_spill_0.mp3 | [grudging, sharp] | PROPOSED: Coin Spill, taken up (`coin_spill`) |
| avarice_twins_shout_sack_slam_0 | Heavy! So heavy! | voice_avarice_twins_shout_sack_slam_0.mp3 | [straining, gleeful] | PROPOSED: Sack Slam, taken up (`sack_slam`) |
| avarice_twins_shout_death_0 | My... gold... | voice_avarice_twins_shout_death_0.mp3 | [dying, whimpering] | PROPOSED: his final death. Needs a code hook |

The wake lines about the twins ("Two brothers, one fortune...", "The Miser pushed his weights...") are the King's, and the "Miser" in the wake line is the mob, not this Guardian. They are not part of this request.

## 3. Efforts and shouts

Wordless voice for ClipEvents (data/guardian_sounds.json). With more than one take, the game picks one at random. Send the tag, then the sound letters.

| id | files | guardian_sounds key, clip moment (s) | takes (tag + sound) | seconds | level |
|---|---|---|---|---|---|
| vox_avarice_twins_grunt | vox_avarice_twins_grunt_1..3.wav | `grunt`: rake 0.633, hurl 0.80 | 1 `[wiry grunt] Hkh!` 2 `[hissing effort] Hssah!` 3 `[snarling grunt] Nyah!` | 0.15–0.9 | -17 |
| vox_avarice_twins_hook | vox_avarice_twins_hook_1..3.wav | `hook:grunt`: hook 0.75 (throw), 1.30 (yank) | 1 `[grasping grunt] Hup!` 2 `[yanking effort] Hnnk!` 3 `[greedy snarl] Grah!` | 0.15–0.8 | -17 |
| vox_avarice_twins_heavy | vox_avarice_twins_heavy_1..2.wav | `slam:grunt`: slam 0.883 (Sack Slam, taken up) | 1 `[strained grunt] Hnnngh!` 2 `[wheezing heave] Hhuurgh!` | 0.2–1.0 | -16 |
| vox_avarice_twins_lift | vox_avarice_twins_lift_1..2.wav | `hoard:grunt`: hoard 0.85 (the box hoisted up) | 1 `[straining lift] Nnnnh!` 2 `[old man heave] Hrrrnn!` | 0.3–1.2 | -17 |
| vox_avarice_twins_hurt | vox_avarice_twins_hurt_1..3.wav | `hit:grunt`: hit 0.033 | 1 `[thin yelp] Ah!` 2 `[whining wince] Eeh!` 3 `[pained hiss] Sssah!` | 0.15–0.9 | -17 |
| vox_avarice_twins_roar | vox_avarice_twins_roar_1..2.wav | `roar`: roar 0.833 (brother down, berserk) | 1 `[anguished shriek] AAAAAAH!` 2 `[furious screech] RRAAAAAH!` | 0.9–2.0 | -14 |
| vox_avarice_twins_breath | vox_avarice_twins_breath_1..2.wav | `breath`: idle 0.633 / 2.233 (only if `idle:breath` is turned back on) | 1 `[wheezy breath] Hhhhh.` 2 `[sniffling breath] Hhff.` | 0.4–1.6 | -26 |
| vox_avarice_twins_death | vox_avarice_twins_death_1..2.wav | `death:grunt`: death 0.10 (also when he goes down) | 1 `[wheezing death] Aaahh...` 2 `[death rattle] Hhhkkhhh...` | 0.7–2.2 | -16 |
| vox_avarice_twins_last_breath | vox_avarice_twins_last_breath.wav | `death:breath` (no breath moment in his death clip yet; optional) | `[fading wheeze] Hhhhaaa...` | 0.7–2.2 | -22 |

Total: 18 lines (2 in game, 3 on-screen, 13 proposed); 9 effort kinds, 20 takes.

# The Gilt Knight (`gilt_knight`): voice request

Guardian of 4-5, "Guardian of the Counting Floor", the gilded paladin who drowned in his own treasure. Read from DepthsOfHell `origin/tripo-rigs-knight` (scripts/enemies/gilt_knight.gd, data/mobs.json `minibosses.gilt_knight` and the abilities, data/guardian_events/gilt_knight.json, data/guardian_sounds.json `guardians.gilt_knight`) and `origin/circle-four` data/story.json.

Now on the shared Guardian Male voice (voice_cast `"gilt_knight": "=guardian_male"`, voice_fx pitch 0.82 shifted, with a short metallic echo for the closed helm). His efforts borrow the Inquisitor's (`vox_inquisitor_*` at pitch 0.94).

## 1. Voice

A huge knight of about fifty: a deep, resonant bass-baritone, heard from inside a closed great helm. Formal, courtly English with the cadence of a sworn paladin. He speaks slowly and with great weight, each phrase set down like a stack of coin. Courteous, solemn and pitiless. He believes he does you a kindness by taking your gold, and your life with it.

## 2. Lines

Status: **IN GAME** = already spoken by the game (record it again in his own voice). **ON-SCREEN** = the game shows this text at this moment but does not speak it yet. **PROPOSED** = new text.

For TTS, send the tag, then a space, then the text.

Weight of Gold: his damage rises with the gold his foe carries (crystals and the Calf's coins), weighed every 0.5 s. The first time it bites, the game shows "WEIGHT OF GOLD +N%". At berserk his gilt cracks (faster, and he takes blows harder).

| id | text (exact) | file | tag | status, trigger |
|---|---|---|---|---|
| gilt_knight_bark | You carry so much. Let me lighten you. | voice_gilt_knight_bark.mp3 | [solemn, courteous] | IN GAME: intro bark when the fight starts (mobs.json `bark`) |
| death_gilt_knight_back | Heavier than before. Let me lighten you again. | voice_death_gilt_knight_back.mp3 | [grave, patient] | IN GAME: replaces the bark once he has killed you (`after_death` `gilt_knight_back`) |
| gilt_knight_shout_weight_of_gold_0 | The weight of gold. I feel it on you. | voice_gilt_knight_shout_weight_of_gold_0.mp3 | [deep, knowing] | PROPOSED: spoken over the on-screen "WEIGHT OF GOLD +N%" (weigh(), first time). The on-screen text has a number, so the spoken words differ. Needs a code hook |
| gilt_knight_shout_weight_of_gold_1 | Such a burden. I will take it. | voice_gilt_knight_shout_weight_of_gold_1.mp3 | [grave, kindly] | PROPOSED, same moment |
| gilt_knight_shout_enrage_0 | The gilt cracks. | voice_gilt_knight_shout_enrage_0.mp3 | [low, ominous] | ON-SCREEN "THE GILT CRACKS": berserk at half health (shout key `enrage`, no code needed) |
| gilt_knight_shout_enrage_1 | Beneath the gold, it burns. | voice_gilt_knight_shout_enrage_1.mp3 | [rising, furious] | PROPOSED, same moment |
| gilt_knight_shout_mace_combo_0 | Tithe! Tithe! Tithe! | voice_gilt_knight_shout_mace_combo_0.mp3 | [booming, rhythmic] | PROPOSED: Mace Combo, three blows (`mace_combo`) |
| gilt_knight_shout_mace_combo_1 | Pay your due! | voice_gilt_knight_shout_mace_combo_1.mp3 | [stern, loud] | PROPOSED, same |
| gilt_knight_shout_shield_bash_0 | Make way. | voice_gilt_knight_shout_shield_bash_0.mp3 | [cold, heavy] | PROPOSED: Shield Bash (`shield_bash`) |
| gilt_knight_shout_shield_bash_1 | Kneel before the vault. | voice_gilt_knight_shout_shield_bash_1.mp3 | [commanding, deep] | PROPOSED, same |
| gilt_knight_shout_gold_leaf_0 | Be gilded. | voice_gilt_knight_shout_gold_leaf_0.mp3 | [solemn, blessing] | PROPOSED: Gold Leaf, the cone that gilds the floor (`gold_leaf`) |
| gilt_knight_shout_gold_leaf_1 | Gold, for the unworthy. | voice_gilt_knight_shout_gold_leaf_1.mp3 | [disdainful, grave] | PROPOSED, same |
| gilt_knight_shout_melt_down_0 | Molten tribute! | voice_gilt_knight_shout_melt_down_0.mp3 | [roaring, charging] | PROPOSED: Melt Down, the shield-first charge that leaves molten gold (`melt_down`) |
| gilt_knight_shout_melt_down_1 | Stand, and be weighed! | voice_gilt_knight_shout_melt_down_1.mp3 | [booming, charging] | PROPOSED, same |
| gilt_knight_shout_death_0 | So... light... | voice_gilt_knight_shout_death_0.mp3 | [dying, relieved] | PROPOSED: his death. Needs a code hook |

The King's wake line about him ("The Gilt Knight hits harder for every crystal you carry. Spend them before you face him.") is not part of this request.

## 3. Efforts and shouts

Wordless voice for ClipEvents (data/guardian_sounds.json). With more than one take, the game picks one at random. Send the tag, then the sound letters. Keep `block:grunt` as the shield's ring (gd_shield_parry_ring): it is not a voice.

| id | files | guardian_sounds key, clip moment (s) | takes (tag + sound) | seconds | level |
|---|---|---|---|---|---|
| vox_gilt_knight_grunt | vox_gilt_knight_grunt_1..4.wav | `grunt`: combo 1.10, 1.617, 2.133 (Mace Combo's three blows) | 1 `[armored grunt] Hrah!` 2 `[heavy grunt] Hmph!` 3 `[deep effort] Hrrgh!` 4 `[clipped grunt] Hah!` | 0.15–0.9 | -17 |
| vox_gilt_knight_heavy | vox_gilt_knight_heavy_1..3.wav | `bash:grunt`: bash 0.50 (Shield Bash) | 1 `[shoving roar] HRAAH!` 2 `[heavy heave] Hhnnngh!` 3 `[driving grunt] HUP!` | 0.2–1.0 | -16 |
| vox_gilt_knight_leaf | vox_gilt_knight_leaf_1..2.wav | `leaf:grunt`: leaf 0.833 (Gold Leaf sweep) | 1 `[sweeping effort] Hhhaah!` 2 `[forceful exhale] Hrrah!` | 0.2–1.0 | -17 |
| vox_gilt_knight_hurt | vox_gilt_knight_hurt_1..3.wav | `hit:grunt`: hit 0.033 | 1 `[grunts, hurt] Ugh!` 2 `[pained growl] Grrh!` 3 `[winded grunt] Hhuh!` | 0.15–0.9 | -17 |
| vox_gilt_knight_roar | vox_gilt_knight_roar_1..2.wav | `roar`: roar 0.667 (berserk, the gilt cracks) | 1 `[thunderous roar] RAAAAAAGH!` 2 `[furious warcry] HRAAAAAAAH!` | 0.9–2.6 | -14 |
| vox_gilt_knight_breath | vox_gilt_knight_breath_1..2.wav | `breath`: idle 0.633 / 2.233 (only if `idle:breath` is turned back on) | 1 `[heavy breath] Hhhh.` 2 `[slow exhale] Hmmhh.` | 0.4–1.6 | -26 |
| vox_gilt_knight_death | vox_gilt_knight_death_1..2.wav | `death:grunt`: death 0.10 | 1 `[deep groan] Uuuuaaagh...` 2 `[dying growl] Nnnghhhh...` | 0.7–2.2 | -16 |
| vox_gilt_knight_last_breath | vox_gilt_knight_last_breath.wav | `death:breath` (no breath moment in his death clip yet; optional) | `[fading breath] Hhhaaahhh...` | 0.7–2.2 | -22 |

Total: 15 lines (2 in game, 1 on-screen, 12 proposed); 8 effort kinds, 19 takes.

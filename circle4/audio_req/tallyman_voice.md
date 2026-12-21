# The Tallyman (`tallyman`): voice request

Guardian of 4-1, "Guardian of the Gate Ledgers". Read from DepthsOfHell `origin/circle-four` (scripts/enemies/tallyman.gd, data/mobs.json `minibosses.tallyman`, data/guardian_events/tallyman.json, data/guardian_sounds.json `guardians.tallyman`, data/story.json `after_death`).

Now on the shared Guardian Male voice (voice_cast `"tallyman": "=guardian_male"`, voice_fx pitch 1.04, formant preserved). His efforts borrow Isaac's (`vox_isaac_*` at pitch 1.06).

## 1. Voice

A gaunt, stooped clerk in his late fifties: thin, dry and reedy, a little nasal, with crisp consonants and the odd ink-stained lisp on the "s". Educated, old-fashioned English clerk's diction, flat and precise. He speaks at an even, metronomic pace, as if reading entries into a ledger. He never shouts until the bill comes due. Cold, polite and pedantic, and he is counting you the whole time.

## 2. Lines

Status: **IN GAME** = the game already speaks this line (it was recorded on the shared voice; record it again in his own voice). **ON-SCREEN** = the game shows this text at this moment but does not speak it yet; the spoken text is the on-screen text in sentence case. **PROPOSED** = new line; the text is not in the game.

For TTS, send the tag, then a space, then the text, for example `[cold, precise] Every blow is entered. Every debt is paid.`

| id | text (exact) | file | tag | status, trigger |
|---|---|---|---|---|
| tallyman_bark | Every blow is entered. Every debt is paid. | voice_tallyman_bark.mp3 | [cold, precise] | IN GAME: his intro bark when the fight starts (mobs.json `bark`) |
| death_tallyman_back | Your account is still open. Shall we continue the count? | voice_death_tallyman_back.mp3 | [dry, courteous] | IN GAME: replaces the bark once he has killed you (story.json `after_death` `tallyman_back`) |
| tallyman_shout_settle_up_0 | Settle up. | voice_tallyman_shout_settle_up_0.mp3 | [cold, final] | ON-SCREEN "SETTLE UP": the tally is full and he begins Settle Up (shout key `settle_up`) |
| tallyman_shout_settle_up_1 | The bill is due. | voice_tallyman_shout_settle_up_1.mp3 | [flat, menacing] | PROPOSED, same moment |
| tallyman_shout_settle_up_2 | Time to settle up. | voice_tallyman_shout_settle_up_2.mp3 | [quiet, final] | PROPOSED, same moment |
| tallyman_shout_enrage_0 | The rate has changed. | voice_tallyman_shout_enrage_0.mp3 | [icy, clipped] | PROPOSED: berserk at half health, when the tally limit drops from 10 to 5 (shout key `enrage`) |
| tallyman_shout_enrage_1 | I count faster now. | voice_tallyman_shout_enrage_1.mp3 | [cold, quickening] | PROPOSED, same moment |
| tallyman_shout_tally_sweep_0 | Struck off. | voice_tallyman_shout_tally_sweep_0.mp3 | [dry, curt] | PROPOSED: Abacus Sweep starts (`tally_sweep`) |
| tallyman_shout_tally_sweep_1 | Carried over. | voice_tallyman_shout_tally_sweep_1.mp3 | [dry, curt] | PROPOSED, same |
| tallyman_shout_bead_shot_0 | One, two, three. | voice_tallyman_shout_bead_shot_0.mp3 | [counting, precise] | PROPOSED: Bead Shot, a fan of 3 beads (`bead_shot`) |
| tallyman_shout_bead_shot_1 | Count them. | voice_tallyman_shout_bead_shot_1.mp3 | [cold, precise] | PROPOSED, same |
| tallyman_shout_ink_line_0 | Sign here. | voice_tallyman_shout_ink_line_0.mp3 | [bored, clerical] | PROPOSED: Ink Line (`ink_line`) |
| tallyman_shout_ink_line_1 | In ink, and final. | voice_tallyman_shout_ink_line_1.mp3 | [cold, precise] | PROPOSED, same |
| tallyman_shout_audit_stamp_0 | Audited! | voice_tallyman_shout_audit_stamp_0.mp3 | [sharp, loud] | PROPOSED: Audit Stamp (`audit_stamp`) |
| tallyman_shout_audit_stamp_1 | Stamped! | voice_tallyman_shout_audit_stamp_1.mp3 | [sharp, loud] | PROPOSED, same |
| tallyman_shout_death_0 | The sum... does not... balance. | voice_tallyman_shout_death_0.mp3 | [dying, disbelieving] | PROPOSED: his death. Needs a code hook (see README) |

The death "wake" line about him ("The Tallyman counted every blow and settled the bill at ten. Hit him slower, or finish faster.") is spoken by the King, not by him. It is not part of this request.

## 3. Efforts and shouts

Wordless voice for ClipEvents (data/guardian_sounds.json). One file per take. With more than one take the game picks one at random (`_1`, `_2`...). Send the tag, then the sound letters. Seconds = how long the trimmed take should run. Level = RMS loudness in the game (tools/voice/efforts.json).

| id | files | guardian_sounds key, clip moment (s) | takes (tag + sound) | seconds | level |
|---|---|---|---|---|---|
| vox_tallyman_grunt | vox_tallyman_grunt_1..3.wav | `grunt`: sweep 0.80 (Abacus Sweep) | 1 `[sharp grunt] Hk!` 2 `[clipped effort] Hah!` 3 `[thin grunt] Nnh!` | 0.15–0.9 | -17 |
| vox_tallyman_heavy | vox_tallyman_heavy_1..3.wav | `stamp:grunt`: stamp 1.10 (Audit Stamp); `settle:grunt`: settle 1.383 (Settle Up slam) | 1 `[strained grunt] Hnngh!` 2 `[heavy effort] Hrraah!` 3 `[forceful grunt] Hhup!` | 0.2–1.0 | -16 |
| vox_tallyman_flick | vox_tallyman_flick_1..2.wav | `beads:cast`: beads 0.333; `ink:cast`: ink 0.417 (the flick of the abacus and the quill) | 1 `[sharp exhale] Tsst!` 2 `[quick breath] Hff!` | 0.1–0.5 | -20 |
| vox_tallyman_hurt | vox_tallyman_hurt_1..3.wav | `hit:grunt`: hit 0.017 | 1 `[pained gasp] Agh!` 2 `[sharp wince] Ngh!` 3 `[winded grunt] Uhh!` | 0.15–0.9 | -17 |
| vox_tallyman_roar | vox_tallyman_roar_1..2.wav | `roar`: roar 0.833 (berserk roar) | 1 `[furious shout] HRAAAAAH!` 2 `[enraged scream] AAAAAAGH!` | 0.9–2.2 | -14 |
| vox_tallyman_breath | vox_tallyman_breath_1..2.wav | `breath`: idle 0.633 / 2.233 (only plays if `idle:breath` is turned back on) | 1 `[slow exhale] Hhhh.` 2 `[dry sniff] Hmf.` | 0.4–1.6 | -26 |
| vox_tallyman_death | vox_tallyman_death_1..2.wav | `death:grunt`: death 0.15 | 1 `[dying groan] Aaahhh...` 2 `[choked cry] Nnnghaa...` | 0.7–2.2 | -16 |
| vox_tallyman_last_breath | vox_tallyman_last_breath.wav | `death:breath` (his death clip has no breath moment yet; optional) | `[fading breath] Hhhaaa...` | 0.7–2.2 | -22 |

Total: 16 lines (2 in game, 1 on-screen, 13 proposed); 8 effort kinds, 18 takes.

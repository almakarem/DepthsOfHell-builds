# Madame Usury (`madame_usury`): voice request

Guardian of 4-4, "Guardian of the Debtors' Cells", the moneylender. Read from DepthsOfHell `origin/tripo-rigs-usury` (scripts/enemies/madame_usury.gd, data/mobs.json `minibosses.madame_usury` with `loan` and the abilities, data/guardian_events/madame_usury.json, data/guardian_sounds.json `guardians.madame_usury`) and `origin/circle-four` data/story.json.

Now on the shared Guardian Female voice (voice_cast `"madame_usury": "=guardian_female"`, voice_fx pitch 0.95, formant preserved). Her efforts borrow Lilith's (`vox_lilith_*` at pitch 1.08 to 1.1).

## 1. Voice

An elegant woman in her early fifties: a low, velvety alto, smooth and a little smoky, with a cold edge under the warmth. Refined old-money English and immaculate diction, and she says "darling" like a signature. She is slow, purring and amused, never in a hurry, because time is what she charges for. Polite, patient and quite merciless.

## 2. Lines

Status: **IN GAME** = already spoken by the game (record it again in her own voice). **ON-SCREEN** = the game shows this text at this moment (madame_usury.gd `floating_text`) but does not speak it yet. The spoken text is the on-screen text in sentence case. **PROPOSED** = new text.

For TTS, send the tag, then a space, then the text.

The Loan (mobs.json `loan`): as the fight opens she lays a contract seal on the floor for 7 s. If you stand on it you sign: +40% damage on her, and 20 s later she collects twice the extra. If you strike her while she offers, or let the offer run out, you refuse, and she fights harder. At berserk she forces a second Loan on every hero, collected 15 s later.

| id | text (exact) | file | tag | status, trigger |
|---|---|---|---|---|
| madame_usury_bark | Everyone borrows, darling. The interest is what makes it interesting. | voice_madame_usury_bark.mp3 | [silky, amused] | IN GAME: intro bark when the fight starts (mobs.json `bark`) |
| death_madame_usury_back | Back so soon, darling? Your credit is excellent. | voice_death_madame_usury_back.mp3 | [purring, delighted] | IN GAME: replaces the bark once she has killed you (`after_death` `madame_usury_back`) |
| madame_usury_shout_loan_offer_0 | A loan, darling? | voice_madame_usury_shout_loan_offer_0.mp3 | [silky, inviting] | ON-SCREEN "A LOAN, DARLING?": offer_loan(), the seal is laid. Needs a code hook |
| madame_usury_shout_loan_offer_1 | Step onto the seal, darling. Sign. | voice_madame_usury_shout_loan_offer_1.mp3 | [coaxing, low] | PROPOSED: same moment (the label on the seal reads "step on the seal to sign") |
| madame_usury_shout_loan_taken_0 | Pleasure doing business. | voice_madame_usury_shout_loan_taken_0.mp3 | [satisfied, warm] | ON-SCREEN "PLEASURE DOING BUSINESS": take_loan(), the hero signed. Needs a code hook |
| madame_usury_shout_loan_refused_0 | How rude. | voice_madame_usury_shout_loan_refused_0.mp3 | [icy, offended] | ON-SCREEN "HOW RUDE": refuse_loan(), struck while she offers. Needs a code hook |
| madame_usury_shout_loan_refused_1 | How very rude. | voice_madame_usury_shout_loan_refused_1.mp3 | [cold, clipped] | PROPOSED: same moment |
| madame_usury_shout_loan_expired_0 | No signature? How rude. | voice_madame_usury_shout_loan_expired_0.mp3 | [disappointed, icy] | PROPOSED: the offer ran out unsigned. The game shows "HOW RUDE" here too, from the same refuse_loan(). Needs a code hook that knows which way it was refused; without one, play `loan_refused` |
| madame_usury_shout_loan_collect_0 | Payment is due. | voice_madame_usury_shout_loan_collect_0.mp3 | [cold, final] | ON-SCREEN "PAYMENT IS DUE": collect(), the Loan comes due and she takes the health. Needs a code hook |
| madame_usury_shout_loan_collect_1 | Twice what you borrowed, darling. | voice_madame_usury_shout_loan_collect_1.mp3 | [sweet, cruel] | PROPOSED: same moment |
| madame_usury_shout_loan_forced_0 | Signed on your behalf. | voice_madame_usury_shout_loan_forced_0.mp3 | [cold, smiling] | ON-SCREEN "SIGNED ON YOUR BEHALF": _force_loan(), berserk (or raised cursed). Needs a code hook. Play this instead of an `enrage` shout |
| madame_usury_shout_foreclose_0 | Foreclosed. | voice_madame_usury_shout_foreclose_0.mp3 | [cold, final] | ON-SCREEN "FORECLOSED": Foreclose, the safe ground shrinks (`foreclose`). Its move shout needs no code |
| madame_usury_shout_foreclose_1 | Everything you stand on is mine. | voice_madame_usury_shout_foreclose_1.mp3 | [low, possessive] | PROPOSED, same |
| madame_usury_shout_interest_bolts_0 | With interest. | voice_madame_usury_shout_interest_bolts_0.mp3 | [amused, light] | PROPOSED: Interest Bolts (`interest_bolts`) |
| madame_usury_shout_interest_bolts_1 | It compounds, darling. | voice_madame_usury_shout_interest_bolts_1.mp3 | [silky, mocking] | PROPOSED, same |
| madame_usury_shout_signed_contract_0 | Read the fine print. | voice_madame_usury_shout_signed_contract_0.mp3 | [sly, low] | PROPOSED: Signed Contract (`signed_contract`) |
| madame_usury_shout_signed_contract_1 | Bound by contract. | voice_madame_usury_shout_signed_contract_1.mp3 | [cold, precise] | PROPOSED, same |
| madame_usury_shout_collection_hands_0 | My collectors will see you out. | voice_madame_usury_shout_collection_hands_0.mp3 | [polite, menacing] | PROPOSED: Collection Hands (`collection_hands`) |
| madame_usury_shout_collection_hands_1 | Collect. | voice_madame_usury_shout_collection_hands_1.mp3 | [commanding, cold] | PROPOSED, same |
| madame_usury_shout_ledger_swipe_0 | Overdrawn. | voice_madame_usury_shout_ledger_swipe_0.mp3 | [curt, disdainful] | PROPOSED: Ledger Swipe (`ledger_swipe`) |
| madame_usury_shout_ledger_swipe_1 | Mind the paper cuts. | voice_madame_usury_shout_ledger_swipe_1.mp3 | [amused, sharp] | PROPOSED, same |
| madame_usury_shout_death_0 | You can't... default... on me... | voice_madame_usury_shout_death_0.mp3 | [dying, disbelieving] | PROPOSED: her death. Needs a code hook |

The King's wake line about her ("Madame Usury collected. Read the contract before you sign, Ajvar, or don't sign at all.") is not part of this request. On screen, "SIGNED" over the hero and "-N COLLECTED" are player feedback: do not voice them.

## 3. Efforts and shouts

Wordless voice for ClipEvents (data/guardian_sounds.json). With more than one take, the game picks one at random. Her casts (bolts, contract, hands) stay silent at her (`cast: {}`), because the spells sound themselves. Send the tag, then the sound letters.

| id | files | guardian_sounds key, clip moment (s) | takes (tag + sound) | seconds | level |
|---|---|---|---|---|---|
| vox_madame_usury_grunt | vox_madame_usury_grunt_1..3.wav | `grunt`: swipe 0.617 (Ledger Swipe) | 1 `[sharp exhale] Hah!` 2 `[clipped effort] Tch!` 3 `[light grunt] Hm!` | 0.15–0.8 | -17 |
| vox_madame_usury_heavy | vox_madame_usury_heavy_1..2.wav | `foreclose:grunt`: foreclose 1.00 (the ground taken) | 1 `[commanding exhale] Hhah!` 2 `[forceful breath] Hnn-hah!` | 0.2–1.0 | -16 |
| vox_madame_usury_hurt | vox_madame_usury_hurt_1..3.wav | `hit:grunt`: hit 0.033 | 1 `[sharp gasp] Ah!` 2 `[offended wince] Oh!` 3 `[pained hiss] Tsss!` | 0.15–0.9 | -17 |
| vox_madame_usury_roar | vox_madame_usury_roar_1..2.wav | `roar`: roar 0.867 (berserk) | 1 `[cold laugh] Ha ha ha ha!` 2 `[furious shriek] AAAAAAH!` | 0.9–2.0 | -14 |
| vox_madame_usury_breath | vox_madame_usury_breath_1..2.wav | `breath`: idle 0.717 / 2.50 (only if `idle:breath` is turned back on) | 1 `[soft sigh] Hhhh.` 2 `[bored exhale] Hmmh.` | 0.4–1.6 | -26 |
| vox_madame_usury_death | vox_madame_usury_death_1..2.wav | `death:grunt`: death 0.15 | 1 `[dying gasp] Aaahhh...` 2 `[choked sigh] Hhhaaah...` | 0.7–2.2 | -16 |
| vox_madame_usury_last_breath | vox_madame_usury_last_breath.wav | `death:breath` (no breath moment in her death clip yet; optional) | `[fading breath] Hhhaaa...` | 0.7–2.2 | -22 |

Total: 22 lines (2 in game, 6 on-screen, 14 proposed); 7 effort kinds, 15 takes.

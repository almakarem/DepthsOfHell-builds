# Circle 4 Guardians: voice and sound requests

These are requests for the Fourth Circle (Greed) Guardians' own voices, which replace the shared and borrowed voices they use now. The ElevenLabs session records from these files. The game code itself is not changed here.

Sources: the DepthsOfHell branches `circle-four` (Tallyman), `tripo-rigs-twins` (Miser, Waster), `tripo-rigs-usury` (Madame Usury), `tripo-rigs-knight` (Gilt Knight) and `tripo-rigs-calf` (Golden Calf), plus the voice pipeline in DoH_audio (data/voice_cast.json, voice_fx.json, voice_script.json, voice_lines.json, tools/voice/gen_voices.py, process_voices.py, gen_efforts.py, efforts.json).

## Files

| file | what it is |
|---|---|
| tallyman_voice.md | The Tallyman (`tallyman`): voice description, lines, efforts |
| avarice_twins_voice.md | The Miser (`avarice_twins`, the thin twin the floor places): voice description, lines, efforts |
| avarice_waster_voice.md | The Waster (`avarice_waster`, the fat twin): voice description, lines, efforts |
| madame_usury_voice.md | Madame Usury (`madame_usury`): voice description, lines including the Loan, efforts |
| gilt_knight_voice.md | The Gilt Knight (`gilt_knight`): voice description, lines, efforts |
| golden_calf_sfx.md | The Golden Calf (`gilded_calf`): animal sound effects (no voice), for a sound-effects generator |

The ids are the game's own: the mobs.json `minibosses` keys.

Every line has one of three statuses:
- **IN GAME**: the game speaks it today, recorded on a shared voice. Record it again in the new voice, under the same id and file.
- **ON-SCREEN**: the game shows the text at this moment but does not speak it. The spoken text is that text in sentence case.
- **PROPOSED**: new text for a moment that should be spoken. The owner (AMSA) can approve or change these before they go into the game.

## How to record

- **Lines:** use eleven_v3 (voice_cast `"model": "eleven_v3"`). The TTS input is `<tag> <text>`, for example `[cold, precise] Every blow is entered. Every debt is paid.` Keep tags at 2–3 words, because eleven_v3 reads long tags aloud. One take per id. Record a few candidates and keep the best.
- **Efforts:** use eleven_v3 in the same Guardian voice. The input is the take as written, for example `[strained grunt] Hnngh!`. Record 3 candidates per take and keep the one whose sounding length sits inside the row's seconds; a take that reads its tag aloud runs long. This is how tools/voice/gen_efforts.py chooses.
- **Golden Calf:** use the ElevenLabs sound-effects generator with the row's description and duration. Do not use TTS.

## Where to push the outputs

Push to the builds repo, branch `claude/project-thread-iepkz5`, under:

```
circle4/audio_out/<id>/
    voice_<line id>.mp3          game-ready lines (processed, see below)
    vox_<id>_<kind>[_<n>].wav    game-ready efforts (processed)
    raw/                         the kept raw ElevenLabs takes, unprocessed (.mp3), same names
    voice.json                   the new ElevenLabs voice id and name for <id>, and the voice_fx you used
```

`<id>` is one of `tallyman`, `avarice_twins`, `avarice_waster`, `madame_usury`, `gilt_knight` or `gilded_calf`. The game-ready files drop straight into the game's assets/audio/.

## Format and loudness the game expects

**Lines** (`voice_<id>.mp3`, from tools/voice/process_voices.py):
- MP3, 44.1 kHz, mono, 128 kbps CBR (libmp3lame).
- Chain: `rubberband=pitch=<p>:formant=<f>`, then the Guardian's voice_fx `chain`, then `loudnorm=I=-19:TP=-2:LRA=11`. That gives -19 LUFS integrated, -2 dBTP true peak and a loudness range of 11 LU.
- The ffmpeg call: `ffmpeg -i raw.mp3 -af "<chain>" -ar 44100 -ac 1 -c:a libmp3lame -b:a 128k voice_<id>.mp3`.
- Request raw takes as `mp3_44100_128`.

**Efforts and the Calf** (`vox_<id>_<kind>[_<n>].wav`, from tools/voice/gen_efforts.py):
- WAV, 44.1 kHz, mono, 16-bit PCM.
- Run the same rubberband and voice_fx chain as the lines (not for the Calf). Trim silence from both ends: 20 ms windows under -42 dBFS. Cut the take at the kind's longest seconds + 0.5 s. Add a 4 ms fade-in and a 60 ms fade-out.
- RMS-normalise to the row's level (dBFS RMS). The standard kinds are grunt -17, hurt -17, roar -14, breath -26, death -16 and last_breath -22. Soft-clip any peak over 0.89 (tanh).
- Naming: a kind with one take is `vox_<id>_<kind>.wav`. A kind with several is `vox_<id>_<kind>_1.wav`, `_2`... and the game picks one at random.

**voice_fx with a new voice.** The present voice_fx entries bend a shared voice into each character (for example the Knight is at pitch 0.82, formant shifted, with a helm echo). For a voice designed for the character, set `pitch` to 1.0, `formant` to `preserved`, and keep only the room or helm colouring:
- Gilt Knight: keep `aecho=0.9:0.9:8|14:0.45|0.3` (the helm).
- Golden Calf's spoken taunt: leave as it is (it stays on Guardian Spirit).

Keep a voice_fx entry for every Guardian, even if it is neutral. gen_voices.py only runs the loudnorm processing for voices that have a voice_fx entry. Without one, the raw take goes into the game un-normalised.

## Wiring: what to change in the game

### 1. Their own voices for lines: data/voice_cast.json

Replace the shared voice with the new voice id (20 characters):

```
"tallyman":       "=guardian_male"    -> "<new id>"
"avarice_twins":  "=guardian_male"    -> "<new id>"
"avarice_waster": "=guardian_male"    -> "<new id>"
"madame_usury":   "=guardian_female"  -> "<new id>"
"gilt_knight":    "=guardian_male"    -> "<new id>"
"gilded_calf":    "=guardian_spirit"     (unchanged: his one taunt stays there)
```

Update their data/voice_fx.json entries as described above. The IN GAME lines (`<id>_bark`, `death_<id>_back`) keep their ids and files, so the new mp3s simply replace the old ones in assets/audio. data/voice_lines.json maps their text to those files already.

### 2. Shouts (move lines, enrage and the new moments): data/mobs.json

None of the five has a `shouts` block yet. Add `"shouts": {"<key>": ["<line 0>", "<line 1>", ...]}` to each `minibosses.<id>`. The line order is the `_<n>` order in the request tables. tools/voice/voice_script.py then gives them ids `<id>_shout_<key>_<n>`, and the game plays `voice_<id>_shout_<key>_<n>.mp3` (Enemy._shout and Sfx.say_any pick one at random). A key may carry a tag in front of the text, as Lilith's do; it goes to TTS as written.

- **Move keys** are the ability ids (`tally_sweep`, `settle_up`, `twin_hook`, `foreclose`, `mace_combo`...). They fire when the move starts (Enemy._begin_attack), with `shout_chance` (default 0.7), `shout_every` (6 s) and `shout_gap` (14 s). This needs no code change. For the Tallyman, consider `"shout_chance": 1.0` so that "Settle up." is always heard; or call `_shout("settle_up", true)` where the game shows "SETTLE UP".
- **`enrage`** fires at berserk (MiniBoss._enrage, always, 1.8 s after the roar). For the twins this is when their brother goes down (take_up calls _enrage). This needs no code change. For Usury, leave `enrage` out: `loan_forced` covers that moment.

### 3. Shouts that need a code hook

These keys exist only in the request. Each needs one line, `_shout("<key>", true)`, at the place the game already shows the on-screen text:

| Guardian | key | where (script, what it shows) |
|---|---|---|
| Miser, Waster | `down` | avarice_twin.gd `_go_down()` ("DOWN, NOT OUT") |
| Miser, Waster | `revive` | avarice_twin.gd `_get_back_up()` ("THE BOOKS DON'T BALANCE") |
| Miser | `dropped` | avarice_twin.gd `_update_active` hoard break ("DROPPED IT") |
| Usury | `loan_offer` | madame_usury.gd `offer_loan()` ("A LOAN, DARLING?") |
| Usury | `loan_taken` | madame_usury.gd `take_loan()` ("PLEASURE DOING BUSINESS"); skip it when called from `_force_loan()` |
| Usury | `loan_refused` / `loan_expired` | madame_usury.gd `refuse_loan()` ("HOW RUDE"): `loan_expired` when `_offer_tick` ran out, `loan_refused` when struck from `_intake` |
| Usury | `loan_collect` | madame_usury.gd `collect()` ("PAYMENT IS DUE") |
| Usury | `loan_forced` | madame_usury.gd `_force_loan()` ("SIGNED ON YOUR BEHALF") |
| Gilt Knight | `weight_of_gold` | gilt_knight.gd `weigh()`, the first announce ("WEIGHT OF GOLD +N%") |
| all five | `death` | MiniBoss `_die()` (Miser and Waster: their final death, `_final`) |

Watch out: Usury's offer comes at the same moment as her intro bark. `_shout` waits only 0.6 s for another voice to finish, so `loan_offer` would be dropped. Call `Sfx.say_any("madame_usury_shout_loan_offer", 0.0, 1.0, 0.0, 6.0)` instead (a 6 s wait), or delay it by the length of the bark.

### 4. Efforts: data/guardian_sounds.json and tools/voice/efforts.json

Now each Guardian's own `sounds` borrow another Guardian's takes. The table shows the present borrowed sfx (the pitch in brackets):

| Guardian | now borrows | keys |
|---|---|---|
| tallyman | vox_isaac_* (1.06) | grunt, hit:grunt, death:grunt, roar, breath, death:breath |
| avarice_twins | vox_bell_ringer_* (1.12) | same |
| avarice_waster | vox_gorger_* (0.92) | same, plus idle:breath |
| madame_usury | vox_lilith_* (1.08, roar 1.1) | same |
| gilt_knight | vox_inquisitor_* (0.94) | same |
| gilded_calf | vox_cerberus_* (0.68–0.74) | grunt, hit:grunt, stun:grunt, death:grunt, roar, breath, idle:breath, death:breath |

To use their own takes:
- **The five humans:** add `"voice"` to their `kits` (after `light` or `heavy`, as the Inquisitor has `["light", "voice"]`). Then delete their borrowed entries for `grunt`, `hit:grunt`, `death:grunt`, `roar`, `breath` and `death:breath`. The voice kit plays `vox_{id}_grunt`, `_hurt`, `_death`, `_roar`, `_breath` and `_last_breath` with no pitch change. Keep `"idle:breath": {}` (silent) except on the Waster, whose wheeze stays on: set it to `vox_avarice_waster_breath`, at about -16 dB, `min_v` 0.
- **Per-move keys from the tables:** add them as entries with no `pitch`, for example `"stamp:grunt": {"sfx": "vox_tallyman_heavy", "db": -3, "jitter": 0.04}`. The keys are `stamp:grunt`, `settle:grunt`, `beads:cast`, `ink:cast` (Tallyman); `hook:grunt`, `slam:grunt`, `hoard:grunt` (Miser); `hurl:grunt`, `slam:grunt` (Waster); `foreclose:grunt` (Usury); `bash:grunt`, `leaf:grunt` (Knight). Leave the Knight's `block:grunt` as the shield ring.
- **Golden Calf:** no voice kit. Point each key at his own file, pitch 1.0: `grunt` → vox_gilded_calf_launch, `gore:grunt` → _gore, `stomp:grunt` → _stomp, `hit:grunt` → _pain, `stun:grunt` → _stun, `roar` → _roar, `breath` → _huff, `idle:breath` → _snort, `worship:breath` → _worship_call, `death:grunt` → _death, `death:breath` → _last_breath. `charge:breath` → _charge_huff also needs two `breath` events added to `gilded_calf_charge` in data/guardian_events/gilded_calf.json. The rampage snort, the phase roar and the engage bellow need code hooks (`Sfx.play_at("vox_gilded_calf_<kind>", self, ...)` in `_glance`, an `_enrage` override and `alert`).
- **tools/voice/efforts.json:** so that gen_efforts.py can re-record them, add each Guardian under `guardians` with their takes. Add the new kinds (`heavy`, `flick`, `hook`, `lift`, `hurl`, `leaf`) under `kinds` with empty shared `takes`, as `retch` is, plus their `seconds` and `level_db` from the tables.

## Not in this request

- The King's "wake" lines about these Guardians (`death_wake_tallyman` and the others). They are the King's voice, not the Guardians'.
- The Golden Calf's spoken taunt (`death_gilded_calf_back`). It stays on Guardian Spirit.
- Foley: steps, weapons, coins, chains. guardian_sounds already covers it.

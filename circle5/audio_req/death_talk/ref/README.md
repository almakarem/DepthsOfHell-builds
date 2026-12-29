# Reference: how the existing King wake lines were made (main, 2026-12-29)

## Three existing takes (copied from circle-five assets/audio/)
| file | text |
|---|---|
| voice_death_wake_cerberus.mp3 | Three heads and you watched one. Cut them off, one at a time. |
| voice_death_wake_coin_hound.mp3 | The Coin Hounds smell gold. You carried too much of it. |
| voice_death_wake_lazarus_2.mp3 | Many have said that. He buried every one of them. (line 3 of wake_lazarus; the narrator's reply) |

## How they were made (tools/voice/gen_voices.py on circle-five)
- **Voice:** "king" = PzbOnG7KhDcFjF26UQHP (data/voice_cast.json). The after_death "narrator" speaker maps to king (voice_script.py SPEAKER_VOICE).
- **Request:** POST /v1/text-to-speech/<voice id>?output_format=mp3_44100_128 with body {"text": say, "model_id": cast.model}.
  - cast.model = "eleven_v3" (data/voice_cast.json).
  - **No voice_settings are sent** (no stability, similarity or style), so these are the voice's own defaults. No audio tags are added.
- **Text:** "say" = say_of(text) in voice_script.py. It only tidies spaced letters and "...", and drops {name}/{count}. For these 19 wake lines say == text.
- **Post-processing:** NONE for the King. Only Guardians (voices in process_voices.fx_table) get the raw take kept in tools/voice/raw/ and reshaped (pitch/formant/filters + loudnorm I=-19:TP=-2:LRA=11). The King's mp3 is written straight to assets/audio/voice_<id>.mp3.
- **File names:** voice_death_wake_<mob id>.mp3, e.g. voice_death_wake_drowning_soul.mp3, matching the request table's ids.

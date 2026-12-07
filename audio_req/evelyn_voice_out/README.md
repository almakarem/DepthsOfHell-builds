# Evelyn voice takes (for audio_req/evelyn_voice.json)

Raw ElevenLabs eleven_v3 takes in voice dzQWeDefynNuE5HIodlu, mp3 44.1 kHz 128k, no voice_fx applied (apply it on import as the request says).

- Shouts: voice_evelyn_shout_<key>_<0..2>.mp3, 3 takes each for combo, rush, parry, leap, oath, bash, wings, crusade, enrage. These are the raw takes for tools/voice/raw/<id>.mp3.
- Efforts: vox_evelyn_<kind>_<n>_c<0..2>.mp3 = 3 candidates for each effort file in the request (last_breath has no n: vox_evelyn_last_breath_c<0..2>.mp3). Pick one per file with gen_efforts.py's rule (length inside `seconds`, then loudest), then run its trim/level step and write the .wav.

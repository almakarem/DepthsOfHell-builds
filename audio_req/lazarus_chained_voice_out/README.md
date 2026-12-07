# Lazarus chained voice takes (for audio_req/lazarus_chained_voice.json)

Raw ElevenLabs eleven_v3 takes in voice YJPHo73PtQWfy4O1MX0q, mp3 44.1 kHz 128k, no voice_fx applied (apply it on import as the request says).

- Shouts: voice_lazarus_chained_shout_<key>_<0..2>.mp3, 3 takes each for sweep, cross, brand, tripwire, strangle, under, sealbreak, cyclone, enrage. These are the raw takes for tools/voice/raw/<id>.mp3.
- Efforts: vox_lazarus_chained_<kind>_<n>_c<0..2>.mp3 = 3 candidates for each effort file in the request (last_breath has no n: vox_lazarus_chained_last_breath_c<0..2>.mp3). Pick one per file with gen_efforts.py's rule (length inside `seconds`, then loudest), then run its trim/level step and write the .wav.

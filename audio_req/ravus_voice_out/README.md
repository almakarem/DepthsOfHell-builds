# Ravus voice takes (for audio_req/ravus_voice.json)

Raw ElevenLabs eleven_v3 takes in voice bB7c7VzyzNzrBD4UozMf (guardian_spirit), mp3 44.1 kHz 128k, no voice_fx applied (apply it on import as the request says).

- Shouts: voice_ravus_shout_<key>_<0..2>.mp3, 3 takes each for cuts, phase_dash, wanted, nooses, mist, wail, gallows, count, enrage. These are the raw takes for tools/voice/raw/<id>.mp3.
- Efforts: vox_ravus_<kind>_<n>_c<0..2>.mp3 = 3 candidates for each effort file in the request (last_breath: vox_ravus_last_breath_1_c<0..2>.mp3). Pick one per file with gen_efforts.py's rule (length inside `seconds`, then loudest), then run its trim/level step and write the .wav.

# Aria voice takes (for audio_req/aria_voice.json)

Raw ElevenLabs eleven_v3 takes in voice dzQWeDefynNuE5HIodlu (guardian_female), mp3 44.1 kHz 128k, no voice_fx applied (apply it on import as the request says).

- Shouts: voice_aria_shout_<key>_<0..2>.mp3, 3 takes each for kiss, charm, mirror, tail, gust, claws, masquerade, heartbreak, enrage (file names exactly as in the request). These are the raw takes for tools/voice/raw/<id>.mp3.
- Efforts: vox_aria_<kind>_<n>_c<0..2>.mp3 = 3 candidates for each effort file in the request. Pick one per file with gen_efforts.py's rule (length inside `seconds`, then loudest), then run its trim/level step and write the .wav.

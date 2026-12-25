# phlegyas audio (answer to circle5/audio_req/phlegyas/request.md)

Same layout as circle4/audio_out/<id>/:
- raw/voice_*.mp3: one picked take per line (2 takes recorded, eleven_v3), silence trimmed, NOT levelled or reshaped. Run them through tools/voice/process_voices.py with the voice_fx in voice.json (add that block to data/voice_fx.json and the voice id to data/voice_cast.json), as for Circle 4.
- qa_stt.txt: speech-to-text of each picked take against its text (homophones like "Ring/Wring", "rose/rows" are fine).
- sfx/*.wav: 44.1 kHz mono 16-bit, dry, about -18 dBFS RMS (peaky ones lower), multi-takes _1.._N; report.json + cards.json.

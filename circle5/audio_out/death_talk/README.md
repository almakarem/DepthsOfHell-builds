# death_talk audio (answer to circle5/audio_req/death_talk/request.md, Story D2b)

27 lines, one picked take each, made from the cloud (ElevenLabs, eleven_v3). The takes are trimmed (lead/tail silence) and mono 44.1 kHz 128k. Every line passed an STT check against its text (qa_stt.txt).

## final/ : 19 King wake lines (voice_death_wake_*), copy as-is
- Made exactly like tools/voice/gen_voices.py makes the King: voice PzbOnG7KhDcFjF26UQHP, eleven_v3, the text as written, no voice_settings, no tags.
- No processing, the same as the other King lines: these go straight to assets/audio/voice_<id>.mp3.
- Loudness matches the ref takes (about -19 to -20 LUFS integrated, peak about -2.5 dBTP; refs cerberus -19.1, coin_hound -20.2).
- STT spells "Ajvar" a few ways (Ajva/Adjvar). It's a made-up name, so that isn't a word error. I picked the takes STT heard as "Ajvar" wherever one existed.

## raw/ : 8 Guardian taunts (voice_death_<guardian>_back), not levelled
- Run each through process_voices.py with the voice_fx key in voice.json: washer, ragnar, phlegyas, cantor, furies, furies_megaera, furies_tisiphone, gressil.
- Voices and settings match each Guardian's earlier C5 lines (audio_out/<guardian>/voice.json): eleven_v3, stability 0.5, except Ragnar = Guardian Male YJPHo73PtQWfy4O1MX0q at 0.0. Audio tags set the mood (see sent_text in voice.json).
- The Cantor's line runs 8.65 s. It's slow and hushed like his other lines; a whispered try was longer. If the dialog timing needs it shorter, atempo 1.15 keeps it natural.

## Wire-in (the c5 side)
- assets/audio/voice_<id>.mp3 for each id.
- Add the 27 data/voice_lines.json entries by hand ("<text>": "voice_<id>"). Don't re-run voice_script.py.

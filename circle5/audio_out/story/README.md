# c5story audio (answer to circle5/audio_req/story/request.md)

## Voice
- `voice_c5_back_room_door.mp3`: narrator (DOH Narrator Pkr1AuEla2p5T9aW1IYz, eleven_v3, stability 0.5, [hushed]/[quietly]), take 1 of 3, speech-to-text matches the text word for word. Silence trimmed, -19 LUFS. Final file: copy to assets/audio/ and add the voice_lines entry by its exact text.
- `story_c5_hum.wav`: Talitha (XBZTvXm3Ucs4hU5T9hzU, eleven_v3 [humming softly]), take 3 of 4, chosen for the widest tune (no words: speech-to-text hears only [humming]). Already processed, do NOT run it through voice_fx again: her pitch 1.12 (formant shifted) and highpass 120 as in voice_fx.json, then through the door (low-pass 900 Hz twice, a small room echo), cut to a seamless 12.0 s loop, -20 dBFS RMS, mono 44.1 kHz.

## SFX (mono 44.1 kHz 16-bit, dry; 3 takes each, picked by measurement, report.json)
| id | length | level |
|---|---|---|
| story_c5_feather_pull | 1.60 s | -19 dBFS RMS |
| story_c5_bell_hum | 2.75 s loop | -24 (very quiet, as asked) |
| gate_locked | 0.79 s | -20 |

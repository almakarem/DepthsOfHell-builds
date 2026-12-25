# c5mobs SFX + efforts (answer to circle5/audio_req/mobs/request.md)

45 WAVs, 44.1 kHz mono 16-bit, dry, all 33 ids. Multi-take ids are `<id>_1.._N` as asked (Sfx picks at random); single ones are `<id>.wav`.
Made with ElevenLabs sound generation (eleven_text_to_sound_v2), one more take than needed per id, picked by measurement (`report.json`), trimmed to the sound. `cards.json` = the prompts.

Level: like the other Circle 5 deliveries, about -18 dBFS RMS with peaks held under -0.5 dBFS (a few very peaky ones sit lower, e.g. leech_latch_2 -29 RMS, mud splats -21..-26). Not peak-normalised to -18: set each one's volume in data/sounds.json by ear in game.

Notes:
- Efforts (roars, grunts, snarls, cackles) are generated creature/man vocals, wordless, not TTS, so no voice_fx is needed.
- c5_cantor_hymn_1/_2: tonal bass phrases (pitch-tracked: take 1 holds about F#2 then falls to B1; take 2 ends near B1), so both end on the tonic of music_sullen_choir (B minor). Underwater fx already applied (low-pass 3 kHz, bubbling tremolo 7 Hz, a short echo); do not add voice_fx. c5_cantor_death has the same fx. Both hymns are 2.44 s.
- c5_gnasher_bite_* and c5_mud_imp_throw_* are cut to <= 0.38 s.

# Circle 5 music (2026-12-25)

Made in the cloud with the ElevenLabs music API (music_v1, 45 s takes, 2 takes each), picked by level curve (no fade-outs or quiet intros) and checked with speech-to-text for words (none: instrumental). Looped like the other tracks: 1.5 s equal-power crossfade, -18 dBFS RMS, Vorbis q6, stereo 44.1 kHz. `picks.json` = take and trim (seconds) used; `music_prompts.json` = the prompts.

| file | length | use |
|---|---|---|
| music_circle_5.ogg | 43.5 s | Circle 5 floors: Sfx.music_circle 5 (the marsh loop) |
| music_sullen_choir.ogg | 43.5 s | Floor 5-4 The Sullen Choir (instead of music_circle_5 there); the Cantor's room until he surfaces |
| music_crossing.ogg | 38 s | The Crossing boat ride at the end of 5-3 |
| music_gressil_1.ogg | 34.5 s | boss_theme("gressil", 1): The Stain |
| music_gressil_2.ogg | 36.5 s | boss_theme("gressil", 2): Wrath |
| music_gressil_3.ogg | 43.5 s | boss_theme("gressil", 3): Nothing Is Clean |

Wiring (PC, branch circle-five): copy to assets/audio/, add to data/sounds.json like music_circle_4 (bus Music), map Sfx.music_circle 5 -> music_circle_5, a per-floor override for 5-4 -> music_sullen_choir (add a small floor music override if none exists), the Crossing set piece -> music_crossing, Gressil phases via boss_theme. The Guardians use the circle's boss music slot as the other circles do.

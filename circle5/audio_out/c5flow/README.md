# c5flow SFX (answer to circle5/audio_req/c5flow/request.md)

8 WAVs, 44.1 kHz mono 16-bit, dry. Made with ElevenLabs sound generation (eleven_text_to_sound_v2, loop mode for the loops), 3 takes each, picked by measurement (`report.json`: length, level spread, seam, peaks), trimmed and levelled. `cards.json` = the prompts.

| id | length | level | notes |
|---|---|---|---|
| c5_mud_wade | 2.03 s loop | -26 dBFS RMS | quiet bed as asked (peak-limited) |
| c5_hand_bubbles | 1.00 s | -18 | builds over the second |
| c5_hand_grab | 0.42 s | -24 (peaky) | trimmed to the burst |
| c5_pool_wash | 0.87 s | -22 (peaky) | bright splash + shimmer |
| c5_stain_up | 0.26 s | -27 | very soft, for frequent ticks |
| c5_drowning_reach | 2.75 s loop | -22 | gurgle + moan, no words (speech-to-text found none) |
| c5_drowning_pulled | 1.13 s | -18 | suction pop, gasp, breath |
| c5_water_rise | 3.75 s loop | -22 | very low churn, under the fight |

Set the per-sound volume in data/sounds.json by ear in game if any sits wrong; the loops are seamless (equal-power crossfade at the seam).

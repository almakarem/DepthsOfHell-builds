# Circle 5 voices (designed 2026-12-25 in the cloud)

AMSA said not to ask him, so the thread picked each voice from 3 eleven_ttv_v3 previews (clean speech-to-text, pitch, pace). Saved in the account as "DOH <name>" (account at 29/30 voice slots after this).

| speaker | voice_id | sample |
|---|---|---|
| gressil | AGPGJFMNBMA9qHWNlGmJ | sample_gressil.mp3 |
| washer | xigNur4FcFjFtIpNCAx4 | sample_washer.mp3 |
| phlegyas | 7z4jAZUfiRKvvg2klw8U | sample_phlegyas.mp3 |
| cantor | McrRijeeBy0xWwDPX9gB | sample_cantor.mp3 (gurgle comes from voice_fx: low-pass + bubbling tremolo, see below) |
| furies (Alecto, Megaera, Tisiphone) | h2RHO3CB6UubSMSb1Oh0 | sample_furies.mp3; the three sisters are one voice with voice_fx pitch 1.08 / 1.0 / 0.92 and the "together" lines are the three mixed |

Ragnar (roars) and Argenti (screams) are efforts on the existing guardian_male voice, made with the lines.
Add the five to data/voice_cast.json. Lines: the PC writes circle5/audio_req/<id>/ (text + short [tags]); the cloud records them and pushes circle5/audio_out/<id>/.

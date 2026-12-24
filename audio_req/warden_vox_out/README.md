# Warden efforts (wordless), for audio_req/warden_vox.json

Voice: his Hall voice "Warden" (GVkKW1XtuRB4YQEQNCMX), eleven_v3 at stability 0.5, with the tags and text hints from the request. I made extra candidates for each effort (raw/), chose the best burst in each, and cut it short and dry: 10 ms fade in and a short fade out, with no breath or silence around it. raw/cuts.txt gives each take's source candidate and cut times, so you can recut any of them from raw/.

| take | length | from |
|---|---|---|
| vox_warden_grunt_take1..3 | 0.44 / 0.30 / 0.52 s | the first push of breath in candidates c1, c2, c5 |
| vox_warden_hurt_take1..3 | 0.74 / 0.46 / 0.72 s | c5 (whole), c2 (first burst), c3 (cut, faded) |
| vox_warden_stagger_take1..2 | 1.22 / 1.22 s | the strained groan and its release, c2 and c4 |
| vox_warden_roar_take1..2 | 2.00 / 2.14 s | c2 ends falling away; c3 is cut off at full strength |
| vox_warden_kneel_take1..2 | 1.14 / 1.70 s | one long voiced exhale (c3); a short breath, a pause, then the long exhale (c2) |

Checks:
- Speech-to-text heard no words in any take, only noises.
- It labels several takes "[laughs]". That is the same mislabel we saw on the Whole Knight's roars. The loudness curves show one smooth sustained sound in each, with none of the short repeated bursts a laugh makes.
- grunt_take1 is about 6 dB quieter than the others. Level every take on import, as usual.
- The helm and Pit-throat fx come from the game's voice chain (voice_fx.json, warden_fight).

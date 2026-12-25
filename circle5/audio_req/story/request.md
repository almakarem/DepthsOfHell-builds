# c5story audio request: Circle 5's story moments

Worker: c5story (branch c5g-story). Wire-in: data/sounds.json ids / data/voice_lines.json below, played from
scripts/story/fifth_story.gd and scripts/story/back_room.gd. Until they land the game uses the placeholders
named per row (or silence). Everything reuses existing cast voices: narrator and talitha (data/voice_cast.json).

## Voice lines

| speaker | line id | text | tags / notes |
|---|---|---|---|
| narrator | voice_c5_back_room_door | Behind the Merchant's back door, someone is humming. A child's tune. The door will not open. | [quiet] [hushed], slow; the hint that Talitha is there (players who missed her glimpses). Placeholder: text only. |
| talitha | story_c5_hum | (no words) a little girl humming a slow, simple lullaby to herself | [humming softly] [no words], about 12 s, calm, a little sad. Deliver it muffled, as heard through a heavy wooden door (low-pass about 900 Hz, a little room), at -20 dBFS, cut to a seamless loop. Placeholder: music_talitha, faint. |

Voice-id caveat: the dialog finds a recorded line by its exact text (data/voice_lines.json). c5story adds the
"text": "voice_c5_back_room_door" entry by hand when the take lands; the meeting's own four lines are already voiced
(voice_code_talitha_0..2, voice_talitha_meeting) and are reused word for word.

## SFX cards (mono, -18 dBFS, dry; the game adds its own space)

| id | length | what it is | notes |
|---|---|---|---|
| story_c5_feather_pull | 1.6 s | one long feather drawn out of a mass of matted, mud-heavy feathers: a slow wet drag that resists, then it slides free with a clean airy whisper | the quiet moment on 5-4 (the hymn has stopped): soft, close, no impact. Placeholder: tal_grab + gd_lucia_wing_beat |
| story_c5_bell_hum | 3.0 s | a huge bronze bell sunk half in mud, faintly resonating on its own: a very low hum with a slow beat, muffled by the mud | plays now and then near the drowned bell holding a holy shard; very quiet. Placeholder: story_bell pitched down |
| gate_locked | 0.8 s | an iron-bound wooden door tried and held fast: a latch rattle, the door knocking once against its frame | the back door that will not open. Placeholder: gate_open pitched down |

Reused from c5flow's request (no new take needed): c5_drowning_pulled (the escort soul pulled from the mud),
c5_pool_wash (the clean-water urn spilling).

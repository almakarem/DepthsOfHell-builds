# main c5 audio request: Gressil's prince kneel line (story, after the 5-6 fight)

Found by c5story2's run r1 on c5g-story 130ed3f1: the story test "every story voice line is recorded (prince gressil)" FAILs because assets/audio/voice_prince_gressil_kneel.mp3 does not exist. Every other prince has his kneel line (behemoth, verrier, luvart, olivier).

Speaker: **gressil** (the designed voice in data/voice_cast.json, gressil; voice_fx gressil: none), the same voice as audio_req/gressil.
- Mood: the fight is over; he is beaten and kneels, offering his mark. Soft, sweet-oily priest's voice, tired, the rage gone. A last spiteful edge on the second half.

| line id | text | notes |
|---|---|---|
| voice_prince_gressil_kneel | [kneeling, soft, oily, tired; the last clause spiteful] Take the Mire's mark. Filth will never cling to you again; it will cling to whoever touches you. | the text is data/story_systems.json princes.gressil.kneel, word for word |

**Wire-in (the c5 side does this when the file lands):**
- assets/audio/voice_prince_gressil_kneel.mp3;
- add `"Take the Mire's mark. Filth will never cling to you again; it will cling to whoever touches you.": "voice_prince_gressil_kneel"` to data/voice_lines.json, next to the other voice_prince_*_kneel lines.

Format: mono, -18 dBFS peak-normalised, dry (no reverb), as audio_req/gressil.

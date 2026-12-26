# Back-room films: Story Bible facts, my calls, open points

Read with back_room_film_brief.md (the game as built). This file adds what the Story Bible settles and what it leaves open.
Two films are needed: `c5_back_room_meeting` and `c5_back_room_door`, both in assets/video/story/.

## What the Story Bible settles
- **When.** In Circle 5, right after Gressil falls and his journal is read. His journal holds Talitha's drawing of "Papa with horns", and his last words lead into it: "Scrub all you like. The child saw the horns."
- **Which film plays.** The meeting is Glimpse 4. It plays only if Glimpses 1-3 were seen:
  - Glimpse 1: her handprint or ribbon after a memory room.
  - Glimpse 2: "Papa?" through a wall, at high Humanity.
  - Glimpse 3: seen across a chasm after Nyx's Unwept quest.
  If any were missed, the player only hears humming behind the shut back door, as a hint for the next run.
- **Where.** The Merchant's back room. He has been hiding her behind his shop.
- **Who.** Talitha is Ajvar's living daughter. She is half demon, which is why the Hinge's cave door opened for her ("The cave opened for me").
  - She came down fleeing bandits after the fire; her red ribbon was lost in the carriage.
  - "Grandpa" is Lucifer, disguised as the Lost Merchant. Children see true faces, so she can see what he is.
  - She unmasks him to Ajvar later, at the END of her own floor (the start of Circle 6).
- **After the meeting.** Her floor is the very next floor, played as her. Her last line, "Next time, you follow me", points at it.
- **Film rules (AMSA's).**
  - Every character blinks.
  - It must be a whole, properly dressed place with real animation and movement, not just walls and tables.
  - The locked-room film is the quality pattern (PS2 vibe, AMSA: "this quality works").
  - No horse, no new Tripo spend.

## My calls (easy to change)
1. **The Merchant stays disguised in this film.** No wings or true face shown: the unmasking belongs to the end of her floor. He is silent here (no lines), watching, holding his candle. A knowing look toward Ajvar is fine.
2. **Use a real curtain.** Line L1 says "Behind the Merchant's curtain, among his crates". The in-game set has no curtain prop (red banners stand in), so the film should have a real heavy curtain at the arch Ajvar comes through.
3. **Take the set from the brief's layout, but dress it fully.** The in-game set's walls are KayKit dungeon pieces, a layout reference only (AMSA: no old looks). Make it the Merchant's storeroom: crates, shelves of odd wares, a trunk, kegs, candles, a small hidden nest where she sleeps (a blanket, a doll or wooden toy). Her drawing could be pinned up nearby, as a nod to the journal.
4. **Talitha.**
   - Use the in-game talitha.glb at its in-game size (about 1.25 m), a young child.
   - Torn dress (from L1). No red ribbon: it was lost on earth, and Ruth keeps it.
   - Start knees-up, cowering, then look up, get up, talk, and run off into the dark of the storeroom, past the camera's lower left, as in the data. Play her clips in the intended order (look, getup, idle, talk_a, idle, run), not the in-game overlap.
5. **Ajvar.**
   - His in-game look, horns showing, weapon on his back (the film's choice of weapon).
   - He comes in through the curtained arch, slows when he sees her, and kneels or crouches to her height on L3 if the rig allows; otherwise he stands.
   - He watches her run on the last beat.
6. **Door version.**
   - The camera stays outside the shut, iron-bound back door, in the Merchant's shop or storeroom side.
   - Muffled humming comes through it; Ajvar walks up, listens, and tries it (gate_locked rattle). It does NOT open.
   - The narration plays over it, and the hum fades. No Talitha on screen.
   - The Merchant may be in frame, busy and silent, as in the game.
7. **Sound.** The film's own track must carry everything: the voice files listed in the brief, music_talitha (meeting), or the hum + gate_locked (door). The game dims its own music during films.
8. **Length.** Keep roughly the engine's beats (meeting ~32 s, door ~20 s). Let each line finish, with a short breath between lines.

## Open (the Bible does not settle these, so pick something modest and note it)
- Talitha's exact age (the Bible's timeline still asks for ages). The model reads as a small child; keep that.
- The exact look of the Merchant's back room and shop.
- Whether Ajvar kneels (call 5).
- Subtitle name for the player: the game shows "{name}" today. Game-side fix (gap 3 in the brief): Circle 5 fills in the player's name.

## Plug-in (Circle 5 does this)
- `fifth.back_room.meeting.film` = {"video": "res://assets/video/story/c5_back_room_meeting.ogv", "times": [4 pairs]}
- `fifth.back_room.door.film` = {"video": "res://assets/video/story/c5_back_room_door.ogv", "times": [1 pair]}
- Send the `times` per line with the film. Circle 5 adds the BackRoom film hook, hands StoryFilm the real lines, and fills in the player's name.
- Talitha's birth memory film plugs in through `memory_scenes.talitha_birth.film` as usual.

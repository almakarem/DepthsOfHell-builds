# Film brief: the Merchant's back room (Circle 5, after Gressil)

For the story-scenes team. Everything below comes from the game worktree `E:/DoH_Projects/DoH_c5g_story`
(branch c5g-story, HEAD 0b283bd6, read only) and from `origin/story-scenes` for StoryFilm. Anything
inferred is marked **(guess)**; values worked out from the code's numbers are marked (computed).

Sources: `scripts/story/back_room.gd` (BackRoom < Interlude < Prologue < MemoryStage), `interlude.gd`,
`prologue.gd`, `memory_stage.gd`, `fifth_story.gd`, `talitha.gd`, `scripts/world/npc.gd`, `iso_camera.gd`,
`scripts/ui/dialog_box.gd`, `scripts/autoload/sfx.gd`, `data/story_systems.json` ("fifth" -> "back_room",
"after_gressil"; "talitha" -> "lines"), `data/voice_lines.json`, `data/story.json` ("speakers").

Durations: wav read with Python's `wave` module; mp3 by parsing the MPEG frame headers in Python
(ffprobe is not on PATH). The frame count matched each file's Xing/Info header. ogg by the last
page's granule position.

**Conventions.** Positions are `[x, z]` in metres from the set's middle (the game builds the set at
world `(0, 0, 900)`; ignore that offset). Heading = rotation about +Y in degrees: 0 faces +Z, 90 faces +X
(NPCs and Ajvar both face their model's +Z). In Blender (glTF axes): Godot `(x, y, z)` -> Blender
`(x, -z, y)`, a heading of θ is `rotation_euler.z = θ`, and the model's front is -Y.

## 1. Meeting: the lines, in order

The lines come from `Talitha.meeting_lines()`; line 2's text comes from `story_systems.json`
`talitha.lines.meeting`. The game finds each line's voice by its exact text in `voice_lines.json`
(`DialogBox.voice_for`). All four have a file.

| # | step | speaker (data) | name shown | voice id | file | dur (s) | text (verbatim) |
|---|------|----------------|------------|----------|------|---------|-----------------|
| L1 | meet 0 | narrator | King of the Underworld | voice_code_talitha_0 | assets/audio/voice_code_talitha_0.mp3 | 6.766 | Behind the Merchant's curtain, among his crates, a girl in a torn dress sits with her knees up. |
| L2 | meet 1 | talitha | Talitha | voice_talitha_meeting | assets/audio/voice_talitha_meeting.mp3 | 3.004 | "You took so long. Grandpa said you would come." |
| L3 | meet 2 | player (Ajvar) | the player's chosen name | voice_code_talitha_1 | assets/audio/voice_code_talitha_1.mp3 | 3.631 | Talitha. How. How are you here? |
| L4 | meet 3 | talitha | Talitha | voice_code_talitha_2 | assets/audio/voice_code_talitha_2.mp3 | 6.113 | The cave opened for me. Nothing else here does. I'll show you. Next time, you follow me. |

- L2's double quotes are part of the text.
- The Merchant has no line in either kind. All mp3s are 44.1 kHz, about 128 kbps.
- Voices play at +2 dB on the Voice bus. The music dims to 35% while a line is up.

## 2. Door: narration and sounds

| what | id / file | length | how it plays |
|------|-----------|--------|--------------|
| D1 narration (speaker narrator, shown as "King of the Underworld") | voice_c5_back_room_door, assets/audio/voice_c5_back_room_door.mp3 | 7.915 s | text from `fifth.back_room.door.line`: Behind the Merchant's back door, someone is humming. A child's tune. The door will not open. |
| hum loop | story_c5_hum, assets/audio/story_c5_hum.wav (mono 44.1 kHz) | 11.994 s | `Sfx.loop_on` at -4 dB, from a node at `[2.4, -4.4]`, 1.2 m up (0.8 m behind the gated wall's line). It starts at a random point in the loop. It gets quieter with flat distance from Ajvar: 0 dB within 5 m, down to -24 dB at 30 m. At his start (6.8 m) that is about -1.8 dB extra; at the door, 0. It keeps playing under the line, because Sfx runs while the game is paused. `stop_hum 2.5` fades it to -50 dB over 2.5 s. |
| gate rattle | gate_locked, assets/audio/gate_locked.wav (mono) | 0.787 s | `Sfx.play` at -6 dB (the step gives no db), not positional. The stand-in `gate_open` (1.760 s, -8 dB, pitch 0.7) plays only if gate_locked is missing, and it is not missing. |

Other sounds in either kind:
- `music_memory.ogg` (42.593 s): `Prologue._play_all` starts it as the scene begins (1.5 s fade, under the black).
- `music_talitha.ogg` (40.001 s, loops): the meeting's first step.
- The door's first step, `music ""`, fades the music to silence over 1.5 s.
- At the end the game goes back to `ambient_dungeon` (2.0 s fade).
- `page_turn.wav` (0.320 s): when the drawing opens (0 dB) and closes (-4 dB), and at each dialog page turn (-10 dB).

What each door camera beat shows (computed, 16:9):
- Beat A, look `[1.4, -1.8]`, zoom 7.0. Ajvar lower left of centre, his back to the camera, heading 160. The Merchant at the left edge by the table. The gated wall right of centre, its top above the frame. The hum starts, then he walks to the gate.
- Beat B, look `[2.2, -3.0]`, zoom 5.5. Ajvar in the middle with his back to us, facing the gate (heading 180). The gate fills the frame behind him. The Merchant is out of frame to the left. The line plays, Ajvar tries the gate (Interact + gate_locked), and the hum fades.

## 3. The set as BackRoom builds it

**Every shot** (`BackRoom._shot` merges the set with the shot; the shot's keys win; then `Prologue._shot`):
- The floor is a 30 x 30 m plane, colour `floor`, roughness 1.0. The set has no edge walls, no embers and no ceiling.
- Lighting: ambient colour/energy from the set; the moon (a DirectionalLight3D, colour (0.55, 0.45, 0.85)) at 0.25. These are scaled by the cinematic Graphics option, 1.0 when it is off. The moon shines along (-0.5, -0.707, -0.5), so from the +X/+Z side downwards.
- Ajvar (the player) stands at the shot's `ajvar`, y = 0.1, heading `ajvar_rot`, playing `Idle`.
- `Player.human_look(model, false)`: his own look, with horns. His weapon is put away on his back; which weapon depends on what the player has equipped **(guess: film's choice)**.
- The HUD and the name labels are hidden.

**Room** (walls are KayKit dungeon pieces, 4 m wide x 4 m tall x 1 m thick, centred on their mark):
- Left wall at x = -3.6 (inner face x = -3.1), running z -3.6 to 4.4: two `wall`s, heading 90, at `[-3.6, -1.6]` and `[-3.6, 2.4]`.
- Back wall at z = -3.6 (inner face z = -3.1), running x -3.6 to 4.4: a `wall` at `[-1.6, -3.6]` and, at `[2.4, -3.6]` (x 0.4 to 4.4), `wall_arched` (meeting) or `wall_gated` (door, the shut back door).
- The +X and +Z sides are open toward the camera.
- The walls are `assets/kaykit/dungeon/<name>.gltf.glb`. Every other prop is `assets/props/new/<name>.gltf`.

**Meeting props** (heading in degrees):
- wall `[-3.6,-1.6]` 90
- wall `[-3.6,2.4]` 90
- wall `[-1.6,-3.6]` 0
- wall_arched `[2.4,-3.6]` 0
- banner_thin_red `[0.75,-3.45]` 0 and `[4.05,-3.45]` 0 (one each side of the arch)
- shelves `[-1.9,-3.15]` 0
- crates_stacked `[-2.75,0.7]` 90
- box_stacked `[-2.85,2.6]` 0
- box_small `[-0.9,-2.95]` 20
- barrel_small_stack `[0.2,-2.9]` 0
- keg `[-3.0,-0.75]` 90
- trunk_medium_A `[-0.6,1.9]` 25
- candle_triple `[-1.25,-2.7]` 0, light #ffb070
- candle_lit `[-2.85,1.75]` 0, light #ff9a55

There is no curtain prop. **(guess)** The red banners flanking the arch stand in for "the Merchant's curtain".

**Door props:**
- wall `[-3.6,-1.6]` 90
- wall `[-3.6,2.4]` 90
- wall `[-1.6,-3.6]` 0
- wall_gated `[2.4,-3.6]` 0
- crates_stacked `[0.45,-3.0]` 0
- barrel_small `[4.1,-3.0]` 0
- shelves `[-1.9,-3.15]` 0
- box_stacked `[-2.85,-0.4]` 90
- table_medium `[-1.4,1.2]` 90
- candle_lit `[1.1,-2.85]` 0, light #ffa060
- candle_triple `[-2.9,1.9]` 0, light #ff9a55

Neither list sets a prop scale, so every prop is at 1.0.

**Environment:**
- Meeting: floor #2a231d, ambient #5c4a3a, energy 0.5. The set also has a zoom of 9.0, but the shot's 7.0 overrides it.
- Door: floor #2a231d, ambient #4e4038, energy 0.45.

**Lights:**
- Each candle prop with `light` gets an OmniLight3D: its colour, energy 1.2, range 6.0 m, 2.0 m above the prop's base.
- The Merchant carries his own OmniLight3D: (1.0, 0.75, 0.4), energy 1.4, range 4.0, at local (0.6, 1.6, 0.5), turning with his heading.
- The Merchant also holds a `candle_lit` at 0.6 scale on `handslot.l`, animated by `Motion.animate`. This candle gives no extra light.

**Figures:**

| who | model | scale | meeting: at / heading | door: at / heading | clips |
|-----|-------|-------|-----------------------|--------------------|-------|
| Talitha (`Npc.keeper`, own model since `Npc.own_model("talitha")` exists) | assets/characters/npc/talitha/talitha.glb + talitha_clips.glb | 0.5319 (MemoryStage.OWN), about 1.25 m tall (computed from bind-pose bounds, rough) | `[-2.25,-2.05]` / 45 (faces the set's middle) | not in the door version | starts on `talitha_cower` (2.00 s loop) |
| The Merchant (`Npc.merchant`, own model) | assets/characters/npc/merchant/merchant.glb + merchant_clips.glb | 1.0, about 1.8 m | `[3.3,-2.35]` / -55 (faces the set's middle) | `[-1.4,2.4]` / 150 (faces the gated door, which is at 147.7, computed) | `merchant_idle` (2.38 s loop), with a random fidget (`merchant_idle_a`, `_b` or `_c`, 6.0 to 6.5 s) every 6 to 13 s. No stand-in horns on the own model. |
| Ajvar (the player) | assets/characters/ajvar/ajvar.glb, horns on | 1.15 (AJVAR_SCALE) | starts `[2.3,-3.1]` / -52, inside the arch's span | starts `[0.6,2.2]` / 160 | `Idle` (1.08 s), `AJ_Walk` (1.08 s loop), `Interact` (1.29 s) |

- Talitha clips used: `talitha_look` 4.40 s, `talitha_getup` 3.60 s, `talitha_idle` 4.40 s, `talitha_talk_a` 3.40 s, `talitha_run` 0.52 s.
- **(guess)** Ajvar has just come in through the arch.

**Camera** (IsoCamera, orthographic):
- `size` = zoom = the frame's height in metres (Godot KEEP_HEIGHT). For 16:9 in Blender, `ortho_scale = zoom x 16/9`: 7.0 -> 12.44, 5.5 -> 9.78.
- Fixed angle: pitch -38, yaw 45. Its distance is 40 m along (0.557, 0.616, 0.557) from the point it frames. In Blender: `rotation_euler = (52, 0, 45)`, location = centre + 40 x (0.557, -0.557, 0.616).
- The centre is not the look point itself. It is `lerp(Ajvar, look, 0.65)` (BackRoom sets `focus_weight` 0.65), so it slides with Ajvar as he walks.
- Position follows at rate 7/s. Zoom eases at rate 2/s, which closes about 63% of the gap in 0.5 s. A shot opens already at its own zoom, snapped.
- During a line the game is paused, so the camera and the animations freeze.

Frame centres (computed):
- Meeting: start (0.81, -2.26) -> after the walk (0.14, -1.71) -> look B (-0.84, -1.91) -> look C (-0.25, -0.41).
- Door: (1.12, -0.40) -> after the walk (1.75, -1.99) -> look B (2.27, -2.77).

**Meeting step timeline.** t = 0 is the start of the shot's fade-in. Each line is counted at its voice length; in game it waits for a press **(guess: no pause added)**.

| t (s) | step (data order) |
|-------|-------------------|
| 0.00-0.90 | fade in. Ajvar idle in the arch, Talitha cowering, the Merchant idle |
| 0.90 | `music music_talitha` (1.5 s crossfade) |
| 0.90-1.50 | wait 0.6 |
| 1.50-3.90 | Ajvar walks to `[0.4,-1.55]` in 2.4 s (about 1.0 m/s, AJ_Walk), then Idle |
| 3.90 | Ajvar turns at once to face Talitha (heading -100.7, computed) |
| 3.90-10.67 | **L1** (meet 0) |
| 10.67 | look `[-1.5,-2.1]`, zoom 5.5 (eases in over the next steps) |
| 10.67-11.87 | Talitha `talitha_look` (one-shot, cut after 1.2 s by the next step) |
| 11.87-13.67 | Talitha `talitha_getup` (one-shot, 3.6 s); `loop idle` queued; wait 1.8 |
| 13.67-16.67 | **L2** (meet 1) |
| 16.67-20.30 | **L3** (meet 2) |
| 20.30 | `loop talitha talk_a` |
| 20.30-26.41 | **L4** (meet 3) |
| 26.41-26.91 | `loop talitha idle`, wait 0.5 |
| 26.91-27.81 | Talitha runs to `[-1.55,0.2]` (0.9 s, about 2.6 m/s, keeps running) |
| 27.81-29.11 | Talitha runs to `[-1.9,5.2]` (1.3 s, about 3.9 m/s), then `talitha_idle` |
| 29.11-30.91 | Ajvar turns to `[-1.9,5.2]` (heading -18.8); look `[-0.6,0.2]`, zoom 7.0; wait 1.8 |
| 30.91-31.81 | fade out 0.9 |

- In game a loop never cuts a one-shot (`CharacterModel.loop`). `talitha_getup` is still playing when `talk_a` and `idle` are set, and it freezes during L2 to L4. So in game neither of those loops ever shows: getup ends 0.8 s into her first run, and the run clip follows (computed).
- The data's intent order is look -> get up -> idle -> talk_a for L4 -> idle -> run **(guess: the film should play the intent)**.
- Her end mark `[-1.9,5.2]` is still inside the last frame (lower left). The code does not take her off screen.

**Door step timeline** (same basis):

| t (s) | step |
|-------|------|
| 0.00-0.90 | fade in. Ajvar at `[0.6,2.2]`, the Merchant by the table |
| 0.90 | `music ""` (music_memory fades out over 1.5 s) |
| 0.90-1.70 | hum starts at `[2.4,-4.4]`; wait 0.8 |
| 1.70-4.30 | Ajvar walks to `[2.4,-2.35]` in 2.6 s (about 1.9 m/s, AJ_Walk), then Idle |
| 4.30 | Ajvar faces `[2.4,-3.6]` (the gate, heading 180) |
| 4.30-5.70 | look `[2.2,-3.0]`, zoom 5.5; wait 1.4 |
| 5.70-13.62 | **D1** (door_line) |
| 13.62-14.92 | Ajvar `Interact` (1.29 s) + `gate_locked`; wait 1.3 |
| 14.92-16.52 | wait 1.6 |
| 16.52-18.72 | `stop_hum 2.5` (silent at 19.02); wait 2.2 |
| 18.72-19.62 | fade out 0.9 |

**Shots -> lines -> length.** Each kind is one data shot. The beats below are its camera looks.

| kind | beat | look / zoom | t (s) | lines | lasts (s) |
|------|------|-------------|-------|-------|-----------|
| meeting | A | [0.0,-1.8] / 7.0 | 0.00-10.67 | L1 | 10.67 |
| meeting | B | [-1.5,-2.1] / 5.5 | 10.67-29.11 | L2, L3, L4 | 18.44 |
| meeting | C | [-0.6,0.2] / 7.0 | 29.11-31.81 | none | 2.70 (with the 0.9 fade) |
| door | A | [1.4,-1.8] / 7.0 | 0.00-4.30 | none | 4.30 |
| door | B | [2.2,-3.0] / 5.5 | 4.30-19.62 | D1 | 15.32 |

Totals: meeting 31.81 s plus four presses; door 19.62 s plus one press.

## 4. Trigger and the steps around it

1. **Gressil falls.** `StoryDirector._prince_answered("gressil")`, after his "KNEELS" card is answered, calls `FifthStory.gressil_fell`, which sets `c5.gressil_fell` to this descent. If his card was answered on an earlier descent, it is called straight away.
2. **His journal is closed.** `StoryDirector.journal_closed(id)` with id `journal_gressil` (`after_gressil.journal`) sets `c5.journal_read` to this descent.
3. **`_try_after`.** Both must be this descent (`Story.state.descent`), `c5.back_room` must not be this descent (once per descent), and nothing else may be pending.
   - It waits 1.2 s (`after_gressil.wait`), then up to 30 s while a dialog is open, the game is paused or the floor is not ready.
   - It gives up if the floor changed, the hero died or it already played. The scene then stays owed to the end card.
4. **`show_drawing`.** The image is `res://assets/ui/story/talitha_drawing.jpg` (1024 x 768; the code calls it "Papa at the table, two horns curling out of his hair").
   - It is shown over the paused game: black dim at 78%, a 680 x 510 page tilted -1.5 degrees, fading in and growing from 0.92 to 1.0 over 0.5 s, with `page_turn`.
   - After 0.6 s a press (interact, accept, cancel or a click) closes it, with `page_turn` at -4 dB.
5. **`play_back_room(m, back = true)`.** It sets `c5.back_room` to this descent, then picks the kind:
   - **meeting** if `Talitha.can_meet()` (glimpses "1", "2" and "3" seen and not met yet). This also runs `Talitha.mark_met()`: met = true, her floor is next, Humanity +3.
   - **door** otherwise. This adds 1 to `c5.door_heard`.
6. The screen fades out (0.8 s), `BackRoom.play_room(kind)` plays (section 3), the game saves a checkpoint, and the screen fades back in (0.8 s) to the floor.
7. **Fallback, `before_end_card`.** Main's `_show_end_card` -> `StoryDirector.before_end_card` -> `FifthStory.before_end_card` (Circle 5 floors only).
   - It waits up to 120 s for a back room already playing.
   - If none was seen this descent (the journal was never read), it calls `play_back_room(m, back = false)`: fade out 0.8 s, then the room. There is **no drawing and no fade back**: the floor stays not-ready, input stays off, and the end card comes up over the dark.
8. `Profile.note("story", "back_room_<kind>", "seen")`. After that, Esc skips that kind on this PC.

## 5. Where the film plugs in

**StoryFilm** (`origin/story-scenes:scripts/story/story_film.gd`; not merged into c5g-story). On that branch `Interlude.play_scene` does `if StoryFilm.has_film(e): await s._play_film() else: await s._play_all()`. `_play_film` hides the floor and the player and calls `StoryFilm.play(main, entry, _can_skip())`.

The game will look for:
- `fifth.back_room.meeting.film = {"video": "res://assets/video/story/c5_back_room_meeting.ogv", "times": [[t0, t1], ...]}`
- `fifth.back_room.door.film = {"video": "res://assets/video/story/c5_back_room_door.ogv", "times": [[t0, t1], ...]}`

`has_film` is true only when the video path exists in the project.

**`times`:**
- One `[t0, t1]` pair per spoken line, in seconds of video time (`stream_position`), in the lines' order.
- A subtitle shows while `t0 <= t < t1`.
- Meeting: 4 pairs (L1 to L4). Door: 1 pair (D1).
- If the count differs from the line count, `subtitles()` logs "N lines, M times" and shows none.
- A pair of `[-1, -1]` never shows: a line the film leaves out (`set_film.py`'s convention).

**Subtitles:**
- Only with the Subtitles option on.
- The text is the data's own line text, prefixed `[color=#ffa070]<speaker name>:[/color]`. The name comes from `story.json` speakers: narrator -> "King of the Underworld", talitha -> "Talitha", player -> "{name}" (see gaps).
- They show centred, low on the picture, 22 px, over a dark box.

**Playback:**
- The film plays 16:9 with black bars, its own audio on the Voice bus (optional `film.volume_db`).
- Game music is dimmed to 0 over 0.6 s and back to 1.0 over 1.2 s after. So the film's soundtrack must carry everything: the voices, music_talitha (meeting), and the hum and gate_locked (door).
- It starts with a 0.25 s fade-in from black and ends with a 0.05 s fade-out (0.45 s if skipped). It pauses with the pause menu, and Esc skips it once that kind has been seen.
- `set_film.py` on story-scenes writes `film` from a scene's `cues.json`. Today it knows interludes, endings, memories and the prologue, but not the back room.

**(guess)** Starting `times` if the film keeps the engine's beats 1:1 (section 3):
- meeting: `[[3.90, 10.67], [13.67, 16.67], [16.67, 20.30], [20.30, 26.41]]`
- door: `[[5.70, 13.62]]`

## 6. Guesses and gaps

Guesses:
1. Line lengths in the timelines are the voice file lengths, with no pause added. In game each line waits for the player's press.
2. The starting `times` arrays in section 5.
3. The red banners flanking the arch as "the curtain" (there is no curtain prop).
4. Ajvar has just come in through the arch (his start mark is inside its span).
5. The film should play Talitha's intended clip order (look, getup, idle, talk_a, idle, run), not the in-game overlap.
6. Which weapon sits on Ajvar's back is the film's choice.
7. Character heights are rough (bind-pose mesh bounds, node rotations ignored).

Gaps (game-side code, not the film team's):
1. **BackRoom has no film branch yet.** In c5g-story, `BackRoom.play_room` always builds the set, and it passes StoryFilm-relevant data only as `entry = {"id": "back_room_<kind>"}`.
2. **StoryFilm cannot read these lines as the data stands.** `StoryFilm.lines_of` reads only the steps' `"lines"`, but the back room's steps use `meet` / `door_line`. Its lines would count 0, so no subtitles. The hookup has to hand StoryFilm the real lines, for example an entry with `"lines": Talitha.meeting_lines()` and no `shots`, as the endings do **(guess)**.
3. **The player's subtitle would read "{name}:".** StoryFilm uses `speakers.player.name` = "{name}" without filling it in. The dialog box fills in the player's chosen name.
4. Nothing missing on the asset side. Every line has a voice file, and story_c5_hum and gate_locked are both in.

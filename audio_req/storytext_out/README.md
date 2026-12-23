# Story-text voice takes (120 files, nothing left to record)

Source script: audio_req/storytext_req (game story-text @ ad304f12). Every take was checked by speech-to-text against its exact `say` text. Differences were spelling only (12th/twelfth, Madeline/Madeleine, favor/favour). There was no clipping and no gap over 2 s.

- assets/audio/voice_story_interlude_*.mp3: 104 scene lines (two takes each, best one kept). empty_cell_0 shares rescue_0's take by text.
- assets/audio/voice_journal_journal_*.mp3: 15 Prince journal pages read by Ajvar as full pages (60-110 s each).
- assets/audio/voice_death_wake_mob_wk.mp3: the King's Whole Knight death tip. It was also unrecorded.
- data/voice_cast.json: the story_req cast plus 7 new entries. Add only these keys to the game's voice_cast.json. Keep its own formatting.
  vane agL69Vji082CshT65Tcy, tobias 7p1Ofvcwsv7UBPoFNcpI, agnes aAsWcN5jdLdiYG7Hq0YL, wren HBDoL4wkcalemIO0nUAu, priest Gsndh0O5AnuI2Hj3YUlA, hireling N2lVS1w4EtoT3dr4eOWO, vane_guard SOYHLrjzK2X1ezoPC6cr
- samples/: one short sample per new voice (for AMSA).

None of the new voices has voice_fx (plain takes), so the files go straight into assets/audio. Then run tools/voice/voice_script.py: it should report 0 unrecorded. Godot then re-imports the files.

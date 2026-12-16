# Story audio handoff (2026-12-16)

AMSA asked for every missing voice line for the story-era work ("Go ahead create everything").
All takes were recorded in the cloud through the ElevenLabs proxy key; nothing here needs the key.
Base: worktree `DoH_update` (branch `update-dec16`, build 1425) as of 2026-12-16 19:10Z.

## What is in `files/` (same paths as the game repo)

- `assets/audio/voice_*.mp3`: 308 takes. 292 new lines plus 16 re-takes of King lines that said "HUMAN"
  (same ids, now "Ajvar": welcome_0, death_wake_*). Overwrite the old files.
- `tools/voice/raw/*.mp3`: raw takes for voices that go through `data/voice_fx.json` (already processed into assets/audio).
- `tools/voice/voice_script.py`: patched. It now also reads the story systems (new `story_voice.py`) and
  Olivier's intro/again/defeat, maps speakers ruth/talitha/gideon/hinge/olivier, and fixes `say_of` turning "It's a" into "It'sa".
- `tools/voice/story_voice.py`: new. The story-systems lines and their ids (see its docstring).
- `data/voice_cast.json`: new voices lucifer, ruth, talitha (AMSA's designs), hinge (premade Brian, reshaped),
  hollow (=ajvar reshaped), Circle 4 Guardians on the shared Guardian voices, Hall residents, 9 unwept souls.
- `data/voice_fx.json`: fx for talitha (pitch 1.12, younger), hinge, hollow, the C4 Guardians, residents, unwept souls.
- `data/story_systems.json`: only speaker fixes in memory scenes. Lines that were "narrator" but quote someone
  are now ruth / talitha / gideon / hinge, so the right name, portrait and voice show.
- `tools/sound_prompts.json` (+54 cards: story, Talitha's floor, Circle 4 mobs, status stings), `tools/music_prompts.json`
  and `tools/gen_music.py` (10 loops). NOT generated yet: the key lacks sound_generation and music_generation; AMSA was asked to switch them on.

## PC steps

1. New branch `story-audio` from `update-dec16` (worktree e.g. `DoH_audio`). Copy `files/` over the worktree.
   The data files were taken from DoH_update at 19:10Z: if `story_systems.json`, `voice_cast.json` or `voice_fx.json`
   changed there since, merge by hand (only the speaker fields and the new voice entries are ours).
2. `python tools/voice/voice_script.py` (rewrites data/voice_script.json + data/voice_lines.json from the real files).
   Expect: total ~1047 lines, 0 left to record except guardian_any lines (babble by design).
3. Wire the lines that are not shown through DialogBox (DialogBox already voices dialog.play and barks by text):
   - `endings.gd`: the alone epilogue plays `voice_ending_<id>_epilogue_alone` (family keeps `_epilogue`).
   - `story_director.gd` prince kneel (main.ask): play `voice_prince_<id>_kneel` when the card shows; stop on close.
   - Guardian mercy line: `voice_mercy_<guardian>` if it exists, else `voice_mercy_default`.
   - `unwept_soul.gd` interact: `voice_unwept_<index in unwept.memories>`.
   - `merchant_quests.gd` ledger page: journal id `ledger_<n>` should play `voice_journal_ledger_<n>` like other journals.
   - Torn pages: check `screens.show_journal` plays `voice_journal_page_memory_<n>` / `page_kara` / `page_hollow` / `page_hinge`.
   - Prologue end: the "Welcome back" after the Hinge plays `voice_story_welcome_lucifer` (Lucifer's real voice per the bible),
     not the King's welcome_0. The memory `hinge_last` "Welcome back." is recorded in Lucifer's voice too (mem_hinge_last_2).
   - Keeper Nyx first token: text "A token. Someone at last remembers this one. I will weep for them." is mapped; check it voices.
4. Godot import, then test groups `sound` + story tests + a dev-console spot check: `story memory meeting_ruth`, an ending,
   a Talitha meeting, a Circle 4 death wake. Listen-free checks: every voice_lines entry has a file; no line plays twice.
5. Commit as usual (no Claude attribution), push `story-audio`, report the sha. Merge into `update-dec16` together with the
   moonwalk fix (coordinate with thread "Fix character moonwalking in build 1425").

## Checks done in the cloud

All 308 takes: no clipping, none near-silent, speaking rate normal. Two torn pages have >1 s pauses at paragraph breaks (fine).
Talitha's pitch lift (1.12) and the Hinge voice are first passes for AMSA to judge by ear.

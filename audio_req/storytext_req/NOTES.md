# Story-text voice round: script export (nothing recorded)

Source: game branch `story-text` @ `ad304f12` (worktree DoH_storytext). No
`story-systems` branch holds that commit yet. I ran `tools/voice/voice_script.py`
on a clean copy of that commit. It made no ElevenLabs calls. The output is the same
as the committed data/voice_script.json, because the branch had already regenerated it.

Totals: 1388 lines, 1268 recorded, 21172 characters left to record.

## What's new
- **Prince journals:** 15 pages, `journal_journal_<id>`, from data/story.json `journals`
  (journal_1 and the 14 princes). Voice `ajvar`, because Ajvar reads journals aloud.
- **Ruth's scenes on earth:** data/story_systems.json `interludes.list`. There are 10
  scenes with 105 lines between them (locked_room 12, proposal 13, ring 16, hill_road 8,
  banns 7, ruins_word 10, wedding_eve 9, wedding 10, rescue 14, empty_cell 6).
  The script holds **104** ids, because `story_interlude_empty_cell_0` is the same text
  in the same voice (wren) as `story_interlude_rescue_0`. The script keeps one take.
  The game finds it by text through voice_lines.json, so both scenes play it.

## How a scene line picks its voice
Each line in `interludes.list[].shots[].steps[].lines[]` has a `speaker`. The scene's
line number n counts up through the scene in order, and the id is
`story_interlude_<scene id>_<n>`. The script's voice comes from the `VOICE` map in
tools/voice/story_voice.py:

| speaker | voice id (voice_cast.json) | lines |
|---|---|---|
| ruth | ruth (already cast) | 38 |
| vane | vane | 19 |
| wren | wren | 19 |
| tobias | tobias | 11 |
| agnes | agnes | 7 |
| priest | priest | 6 |
| hireling | hireling | 3 |
| guard | **vane_guard** | 1 |

None of vane, wren, tobias, agnes, priest, hireling or vane_guard is in voice_cast.json
yet. Add an entry for each one, with a voice_id and settings, and gen_voices.py will
record them.

## Files
- data/voice_script.json, data/voice_lines.json (made from the source)
- data/story_systems.json (interludes and page texts), data/story.json (journals)
- data/voice_cast.json, data/voice_fx.json
- tools/voice/*.py, from the source as they are

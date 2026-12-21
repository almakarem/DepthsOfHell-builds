# Sound effects + music handoff (2026-12-21)

Made in the cloud through the ElevenLabs key (Sound Effects + Music now allowed). About 8,450 credits for SFX and 10 music tracks.

## Files (`assets/audio/`, copy over the game)

- 57 WAVs (44.1 kHz mono 16-bit, already picked, trimmed and levelled by tools/import_sounds.py with each card's new `level_db`):
  story_* (19), tal_* (16; tal_step_1..4), c4_* (11 + amb_c4_counting loop), status_* (8). Loops: story_whisper, tal_breath, tal_heartbeat, amb_c4_counting.
- 10 OGGs (Vorbis q6, stereo, -18 dBFS RMS, 1.5 s crossfade seamless loops; music_endings is a 58 s piece with a fade, not a loop):
  music_circle_4, music_olivier_1/2/3, music_gideon_1, music_gideon_hoh_1, music_whole_knight_1, music_talitha, music_memory, music_endings.
- `tools/sound_prompts.json` (cards with level_db, tal_step/tal_hide/tal_faint prompts re-rolled) and `tools/music_prompts.json` (Olivier 3 prompt reworded).

## Wiring (PC)

Branch `audio-sfx-music` from the current head of the update branch being built (update-dec21 if it exists, else update-dec16). Add each new id to data/sounds.json like the others (bus/volume), then:

- Story: `story_whisper` 3D loop at a hidden memory wall within `memories.whisper_range` (story_director ~523; nothing plays there now). `story_seal_touch` when a sealed door is read; `story_seal_break` when a seal breaks; `story_marker_on` instead of gate_open/ui_click in story_marker.gd ~258; `story_bell` for the bell-sequence task instead of ui_click (seal_run.gd ~590, keep the per-index pitch). `story_sun_door` Gideon's door opening; `story_shard_pickup`; `story_page_pickup` (torn pages); `story_memory_enter`/`_exit` (memory_stage.gd ~52 and the exit); `story_hollow_appear`/`_defeat`; `story_unwept_fade` instead of potion_drink (unwept_soul.gd ~89); `story_ending_sting` at an ending's first panel; `story_prince_kneel` with the kneel card; `story_gift_take` / `story_gift_let` on the choice; `story_spare` / `story_finish` on the mercy choice.
- Talitha's floor (talitha.gd): `tal_step_*` on her steps; `tal_breath` loop with volume by fear; `tal_gasp` on a fear spike / grab; `tal_whimper` at high fear (cooldown); `tal_repel` / `tal_repel_tired`; `tal_faint` / `tal_wake`; `tal_grab` instead of mob_spawn (~1020); `tal_walls_shut` instead of gate_open (~915); `tal_hide` entering a niche; `tal_ribbon`; `tal_handprint`; `tal_heartbeat` instead of the synthesized heartbeat_stream (keep the synth as fallback); `tal_unmask` instead of void_cast (~1538).
- Circle 4 mobs: coin_hound growl (aggro) / bite (attack); ledger_imp giggle / steal; gold_mimic wake / bite; debt_collector hook; waster coin_throw; usurer ink; gilded_skeleton plate_break (on hit or death); `c4_coins_spill` on gold mobs' deaths. Use whatever per-mob sound override mobs.json/Enemy supports, or add a small one. `amb_c4_counting` = ambience loop on Circle 4 floors.
- Statuses: `status_<kind>` when burn/bleed/freeze/shock/poison/stun/slow/curse lands on the hero (quieter on foes), with a per-kind cooldown.
- Music: music_circle_4 for Circle 4 (Sfx.music_circle 4); olivier via boss_theme("olivier", phase 1-3); Gideon fight 1 -> music_gideon_1, Hand of Heaven -> music_gideon_hoh_1 (map their boss ids); music_talitha on Talitha's floor; music_memory in memory rooms and the prologue (now music_title); music_endings in endings.gd (now music_title). music_whole_knight_1 is ready for his fight (wire if the fight exists on the branch).

Then Godot import, test groups sound + story + talitha + c4 checks, commit (TheAMSA, no Claude attribution), push, report the sha.

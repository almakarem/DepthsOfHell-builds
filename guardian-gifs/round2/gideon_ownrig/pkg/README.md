# Gideon (the Sun Knight, fight 1): package

Game: branch `tripo-rigs-gideon`, 2579dcfb (WIP before it: ed810ec8). Clips untouched: gate B bake k17 (dcbf1685; the installed
gideon_clips.glb md5 matches gideon_b/k17/c.glb). Not merged, and his real fight wiring is NOT here (see "Test spawn").

## What is in this folder
- `clips/gideon_<move>_z8.mp4`: AFTER-only (he has no "before"), one per attack, game camera zoom 8, floor 12 seed 52, the refectory room, with sound.
- `gideon_phone.mp4`: every attack in one phone cut.
- `gideon_showcase.mp4` + `gideon_showcase_contact.jpg`: hero hidden, camera on him, all attacks then the kneel (his fight-1 end).
- `sheets/<move>.jpg`: six frames per attack from the move start, plus death (take a4).
- `crops/gideon_<move>_hit.jpg`, `crops/gideon_judgement_columns_landing.jpg`: crops at the hit times (what was checked before the take was accepted).
- `audio_req/gideon_voice.json`: copy of the voice request (pushed to `claude/project-thread-mccams`).

## Voice (request only; nothing generated on this PC)
- Request: builds `claude/project-thread-mccams` 2decde46 (merged as 4bd14c06), `audio_req/gideon_voice/gideon_voice.json`: 44 takes = bark, 3 aggro
  alternates, 3 shouts for each of his 8 moves (oath, dawnarc, consecrate, lance, judgement, charge, lastrites, parry), 3 lines for
  the change to Hand of Heaven, 2 kneel prayers, efforts (grunt x3, hurt x2, stagger x2, breath x2, roar, death). eleven_v3, short tags.
- Proposed voice: **George** (premade, `JBFqnCBsd6RMkjVDRZzb`), warm, deep, mature British male: a grave, kindly knight.
  Alternate: **Daniel** (`onwK4e9ZLuTAKqWW03F9`). Both unused: checked data/voice_cast.json on every branch (16 ids) and every
  audio_req/*.json (adds the Abbess's Lily). voice_fx proposal: pitch 0.94 (formant shifted), short stone-hall echo 90/180 ms, no vibrato.
- Silence-safe in game now: shouts are listed as `shouts_pending` in the test def (the `shouts` list stays empty until the takes are
  imported: a listed shout must be recorded, clip_events test); guardian_sounds `gideon` has empty grunt/breath/hurt/death/roar
  placeholders and kits [heavy] (add "voice" on import). Sfx.say_any / Sfx.pick play nothing for a missing file.

## Foley (library only, no downloads)
tools/derive_guardian_foley.py, the Abbess/Isaac way (mixed from assets/audio takes):
| id | what | sources |
|---|---|---|
| gd_gideon_step (x4) | armoured plate step, heavier and lower than Evelyn's | step_stone, impact_earth, hit_metal, gear_jingle |
| gd_gideon_swing (x4) | broadsword whoosh | swing_sword, swing_greatsword |
| gd_gideon_bash (x3) | sun-shield bash (charge hit, Last Rites) | hit_block, hit_metal, impact_earth, gear_jingle |
| gd_gideon_plant (x2) | shield planted on stone (Judgement 0.22), Consecrate's sword point | hit_stone, hit_block, impact_earth, hit_metal |
| gd_gideon_clang (x3) | block/parry clang (parry hit, riposte ring) | hit_block, hit_metal |
| gd_gideon_holy (x3) | the light of Dawn Arc, Lance, Judgement | impact_holy, cast_holy, hit_metal |
| gd_gideon_kneel (x2) | both knees in plate on stone | impact_earth, hit_metal, gear_jingle, step_stone |
Wired in data/guardian_sounds.json `gideon` on his clip events (data/guardian_events/gideon.json, regenerated: guardian_events.py
spec "death_like" kneel -> floor/body 1.32 s and drop/shield 1.52 s; "staff_floor" judgement 0.22 -> the shield plant).

## VFX (Isaac pattern)
11 Effekseer recipes vfx/src/VFX_Gideon_* (+ _gideon.py palette), GideonFx (scripts/combat/gideon_fx.gd), GideonGround
(scripts/combat/gideon_ground.gd), wired in Gideon (scripts/enemies/gideon.gd, extends FirstGuardian). GIDEON_FX=0 = stock look.
| move | look | starts at |
|---|---|---|
| wind-up | small gold gather (Gather) | sword point; shield face for charge, lastrites, judgement, parry |
| oath | short gold cut per blow (Blade_Arc) | sword reach |
| dawnarc | rising gold arc (Dawn_Arc) + light run across his cone on the floor (GideonGround cone, wall-clipped) | sword |
| consecrate | point bite (Consecrate) + holy ground out to 4.2 m (GideonGround circle, wall-clipped, 2.6 s) | sword point in the stone |
| lance | lance of light (Lance, beam, stops at a wall) + end burst (Lance_Impact) + floor scorch line (wall-clipped) | sword point |
| judgement | shield plant bite, then a column of light falls on each of 5 circles (GDScript shaft, 3.0 m, top faded + Column base glow/dust/motes) | shield foot / circles |
| charge | sunlight held on the shield face (Charge_Ward), flare at the bash (Shield_Flare) | shield face |
| lastrites | shield flare on the bash, then a gold spike from the point on the thrust (Thrust) | shield face / sword point |
| any blow landing | warm gold hit (Hit), replacing the stock white starburst | the hero |
Rules kept: warm gold, never pure white (hottest colour 255/232/178; the linter's "no white-hot" warning is on purpose), no cyan, no
pale UI rings; he never glows (no Light3D, no emission on him: test); telegraphs are warm dark patches (#8a5a20 at 40%) and FloorClip'd;
every layer depth-tested; floor light clipped at the walls; columns 3.0 m max (under the wall tops).
Landing mark: his own fading warm-brown scorch (EvelynFx.scorch_mark, gone by 3.5 s).

## Test spawn (ONLY what was added; remove when he is wired)
Four small pieces, each marked `TEST SPAWN HOOK (gideon package)`:
1. `scripts/autoload/game_data.gd`: new `GameData.load_test_mob(id)`. If `id` is not in mobs.json, it reads
   `res://data/test_mobs/<id>.json` and merges that file's `minibosses` and `abilities` into `GameData.mobs` without overwriting
   anything. Nothing calls it in normal play.
2. `scripts/main.gd`: one line in the `guardian_fight` debug scenario, `GameData.load_test_mob(gid)`, after `--mob` is read.
3. `data/test_mobs/gideon.json`: his test def (Evelyn's fight-1 numbers, his 7 abilities + judgement as enrage, script
   res://scripts/enemies/gideon.gd, death clip gideon_kneel, shouts_pending). He is NOT in data/mobs.json, floors or any spawn table.
4. `tests/run_tests.gd`: the same `load_test_mob` line before `Enemy.create` in the clip_events loop, and the new `vfx_gideon` group.
To remove it, delete the function and the two call lines, then move the def into mobs.json when he is wired for real.
Film: `--scenario=guardian_fight --mob=gideon`, floor 12, seed 52, refectory room, game camera zoom 8.

## Checks
- Tests, one run with --retries 0: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models,
  first_circle_guardians, guardian_clips, clip_events, guardian_death_props, vfx_gideon: ALL TESTS PASSED, 0 SCRIPT ERROR/Parse Error.
  The clean import before it had 0 errors.
- vfx_gideon covers: all 11 effects built; the warning colour is dark and translucent; the sword tip and shield face sit where
  they should on the rig; aim is within 3 deg at 4 yaws; the flare, thrust and lance start within 0.3 m of the shield or sword;
  floor light from 2 spots never passes a wall; shaft top is at most 3.0 m; each real attack fires the expected effects
  (oath 3 blades, judgement 5 columns, and so on); telegraphs are FloorClip'd; the hit lands at the clip's hit frame;
  no Light3D on him and his body is not self-lit.
- Takes: a4 (2056 frames, 0 errors) and showcase s3 (2057 frames, 0 errors). Crops at the hit times were checked before accepting
  (crops/). The judgement columns failed twice as Effekseer columns that read as 1 m cones, so the cause was fixed
  with a real 3 m GDScript shaft rather than retaken blind.
- Strut on the final installed clips: 0 fails. md5 of the installed clips equals k17 c.glb. Every effect md5 is ok.
- True peaks, all under -1.5 dBTP (limited at -1.6):
  - gideon_phone.mp4 -2.0 dBTP (true peak)
  - clips/gideon_charge_z8.mp4 -2.3 dBTP (true peak)
  - clips/gideon_consecrate_z8.mp4 -2.1 dBTP (true peak)
  - clips/gideon_dawnarc_z8.mp4 -1.9 dBTP (true peak)
  - clips/gideon_judgement_z8.mp4 -1.6 dBTP (true peak)
  - clips/gideon_lance_z8.mp4 -1.9 dBTP (true peak)
  - clips/gideon_lastrites_z8.mp4 -2.2 dBTP (true peak)
  - clips/gideon_oath_z8.mp4 -1.8 dBTP (true peak)
  - gideon_showcase.mp4 -1.7 dBTP (true peak)

## Notes / open
- Charge: in the scenario the hero stands close when the charge starts, so the dash is short in the clip. The shield ward is
  deliberately subtle.
- The VFX linter's "no white-hot" warnings are on purpose (warm gold rule). Its similarity warnings are between his own recipes.
- Voice: placeholders only until the coordinator's TTS is imported (see Voice).
- Oath blade arcs are short and faint at game zoom (good, not perfect).

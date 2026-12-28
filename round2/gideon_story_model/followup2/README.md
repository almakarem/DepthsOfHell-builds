# Gideon story model: follow-up 2 (gideon-story-model 48aa861b, pushed)

All takes are real-time D3D12 Forward+ runs: 1280x720, 30 fps, hidden desktop, own APPDATA, none suspended by memguard. The game camera is 38 degrees down at zoom 8. "close" keeps the camera on Gideon at zoom 4.5.

## Branch

The unpushed commits were rebuilt on ffa2b28a without the story_prologue ERROR-count diagnostic. The branch fast-forwards. `git merge-tree` is clean against next-build ef955360 and against 4d444db1.

## Tests

Groups: story_prologue, story_talitha, story_memories, story_interludes.

| Run | ok | FAIL | Script errors | ERROR lines |
|---|---|---|---|---|
| 48aa861b run 1 | 94 | 1 | 0 | 0 |
| 48aa861b run 2 | 95 | 0 | 0 | 0 |
| 48aa861b run 3 | 95 | 0 | 0 | 0 |

- Run 1's FAIL is "a blow that would kill: she faints instead", a pre-existing Talitha flake (see below).
- Per-group check counts match ffa2b28a: Talitha 43, memory rooms 19 and Ruth 16 on both. The prologue has 17: ffa2b28a's 16 plus the new mid-move check.
- No test stopped early.

### "no ERROR line on the way (1)"

- The engine line: `material is null`, at `material_get_instance_shader_parameters`. It came from this branch's own new mid-move check: Ajvar walked over nothing at the memory stage after its set was freed.
- The check now builds the shot's ground first, as the cutscene does. The check itself is unchanged.
- It was not present on ffa2b28a: 0 ERROR lines there.

### "Ser Gideon waits part-way"

- This is a pre-existing flake. The check and Gideon's 7 m meet rule are unchanged from c6e0c0fc.
- Her floor's layout is random per run. When the test's "calm room further on" lands within 7 m of him, he meets her before the check.
- A state watch caught it in 1 run of 12.
- Other Talitha flakes fail on ffa2b28a too:
  - "what hunted her loses her";
  - "she faints instead";
  - "a held wall opens again".

## Talitha's floor: Gideon's light on Forward+ (fixed)

- `talitha_light_1226_disc_teeth.png`: the 12-26 re-take still showed a flat mustard disc with a hard rim and saw-tooth teeth.
- `talitha_aura_diag_disc_light.png`: the take's new `--aura-diag` steps through four states. The four panels are, top-left to bottom-right: disc and light, light only, disc only, neither.
  - The teeth and the plate come from the disc.
  - The light alone gives a soft warm pool.
- Fix: on Forward+ the disc draws nothing. His light alone is his aura.
- `talitha_cape_lit_by_own_light_before.png`: his light sits in his chest, and from there it lit his cape a flat yellow from inside.
- Fix: his body is on `GideonArcs.CHAR_LAYER`, which his light's cull mask leaves out. His sword, his shield, Talitha and the floor stay lit, and the world's lights still light him.
- After: `talitha_light_now_game_20s.png` and `talitha_light_now_close_29s.png`. There is no disc and no rim, and he does not glow.
- `after_talitha_close.mp4` holds his stop, his line ("Go on, child...") and his fade.
- In `after_talitha_game.mp4`, the layout's "way grinds shut" twist kept her from the shop, so his stop is not in that take.

## Prologue strike: re-staged

`--take=strike` played 12 stagings at the game camera. The gate: at least 3 frames with at least 4 of 16 blade samples drawn over Ajvar, and a body gap of at least 2 cm.

| # | Staging (clip:Gideon yaw:spacing m:Ajvar yaw:chop lead s) | Frames >= 4/16 (of 42) | Best | Min gap | Gate |
|---|---|---|---|---|---|
| 0 | thrust:8:2.0:0:0 (old) | 13 | 8 | 26.8 cm | pass |
| 1 | thrust:16:2.0:0:0 | 14 | 11 | 14.1 cm | pass |
| **2** | **thrust:24:2.0:0:0 (chosen)** | **16** | **13** | **9.0 cm** | **pass** |
| 3 | thrust:16:2.0:-30:0 | 12 | 5 | 35.5 cm | pass |
| 4 | thrust:8:2.0:0:0.7 | 12 | 7 | 34.9 cm | pass |
| 5 | thrust:16:2.0:-30:0.7 | 11 | 5 | 38.9 cm | pass |
| 6 | oath:0:2.0:0:0 | 1 | 8 | 45.0 cm | fail |
| 7 | oath:0:1.8:-30:0 | 1 | 8 | 29.1 cm | fail |
| 8 | oath:10:1.8:-30:0 | 1 | 9 | 26.0 cm | fail |
| 9 | oath:-10:1.8:-30:0 | 3 | 4 | 31.9 cm | pass (barely) |
| 10 | oath:0:1.8:-30:0.7 | 0 | 2 | 52.3 cm | fail |
| 11 | oath:0:1.6:-45:0.7 | 2 | 6 | 31.7 cm | fail |

The real prologue take's contact-frame gate:

| Camera | Body gap | Blade samples over Ajvar, in front of him | Gate |
|---|---|---|---|
| game | 10.0 cm | 10/13 | PASS |
| close | 10.0 cm | 5/13 | PASS |

Contact frames at full size:
- `strike_contact_game.png`
- `strike_contact_game_zoom.png`
- `strike_contact_close.png`

The lunge drives his blade across Ajvar's waist, drawn in front of him.

Strips at 10 fps, 44.0 to 46.4 s:
- `gideon_strike_game_10fps.jpg`
- `gideon_strike_close_10fps.jpg`

## Takes

| Take | Frames | End |
|---|---|---|
| after_prologue_game | 1787 | TAKE done 59.2 s |
| after_prologue_close | 1787 | TAKE done 59.2 s |
| after_talitha_game | 1696 | TAKE done 55.5 s |
| after_talitha_close | 1625 | TAKE done 53.1 s |

All four takes ended with 0 script errors.

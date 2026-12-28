# gideon-story-model: Gideon's approved fight-1 look everywhere the story shows him in-engine

AMSA, build 1876: "Gideon's model is an old trash model stand in, was never fixed or changed, same thing with all
animations they are so messed up." It came right after his note that Ajvar glides in the opening.

Branch `gideon-story-model`, based on next-build c6e0c0fc. Code lives in the DepthsOfHell repo.
Status (12-28, late): follow-up 4 below (branch at 8e740bf5: the meet turn eased); follow-up 3 (728bd85c) and 2 under it.

## Follow-up 4 (2026-12-28, late): Gideon's meet turn, every instant turn eased

Full write-up and strips: `round2/gideon_story_model/followup4/README.md`. Branch at **8e740bf5**.
- **Fix:** `Prologue.turn_to()` eases a turn the shortest way round; a half turn takes 0.4 s.
- **Where it applies:**
  - Gideon turns to Talitha as he stops for the meet, before the line opens. It was a ~180° flip in one frame.
  - He turns into each leg of his walk to her.
  - He follows her facing at a turn's pace.
  - Prologue moves turn the figure as it sets off (was `look_at` at once).
- **Tests:** 99/0, 99/0, 97/2 (pre-existing Talitha flakes). 0 SCRIPT ERROR, 0 ERROR:. Per group: Talitha 43, memory 19, Ruth 16, prologue 21 (+1 turn check).

## Follow-up 3 (2026-12-28, late): the two new breaks from the 48aa861b review

Full write-up, strips and takes: `round2/gideon_story_model/followup3/README.md`.

1. **Prologue: Ajvar froze mid-stride through the talk, then popped to his idle.**
   - Cause: a line pauses the tree, so the walk-to-idle blend froze.
   - Fix: every shot move now lets go of the hook and hands back to the exact idle his locomotion picks, over 0.2 s, waited out before the next step.
   - Checked at each move's end: on the idle, playing, not paused.
2. **Talitha: Gideon's exit fade was not whole.**
   - Causes: the plate pass set ALPHA outright, and the fade ran beside the wait, so the rest was freed in one frame.
   - Fix: `ALPHA *= m` in the plate shader (unchanged at transparency 0). `Talitha.fade_whole()` fades every part, every pass and his light after the wait, with a depth-only lining drawn after the floor's own layers.
3. **Tests:** 98/0 (96/2 once, the known Talitha flake, also on base). 0 SCRIPT ERROR, 0 ERROR:. Per group: Talitha 43, memory 19, Ruth 16, prologue 20 (base 16 + 4 new).
4. **Merge:** the whole branch merges cleanly onto next-build 1b80bde0. ffa2b28a is not in next-build; the base c6e0c0fc is. The 6 new commits do not cherry-pick alone: they build on the branch's earlier talitha.gd, prologue.gd and test changes, and take.gd is not in next-build at all.

## Follow-up 2 (2026-12-28): rebuilt branch, the two FAILs, Talitha's light, the strike re-stage

**Branch.** The unpushed commits were cherry-picked onto the pushed ffa2b28a without the diagnostic c42827e3
(story_prologue printed its ERROR count per stage). It fast-forwards from ffa2b28a. Old local head kept as
branch `gsm-old-0a607cc0`. New on top: 3677b6ab (take tool `--aura-diag`), 9e6d15c0 + 48aa861b (Talitha
light), 33789a07 (prologue test on the set's ground), b95f880c (strike yaw 24).

**"no ERROR line on the way (1)": caused by this branch's own new test, now fixed (not pre-existing).**
- The line: `ERROR: Parameter "material" is null` at `material_get_instance_shader_parameters`
  (servers/rendering/dummy/storage/material_storage.cpp:264). It is printed in the prologue's teardown, after the
  Merchant step. Headless (dummy renderer) only; the D3D12 prologue takes print no such line.
- Not on ffa2b28a: story_prologue alone 18/0 with 0 ERROR lines; all 4 groups 94/0 with 0 ERROR lines.
- On the branch: story_prologue alone 18 ok / 1 FAIL, 1 ERROR line. Variant runs (hold5.sh, var_err*.log):

  | variant | result |
  |---|---|
  | branch as is | 1 ERROR |
  | without the new mid-move check (60a12779) | 0 ERROR |
  | without `stop_once()` (63b60e75) | 1 ERROR, and the mid-move check FAILs (stop_once is needed) |
  | mid-move check + zeroed velocity before the teleport back | 1 ERROR |
  | mid-move check on the shot's own ground (`_build_props`) | 0 ERROR, 19/0 (run twice) |

- Cause: the mid-move check walked Ajvar at the memory stage (0, 0, 900) after Prologue.run had freed its set, so he
  walked over nothing. No new GeometryInstance3D came from the walk (checked).
- Fix (33789a07): the check builds the shot's ground first (`pro.scene = {}; pro._build_props()`), as the real
  cutscene does. The check itself is unchanged.

**"Ser Gideon waits part-way": pre-existing flake, not from this branch.**
- The check, `_place_gideon`'s placement and `_gideon_tick`'s "waiting" -> "met" rule (her within 7 m) are the same
  on c6e0c0fc and ffa2b28a. This branch only changed his light and his follow while "with".
- Her floor's layout differs from run to run (the seed string is fixed; the layout is not: handprint at
  (30.5, 91.8) in one run, (97.0, 34.5) in another).
- The test parks her at "a calm room further on". When that room lies within 7 m of Gideon's room, he meets her
  before the check.
- Caught with a state watch (gwatch.patch, var_gw_r11.log): `with p=(97.0, 0.0, 35.1) g=(100.0, 0.0, 42.0) d=7.5`,
  her at the calm-room checkpoint. That was 1 run in 12 on the branch.
- The other Talitha FAILs seen are pre-existing flakes in the same group, and ffa2b28a shows them too:
  - "what hunted her loses her" + "hidden, her heart slows fast";
  - "a blow that would kill: she faints instead";
  - "she faints and wakes in the niche";
  - "a held wall opens again".
- Counts, story_talitha only:
  - ffa2b28a: 2 of 4 runs fail (rep_btal_*.log);
  - branch: 1 of 4 (rep_tal_*) and 2 of 12 (var_gw_*);
  - all 4 groups under memory pressure (tests_final.log): 5 of these FAILs in one run.
- Per-group check counts match ffa2b28a, so no test stopped early:
  - Talitha 43 = 43;
  - memory rooms 19 = 19;
  - Ruth 16 = 16;
  - prologue 17 = 16 + the new mid-move check.

**Final tests (4 groups, 3 runs each, the same hour, rep_fin_*.log / rep_bfin_*.log):**

| Head | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| 48aa861b (pushed) | 94 ok / 1 FAIL ("she faints instead", the flake above) | 95/0 | 95/0 |
| ffa2b28a | 94/0 | 94/0 | 94/0 |

Every run: 0 SCRIPT ERROR and 0 "ERROR:" lines.

**Talitha's floor, Gideon's light on Forward+ (fixed).** The 12-26 re-takes still showed the problem
(`talitha_light_1226_disc_teeth.png`): a flat mustard disc with a hard rim and saw-tooth teeth.
- `--aura-diag` stepped the take through disc+light / no disc / no light / none (`talitha_aura_diag_disc_light.png`).
  The teeth and the plate come from the disc alone. The light alone gives a soft warm pool with no rim.
- 9e6d15c0: on Forward+ the disc draws nothing (`_aura.mesh = null`; the node stays, its `visible` still gates the burn).
  OpenGL is unchanged.
- The next re-take showed his own light, in his chest, lighting his cape from inside a flat yellow seen from behind
  (`talitha_cape_lit_by_own_light_before.png`).
- 48aa861b: his body goes on `GideonArcs.CHAR_LAYER` (the existing helper `keep_off`), and the light's cull mask is
  `GideonArcs.LIGHT_MASK`. The floor, Talitha, his sword and his shield stay lit. The world's lights still light him.
- After (`talitha_light_now_game_20s.png`, `talitha_light_now_close_29s.png`): no disc, no rim, and he does not glow.
  The warm light falls on the floor and wall round him.

**Prologue strike re-stage.** The take tool's `--take=strike` played 12 stagings. Each is
clip : Gideon's yaw toward the camera : spacing (m) : Ajvar's yaw : Ajvar's chop lead (s). Every frame from 0.6 s
before to 0.8 s after the hit counts the 16 blade samples drawn over Ajvar with nothing nearer covering them,
at the game IsoCamera (38 degrees, zoom 8).
Gate: at least 3 frames with at least 4 of 16 visible, and a body gap of at least 2 cm.

| # | staging | frames with >= 4/16 (of 42) | best | min body gap | gate |
|---|---|---|---|---|---|
| 0 | thrust:8:2.0:0:0 (12-26 staging) | 13 | 8 | 26.8 cm | pass |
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

- b95f880c sets the story's thrust to yaw 24 (data/story_systems.json); the spacing is unchanged.
- In the real prologue take the contact-frame gate (STRIKE line) reads:

  | | game | close |
  |---|---|---|
  | body gap | 10.0 cm | 10.0 cm |
  | blade samples over Ajvar, in front of him | 10/13 | 5/13 |
  | result | PASS | PASS |

- Checked by eye at full size (`strike_contact_game.png`, `_zoom`, `strike_contact_close.png`): his lunge drives
  the blade across Ajvar's waist, drawn in front of him. It reads as a hit, with no prop over a face.

**Takes (D3D12 Forward+, 1280x720, 30 fps, hidden desktop, own APPDATA; none suspended by memguard):**

| take | frames | end |
|---|---|---|
| after_prologue_game | 1787 | TAKE done prologue game 59.2 s |
| after_prologue_close | 1787 | TAKE done prologue close 59.2 s |
| after_talitha_game | 1696 | TAKE done talitha game 55.5 s |
| after_talitha_close | 1625 | TAKE done talitha close 53.1 s |

- All four takes: 0 script errors.
- after_talitha_game: this layout's "way grinds shut" twist kept her from the shop, so his stop is not in it.
- after_talitha_close holds his stop, his line and his fade.
- Two earlier Talitha attempts are not used:
  - takes_fail/: one layout left her on a lava island;
  - one take was suspended by memguard (invalid, killed).
- The lava-island take's log also has 3 lines of `ERROR: Lambda capture at index 0 was freed`, after
  "TalithaDemo: tour gideon". No other take shows them. Not pinned: they come from the take tool's tour or from
  the floor, in that layout only.

**Next-build:** `git merge-tree --write-tree` against ef955360 and against the current origin/next-build
(4d444db1) is clean.

## Audit: every in-engine place that shows Gideon (next-build df93ae41, rechecked on c6e0c0fc)

| # | Place | Where | Before (b1876) | After |
|---|---|---|---|---|
| 1 | Fight 1 (Door of the Sun) | scripts/story/gideon_door.gd:17-41 | Already the approved rig: Enemy "gideon" from data/test_mobs/gideon.json with gideon_tripo.glb, gideon_clips.glb (29 own clips), the approved sword and shield grips, plate steel and cape damping. Rig, clips, weapons and def are byte-identical to gideon-fight-int. | Unchanged. The int-only fight wiring (Field of Two Weeks arena, prayer walk, no loot roll) comes with the gideon-fight-nb merge. |
| 2 | Duel memory, its fight beat | scripts/story/memory_stage.gd `_duel` | Spawned the **Oathless Knight mob** ("knight": mb4 Tripo body or KayKit Knight, 1H_* clips), renamed "Ser Gideon Prise". | The real fight-1 Gideon (`MemoryStage.duel_foe`): approved body, clips, sword and shield, his fight-1 attacks, guard and Sickness. The story-only mechanics are off: prayer/Hand of Heaven, horns choice, Final Judgement, enrage abilities. The beat's design is kept: 999999 HP, he hits for 4% of max HP, and it ends at 30% HP or 25 s (fought and lost). |
| 3 | Talitha's floor, Ser Gideon (story_systems talitha.gideon_at / gideon_hint) | scripts/story/talitha.gd `_place_gideon`, `gideon_npc`, `_gideon_tick`, `_gideon_meets` | The approved glb, but with no plate steel (read pale lavender-white), no cape damping and no own-clip whitelist (stock KayKit clips could play). He followed at 3.6 m/s on his walk clip, which covers 1.07 m/s, and his exit squashed his scale to y 0.01. | Same body and grips through `GideonLook`, now with plate steel, cape damping and own clips only. Walk and run play at the rate that matches his speed. The meet walk is timed by his clip's ground speed. His exit fades (GeometryInstance3D.transparency) where he stands. |
| 4 | Prologue fallback shots | scripts/story/prologue.gd; data/story_systems.json prologue shot 3 | Gideon was the **KayKit Knight** (tinted) playing 1H_Melee_Attack_Slice_Diagonal. Ajvar was tweened across the floor on a stock or idle clip (glide). | Gideon on `GideonLook` (gideon_idle). His strike is `gideon_sweep`, the nearest approved single blow, with the beat's wait 0.6 -> 0.8 s so Ajvar's flinch lands on the sweep's hit (0.47 of 1.7 s). Ajvar walks and runs on his own AJ_Walk/AJ_Run (Player.own_clip, sheathed), and each move lasts as long as that clip takes to cover it at rate 1. The film hook (story-scenes) is untouched. Ruth and Talitha already wore their own bodies (MemoryStage.OWN), so they are unchanged. |

Not affected: the Hall, the journal and portraits (2D only), Infinite (Gideon is in no floor list), and WkFight
(approved gideon_hoh). The films (opening part b, mem_gideon_duel) belong to story-scenes and are untouched.

## Decisions (coordinator, standing in for AMSA tonight)
- **Story-size Gideon:** in the story NPC places (prologue, Talitha) he stands at his rig's own scale, 1.05:
  2.08 m to the head, 1.2x Ajvar's 1.73 m. That's the size b1876's Talitha Gideon already had. The fight's boss size
  (mobs scale 1.55 x 1.05 = 3.22 m) would tower over Talitha and Ajvar.
- **Duel memory size:** his real fight-1 size (3.22 m), behind a 0.3 s black memory fade out and 0.3 s fade in as he
  stands up for the fight. The duel film shows him at 2.08 m. His kit isn't rig-relative: attack ranges, radii and
  lunges are absolute metres in the shared ability defs, telegraphs are built from them, and only some effects
  scale with the body. One factor can't shrink it cleanly in the memory only. Stats are unchanged, and fight 1 stays
  at its approved size.
- **Prologue strike:** `gideon_sweep`. No fight-1 clip is a single quick slash. The sweep's one wide blow reads
  best as the killing stroke (gideon_oath is a 3-hit combo, gideon_thrust a lance).
- **No fitting approved clip:** a bow and a talking gesture. He talks in his idle.

## Foot-slide numbers (tools/character_fit/gideon_story/foot_probe.tscn, headless)
Ground speeds are what the planted foot covers per second at rate 1:
- **Gideon at fight size:** gideon_walk 1.663 m/s (stance 0.77 s of 1.2 s), gideon_run 6.713 m/s.
- **Gideon at story size** (÷1.55): walk 1.073 m/s, run 4.331 m/s.
- **Ajvar:** AJ_Walk 1.728 m/s (stance 0.35 s), AJ_Run 6.415 m/s, stock Walking_A 1.460 m/s.
- **KayKit Knight stand-in:** Walking_A 0.790 m/s.

The run figures come from short stances (2-3 frames at 60 fps), so they are less exact than the walk figures.
The filmed takes check them by eye.

Slide is the planted foot's drift per step, |body speed - clip ground speed x rate| x stance:

| Walk | Before | After |
|---|---|---|
| Talitha: Gideon follows at 3.6 m/s | his walk at rate 1: **194 cm** per step | gideon_run at rate 0.85 (4.331 x 0.85 = 3.68 m/s): ~0.4 cm |
| Talitha: he follows from far, 5.76 m/s | walk at rate 1: **360 cm** | run at rate 1.35 (5.85 m/s): ~0.5 cm |
| Talitha: he meets her, tween at 2.2 m/s | walk at rate 1: **86 cm** | timed by his walk (1.073 m/s, or run past 6 m) at rate 1: 0 |
| Prologue: Ajvar walks in (4.6 m in 2.2 s = 2.09 m/s) | stock Walking_A: 24 cm (idle where he lacks it: the whole 4.6 m glides) | AJ_Walk at rate 1, 2.66 s: 0 |
| Prologue: Ajvar leaves (2 m in 4 s = 0.5 m/s) | Walking_A: 37 cm backwards (a moonwalk) | AJ_Walk at rate 1, 1.16 s: 0 |
| Prologue: Ajvar runs at Gideon (4.2 m in 0.5 s) | Running_A at 8.4 m/s | AJ_Run at rate 1, 0.65 s: 0 |
| Duel memory: the knight mob chasing | its own mob walk | the fight's own chase (unchanged fight code) |

Rates are snapped to 0.05 steps (no re-blend every frame), which leaves at most ~2 cm per walk step.

## Tests (headless, next-build c6e0c0fc + branch)
Groups: story_prologue, story_talitha, story_memories, story_interludes. New checks in story_prologue:
- Gideon's story body is the fight-1 rig, own clips only, plate steel on;
- he holds his sword and shield;
- his idle and walk are his own, and no stock KayKit clip can play;
- Ajvar walks the prologue on AJ_Walk/AJ_Run;
- the duel memory is fought against the real Gideon, with the story mechanics off;
- both sizes are right (memory = fight size, story = 1.05).

Results (2026-12-26 ~02:05, gideon-story-model 3968b9d6): **94 ok, 0 FAIL, 0 script errors, 0 ERROR lines** (story: memory rooms, Talitha, the prologue cutscene, Ruth's scenes on earth). An earlier hold ran own_clips_only (172 ok, 0 FAIL) but hit its time cap before gideon_kit.

## Proof: D3D12 Forward+, 1280x720, 30 fps fixed (Godot 4.7.2 --write-movie, AMD RX 9070 XT)
Before = next-build c6e0c0fc, after = gideon-story-model. Tool: tools/character_fit/gideon_story/take.tscn
(`--no-warmup --take=prologue|memory|talitha --cam=game|close`). The same take file films both trees.
`game` is the game camera; `close` is zoom 4.5 on Gideon.

Each take runs to its own end (`TAKE done`). Each one's frame count matches its length, and its first frames are
the scene, not the loading screen:

| Take | Frames | Length | End | Script errors |
|---|---|---|---|---|
| before_prologue_game | 1769 | 59.0 s | TAKE done prologue game 58.6 s | 6 |
| after_prologue_game | 1776 | 59.2 s | TAKE done prologue game 58.8 s | 0 |
| before_prologue_close | 1769 | 59.0 s | TAKE done prologue close 58.6 s | 6 |
| after_prologue_close | 1776 | 59.2 s | TAKE done prologue close 58.8 s | 0 |
| before_memory_game | 756 | 25.2 s | TAKE done memory game 24.8 s | 8 |
| after_memory_game | 756 | 25.2 s | TAKE done memory game 24.8 s | 0 |
| before_memory_close | 756 | 25.2 s | TAKE done memory close 24.8 s | 2 |
| after_memory_close | 756 | 25.2 s | TAKE done memory close 24.8 s | 0 |
| before_talitha_game | 1107 | 36.9 s | TAKE done talitha game 35.8 s | 751 |
| after_talitha_game | 1243 | 41.4 s | TAKE done talitha game 40.4 s | 0 |
| before_talitha_close | 1107 | 36.9 s | TAKE done talitha close 35.8 s | 761 |
| after_talitha_close | 1223 | 40.8 s | TAKE done talitha close 39.7 s | 0 |

All "before" errors are in the c6e0c0fc tree itself, not in this branch:
- missing floor-piece and spike scenes (floor_pieces.gd:37, spike_trap.gd:31);
- SwingPose._process (swing_pose.gd:238) on Talitha's floor.

The after takes have none. Talitha's after takes run ~5 s longer because he now walks her to the merchant at his clip's pace.

Clips (mp4, H.264): `before_*.mp4` / `after_*.mp4` for each take above. Side-by-side stills (before left, after right), full size:
- `ba_prologue_field_36s.png`: Field of Two Weeks, close. The KayKit chibi knight is replaced by the approved plated Gideon with sword and shield.
- `ba_memory_game_17s.png`, `ba_memory_fight_18s.png`: the duel memory's fight beat.
  - Before: the Oathless Knight mob.
  - After: the real Gideon at fight size. At zoom 4.5 the close camera crops his helm, so judge his size on the game cam.
  - No 999999 bar shows.
- `ba_talitha_meet_8s.png`, `ba_talitha_game_20s.png`: Talitha's Gideon. The floor layout differs per take (the floor seed is random).
- `after_*_end.png`: last frames. The prologue ends on its fade to black.

Checked by eye at full size:
- **Gideon's walks:**
  - after_talitha_close 26.5-27.7 s (10 fps strip): the feet alternate with the ground under him. There is no gliding, though the cape covers most of the stride.
  - after_talitha_game 18-30 s: he follows her to the merchant, stops ("I will not walk where that one trades") and fades out where he stands.
- **Ajvar's prologue walk:** home shot, after_prologue_game 0-9 s. AJ_Walk plays at rate 1, timed by its own ground speed.
- **Glow / tint:** none from the material.
  - His steel takes on Circle 6's violet fill light. The pillar beside him shows the same violet rim (after_talitha_close 25 s), and the before takes show it on the same body.
  - In the prologue and memory he reads grey steel.
- **Props:** his sword stands upright behind the pauldron in his own fight idle, behind the helm, not through it. The shield sits on his arm.

Open, not part of this branch:
- **Purple disc:** both trees show an unlit purple disc in the duel memory's sky (the memory stage itself).
- **Wall clipping:** in Talitha's follow, his path can cut over a wall's corner. That is talitha.gd's existing follow motion; only his clips and rates changed.

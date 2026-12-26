# gideon-story-model: Gideon's approved fight-1 look everywhere the story shows him in-engine

AMSA, build 1876: "Gideon's model is an old trash model stand in, was never fixed or changed, same thing with all
animations they are so messed up." It came right after his note that Ajvar glides in the opening.

Branch `gideon-story-model`, based on next-build c6e0c0fc. Code lives in the DepthsOfHell repo.
Status: code pushed (gideon-story-model ffa2b28a; game code unchanged since 3968b9d6, the last commit only fixes the take tool), headless tests green, D3D12 before/after takes below.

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

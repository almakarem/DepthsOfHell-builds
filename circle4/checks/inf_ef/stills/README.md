# Infinite -ef stills (12-29): b864f765 at the game camera, OpenGL | D3D12

**What the game code is.** It is b864f765's. The tree was inf-cbp-ef 33d06ee1, which is b864f765 plus the NetProbe preload in one test file. data/render.json was used as it is, and nothing was tuned.

**How each take was made.** Each take was run twice:
- OpenGL: the project default, gl_compatibility.
- D3D12: `--rendering-method forward_plus --rendering-driver d3d12`.

Every log names its renderer. Both use `--resolution 1920x1080 --fixed-fps 60` and the game's own camera. All runs were windowed through hiddesk, under c4guard and glock, with their own APPDATA under E:.

**The files:**
- `*_sbs.jpg`: OpenGL left, D3D12 right, each at half size.
- `*_crop.png`: the same box at 1:1 from each full frame.
- `*_strip.jpg`: the frames at 1:1. OpenGL rows come first, then D3D12.

Each pair is the same command run twice. A live fight isn't frame-identical between runs, so poses and telegraphs differ.

**Two things are in no still:**
- **Blink:** this tree has no eye-blink for characters. "blink" appears only as the dash i-frame flash and the rift hero's hit flash. So a still can't show a blink.
- **Self-lit:** no light is parented to a character in these shots. Grave Call's allies are lit by an emission tint (below).

## Boards

### rift_c1_strip / rift_c3_strip: the rift skeleton on the slowest course
The course is tier easy, so the skeleton paces at 0.75 x 2.0 = 1.5 m/s. It is circle 1's skel_minion on floor 1, and circle 3's ossuary_swarm skeleton on floor 13. The strips run at 15 fps (every 4th frame at 60).
- It trots with `Running_A` at `GraveAlly.run_rate`. The run covers 3.61 m/s at rate 1 (x0.9 body scale gives about 3.2), so 1.5 m/s asks for about x0.46. That is clamped to x0.6, and the legs then cover about 1.95 m/s against 1.5. Expect the feet to slip backward about 25% of each stride.
- In the strip, the slip shows as a slight drift of the planted foot (c1, frames 13 and 14). At the game camera it reads as a brisk trot, not an obvious skate.
- c34's old `MobModels.pace` would have chosen the same run at the same x0.6 here. The walk only takes over below walk x 1.7, about 1.3 m/s. So dropping the slow walk changes nothing at this speed.
- **c1 (floor 1):** the skeleton turns at the end of its span and walks back across the broken-stone rubble prop on the platform. From frame 16 on, its feet are hidden in the block: it walks *through* the rubble. Is the rubble placed inside its patrol span?
- **c3:** a clean back-and-forth.
- **D3D12:** the whole rift is washed toward pink haze and the skeleton loses contrast. It still reads, but flatter than on OpenGL.

### ally: Grave Call's risen by the hero (3-1 look, floor 12)
- **Both renderers:** the two risen are flat, solid mint-green silhouettes with no shading. This is next-build's glowing grave-green tint, `tint(Color(0.7,0.95,0.85), Color(0.1,0.55,0.35), 0.7)`, which the -ef stack keeps by the rule "next-build's way wins". **It reads as self-lit**, which goes against the no-self-lit rule. c34's own version had no glow. This is for the owner to decide, and is not changed here.
- **D3D12 only:**
  - three large blown-out white glow blobs (the room's fire and lantern lights blooming) that OpenGL doesn't have;
  - the hero is nearly black against the floor;
  - the skeleton allies are the brightest thing in the shot.

### bones: the bones prop (next-build's lying skeleton, `DungeonBuilder.remains`), 3-1 look
- The harness puts the hero beside the nearest Remains, 1.6 m off.
- **OpenGL:** the skeleton lies clearly by the hero's feet, dust-tinted, in a natural pose.
- **D3D12:** the same skeleton is almost lost in the dark floor and only its outline reads. This is skeleton readability on D3D12, for the renderer work.

### ossuary + ossuary_strip: the Risen Ossuary's rise on 4-2 (floor 19)
- The harness opens the chest as the hero steps up. The strip is 36 frames at 30 fps from 0.25 s after that, and the sbs is the end frame.
- Gilded skeletons stand up from the heap, and the laid-out dead (Remains) lie gold around it. The rise works on both renderers.
- **Not a matched pair:** the event scenario takes no `--seed`, so OpenGL and D3D12 got different rooms (teal floor against gold).
- The chest's loot messages and "Level 22!" lines sit over the event at the default event zoom. They don't hide the rise, but they crowd it.
- **D3D12:** warmer and brighter than OpenGL here (gold floor). The skeletons read better than in the other D3D12 shots.

### deep_c1 / deep_c2: Infinite deep starts, circles 1 and 2 (1-1 look on floor 0, 2-1 look on floor 6)
- **OpenGL:** clear rooms. The skeletons and the hero read well.
- **D3D12:**
  - much darker overall;
  - the skeletons around the hero barely read;
  - the telegraph fills are bright, flat orange-red cones and rings, and are the brightest thing on screen (the exposure-2.5 issue d3d12_recheck flagged).
  - A story-mode D3D12 still of each floor is queued, to tell Infinite's light from the general D3D12 look.

### deep_c3 / deep_c4: Infinite deep starts, circles 3 and 4 (3-1 look on floor 12, 4-1 look on floor 18)
- **deep_c3 (The Sleet Fields):**
  - **OpenGL:** rain, wet stone, a lying skeleton prop and a risen skeleton by the hero. All read.
  - **D3D12:** the same three large white and yellow bloom blobs as on the ally board (one by the floor torch, one above the cauldron, one at the left wall). The hero and skeletons are dark. The blobs are being probed (see below).
- **deep_c4 (The Gilded Gate):**
  - Warm and readable on both renderers. D3D12 is darker away from the braziers.
  - The four gilded hounds around the hero read on both renderers. No self-lit bodies.

### lair_behemoth / lair_verrier / lair_olivier / lair_luvart: the four lairs at the game camera
`--lair=fight` only stages a fight for Luvart (`InfiniteMode._lair_scenario`). For Behemoth and Verrier it kills the boss and shows the lair after the fight: the altar, the drops and the way on. Olivier comes from `inf_olivier --stage=fight`, a live fight.
- **lair_behemoth** (kitchen):
  - **OpenGL:** the beaten Behemoth lies to the left, under the red altar beam and drops.
  - **D3D12:** the body is lost in the dark floor. The altar beam and the brazier read on both.
  - The brazier fire is a prop flame, not a light on a character.
- **lair_verrier** (court):
  - **OpenGL:** a bright pale court with the rune circle.
  - **D3D12:** much darker. The rune circle still reads, and the altar's red glow is the brightest thing in it.
- **lair_olivier** (Counting House):
  - On both renderers he and the hero fight mid-room, under his scales' chain telegraph.
  - On D3D12 the telegraph's gold lines blow out a little.
  - His halo is gold-shaded, not lit.
- **lair_luvart** (chapel, phase 1):
  - The rings-of-sound telegraph reads on both renderers.
  - On D3D12 the hero (left, by the font) is nearly invisible.
  - Luvart stands at the top edge of the frame, mid-cast.

### story_vs_deep_c1_dx / story_vs_deep_c2_dx: D3D12 story mode against Infinite on the same floors
- The story stills come from `--scenario=combat` on floor 0 (1-1) and floor 6 (2-1). That scenario stands in each floor's Guardian room, so it carries boss fight light and VFX. Infinite's deep starts stand in an ordinary room.
- Mean frame brightness, HUD excluded: story 1-1 37 against Infinite 28; story 2-1 35 against Infinite 28.
- Both are the same dark, purple D3D12 look.
- **By the code, Infinite lights these floors exactly as story mode does:**
  - Infinite calls `main._apply_env(main._circle_env(theme))` (infinite_mode.gd:302).
  - Story's ordinary floors call `_apply_env(_circle_env(index))` (main.gd:1051-1052).
  - Both use ENV_NORMAL for circle 1 and ENV_SECOND for circle 2.
  - Before this stack, Infinite always used ENV_NORMAL. For circle 1 that is the same env.
- **So the darkness is the general D3D12 look** (Forward+ exposure 2.5 and friends in data/render.json), for the renderer work. It isn't Infinite's own.

## Status at the pause (12-29 22:45): AMSA back at the PC, every take of ours stopped

### Game-repo branches, read back from origin
| branch | sha | what it is |
|---|---|---|
| inf-allytint-ef | e1fb1adc0fa76549a75598ebd3e993bb43822a95 | b864f765 plus one commit. Grave Call's risen get an albedo-only grave-green cast, `GraveAlly.ALLY_TINT` (0.5, 1.0, 0.7), shaded by the room with no emission (next-build's emissive tint is removed). infinite_bodies checks that the ally isn't emissive or unshaded and that it wears the cast. |
| inf-cbp-ef | 33d06ee197a9cb596eebdc3a9318477d31050792 | b864f765 plus a NetProbe preload in tests/coop_boss_phases_tests.gd. net_probe.gd has no class_name, so the file never parsed. |
| inf-riftrocks-ef | not pushed | Prepared but not committed: bonus_stage.gd `_build_solids` puts plain `floor_tile_large` on course tops and keeps the `_rng.randf()` roll. Its commit waits on the `--seed=7` rift_c1 retake that confirms the clip. |

### Runs: headless, own APPDATA under E:, c4guard and glock, BelowNormal
`SE` counts `^SCRIPT ERROR` lines.

| run | tree | ok/fail | SE | Lambda capture | end line |
|---|---|---|---|---|---|
| a_parse | e1fb1adc | 2/0 | 0 | 0 | ALL TESTS PASSED |
| a_infinite_bodies | e1fb1adc | 17/0 | 0 | 0 | ALL TESTS PASSED (includes the two new ally checks) |
| h_parse_cbp | 33d06ee1 | 2/0 | 0 | 0 | ALL TESTS PASSED |
| t_tcg1 (third_circle_guardians) | 33d06ee1 | 43/0 | 0 | 0 | ALL TESTS PASSED |
| t_tcg2 (third_circle_guardians) | 33d06ee1 | 43/0 | 0 | 1 | ALL TESTS PASSED |
| h_extras_gp1 / gp2 (fourth_circle_extras) | b864f765 | 24/0, 24/0 | 0 | 0 | ALL TESTS PASSED |
| h_extras_base | ef955360 | 23/1 | 0 | 0 | the same "scales tipped" FAIL: a crit-roll flake in base |

- third_circle_guardians' one Lambda-capture line shows in 1 of 3 runs on our stack, at a different spot each time. Base had 0. It is a timing flake.
- The Lambda-capture lines in fourth_circle_mobs, fourth_circle_hazards and fourth_circle_labels are at the same spots on plain ef955360, so they are base.

### Crops in this folder
- `*_crop.png`: 1:1 OpenGL | D3D12, for ally, bones, ossuary, deep_c1 to deep_c4, and the four lairs.
- `*_sbs.jpg`: the full frames, half size.
- `rift_c1_strip.jpg`, `rift_c3_strip.jpg`, `ossuary_strip.jpg`: the frame strips.
- `story_vs_deep_c1_dx.jpg`, `story_vs_deep_c2_dx.jpg`: D3D12 story mode against Infinite.

### Still pending, stopped at the pause; nothing held, no lock or ticket left
- unlocked_gems on e1fb1adc. It is headless and waits for memory.
- The ally+enemy crops on e1fb1adc, both renderers: 3-1 floor 12 `--ally`, and 1-1 floor 0 `--ally` with the floor's skeletons around the hero. Windowed, so they wait for word.
- The rift_c1 `--seed=7` retake on both renderers (windowed). After it: the inf-riftrocks-ef commit, a parse, the rift groups (rift_stage, rift_sections, rift_portal), a retake after the fix, and the push.
- coop_boss_phases on inf-cbp-ef (excl, the lowered gate), with host and guest logs grepped. It is headless; it waits for memory and AMSA's game.
- The 3-1 bloom probe is dropped (the graphics thread fixed the cause). The D3D12 darkness is intended.
- The rift platform skeletons don't glow: `PlatformMob.skeleton` sets no `tint()` or emission, so they needed no fix.

### Headless runs after the pause (12-29 / 12-30, coordinator OK; normal c4guard gates, nothing loosened)
| run | tree | ok/fail | ^SCRIPT ERROR | Lambda capture | end line |
|---|---|---|---|---|---|
| u_unlocked_gems | e1fb1adc (inf-allytint-ef) | 20/0 | 0 | 0 | ALL TESTS PASSED |
| h_coop_boss_phases (stepsH2, excl, 12-30 11:54) | 33d06ee1 (inf-cbp-ef) | 56/1 | host 0, guest p_bob 0 | 0 | FAILED: 1 |

- **coop_boss_phases now parses and runs.** It ran once, at 12-30 11:54-11:56, under co-op's lowered gate (peak commit 73%).
  - The host log and the guest's own log (net_tests/xdg_p_bob/.../logs/godot.log) both have 0 `^SCRIPT ERROR`, 0 `ERROR:` and 0 Lambda capture.
  - The guest's directory is xdg_p_bob, not xdg_c_*. So stepsH2's own guest grep found nothing, and the guest log was counted by hand.
- **The one FAIL:** "her shield broken: the threads glow (3 lit): Bob's luvart shows it within 1 s (never)".
  - After `Luvart.open_window(8.0)`, the host's own signature shows no lit threads either (`...|000` on both). So this is not a sync miss between host and guest: the test's step doesn't light the threads on the host.
  - This test came in with inf-luvart 412d6c19. It never parsed before 33d06ee1, so this is its first run anywhere, and ef955360 has no such file to compare against. Its expectation hasn't been checked against the code yet.

### inf-cbp2-ef: the coop_boss_phases FAIL fixed (12-30)
**inf-cbp2-ef = 7e5f38ddf9ada5875efe959bf3b14c130b41f93e**, on 33d06ee1 (pushed, read back).

**The cause** was a game-code bug from inf-luvart 412d6c19, not the test. A guest's `Luvart._coop_window` (scripts/enemies/luvart.gd) set the window and the ghost look, but never opened the threads. So `coop_visual`'s lit count stayed 0 on a guest, and a guest never saw the threads glow.

**The fix:** `_coop_window` now opens and closes the tethers the way the host's `open_window` and `close_window` do:
- on open: `t.open(rule("tether_cap", 0.03) * health.max_hp)`;
- on close: `t.close()`.

A thread severed for good stays gone: `_coop_settle` runs before the window, and `open()` returns early when `_gone`.

| run (headless, gates unchanged) | tree | ok/fail | ^SCRIPT ERROR | Lambda capture | end line |
|---|---|---|---|---|---|
| x_parse | 7e5f38dd | 2/0 | 0 | 0 | ALL TESTS PASSED |
| x_coop_boss_phases (excl, lowered gate) | 7e5f38dd | 57/0 | host 0, guest p_bob 0 | 0 | ALL TESTS PASSED |
| x_infinite_olivier | 7e5f38dd | 36/0 | 0 | 0 | ALL TESTS PASSED |
| x_infinite_luvart | 7e5f38dd | 57/0 | 0 | 0 | ALL TESTS PASSED |

**The guest's log** is at E:/doh_work/inf_nb/appdata/Godot/app_userdata/Depths of Hell/net_tests/xdg_p_bob/Godot/app_userdata/Depths of Hell/logs/godot.log. That is under the worker's own APPDATA, not the project folder.
- It holds only Godot's 73-byte header line. The guest copy's file log never gets past it before the copy quits.
- So the guest's 0 can't be fully relied on.
- The guest's crash trail (crash/trail.log) is clean and ends in "Quit".
- The test's own check ("Bob's log has no script errors") reads that same file.

Still pending: the windowed takes (ally+enemy crops, the rift_c1 `--seed=7` retake) and then inf-riftrocks-ef. The riftrocks change is saved as E:/doh_work/inf_nb_stills/riftrocks.patch.

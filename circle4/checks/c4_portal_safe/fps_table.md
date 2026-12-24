# Floor labels: frame-time proof (c4_portal_safe round 4 v3, 2026-12-24)

Same scene every run: seed 3, 4-6 after Olivier's fall (8 floor labels on screen), 1920x1080, through the hidden
desktop (hiddesk), each run its own Godot. Per run, 10 s of frames: the first 5 s with the camera still, the last 5 s
with it drifting in a 1.5 m circle. All runs of a batch share one c4 heavy-slot hold, configs interleaved A B C.

- A: stacking off, no plates (as before round 4)
- B: stacking on, no plates
- C: stacking + plates (shipped)

"label code" is WorldLabels' own time per frame: all of _process, its floor-label part (noting, laying out,
leader lines), and _draw. HUD/3D times are the renderer's own per-viewport timings. "commit" is the PC's
commit charge over the run; "other heavy processes" are Godot/Blender processes not ours seen during the run.

## Result

- Frame time is the same in A, B and C: 30.4 ms mean, about 31.2 ms p99, in both halves. Through hiddesk the
  frame rate holds at about 33 fps whatever is drawn, so the FPS counters on earlier stills (181, 92, 13)
  came from load and the moment of each shot, not from the labels.
- Stacking cost 0.06-0.09 ms a frame before the fix below, 0.02-0.03 ms after. Plates cost nothing measurable (HUD GPU time and draw calls
  within noise). Both are under the 0.3 ms bar.
- p20 found the labels laid out again on about 2 frames in 3 (198-227 lay-outs in about 328 frames). The cause
  was float dust in label sizes: placing a label every frame left its height wobbling, e.g. 19.00002 one frame
  and 19.00003 the next, and every wobble counted as a size change. Sizes are now compared to the half pixel
  (d594f2a4). In p26 there are 13 lay-outs in 10 s, all of them while the zoom eases home from the boss fight
  (24.26 to 24.00 in 0.02 steps), and none while drifting. The floor-label part fell from about 89 to 44-48 us a frame.

## After the fix (p26, one round, d594f2a4)

| run | config | frame mean / p99 ms (10 s) | still mean / p99 | drifting mean / p99 | label code us/frame (all / floor part / draw) | lay-outs | HUD gpu ms | 3D gpu ms | draw calls | commit | other heavy processes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| r1_A | A | 30.37 / 31.14 | 30.41 / 31.27 | 30.33 / 31.03 | 64.4 / 19.3 / 0.0 | 0 | 0.326 | 3.135 | 1527 | 73-78% | Godot_v4.7.2-stable_win64:DoH_work, Godot_v4.7.2-stable_win64_console:DoH_work |
| r1_B | B | 30.41 / 31.21 | 30.42 / 31.28 | 30.39 / 31.15 | 79.0 / 43.9 / 3.3 | 13 | 0.329 | 3.069 | 1528 | 73-78% | Godot_v4.7.2-stable_win64:DoH_work, Godot_v4.7.2-stable_win64_console:DoH_work |
| r1_C | C | 30.41 / 31.22 | 30.38 / 31.11 | 30.44 / 31.35 | 86.3 / 48.1 / 3.7 | 13 | 0.331 | 3.142 | 1544 | 71-78% | Godot_v4.7.2-stable_win64:, Godot_v4.7.2-stable_win64:DoH_work, Godot_v4.7.2-stable_win64_console:, Godot_v4.7.2-stable_win64_console:DoH_work |

| config | runs | frame mean ms (median of runs) | p99 ms (median) | label code us/frame (median: all / floor part / draw) | HUD gpu ms (median) | draw calls (median) |
|---|---|---|---|---|---|---|
| A: stacking off, no plates (as before round 4) | 1 | 30.37 | 31.14 | 64.4 / 19.3 / 0.0 | 0.326 | 1527 |
| B: stacking on, no plates | 1 | 30.41 | 31.21 | 79.0 / 43.9 / 3.3 | 0.329 | 1528 |
| C: stacking + plates (shipped) | 1 | 30.41 | 31.22 | 86.3 / 48.1 / 3.7 | 0.331 | 1544 |

| run | config | lay-outs in the 10 s | still half: lay-outs (why) | drifting half: lay-outs (why) |
|---|---|---|---|---|
| r1_A | A | 0 | 0 lay-outs (on/off screen 0, size 0, a thing moved 0, zoom/view 0) | 0 lay-outs (on/off screen 0, size 0, a thing moved 0, zoom/view 0) |
| r1_B | B | 13 | 13 lay-outs (on/off screen 0, size 0, a thing moved 0, zoom/view 13) | 0 lay-outs (on/off screen 0, size 0, a thing moved 0, zoom/view 0) |
| r1_C | C | 13 | 13 lay-outs (on/off screen 0, size 0, a thing moved 0, zoom/view 13) | 0 lay-outs (on/off screen 0, size 0, a thing moved 0, zoom/view 0) |

## Before the fix (p20, three rounds; lay-outs here include the size dust)

| run | config | frame mean / p99 ms (10 s) | still mean / p99 | drifting mean / p99 | label code us/frame (all / floor part / draw) | lay-outs | HUD gpu ms | 3D gpu ms | draw calls | commit | other heavy processes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| r1_A | A | 30.41 / 31.32 | 30.42 / 31.37 | 30.39 / 31.32 | 56.1 / 15.7 / 0.0 | 0 | 0.305 | 3.233 | 1523 | 68-74% | Godot_v4.7.2-stable_win64:--headless, Godot_v4.7.2-stable_win64_console:--headless |
| r1_B | B | 30.41 / 31.19 | 30.42 / 31.19 | 30.39 / 31.20 | 127.8 / 89.1 / 3.5 | 198 | 0.315 | 3.243 | 1529 | 68-74% | Godot_v4.7.2-stable_win64:--headless, Godot_v4.7.2-stable_win64_console:--headless |
| r1_C | C | 30.39 / 31.11 | 30.40 / 31.06 | 30.38 / 31.19 | 147.9 / 102.3 / 4.0 | 227 | 0.333 | 3.252 | 1541 | 69-75% | Godot_v4.7.2-stable_win64:--headless, Godot_v4.7.2-stable_win64_console:--headless |
| r2_A | A | 30.40 / 31.37 | 30.39 / 31.44 | 30.41 / 31.29 | 44.1 / 12.7 / 0.0 | 0 | 0.304 | 3.243 | 1535 | 70-75% | Godot_v4.7.2-stable_win64:--headless, Godot_v4.7.2-stable_win64_console:--headless |
| r2_B | B | 30.40 / 31.15 | 30.41 / 31.16 | 30.40 / 31.15 | 106.6 / 74.6 / 3.2 | 198 | 0.347 | 2.411 | 1533 | 69-77% | Godot_v4.7.2-stable_win64:DoH_work, Godot_v4.7.2-stable_win64_console:DoH_work |
| r2_C | C | 30.39 / 31.15 | 30.37 / 31.13 | 30.40 / 31.16 | 111.0 / 76.7 / 3.6 | 204 | 0.297 | 3.236 | 1532 | 71-77% | Godot_v4.7.2-stable_win64:DoH_work, Godot_v4.7.2-stable_win64_console:DoH_work |
| r3_A | A | 30.41 / 31.19 | 30.41 / 31.14 | 30.41 / 31.30 | 46.7 / 13.3 / 0.0 | 0 | 0.309 | 3.257 | 1533 | 67-74% | Godot_v4.7.2-stable_win64:--headless, Godot_v4.7.2-stable_win64_console:--headless |
| r3_B | B | 30.44 / 31.40 | 30.43 / 31.40 | 30.44 / 31.49 | 146.9 / 101.9 / 4.5 | 212 | 0.337 | 2.963 | 1528 | 69-77% | Godot_v4.7.2-stable_win64:, Godot_v4.7.2-stable_win64:--headless, Godot_v4.7.2-stable_win64_console:, Godot_v4.7.2-stable_win64_console:--headless |
| r3_C | C | 30.40 / 31.32 | 30.38 / 31.28 | 30.42 / 31.36 | 128.3 / 89.0 / 3.9 | 218 | 0.306 | 2.993 | 1540 | 70-77% | Godot_v4.7.2-stable_win64:, Godot_v4.7.2-stable_win64_console: |

| config | runs | frame mean ms (median of runs) | p99 ms (median) | label code us/frame (median: all / floor part / draw) | HUD gpu ms (median) | draw calls (median) |
|---|---|---|---|---|---|---|
| A: stacking off, no plates (as before round 4) | 3 | 30.41 | 31.32 | 46.7 / 13.3 / 0.0 | 0.305 | 1533 |
| B: stacking on, no plates | 3 | 30.41 | 31.19 | 127.8 / 89.1 / 3.5 | 0.337 | 1529 |
| C: stacking + plates (shipped) | 3 | 30.39 | 31.15 | 128.3 / 89.0 / 3.9 | 0.306 | 1540 |

Logs: round4/p20_fps_batch.txt, round4/p26_fps_round.txt (the FPSPROBE lines), round4/p21/p22_layout_causes.txt
(the two probes that found the cause).

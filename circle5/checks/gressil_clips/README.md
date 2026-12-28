# Gressil (Circle 5 boss, 5-6): his own clips, gate B

- Game branch: `c5-rig-gressil-clips`, commit `9b903597` (pushed).
- Body: `assets/characters/guardians/gressil/gressil_tripo.glb`. This is the c5 body from gate A round c5 (md5 `3e28e3b0`): the robe covers the shins and the shoulder raise cap is 110.
- Clips: `gressil_clips.glb`, build b6 (md5 `243c2b99`), imported at 60 fps.
- Builder: `tools/character_fit/gmoves_c5_gressil.py` (`gressil_own`).
- The parse check before the push was the take's import: rc 0, 0 errors.

## What's here

- `pages/`: Blender Workbench gate-B pages of b6, textured and double-sided as in game.
  - `sh/`: shoulders and armpits, front, back and game camera.
  - `hand/`: the hands on the grip.
  - `elb/`: elbows.
  - `lo/`: hips, knees and feet.
  - `wing/`: the wings.
  - `grid/`: the death every third frame (c45), plus `grid_death_c90_*`.
  - The extreme frames and the in-betweens are all included: roar f24-33/f88-106, phase f27/f72-78, rise f30-41.
- `game/`: the in-game take on Forward+ D3D12, with the robe and wing springs live (`tools/probe/spring_take.tscn`).
  - Four views: game camera facing (`game0`), game camera side-on (`game90`), `front0` and `back0`.
  - Each section is labelled on the frame: walk 2.04 m/s (rate 1); strafe 2.44 m/s (walk rate 1.19); chase run 5.42 m/s (run rate 0.999); fast turn back; tide from the run with the 90-degree attack snap; baptism.
  - `*.jpg`: one sheet per view with three frames per section. `*.segs`: the frame where each section starts.
  - `md5.txt`: the take used the c5 body and the b6 clips.
- `before_after/`: c4 body + b3 clips against c5 body + b6 clips, on the same frames. The frames are walk, run, roar, phase, rise, swing, tide, drown_hold, baptism and death.
- `judge/`: full-size crops for the coordinator (see below).
- `b6_check.json`, `b6_angles.json`, `b6_verdict.txt`: the numeric gate over every frame.

## Gate table, b6, every frame (verdict PASS: 0 of 20 clips failing; no joint cap exceeded)

| clip | frames | loop | raise l / r (deg) | aspergillum to head / torso (m) | foot slide l / r (cm) | body reversals | seam step (deg) |
|---|---|---|---|---|---|---|---|
| baptism | 111 |  | 11.1 / 97.1 | 0.419 / 0.077 | 0.00 / 0.00 | 0 |  |
| death | 199 |  | 90.7 / 90.7 | 0.518 / 0.191 | 0.14 / 0.05 | 0 |  |
| drown | 101 |  | 21.6 / 66.5 | 0.328 / 0.183 | 0.00 / 0.00 | 0 |  |
| drown_hold | 97 | yes | 20.6 / 68.8 | 0.315 / 0.429 | 0.00 / 0.00 | 0 | 4.6 |
| fouling | 145 |  | 44.2 / 60.4 | 0.439 / 0.064 | 0.00 / 0.00 | 0 | 0.4 |
| hit | 37 |  | 11.0 / 27.4 | 0.493 / 0.162 | 0.00 / 0.00 | 1 |  |
| idle | 193 | yes | 11.1 / 28.5 | 0.498 / 0.187 | 0.00 / 0.00 | 0 | 0.2 |
| phase | 97 |  | 45.0 / 29.5 | 0.455 / 0.112 | 0.00 / 0.00 | 0 |  |
| rise | 59 |  | 46.4 / 33.7 | 0.465 / 0.191 | 0.00 / 0.00 | 2 |  |
| roar | 133 |  | 58.6 / 27.3 | 0.485 / 0.189 | 0.00 / 0.00 | 1 |  |
| run | 61 | yes | 19.0 / 41.7 | 0.371 / 0.184 | 0.00 / 0.00 | 0 | 1.6 |
| rush | 91 |  | 47.9 / 30.5 | 0.501 / 0.201 | 0.00 / 0.00 | 0 |  |
| sink | 73 |  | 29.9 / 25.8 | 0.473 / 0.192 | 0.00 / 0.00 | 0 |  |
| spray | 97 |  | 37.6 / 95.5 | 0.504 / 0.128 | 0.00 / 0.00 | 0 |  |
| sprinkle | 104 |  | 35.1 / 30.0 | 0.434 / 0.072 | 0.00 / 0.00 | 0 |  |
| swing | 103 |  | 38.1 / 85.1 | 0.518 / 0.173 | 0.00 / 0.00 | 1 |  |
| tide | 110 |  | 62.5 / 50.7 | 0.224 / 0.088 | 0.00 / 0.00 | 2 |  |
| touch | 61 |  | 32.1 / 31.1 | 0.505 / 0.200 | 0.00 / 0.00 | 0 |  |
| walk | 35 | yes | 14.8 / 31.9 | 0.490 / 0.183 | 0.01 / 0.01 | 6 | 9.8 |
| wings | 110 |  | 40.2 / 42.7 | 0.432 / 0.198 | 0.00 / 0.00 | 0 |  |

The highest shoulder raise in any clip is 97.1 (baptism, right arm), which is under the limit of 110.

## What I looked at, full size

I looked at every clip's extreme frames on the sh, hand and lo pages, and at the whole death.
- I compared b4 and b5 animation data channel by channel. Only the clips I changed differ, so I reused the b4 pages for the untouched clips.
- From b5 to b6, only rise changed.
- In the game take I checked each section at game scale, plus full-resolution crops of the turn and the tide.

| clip | verdict |
|---|---|
| idle, walk, run, hit, swing, sprinkle, spray, rush, drown, wings, fouling, touch, sink | clean |
| death | clean. He lets go at f21-27, topples at f96-117, and lies still on the floor. |
| drown_hold | fixed in b5. At f0/f96 the ball was inside his head, from a wrist-roll restore in `helpers_drive`; `final_pass` now clears its write record. |
| baptism | fixed in b5. The right-arm raise is down from 110.4 to 97.1. |
| roar | fixed in b5. `shoulder_back.l` no longer goes over its cap. The in-between left arm now rises from the hanging hand. |
| tide | fixed in b5. The left fist stays on the shaft in the recovery (gap 0.3 cm), so the f87 snap is gone. |
| rise | fixed in b6. The ball no longer rolls over at f35-41; it goes through roar's gather grip. |
| phase | f72-78 fixed. At f26-30 the ball snaps down at the burst (0.63 m in one frame). This is for the coordinator to judge. |

In game, the robe springs lift the hem at the fast turn (the calves show) and it settles again. The wings open at the run and the turn. The tide snap and the baptism read well from the game camera.

## For the coordinator to judge (`judge/`)

- `phase_f26-31_ballsnap_sh.jpg` and `phase_f26-31_ballsnap_hand.jpg`: the ball snaps down at the phase burst, outside his body. I kept it because it reads as the burst. Phase is not a section of the in-game take, so these crops are Blender only.
- `run_lo_back_robe_flat_panels.jpg`: flat light panels on the back of the robe during the run. This is in the body texture and shading; the clips don't cause it.
- `walk_f12-17_lo_side_hem_triangle.jpg`: a small light triangle on the hem in the low side view only, at walk f12-17.

## Open, minor

- The walk loop seam has a 9.8-degree step at the head. It was the same in b4 and is inside the gate.
- c5_checked is not set; that waits on the coordinator's word.

## b8: the walk loop closed (coordinator follow-up, after gate B passed b6)

- Game commit `88ffc18b` on `c5-rig-gressil-clips` (pushed). Clips md5 `7220c19e401639c6e1cc6c13bf0f01bf`. Body unchanged.
- **The twitch.** The 9.8° seam step the gate reported was on **lowerarm.r** (the aspergillum forearm), not the head. The gate's "at: head" belongs to its max_joint field, which is 0. The head moves at most 0.37° a frame.
  - The walk's grip is solved on 17 keys. The forearm roll hopped between branches from key to key, so the hand rolled while its target barely moved.
  - b6 steps: lowerarm.r 9.8 at the seam and 14.3 at f16-17; hand.r 10.6 at f12-13 and 9.5 at f6-7.
- **The fix** (`walk_arm_loop` in `final_pass`, walk only): upperarm.r, lowerarm.r and hand.r are smoothed round the loop (gaussian, σ 3.2 frames, wrapping the seam), then the helpers are driven again. b7 used σ 2.5 and left 3.37/3.06, so b8 uses 3.2.
- **Numbers** (`b8_walk/walk_steps_b6_b8.txt`, max step per frame over the whole cycle, b6 → b8):

| channel | b6 | b8 |
|---|---|---|
| lowerarm.r | 14.31 | 2.59 |
| hand.r | 10.55 | 2.34 |
| elbow_h.r | 7.57 | 1.37 |
| upperarm.r | 2.85 | 1.02 |
| head | 0.37 | 0.37 |

  - Legs, measured as continuity: the largest seam step against the mean of its neighbouring frames' steps is 0.53° (upperleg.l). The gait is not slowed.
  - Body reversals 6 → 0. Gate PASS 20/20 (`b8_walk/b8_verdict.txt`, `b8_check.json`).
  - Torso clearance 0.183 → 0.198 m. Foot slide 0.01 cm.
- **Identity** (`b8_walk/animdiff_b6_b8.txt`): the 19 other clips are channel-identical to b6; only gressil_walk differs.
- **Strip** (`b8_walk/ba_gB_walk_p0*.jpg`): b6 against b8 at the game camera (shoulder, right hand, legs) at f1, f2, f4, f16, f17, f26, f28 and f30-34 (f34 = f0, the seam). The fist stays closed on the shaft, and b6's knuckle roll at f16-17 and f30-33 is gone.
- **Seam page** (`b8_walk/seam_b6_b8_game.jpg`): the walk across the loop seam in order, at the game camera (yaw 45, pitch 38): f28, f30, f31, f32, f33, f34 (= f0), then f1, f2, f4. b6 is on the left and b8 on the right, with the shoulder, the right hand and the legs per side. The rows are the same Blender renders as the strip pages, restacked in seam order; there was no extra render.
- **In game** (`b8_walk/game/`): the spring take of b8 on Forward+ D3D12, with the robe and wing springs live. Views: game camera facing (`game0.mp4`) and side-on (`game90.mp4`). Sections: walk 2.04 m/s (rate 1) for 4 s (about 7 loops across the seam), then strafe 2.44 m/s (walk rate 1.19). `*_walk_seam_sheet.jpg` shows every 3rd frame of f100-135 (about two loops). The aspergillum stays ball down in the fist with no snap at the seam.
  - The take's import was the parse check: rc 0, 0 errors.
  - SCRIPT ERROR lines: 0 in `simport_s8`, `spring_s8_game0` and `spring_s8_game90`. The s5 take logs and the parse logs behind 9b903597 were also 0.
  - `md5.txt` lists the c5 body `3e28e3b0` and the b8 clips `7220c19e`.

# Evelyn arm fix: combo R f50 cut (round 2), plus plant / wings / roar R (round 1)

Branch arm-fix-evelyn at a6c26dc706f540070f50958b2ffc370b1c2eebc1. Nothing is merged. This round re-authors the
combo's f50 cut. Round 1 removed the flip, but its cut sat level and pushed forward, so it did not read as a cut. Plant, wings
and roar are approved and have not changed since round 1. Leap R is left as is (see below).

- SOURCE = ec8a6c43 (origin/tripo-rigs).
- CURRENT = the round-1 fix (8fbf16e8).
- NEW = the branch now (combo R f42-59 changed; everything else as in CURRENT, byte for byte).

**Media.** Everything at the top level is an IN-GAME take (Godot 4.7.2, `tools/character_fit/evelyn_armfix/ev_take.tscn`):
- Evelyn as the game spawns her (Enemy.create: body, clips, sword, shield, JointLock), posed frame by frame.
- The game camera is ortho, pitch 38, az 0, at z8 pixel density (8 m over 1080 px).
- The close-up is the same direction, 1.3 m tall, at her right forearm. The side view is the game camera turned 45 deg toward
  her right arm.
- SOURCE and CURRENT play their own clips glb in the same scene.

`blender/` holds the Blender renders: the review sheets, the full-size joint crops and the round-1 sheets. `raw/` holds every
gate's output.

## Honest notes
1. **The across-the-front sweep is gone.** In SOURCE and CURRENT, f42-48 sweeps the blade down across her front out of the
   high guard and ends up-left. That sweep crossed her face in the front view (visor f45 -0.010) and left the hit as a pivot.
   NEW goes from the guard straight into a wind-up at her right. The cut is arm-only and the hit stays at f50, so the 8
   frames f42-49 can hold either the sweep or a wind-up, not both. The combo loses that beat.
2. **The cut's turns sit near the limits.** At f48-50 the upper arm, hand and blade line turn 40.5 / 40.8 / 40.7 deg per
   frame, against 45 in the f38-56 strike window. That is the price of the speed: the tip moves 0.84 / 0.94 / 0.85 m per
   frame.
3. **f49 is foreshortened at the game camera.** The blade points down toward the camera, so on screen it is 0.44 of its
   1.03 m. The cut reads as f48 level at her right, then f50 low at her left: 3 frames at 60 fps, with the tip moving
   0.73 / 0.90 / 0.80 m per frame on screen.
4. **The follow-through is small on screen.** After the hit the tip moves 0.14 m on screen at f51, then 0.02-0.07 per frame
   to f60. In 3D it still drops and pulls back, but along the camera's line of sight, because f60 (the start of the bash) is
   kept exact.
5. **At the hit the blade lies low across her skirt at z8.** It is in front, never through: sword->skirt_legs 0.040 m (f84,
   bash, unchanged), the body proxy 0.032 m (f60, the kept frame).

Fixed this round, after the in-game review of n19dx (the review is in `review_n19dx_ingame/`):
- The tip no longer dips at f42-44 before the wind-up. It used to drop about 0.43 m on screen and rise again, which read as
  a hitch.
- The elbow no longer rolls 28 / 31 / 38 deg per frame over f48-50. It now swivels at most 22.9 per frame, spread over
  f48-52.
- The kept frames are byte-identical to CURRENT.

## The new cut (combo R f42-59)
| f | what reads at z8 (in-game) |
|---|---|
| f23-41 | the round-1 high guard, unchanged |
| f42-46 | the wind-up: the fist goes out to her right and the blade stays up, rising to near vertical over her right shoulder (tip 1.38 m above the hips, z -0.11 = behind the shoulder line) |
| f47-48 | the blade comes over, level at her right at f48 |
| f49-50 | the fast diagonal down across her front to her low left: the f50 HIT |
| f51-59 | it eases into f60, exact from there (follow-through, bash, coil, lunge) |

- **The shoulder and chest drive it.** The chest already turns 44 deg to her left over f42-50 in the clip, the same in all
  three, and the arm cuts with it. Legs and everything else are untouched (trackdiff: only R-arm channels change).
- **How it was solved.** It is an arm-space path (`armopt.py`): per frame the shoulder-elbow-wrist itself, so the sword
  follows from a natural arm by construction. Every gate below is a hard term in that search. The recipe is in
  tools/character_fit/evelyn_armfix/README.md. The committed clip rebuilds byte for byte from it.

| combo R | SOURCE | CURRENT | NEW |
|---|---|---|---|
| fist (hand slot) path f42-60, world | 3.12 m (through the flip) | 1.28 m | **1.77 m** (0.85 m in f46-50) |
| tip speed f48 / f49 / f50 | 0.39 / 1.76 / 1.34 m/f (the flip) | 0.39 / 0.20 / 0.17 | **0.84 / 0.94 / 0.85** |
| elbow swivel per frame (flipscan pole), max f40-62 | 57 @f50 (the flip) | 13 | **22.9** @f50 (f47-53: 14 23 23 22 20 22 7) |
| blade roll, roll-and-back > 90 | yes | none | **none** (range -92..27) |
| grip line in the fist | 0 | 0 | **0.0** |

Hand turn per frame, f44-52 (world deg vs the chest / local vs the forearm; limits 45 / 30 in the strike window):
f44 13/4, f45 14/8, f46 13/9, f47 23/5, f48 40/13, f49 37/23, f50 41/27, f51 31/21, f52 13/19.

## Gates, SOURCE -> CURRENT -> NEW
| gate | SOURCE | CURRENT | NEW |
|---|---|---|---|
| arm_audit combo R | ELBOW[flip] 16f, CAP 49/44, WRIST 26f, SNAP 54 | PASS | **PASS** (flex 137, cap 52, inv 0, joint 23, total 83, wflex 37, wdev 22, snap 27 @f50) |
| arm_audit, all other rows | - | identical | identical |
| elbow (a), arm_b: abs(az)>90 at flex>60 or az jump >30 | 18/32 clip-arms failing | 14/32 (combo R ok) | **14/32, combo R ok** (the 14 are source-only, below) |
| elbow (b), arm_audit: CAP >120 at flex>30 | combo R 179 (44f inverted) | 52, 0 inverted | **52, 0 inverted** |
| elbow_gate | FAIL | PASS | **PASS** |
| s22 world turn (45/frame, 30 outside strike windows, spike) | combo R FAIL: hand 122, prop 102, forearm 94 at f49-50 | PASS | **PASS, 0/16 clips failing**; combo R upper 40.5 @f50, fore 33.8 @f42, hand 40.8 @f50, prop 40.7 @f50; 0 OVER / FAST / SPIKE |
| flipscan (changed clips, both arms) | combo R 3 flagged | 0 | **0** |
| wrist s19 (joint 30 / total 85 / flex 40 / dev 25) | combo 37/108/18/18 | <= 23/83/37/22 | **<= 23/83/37/22** |
| hand turn vs forearm (15 / 30 in strikes / 45) | combo 54, 2 frames > 45 | 27 | **27 @f50** (strike window) |
| VISOR sword (Blender, every frame) | fl 17f -0.177, front 3f -0.050 (f52), game2d 22f -0.151 | fl 13f -0.177, front 1f -0.010 (f45), game2d 20f -0.149 | **fl 13f -0.177 (f0-9, f118-120, source-only), front 0, game2d 19f -0.149 (f23-41, the round-1 guard, unchanged)** |
| sword hides face (front / game view) | - | 0 / 0 | **0 / 0** |
| CLEAR sword>head | 0.036 m | 0.333 m | **0.338 m** @f49 |
| prop_gate: sword through skirt/legs, torso, head, own forearm, shield | 0 | 0 | **0** |
| trackdiff | - | OK | **OK**: only R-arm channels in combo, plant, wings, roar; lengths equal |
| probe_cmp (Godot 4.7.2 in-game bones vs numpy FK) | - | PASS | **PASS** (combo 0.08 cm / 0.10 deg; rests identical, lengths equal) |

The game2d gap is the 2D silhouette at the game camera. The guard's blade sits over the helm's outline at f23-41. It is the
round-1 guard, which is approved and unchanged; the in-game takes f36-41 show it.

Source-only fails in arms this fix does not touch (unchanged):
- arm_b def (a), 14/32 clip-arms: leap R, and the L-arm (shield) INVs.
- leap R: CAP 11/0, WRIST 62f, def (a) INV 15f.
- The authored sword/shield visor crossings outside the edited frames.
- The wings shield>head 0.058 m.

**Leap R is left as is.** Its wind-up (f13-21) needs, for any arm holding the authored sword, either the shoulder 32-40 deg
back (cap 30) or raised 139-142 deg with deviation 26-27. That is a sword change, not an arm-only fix.

Thin margins (all inside the gates):
- the cut's turns, note 2;
- the wrist deviation, up to 21 of 25;
- the hand vs the forearm at the hit, 27 of 30.

Checked and not new:
- A dark notch on the elbow cop at f53-59 in the close-ups. CURRENT f55 and the kept f60 show it too, so it is the cop's own
  geometry at that flex.
- The inner-elbow gap at f44-47 is also in the guard at f40.

## Files
**In-game (Godot)**
- `combo_3way_game_{slow,half,speed}.gif`: SOURCE | CURRENT | NEW, combo f20-75, at the game camera. GIF rates are 10 fps
  (1/6 speed), 30 fps (1/2) and 50 fps (GIF's fastest).
- `combo_3way_game_{60fps,half,slow}.mp4`: the same at exactly 60 fps (game speed), 30 fps and 10 fps.
- `combo_3way_close_*`: the same in close-up.
- `combo_new_{game,close}_{half.gif,60fps.mp4,half.mp4}`: NEW alone, bigger.
- `combo_3way_z8_f036-040 .. f051-055.jpg`, `combo_3way_close_f0xx.jpg`: static 3-way sheets, f36-55.
- `combo_3way_strip.jpg`: f40, 42, 43, 44, 46, 47, 48, 49, 50, 51, 52, 54, 56, 60. Rows: game SOURCE / CURRENT / NEW, then
  close-up.
- `r1_<clip>_fNNN.jpg`: the round-1 frames (combo guard / bash / lunge, plant, wings, roar), SOURCE | NEW. Each has the game
  camera, 45 deg side and close-up.
- `joints/new_fNNN.jpg`: NEW f42-59 at full take resolution (close-up, side, game), the per-frame joint check.

**`blender/`**
- `combo_3way_z8_*`, `combo_3way_close_*`: the 3-way review sheets, f36-55.
- `combo_cut3_*`: GIFs and strip, f36-60 (game camera at 10 / 30 / 60 fps, close-up at 30 fps).
- `combo_cut_f0xx.jpg`: the full sheets.
- `joints_cur_new/`, `joints_src_new/`: the full-size joint crops (shoulder, armpit, elbow, hand), CURRENT | NEW f36-60 and
  SOURCE | NEW f42-56.
- `round1/`: the round-1 before/after sheets (plant, wings, roar, combo guard / bash / lunge).

The Blender renders, the Blender gates and every numpy gate are of the committed clip (n20cx) itself.

**`raw/`**
- every gate after (NEW) and before (SOURCE); `raw/current/` holds the round-1 results; `raw/round1/` the round-1 grip files.
- the cut per frame: `cut_per_frame.txt`, `cut_turns.txt`, `cut_screen.txt`, `cut_edge.txt`, `cut_roll.txt`,
  `cut_path_summary.txt`, `gripline.txt`, `elbow_step_grip.txt`.
- the visor and body proxies, trackdiff, and probe_cmp (in-game).

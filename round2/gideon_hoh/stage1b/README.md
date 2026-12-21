# Gideon, Hand of Heaven: stage 1b (arm swing + the helm rule)

AMSA (via the coordinator): "electricity is enough, He should swing his arm more in walk and running even more. He is a heavy paladin."
House rule added at the resume: a prop never crosses the face at ANY camera.

Changed: `gideon_hoh_idle`, `gideon_hoh_walk`, `gideon_hoh_run`. The other 18 clips are byte-equal to stage 1 (98d2eaa8),
and the hammer lightning is unchanged. Bone rests are unchanged: the in-game probe gives RESTS_DIFFER 0.

## Files
- `ingame/hoh_{idle,walk,run}_before_after.mp4`: in game at the game camera (38 deg, zoom 8, floor 12, seed 52), side
  by side. Left is stage 1 (98d2eaa8 clips), right is stage 1b. They are separate takes of the same scenario, so his
  path and facing differ.
- `ingame/stills/ba_*.png`: matching moments from those takes (4 per loop).
- `blender/helm4_{idle,walk,run}.png`: the 4-view check sheet per loop for 1b. Rows: fl = the front diagonal on his
  hammer side (the old close-up), fr = the other front diagonal, game = the game camera, front = facing. 6 moments each.
- `blender/stage1_helm4_{idle,walk,run}.png`: the same sheets for stage 1. In every fl frame the hammer head sits on
  the visor.

## What changed
- **Swing.** The arms counter-swing to the stride, with the right (hammer) arm forward on the left foot. The chest and
  spine turn against the hips, and the run swings wider than the walk.
- **Carry (the helm rule).** The haft now rests back toward his right shoulder, with the head up behind the line of
  his face.
  - In the stage-1 carry the haft stood upright at his right. From his front-right diagonal the head covered the helm in
    every frame of all three loops.
  - The haft leans in on the back swing and out on the front swing. The walk hammer's swing is centred 10 cm back.
  - Idle changes with the carry: it is still held up and ready, with the fist at shoulder height and the head above
    the helm.
- **Run.** The hammer-side swing is cut by 14% (key rsw 0.14 -> 0.12). This is the coordinator's option b: it is the
  only way to keep the run hammer >= 8 cm from the halo while the wrist stays <= 30 deg. The shield arm and torso swing
  are unchanged.

## Numbers (stage 1 -> 1b; swing.py, every 60 fps frame)
| | walk before | walk after | run before | run after |
|---|---|---|---|---|
| hammer (R) shoulder fore/aft range | 6.5 deg | 43.3 deg | 10.0 deg | 52.7 deg |
| shield (L) shoulder fore/aft range | 13.5 deg | 48.1 deg | 12.9 deg | 69.7 deg |
| R elbow flex range | 0.4 deg | 56.5 deg | 0.4 deg | 53.3 deg |
| L elbow flex range | 7.6 deg | 33.6 deg | 6.5 deg | 44.5 deg |
| R fist travel fore/aft | 8.7 cm | 50.4 cm | 11.2 cm | 62.2 cm |
| L fist travel fore/aft | 11.2 cm | 39.9 cm | 11.4 cm | 58.7 cm |
| chest yaw vs hips range | 6.4 deg | 18.1 deg | 7.4 deg | 29.0 deg |
| counter-swing corr (R fist vs L foot / L fist vs R foot) | -0.12 / -0.28 | 0.93 / 0.91 | 0.60 / 0.44 | 0.95 / 0.92 |

## Gates (1b)
- **Helm silhouette** (helm.py, every frame; hammer head vs the helm outline, < 0 = crosses):

  | view | stage 1 | 1b |
  |---|---|---|
  | front-diagonal, hammer side (fl) | -0.156 m, every frame of idle/walk/run | idle +0.098, walk +0.045, run +0.087 m |
  | other front diagonal (fr) | | clear (head never in front of the helm) |
  | game camera | | clear in idle/walk/run |
  | facing | | idle +0.231, walk +0.217, run +0.219 m |
  | facing game tilt | | >= 0.170 m |

- **Wrist** (right arm; roll <= 30, flex <= 40, dev <= 25): 0 bad frames. Roll max idle 22.7 / walk 29.9 / run 29.2. The
  grip was re-solved; the gate was not loosened.
- **Elbow:** elb3 0 bad frames; elbow_gate PASS (0 / 3 clips failing).
- **Prop clearance** (clear.py, every frame; rule >= 0.08 m):
  - hammer > halo: idle 0.154, walk 0.091, run 0.106 m;
  - hammer > head: >= 0.174 m;
  - shield > head: >= 0.315 m.
- **Haft vs cape, pauldron and torso** (capegap.py, least vertex distance, every frame):
  - cape: >= 0.413 m;
  - right pauldron: idle 0.196, walk 0.038, run 0.051 m;
  - torso (chest/spine): >= 0.123 m.
  - prop_gate: 0 faces crossing (hammer/shield vs torso, legs, head, other arm), face/hood hidden share 0 (front and
    game views), 0 frames under the floor.
- **Feet** (legs unchanged): walk 1.250 m/s, slide 0.38 cm/frame; run 3.400 m/s, slide 0.52 cm/frame. The loop rates
  come from data/mob_models.json ground {walk 1.25, run 3.4} through Enemy._loop_move, unchanged.
- **Godot probe:** RESTS_DIFFER 0; walk/run against numpy FK max 0.17 cm / 0.19 deg; PROBE_CMP PASS.
- **Clip events:** regenerated; idle/walk/run events are unchanged (breath 1; step_l/step_r 1 each).
- **--only=gideon:** 195 ok, ALL TESTS PASSED, on commit f6ebc6ca. The swing test reads walk.r 39.0 / run.r 55.3 deg.
  - The first run gave 194 ok with one FAIL: "Gideon Penitent Sweep" (form 1, not HoH) did not land (140 -> 140).
  - The re-run passed it (140 -> 112), so it is flaky and unrelated; HoH clips don't touch form 1.

## In-game checks
- **Idle reads held up and ready at the game camera.** The haft is near vertical, the fist at shoulder height and the
  head above the helm (ingame/stills/ba_idle*.png). In these takes he stands near the top of the screen, so the raised
  hammer reaches the boss bar.
- **The arcs ride the hammer head.** On the run back-swing they reach the halo top (ba_run4). They never trail into his
  back.

## Reviewer round 3 (independent, stills only)
- No blockers. The stage-1 fault (the hammer head on the visor in every front-diagonal frame) is gone, and no prop
  covers the visor in any view.
- Should-fix: on the run back-swing peak (helm4_run fr 0.23-0.46 s, game 0.34-0.46 s, ba_run3/4) the hammer head stacks
  on top of the helm crown and halo from behind. The visor stays clear and the halo gap is 0.106 m, but the head
  silhouette gets busy. Lowering or opening that peak cost the 30-degree wrist in every grid tried; left for AMSA's
  call.
- Should-fix: in ba_idle/ba_idle2 a long lightning bolt drops from the hammer to the floor. This is the existing
  electricity, unchanged by brief.
- Minor: haft to pauldron at the swing peaks. Measured 3.8 cm (walk) / 5.1 cm (run) at the closest vertices, with
  0 crossing faces.

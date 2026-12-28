# gideon-story-model, follow-up 4 (2026-12-28): Gideon's meet turn, and every instant turn eased

Branch `gideon-story-model` is at **8e740bf5** (fast-forward from 728bd85c, pushed). The takes are D3D12 Forward+, 1280x720, 30 fps fixed, on a hidden desktop.

## The flip
When the meet's first line opened, Talitha's floor set `_gideon.rotation.y` to face her in one frame. If she had walked up closer than 2.2 m, he first stepped back to a spot 2.2 m away, facing away from her, so that set was a ~180° flip. The before strips at 30 fps:
- `meet_turn_BEFORE_lx_5.5-6.3s_30fps.jpg` (flip at 5.83→5.87 s)
- `meet_turn_BEFORE_lp_6.1-6.9s_30fps.jpg` (flip at 6.50→6.53 s)

## The fix: `Prologue.turn_to(who, yaw, secs)`
- An eased turn (sine in-out) the shortest way round.
- A half turn takes `TURN_TIME` = 0.4 s; smaller turns are shorter, down to 0.2 s.
- At once in quick (test) runs.
- His idle plays while he turns: his clips have no turn-in-place, and at this speed the root turn reads fine.

### Every place that set Gideon's or Ajvar's facing at once during a visible beat
| where | was | now |
|---|---|---|
| `talitha.gd` `_gideon_meets()`, the meet | `_gideon.rotation.y = atan2(to her)` in one frame, then the line | `turn_to` her as he stops, awaited **before** the first line pauses the world (≤0.4 s) |
| `talitha.gd` `_gideon_meets()`, each leg of his walk to her | `rotation.y` set at once at every waypoint | `turn_to` the leg's way over min(0.4 s, the leg's time), turning as he walks |
| `talitha.gd` `_gideon_tick()`, walking with her | `look_at(her)` every frame (a snap if she darted round him) | turns toward her at most a half turn per 0.4 s |
| `prologue.gd` `_step()` move, Ajvar and every figure | `look_at` the way at once as the move starts | `turn_to` the way over min(0.4 s, the move's time), as he sets off |

### Left as they were (not instant, or not seen)
- `prologue.gd` `_face()` (a step's `face`/`yaw`): already a 0.18 s eased turn. It stays at 0.18 s because the shot 3 strike staging (Gideon's thrust after `face ajvar, yaw 24, wait 0.15`) is timed on it.
- `prologue.gd` `p.rotation.y = ajvar_rot` at a shot's start (the screen is dark), and `p.rotation = 0` after the last shot (faded out).
- Set pieces placed with a rotation (walls, props, the Hell-hand), and figures as they are placed at a shot's start.

## Proof
- `meet_turn_AFTER_t1_8.5-9.5s_30fps.jpg` and `meet_turn_AFTER_t2_8.3-9.3s_30fps.jpg`: two new close takes, `after_talitha_close_t1.mp4` and `_t2.mp4`.
  - Talitha's floors are random, so these are new layouts with the same take script as lx and lp.
  - Both times he steps back from her, stops, and turns to her over 8.77→9.10 s (~0.33 s). Every frame is between the two facings; then the line opens.
- The prologue close take on 8e740bf5 still passes the strike gate with the same numbers: gap 0.100 m, blade in front 5/13, PASS/PASS.

## Tests: 4 story groups x3 on 8e740bf5, headless
| run | ok/FAIL | SCRIPT ERROR | ERROR: | Talitha | memory | Ruth | prologue |
|---|---|---|---|---|---|---|---|
| 728bd85c (x3) | 98/0, 96/2*, 98/0 | 0 | 0 | 43 | 19 | 16 | 20 |
| **8e740bf5 (x3)** | 99/0, 99/0, 97/2* | 0 | 0 | 43 | 19 | 16 | 21 |

- Prologue +1 is the new check: a quarter turn and a half turn ease the shortest way round, with no flip.
- \* Pre-existing Talitha flakes. On 8e740bf5: "a blow that would kill: she faints instead" (it also fails on base ffa2b28a, rep_btal_2) and "a held wall opens again" (a twist-wall timer; it also failed on the branch in follow-up 2, tests_final.log). Neither touches Gideon's facing.
- Every group's count is the same in every run, so no test stopped early.

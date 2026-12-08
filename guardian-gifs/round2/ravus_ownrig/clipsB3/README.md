# Ravus gate B round 3: a high guard that reads from the game camera (bake k7, code e1741b2)

Round 2 (k6) did not pass. Facing the game camera, which looks 38 degrees down, the blade still read short and down across his right hip. Same rig (b11), same sabreur's grip; this is a clips fix.

## The cause
- Round 2 held the blade 40-47 degrees above level, pointing at the foe. Facing the camera, the foe direction is the lens, so the blade foreshortens: its on-screen rise goes with sin(elevation - 38). At 45 degrees that is almost nothing.
- The fist sat low, in front of his right hip, so the short projected blade lay over his coat.
- Measured in screen space (proof/silhouette_k6_before.txt, facing view): the blade was 0% outside his body outline in idle, walk and run, with the tip outside in 0 of the sampled frames. The tip rose only 8-22 px above the hand in idle (-11 to 7 px in run, so it dipped below).

## The fix (tools/character_fit/gmoves_c1.py, ravus_own: GA and the dash and hit garde calls)
A high guard:
- upper arm 30 degrees forward and 42 out;
- elbow 95;
- wrist straight.

The fist lands at navel/lower-chest height, about 0.65 m above the hips bone (0.50 before), and is carried out to his right.

The blade is 65-70 degrees above level. Its point is still toward the foe, angled 26-30 degrees off his centre line to his right, so it rises above the hand and clear of his outline.

| Clip | Upper arm | Elbow | Blade elevation | Off centre line |
|---|---|---|---|---|
| dash | 38 fwd | 88 | 55 | 20 to his right |
| hit | 20 fwd, 44 out | 100 | 68 | 25 to his right |

Walk and run sway around the same guard. The grip, the caps, the clip rules (elbow ≤130, raise ≤140) and the relaxed left arm are unchanged. Every attack starts and ends on the guard. data/guardian_events/ravus.json is rebuilt from the new clips.

## Screen-space check (proof/silhouette_k7.txt; proof/sil.py)
Method:
- Render a body-only alpha mask (props hidden) per frame and view.
- Sample the blade at 21 points from 25% to 100% of the hand-to-tip line and project them.

Every sampled frame of idle (19), walk (17), run (11), hit (14) and dash (7), plus the first and last frame of roar and every attack:

| view | blade outside outline | tip outside outline | tip above hand |
|---|---|---|---|
| facing camera (game pitch, him facing it) | idle 0.67-0.76, walk 0.71-0.81, run 0.76-0.81, hit 0.67-0.90, dash 0.14-0.43 | **all frames, every clip** | idle 57-66 px, walk 47-58, run 39-54, hit 58-72 (k6 idle: 8-22) |
| game 45 (front-left) | 1.00 | all frames | 51-87 px |
| side | 1.00 | all frames | 94-114 px |
| game, front-right | 0.00-0.38 | partial (idle 0/19) | 36-68 px |

From the front-right the blade crosses in front of his chest. It still points up: the tip is 36-68 px above the hand at a screen angle of 60-86 degrees. That is an accepted minor; see facing/*.jpg, column 5.

## Blade angle (proof/blade_table_k6_to_r3.md and proof/blade_table_k2_to_r3.md, every 60 fps frame)
| clip | blade above level, k6 -> round 3 (deg) | tip above hand (m) | elbow | fist above hips (m) |
|---|---|---|---|---|
| idle | 40-47 -> **65-70** | 0.84-0.87 | 102-104 | 0.64-0.67 |
| walk | 35-42 -> **59-65** | 0.79-0.84 | 100-103 | 0.62-0.66 |
| run | 31-40 -> **55-63** | 0.75-0.82 | 101-104 | 0.60-0.68 |
| dash | 26-29 -> **52-55** | 0.73-0.76 | 93-95 | 0.55-0.58 |
| hit | 42-54 -> **66-73** | 0.84-0.88 | 102-103 | 0.63-0.70 |
| roar | 17-60 -> 16-68 | 0.25-0.86 | 33-105 | 0.36-0.88 |

0 frames below level or trailing in the rest clips. Run dips to 55 degrees at the bottom of its stride, and the hit recoil peaks at 73.

## Gates
- **Bake k7:** CAPWARN 0. Prop gate: 0 crossings in all 15 clips. FLOOR_TOTAL 0. Details in proof/bake_k7_gates.txt.
- **Arm audit:**
  - 58 jerk flags in total (59 in k6), all inside attacks; none in idle, walk, dash or hit, and 2 in run;
  - loop seams 0.0;
  - max right elbow 114, max raise 94.
  - Details in proof/arm_motion_audit_k7.txt.
- **Godot tests:** the same 11 groups (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, guardian_clips, clip_events, guardian_death_props, second_circle_guardians, second_circle_movesets, vfx_ravus). ALL TESTS PASSED, 0 FAIL, 0 SCRIPT ERROR. The `rv_bone_handslot.l` metadata errors come from the paused effects package (ravus_fx.gd). The lambda-capture errors were already in round 2's log. Details in proof/godot_tests.txt.

## Files
- **facing/facing_<clip>.jpg**, one sheet per clip; rows are frames (start, end, key poses). Columns:
  1. facing camera, k2 (round 1);
  2. facing camera, k6 (round 2);
  3. facing camera, **round 3**;
  4. round 3, game 45 (front-left);
  5. round 3, game (front-right);
  6. round 3, side.
- **ingame/ingame_facing.jpg**, in-game stills of him facing the camera, floor 7:
  - idle at zoom 6: k2, k6 and round 3;
  - round 3 idle at zoom 8;
  - walk and run at zoom 6, run at zoom 8, hit at zoom 6.
  - The full frames are ingame/s3_*.jpg.
- **views_45_side.jpg**, round 3 rest clips in the game 45, front-right and side views.
- **proof/**: the blade tables, per-frame blade JSON, the silhouette JSON and text (k6 before, k7 after), sil.py, sheet3.py, the bake gates, the arm audit and the test summary.

# The Fury (G5-5), gate A: WIP (held for the render window)

**Status: NOT READY.** The gate A2 pack (build b10) went to one independent Opus reviewer, which returned **FAIL** with four must-fix flags. Two are fixed in the rig (build b11 on branch `c5-rig-fury`, commit de98e340), but not yet re-rendered: AMSA is at the PC, so no rendering is allowed. One is a props item and one is a clip rule. The full gate pack (every deforming bone's sheet, caps, props pages, audit) will be pushed here after the re-gate.

**No wings.** G5-5 has none, either in the design or in the mesh.

## The review's flags, checked by me at full size
1. **Right shoulder: a pale spike in forward raises (side view, medium upper-body shot).** Real. The right shoulder hole's rim went from chest 0.8 to upper arm 0.86 within 6 mm, and those faces stretched x11-14 at fwd 90. The left shoulder was clean.
   **Fixed in the rig:** a new pass, `seam_fade()`, runs after `despike()`. Round both shoulders, every short edge with a weight step over 0.3 becomes a ramp a few cm wide (3 distance-weighted passes, kernel 2.5 cm).
   Offline on the same weights (numpy skinning; the module code was dry-run against it and matches to 1e-4):

   | Pose | Max stretch | Big stretched faces |
   |---|---|---|
   | Right fwd 90 | x13.9 -> x6.5 | 46 -> 14 |
   | Left fwd 90 | | 33 -> 3 |
   | Right out 90 | | 48 -> 14 |

   The shipped b11 glb, measured the same way, gives exactly these numbers. It also gives right fwd 140 x18.4 -> x8.6 (88 -> 45 faces), left fwd 140 x22.5 -> x7.8 (42 -> 16) and left out 90 x14.4 -> x8.2 (33 -> 8). `review_flag1_spike_b10_side_zoom.jpg` is the flag in the b10 gate sheet (`42_upperarm_r`, side row: rest on the left, fwd 90 on the right). `seam_before_after_offline.jpg` and `seam_zoom_offline.jpg` show it (an offline numpy render, right side, before and after). Panels: right fwd 90 before, after; right fwd 140 before, after. The red marks are faces stretched over x4.
2. **The fist did not wrap the haft (side view).** Real: the fingers draped down the haft's near side. The cause: the palm and finger pads held the haft 4.5 cm off the knuckles, and every joint past about 45 drove a phalanx into it.
   **Fixed in the rig:** the pads may sink up to 6 mm into the haft, which hides them (`FIST_PAD_SINK`). Offline, the fingers wrap 130-185 deg (they were 100-135), the tips come round under the haft, and the thumb closes from the other side. `fist_offline_pads6.jpg` shows the finger skin along and across the haft. The circle is the haft; the colours are index, middle, ring, pinky and thumb.
   Solved in Blender on her skin (fit_fist, build log): index 50/38/36 (146 deg), middle 58/46/42 (178), ring 54/40/36 (184), pinky 42/40/38 (132), thumb 29/73/39. No skin is more than 2 mm past the pads' allowance inside any of the 4 props. These are written to `data/grips.json` and the glb's `grip_angles`. The real props' slot positions move with the new hollow: torch [0.0112, 0, 0.0053], sickle [0.0036, 0, 0.0065], whip [0.011, 0, 0.0065]; the placeholder is at [0.011, 0, 0.0065].
3. **The weapons do not read at the game camera at yaw 0/±20.** The torch's cage is black iron with VFX fire; the sickle's blade is dark and edge-on; the whip's lash hangs straight in Blender. This is the props' look, not the rig. **It goes to the props owner** and to the Godot PBR take at gate B.
4. **The sickle's hook reaches into the snake hair at up 140 (at the cap, 16 cm off the skull).** **Clip rule:** the sickle sister's right arm stays at a raise of 120 or less. The torch's overhead is allowed only as a deliberate swing, checked per frame. The three sisters share one body, so this is a per-weapon rule, not a cap.

## Minors, accepted, to be listed in the final README
- Left elbow-140 sleeve rags (close-up only).
- Kilt panels swing as stiff boards at swing 30/50 (clean in walk and run).
- Hip back 25 panel overlap in the back view (clean at the game camera).
- The past-cap squat.
- The props' wrist pages were copies of the plain wrist page: gate_a draws no prop on that page, so they are left out.

## What the render window must run
`cd /e/doh_work/c5/c5fury && source env2.sh && bjs2 j9r $W/jobs/j9r.sh > logs/j9r.out 2>&1` (about 12 min of Blender, rank 3). Then I look at the frames at full size, the reviewer re-checks the fixed flags, and the final pack is pushed here.

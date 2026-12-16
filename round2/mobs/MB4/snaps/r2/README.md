# MB4 snaps r2: Bash shield kept upright while it turns

DoH branch `tripo-mobs-mb4-snaps`, commit 1f9db1fb (on top of f9dffcd1).

## Problem
With f9dffcd1, the eased arm swung the shield's face toward the camera through Bash f9-16 (up to 55 deg of yaw and 19 deg of tip). At the game camera it looked like a tray.

## Fix (Bash only)
- The slam and recovery keys are held as solved (f0, 22, 29, 43, 60).
- The shield face is drawn 0.6 of the way back, on the wrist and hand, to where the free solve pointed it on each frame. Only its spin about the face is eased.
- The charge-set key (f12) can't be held as well: from the guard to it, the hand turns about 250 deg in the world, which is at least 21 deg/frame with both ends held.
- At full strength (1.0) the face matched exactly, but the wrist went 4 deg past its cap at f6-9.

## Gates
- Bash: 0 snaps over 15 deg/frame, 0 flips, 0 past cap, wrist max 35.7.
- All 7 knight clips: 0 snaps, 0 flips.
- prop_gate on Bash: 0 crossings, 0 frames under the floor.
- face_occlusion knight: PASS.
- Slash, Idle, Walk, Run, Hit and Death are bit-identical to f9dffcd1.
- Godot: import OK, ALL TESTS PASSED, 0 "couldn't resolve track".
- Probe game vs Blender: Bash 1.27 cm, Slash 0.17 cm.

## Images
- `bash_game_f4-17_shipped_r1_r2.jpg`: game camera, f4-17. Left to right: shipped, f9dffcd1 (tray), this round.
- `z8_bash_010_015_020.jpg`: z8, crops at 2x, Bash held at frac 0.10 / 0.15 / 0.20 (f6 / f9 / f12), turns 0 / 45 / 90 / 135.
- `z8_bash_*.png`: full frames.

# MB4 snaps round (knight Bash and Slash)

DoH branch `tripo-mobs-mb4-snaps`, commit f9dffcd1, based on origin/tripo-mobs (which includes b88a1c6c).

## Hand snaps (gate_b_mob: world hand turn >15 deg/frame) and roll flips (>25 deg/frame)

| clip  | before                          | after            |
|-------|---------------------------------|------------------|
| Bash  | 16 snaps (max 41 deg/f), 2 flips | 0 snaps, 0 flips |
| Slash | 8 snaps (max 40 deg/f), 0 flips  | 0 snaps, 0 flips |

All 7 knight clips after: 0 snaps, 0 flips, 0 past cap, 0 wrist>40.

## Cause and fix
- Bash: the guard holds the round shield at spin -80. The charge and slam need +45 to reach where they hold it,
  so the shield forearm turned 125 deg in a few frames. Holding one spin was tried, but the slam pose is out of his
  caps at any spin near -80, so the pose would have had to change.
- Slash: the sword arm jumped 40 deg in one frame at f34.
- Fix (gideon_own wrist19, MB4_ARMSNAP, default bash,slash): the arm chain keys are eased toward their neighbours
  around every frame whose world hand turns >12 deg, and the helpers are driven again. Key poses and timing are kept;
  only the in-betweens move (see the before/after sheets: left = shipped, right = new).

## Other checks
- Idle/Walk/Run/Hit/Death are bit-identical (0.00 deg). Only Bash and Slash are replaced in mb4_clips.glb. The soldier is untouched.
- prop_gate on Bash and Slash: 0 face crossings, 0 frames under the floor.
- face_occlusion knight: PASS.
- Godot (one hold, every call under timeout): import OK, tests ALL TESTS PASSED, 0 "couldn't resolve track".
- Probe game vs Blender: Bash 0.32 cm, Slash 0.17 cm.

## Images
- `z8_bash_slash_3fracs.jpg`: z8, crops at 2x, held at frac 0.15 / 0.35 / 0.55. Left to right: Bash 0 deg, Bash 45 deg, Slash 0 deg, Slash 45 deg.
- `z8_hold_*.png`: full frames. `z8_idle*.png`: idle reference.
- `bash_before_after.jpg`, `slash_before_after.jpg`: close-ups (front, front-right, game camera).

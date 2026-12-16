# X8 Mired Soul: Godot bone probe re-run on the round-2 clips (2026-12-16)

The round-2 clips (sink check, tripo-mobs b969a3dd; x8_clips.glb md5 3051fdd0, same file as the X8 worker's r9 build)
had not been probed in Godot. This re-run uses the X8 probe's method (tools/character_fit/probe_x8.gd: the game's
MobModels.own_clips strip inlined on the x8_tripo.glb skeleton) but samples EVERY 60 fps frame and EVERY bone (45),
not 11 bones at 6 fractions. Each frame is posed twice: "game" (scale tracks and position tracks other than
hips/root removed, as own_clips does) and "full" (every track kept). The Blender side evaluates the same bones at
the same frames in the authored blend (r9/x8_clips.blend, scene 60 fps). Skeleton space, rig units (the X8 rig is
in metres; the game draws it at x1.15).

Run: godot 4.7.2 --headless --script x8_allframes.gd (one glock hold, after a clean --import: 0 SCRIPT ERROR /
Parse Error), then blender -P x8_check.py -- x8_clips.blend x8_godot.json probe_vs_blender.json.

## Result: worst bone miss per clip (all frames, all bones)

| clip | length Godot / Blender | worst miss (game) | bone, frame | without the strip |
|---|---|---|---|---|
| Idle  | 3.000 / 3.000 s | 0.26 cm | handslot.r, f23 | 0.26 |
| Drift | 1.600 / 1.600 s | 0.23 cm | handslot.r, f74 | 0.23 |
| Grasp | 2.000 / 2.000 s | 0.31 cm | sludge_br_3, f31 | 0.31 |
| Claw  | 1.200 / 1.200 s | 0.15 cm | sludge_f_3, f54 | 0.15 |
| Hit   | 0.600 / 0.600 s | 0.39 cm | sludge_bl_3, f8 | 0.39 |
| Death | 2.800 / 2.800 s | 0.80 cm | sludge_f_2, f69 | 0.80 |
| Rise  | 1.600 / 1.600 s | 0.55 cm | handslot.r, f27 | 0.55 |

- Nothing over 1 cm (worst 0.80 cm x1.15 = 0.9 cm in game, Death f69, the front sludge chain as the column
  gathers in for the sink). Clip lengths match exactly (60 fps import, max 175 keys on a 3.0 s track).
- The own_clips strip removes nothing from these clips (0 scale tracks, 0 non-hips/root position tracks), so
  "game" and "full" are identical: every miss is import resampling/interpolation, not a dropped track.
- Rest check: body vs clips skeleton rests differ by at most 0.056 deg, 0 cm.

Files: probe_summary.txt (per clip, top 3 bones), probe_vs_blender.json (per clip, top 6 bones with frames, the
stripped-track list), x8_allframes.gd / x8_check.py (the scripts; not committed to the game).

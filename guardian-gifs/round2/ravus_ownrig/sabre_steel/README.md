# Ravus: the sabre's steel (Fable finding: the blade does not read from the front-right in walk)

Option used: **(c) only**, a material change on ravus_sabre. Option (b) (carrying the guard further out in
gmoves_c1.py) was **not** needed: the clips, the clips glb and the rig are unchanged.

Where: `data/mob_models.json`, ravus -> held ravus_sabre: `"metallic": 0.62` (was 0.5), `"roughness": 0.24` (was the
texture's own, ~0.26 on average, now a flat value), and a new `"albedo": 1.7` (the steel's colour x 1.7 over its dark
texture). It is applied in Godot by `MobModels._tune_metal` (scripts/world/mob_models.gd, which now also reads
"albedo") on a duplicate of the sabre's material when he takes it in hand, so it survives any re-import of the glb.
No emission, no glow.

In-game stills, floor 7, zoom 8, guardian_look (him turned with a temporary `--model_yaw` flag in scripts/main.gd,
under godot.lock, reverted before the lock was released; never committed). Yaw 45 = front-right, 0 = facing,
-45 = front-left; clips ravus_idle / ravus_walk / ravus_run at 30 %.
- `front_right_before_after.jpg`: front-right, idle / walk / run; top before, bottom after.
- `three_views_before_after.jpg`: the same for all three views.
- `front_right_<clip>_before.jpg` / `_after.jpg`: the full frames.

Measured (front-right walk, luminance median / p90 of the pixels):

| | blade | coat beside it | his left hand |
|---|---|---|---|
| before | 25 / 31 | 25 / 32 | 74 |
| after | 59 / 66 | 35 / 45 | 91 |

Before, the blade was the coat's own value: it did not read. After, it reads as a grey steel blade over the coat, and
it is still darker than his hands (not the brightest thing on him).

Note: the after stills are also his see-through ghost body from the moment he spawns (the spawn-alpha fix, see
round2/vfx/ravus/README.md): before it he stood opaque until his first phase. That fix is part of why the coat behind
the blade is a little lighter.

## With the depth pre-pass (re-taken 2026-12-09, after the Fable re-check)
The stills above predate his depth pre-pass (their "after" row still shows his face through the hat). Re-taken in game
at zoom 8, floor 7, idle and walk, with the same temporary --model_yaw method (reverted, never committed):
`front_right_{idle,walk}_prepass.png`, `facing_*_prepass.png`, `front_left_*_prepass.png`, and
`three_views_prepass.jpg` (top: the earlier "after" stills, bottom: with the pre-pass; rooms differ between runs).
The sabre still reads from the front-right: the pale steel blade stands out against his now darker coat. His face
stays hidden under the hat brim in every view. Option (b) is still not needed.

# MB10 imp: tail ring (tripo-mobs polish, commit 2710dff6)

**What was wrong.** A hard weight edge at the tail root's cut (tail_ymin 0.24). The knob in front of the cut was hips 0.6 + upper legs; 1 cm behind it the tail was spring_tail_c_1 0.8 + hips 0.2 (a 6 cm ease). When the legs swung, the cut stretched up to 9x across one edge row: a ring round the tail root.

**Fix (build script).** `tools/character_fit/rig_a.py`, MB10 tail: `tail_root` 0.16 (a 16 cm ease) and `tail_from_knob`. The tail's non-chain share is now its nearest knob vertex's own weights, not hips only, so the weights fade over the surface. The normals were already smooth across the seam (it is one surface), so the ring came from the weights alone.

The current rig_a no longer reproduces the shipped glb vertex for vertex (23696 vs 22371 verts). So `tools/mob_tripo/mb10_tail_root.py` applies the same rule to the shipped glb: 22 tail vertices change, and the mesh, skeleton and clips stay the same. On a rebuild, the rule matches the build output within L1 0.18.

**Numbers.** Worst |log stretch| within 15 cm of the tail root, before -> after:

| Clip | Before | After |
|---|---|---|
| Run | 9.24x | 2.67x |
| Death | 6.0x | 2.39x |
| Idle | 5.55x | 2.44x |
| Walk | 4.47x | 2.58x |
| Claw | 2.52x | 1.55x |
| Hit | 2.69x | 1.56x |
| Spit | 2.58x | 1.51x |

The figures are in seam_before.json and seam_after.json. What is left is the knob's own leg/hip mix in Run and Walk.

**Gate B, every clip: PASS** (gateb.json):
- 0 over caps, 0 roll_bad, 0 membrane edges over 2.2;
- wrist at most 32.5 (cap 35);
- foot slide as before (only Death's pre-land hoof pivot);
- springs still move (tail up to 62.7 degrees).

**Images.**
- tail_root_before_after.jpg (Blender): back, game and left-side views of Run 25, Idle 95, Death 46 and Walk 48.
- ingame_z8_before_after.jpg: the game camera, z8, game light (Idle, Run 0.3, Run 0.6, Claw).
At z8 the ring was a small fault. It is gone in the close views.

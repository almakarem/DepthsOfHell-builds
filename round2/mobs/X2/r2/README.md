# X2 Reliquary Mimic - round 2 (tripo-mobs-x2 @ 1572dc5b)

All game shots: floor 3-4 The Confessionals, game camera z8 (one z12), game light (no --light).

1. Scale: tripo entry 1.1111 -> 1.5556 (model 0.9 x 1.5556 = 1.4, about the size of the third:reliquary disguise). Collision unchanged. The tests compare against the entry, so no expectations changed.
2. Paint, albedo only (tools/mob_tripo/x2_paint.py): the wood and gilt are brighter and warmer, the teeth paler, the tongue red. The mouth flesh stays dark for contrast. No emissive. The jpgs are plain JFIF (no Exif/ICC).
3. Silhouettes: lid cap 24 -> 40 deg, tongue stretch cap 1.35.
   - Pounce: crouched gather, then airborne nose up and gaping, legs trailing, tongue streaming. pounce_z8 shows gather / mid-air at the engine's 3 m / coming down.
   - Snap: lid wide, tongue lashed straight out.
   - Walk: shut, higher steps. The legs are near straight at rest, so the box can rise only ~5 mm before the IK clamps.
4. Disguise: the reliquary's two ridge knobs gem_red -> gem_amber (a colour change only). disguise_candles_zoom.jpg shows them.
5. Shots:
   - silhouettes_sheet_z8 / silhouettes_z8: Idle, Walk, Pounce, Snap, Hit, Death.
   - pounce_z8, snap_z8, walk_z8 (Walk, Walk, Run).
   - disguise_z8 / z12: the disguise next to a sprung body.

Checks:
- Gate B on every clip (gateB_report.json): no frames under the floor, no caps broken, no frozen windows. Foot slide <= 0.29 cm/frame.
- Godot probe vs Blender: worst 0.93 cm.
- Import has no Parse or Compile errors.
- Tests guardian_tripo, mob_models, own_clips_only, third_circle_mobs: ALL TESTS PASSED.

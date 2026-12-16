
## Look round (coordinator, 2026-12-16), DoH d16ce997, ingame_lookround/ (Floor 3-3, Circle 3 light)
- Paint: base colour lifted toward a dark violet-grey (rig_x9 X9_PAINT 1.5: darks lifted with their contrast, pale
  skin kept; mean sRGB 0.22 -> 0.32). Albedo only, no emissive; the jpg is saved without Exif/ICC (checked in the glb).
- See-through: a Tripo mob whose mobs.json def has "alpha" (or its entry's own "alpha"; possessed 0.7) wears
  CharacterModel.ghost(): its habit in its own paint at that alpha with a depth pre-pass (as Ravus), its lining/core
  ("_inner" material) depth only with no colour, drawn first. A see-through lining was tried first and x-rayed red
  through the habit in the Compatibility renderer (xray_debug_*.jpg), hence depth-only. The hit flash shows in the
  habit's own surfaces (no overlay on any layer), off after; a tint and its death keep it a ghost. Ravus keeps his own
  look (own_ghost()).
- Tests guardian_tripo, mob_models, own_clips_only, tripo_ghost (new), third_circle_mobs, vfx_ravus: ALL TESTS PASSED,
  0 SCRIPT ERROR / Parse Error, 0 "couldn't resolve track". Probe max 0.62 cm. One Godot hold for all of it.

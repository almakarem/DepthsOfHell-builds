# Ghost darkening: gloom, rain_wraith, possessed (tripo-mobs polish, commit 80acad7c)

Ghosts with a see-through Tripo body: gloom (alpha 0.6), rain_wraith (0.8) and possessed (X9, 0.7). lost_soul's entry stays opaque (alpha 1.0) on purpose and is unchanged; it is the left figure in every frame, for reference. Ravus draws his own ghost.

**What was wrong.**
- **Mainly shadows.** Under `CharacterModel.ghost()` the habit took its own shadows: from its arms, its head and its invisible lining, which still casts. The shadow fell in dark, mottled patches over the chest, hood and arms, so each ghost read darker and muddier than its opaque self.
- In-game diagnosis on floor 15 (diag_rain_wraith_f15.jpg):
  - casting no shadows takes the patches away;
  - hiding the lining, culling the lining's front faces, or culling the habit's back faces does not.
- Metal is not the cause (metallic mean 0.02).
- Gloom's own paint is near-black (albedo mean 0.10, by design "a small black hooded shade"). See-through over a dark floor, it read as a black blot.
- Possessed's paint is dark too (mean 0.30).

**Fix.** Albedo, alpha and shadow reception only. No emission, no unshaded surface, still lit by the scene.
- `scripts/world/character_model.gd` `ghost(alpha, lift := 1.0)`:
  - the habit's surfaces take `disable_receive_shadows`, so the ghost still casts its shadow on the floor;
  - their paint is multiplied by `lift`.
  - A tint (elite or curse) keeps the lift.
- `scripts/enemies/enemy.gd` passes the Tripo entry's `"ghost_lift"` (default 1).
- `data/mob_models.json`:
  - gloom `"ghost_lift": 3.5` (a dusky violet see-through shade, no longer a black blot);
  - possessed `"ghost_lift": 1.4` (a pale lilac spirit).
  - rain_wraith needs no lift (its paint is pale).
- `tests/run_tests.gd` tripo_ghost: a ghost_lift of 2 doubles the see-through paint, lit, no emission, no shadows on it, and a tint keeps it.

**Images** (z8, game light, `--solo`, seed 52; left to right lost_soul (opaque), gloom, rain_wraith, possessed):
- z8_f15_before_after.jpg: floor 15 (3-4, the Confessionals), the home circle of rain_wraith and possessed. The dark patch is gone from rain_wraith's chest and hood. Possessed reads pale lilac and gloom violet.
- z8_f8_before_after.jpg: floor 8 (2-3, the Drowned Cloister), gloom's home circle. Gloom and possessed are much paler.
  - rain_wraith's upper body still reads dark on this circle-2 floor, while it is pale on circle 3. Hiding the storm's second directional light did not change it, so that change was not kept.
  - rain_wraith spawns only in the Third Circle, so this was left.
- z8_f15_after_poses.jpg: after, in attack poses.
- z8_f15_lift_sweep.jpg and z8_f8_lift_sweep.jpg: possessed at lift 1.0 / 1.4 / 1.8 and gloom at 2.5 / 3.5 / 5.0. The shipped values are the middle ones; they can be tuned in mob_models.json.

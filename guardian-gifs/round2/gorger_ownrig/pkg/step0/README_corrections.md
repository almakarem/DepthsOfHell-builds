# Step 0: correction notes added to the k2 and k3 READMEs (2026-12-11)

## ../../clipsB_k2/README.md

> **Correction (package step 0, 2026-12-11):** this was wrong for forks and rats. `enemy.gd` `_begin_attack` plays the nova and summon shapes at `L * 0.7 / windup`, so the game bursts the forks at f92 and summons the rats at f101 (0.7), not at 0.42. Step 0 of the package (bake k4a, `../pkg/step0/` (this folder)) re-keys both so the burst lands at 0.7.

## ../../clipsB_k3/README.md

> **Resolved (package step 0, 2026-12-11):** forks and rats are re-keyed so their burst lands AT 0.7 (f92, f101) in bake k4a; see `../pkg/step0/` (this folder). The 0.42 frames for these two in this README (hit flat, silhouettes, in-game Q stills) are their k3 0.42 frames, not their game strike.

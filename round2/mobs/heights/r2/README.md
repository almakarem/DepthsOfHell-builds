# Heights round 3: Watcher x1.30, Mired Soul x1.15 (DoH tripo-mobs-heights 6d0323d2)

The tripo scale was the only thing changed: watcher 1.0526 -> 1.3684, mired_soul 1.0 -> 1.15. Maw and Ossuary Swarm are unchanged. Collision is unchanged.

## Heights in game, Mob look New

| mob | before | after |
|---|---|---|
| Watcher | 1.21 m | 1.58 m (test: 1.56 m, range 1.45-1.75) |
| Mired Soul, posed upright | 1.75 m | 2.01 m |
| Maw / Ossuary Swarm | 0.72 / 0.95 m | unchanged |

## Watcher chains at the bottom of the bob (`--float=-1`, model y 0.35)

Lowest posed vertex above the floor, from an in-game sweep of 10 frames per clip (`guardian_look --lowest`):

| clip | lowest | gate B lowest chain x1.3 + 0.35 |
|---|---|---|
| Idle | 0.256 m | 0.254 m |
| Edict (Spellcast_Raise) | 0.202 m | 0.179 m |
| Stare (Spellcast_Shoot) | 0.299 m | 0.299 m |
| Hit | 0.310 m | 0.293 m |

The chains clear the floor by at least 20 cm. Stills: `watcher_float_before_z8` and `after_z8`, left to right Idle 0.5, Edict 0.5, Stare 0.5; plus `sweep_*`.

## Mired Soul sink and rise

The puddle is part of the skinned body (the base bone), not a decal. It scales with the body, so the rim still covers the footprint at the same ratio. The X8 sink check (round2/mobs/X8/round2/sink/sink.json) is unchanged in ratio:
- Rise: 0 frames outside.
- Death: worst 5.5 cm, which is 6.3 cm at x1.15, while the puddle drains.

Stills `mired_sink_{before,after}_{z8,z4}`, floor 11, left to right:
- Rise at 0.35 and 0.55;
- Idle;
- Death at 0.55 and 0.65.

Tests: mob_models, own_clips_only, guardian_tripo, third_circle_mobs, second_circle_mobs and first_circle all pass (ALL TESTS PASSED), with 0 script errors and 0 "couldn't resolve track".

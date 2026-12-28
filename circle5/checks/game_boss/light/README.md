# The Mire's arena light (Gressil, 5-6): stills l1-l4, 12-28 (c5boss2)

Forward+ D3D12, cinematic/high, the game camera at the fight's zoom 25. Ajvar stands by clean spring 0, spring 1 is
fouled, Gressil is at (0,0,-1) with a brawler beside him. Every run shoots `before` (the old light), then `after` (the
tree's light), then `sN` (sweep steps: the tree's light with the listed keys changed). All runs are on the LOCAL take
tree, which is c5g-boss with origin/next-build 4d444db1 merged in and is never pushed.

Each run folder has these files:
- `light_*.jpg`: full frames (q90).
- `crops/*_centre.png` (x2), `*_wing.png` (x3), `*_brazier.png` (x2), `*_pool.png` (x3, a brawler in a brazier pool).
- `mud.tsv`: the empty-mud box's (300,620 400x200) mean rgb, luma and b/r.

LUMA columns are mean luma for Ajvar, Gressil, the clean spring, the fouled spring, and the whole frame. The
mud column is the empty-mud luma, then its b/r ratio (blue over red: lower is warmer brown, and bl 0 is 0.41).

## Cause (found before changing values)
1. The scaffold (f0879abd) cleared the Mire's `boss_torches` and left its 8 braziers unlit, so the arena had no
   warm light. looks3 12 was a mock-up: C4 floor 19's torch-lit room under ENV_FIFTH.
2. ENV_MIRE had no `moon_haze`, so main.tscn's violet moon (0.55, 0.45, 0.85) filled the cinematic haze. That was
   the purple cast.
3. The take tool's game camera was at zoom 12, not the fight's 25.
4. The black disc round each brazier's foot was the brazier's own bowl shadowing the floor under its fire.

## Runs

### l1, tree 997a42d0: ENV_MIRE warm + moon_haze, wall torches back, braziers lit
| still | ajvar | gressil | clean | fouled | frame | mud / b/r |
|---|---|---|---|---|---|---|
| before | 21.1 | 21.1 | 80.6 | 7.6 | 20.8 | 22.0 / 1.49 |
| after | 26.5 | 15.1 | 157.5 | 15.4 | 29.2 | 16.0 / 0.69 |
| s1 old env on cine keys | 28.6 | 21.2 | 123.7 | 17.7 | 26.0 | 22.0 / 1.49 |
| s2 cm=0.6 | 29.4 | 19.0 | 159.3 | 13.5 | 32.0 | 20.5 / 0.85 |
| s3 ch=1 | 19.9 | 11.3 | 120.9 | 30.4 | 24.5 | 12.2 / 1.05 |
| s4 cf=1 | 26.1 | 15.0 | 155.9 | 5.1 | 22.9 | 16.0 / 0.69 |
| s5 ae=1.1 lift=2.0 | 28.8 | 20.4 | 158.4 | 15.0 | 33.5 | 22.5 / 0.58 |
| s6 amb=0.27/0.17/0.12 | 25.1 | 13.6 | 156.2 | 13.5 | 27.8 | 14.2 / 0.66 |
| s7 se=1.6 sr=5 | 35.4 | 15.0 | 189.1 | 14.4 | 29.9 | 16.1 / 0.69 |
| s8 lift=2.4 | 29.3 | 19.5 | 157.3 | 16.5 | 33.3 | 21.4 / 0.59 |

The purple is gone, but the centre stays dark: Gressil is darker than Ajvar.

### l2, tree 4fffe7ef: Forward+ warm floor fills (PitLook pattern), brazier light at 4.2 m, cine_lift 2.6
| still | ajvar | gressil | clean | fouled | frame | mud / b/r |
|---|---|---|---|---|---|---|
| before | 20.9 | 21.1 | 80.3 | 7.4 | 20.7 | 21.9 / 1.49 |
| after | 34.7 | 27.7 | 163.5 | 15.2 | 38.1 | 28.5 / 0.47 |
| s1 fe=0 | 30.1 | 20.5 | 159.6 | 14.3 | 33.5 | 22.6 / 0.57 |
| s2 fe=0.15 | 32.8 | 25.0 | 159.8 | 14.1 | 36.0 | 26.2 / 0.50 |
| s3 fe=0.4 | 37.0 | 31.5 | 163.7 | 14.5 | 40.5 | 31.8 / 0.43 |
| s4 by=3.2 | 34.8 | 27.7 | 162.4 | 12.9 | 37.3 | 28.6 / 0.47 |
| s5 lift=2.0 | 31.1 | 25.0 | 160.5 | 14.4 | 35.7 | 25.3 / 0.49 |
| s6 fr=0.8 | 38.5 | 36.5 | 164.2 | 16.2 | 42.9 | 34.1 / 0.41 |

fr 0.8 won and was kept. The brazier discs were still there.

### l3, tree 3773ecfc: fill range 0.8, brazier light unshadowed, world back light (cool, from behind in camera terms, no shadow/haze, specular 0)
The rim light from c4ac26aa was removed (AMSA: no self-lit characters).

| still | ajvar | gressil | clean | fouled | frame | mud / b/r |
|---|---|---|---|---|---|---|
| before | 20.9 | 21.1 | 80.2 | 7.6 | 20.9 | 22.0 / 1.48 |
| after bl=0.3 cool | 43.0 | 45.7 | 174.2 | 16.6 | 56.6 | 52.6 / 0.67 |
| s1 bl=0 | 38.5 | 36.5 | 165.1 | 16.1 | 43.5 | 34.1 / 0.41 |
| s2 bl=0.15 cool | 40.8 | 41.4 | 168.2 | 17.3 | 50.8 | 44.3 / 0.57 |
| s3 bl=0.5 | 45.4 | 50.7 | 177.9 | 19.9 | 64.1 | 62.1 / 0.74 |
| s4 bl=0.8 | 49.3 | 57.2 | 184.5 | 20.6 | 72.9 | 74.1 / 0.82 |
| s5 fe=0.4 | 46.9 | 52.2 | 175.5 | 18.4 | 60.5 | 57.1 / 0.61 |
| s6 fe=0.15 | 40.4 | 40.9 | 170.7 | 14.9 | 53.7 | 49.4 / 0.72 |

The cool back light turns the open mud grey and frost-like from 0.15 up, which is ruled out. The discs are gone,
but so is any contact shadow from the braziers. `crops/wing_bl_0_015_03_05.png` puts the wing at bl 0 / 0.15 / 0.3 / 0.5 side by side.

### l4, tree 9fb8ee5e: the braziers' own geometry casts no shadow (6757a347), their lights shadow fighters again (Lighting's torch_lights)
| still | ajvar | gressil | clean | fouled | frame | mud / b/r |
|---|---|---|---|---|---|---|
| before | 20.9 | 21.1 | 80.4 | 7.7 | 20.9 | 22.0 / 1.49 |
| after bl=0.15 cool | 40.7 | 41.4 | 168.5 | 16.2 | 50.6 | 44.2 / 0.57 |
| s1 bl=0.15 neutral-warm (1.0, 0.93, 0.85) | 42.0 | 43.4 | 170.0 | 16.6 | 53.4 | 48.2 / 0.46 |
| s2 bl=0.1 cool | 39.9 | 39.9 | 167.3 | 16.4 | 48.3 | 41.1 / 0.53 |
| s3 bl=0 | 38.0 | 36.5 | 164.3 | 14.9 | 43.4 | 34.1 / 0.41 |

The crops `crops/wing_compare_bl0_01cool_015cool_015warm.png` (left to right: bl 0 | 0.1 cool | 0.15 cool | 0.15
warm) and `crops/pool_compare_before_bl0_015.png` (before | bl 0 | bl 0.15 cool) put the steps side by side.
Tests in the same run: gressil_death, olivier_floor, death_talk, fifth_circle_mire gave ok 106, FAIL 1, SCRIPT ERROR 0,
PARSE 509/0. The one FAIL is death_talk: the C5 roster has no wake lines, and that is handed to the story worker.

## Pick (for the coordinator's look)
bl 0.15 neutral-warm (l4 s1) is the proposed winner:
- Gressil's luma is at least Ajvar's (43.4 vs 42.0), and the wing parts from the mud.
- The open mud stays brown, with b/r 0.46 against bl 0's 0.41 (cool 0.15 is 0.57, cool 0.1 is 0.53).
- Clean spring 170 (≥140), fouled spring 16.6 (≤20).
- The cost: the open mud is brighter (luma 48 against 34 at bl 0).

bl 0 also passes "Gressil reads first" on the diamond, but not on the numbers (36.5 vs Ajvar's 38.0).
The code still says 0.15 cool (0f5626eb). The colour changes only on the coordinator's word.

## Open
- Brazier discs: gone at every step in l4, with the shadows back on.
- Pool contact shadow: at full size in `crops/*_pool.png` a contact shadow is NOT clearly visible yet. Lighting shadows
  the 8 torch_lights nearest the hero that are on screen, and the wall torches may take those slots before the far pool's brazier.
  Not confirmed either way.
- From the fight takes: the phase-3 line overlap and the strafe that wasn't seen (see ../README.md).

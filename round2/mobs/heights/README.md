# Tripo mob heights: the fix (worker mob_heights, 2026-12-16, round 2)

DoH branch `tripo-mobs-heights` (merged origin/tripo-mobs 7b435b01). The coordinator approved scaling the mobs, not
Ajvar. Only the tripo "scale" numbers changed, in data/mob_models.json and tools/mob_tripo/entries/*.json (each file
checked with json.loads):
- **×1.15** on every Tripo humanoid: harpy, tormentor, soldier, knight, penitent_sister (+ summon), madeleine,
  candle_bearer, confessor, drowned_monk, cultist, druid, huntsman, oathbreaker, mob_mb6 (×3 gate ids), olivier_beggar,
  olivier_waster, possessed (X9) and flagellant (X6, which merged in at the old human scale).
- **MB1 skeletons:** ×1.15 was applied at merge (0.8988). Not scaled again.
- **Big mobs:** reaver ×1.30, glutton ×1.40, executor ×1.40.
- **Unchanged:** rat, imp, gloom, hound, the ghosts (lost_soul, rain_wraith), the collector and the Miser (designed
  small), plus mired_soul (X8), watcher (X3), maw and ossuary_swarm.

**Ajvar: 2.28 m** (crown included). Heights are posed Idle tops over the floor, with held props included.
All measured in one Godot hold. "old new" is the first audit.

![lineup](lineup_z8_rescaled.jpg)

`lineup_z8_rescaled.jpg`, z8, left to right: Ajvar, Beggar, Waster, Collector, Miser, knight, flagellant, reaver,
glutton, executor, imp, rat.

| mob | classic m | old new m | new m | factor | new/Ajvar | note |
|---|---|---|---|---|---|---|
| larder_rat | 0.66 | 0.49 | 0.49 | - | 21% | small, long not tall, reads at z8 |
| maw | 1.28 | - | 0.72 | - | 31% | floor ring, unchanged |
| swill_hound | 0.98 | 0.95 | 0.95 | - | 42% | hound |
| ossuary_swarm | 1.29 | - | 0.95 | - | 42% | small skeleton by design (mobs.json scale) |
| gloom | 1.60 | 0.98 | 0.98 | - | 43% | small (about half a man), reads at z8 |
| mired_soul | 1.90 | - | 1.06 | - | 46% | X8 sludge column (rises from its puddle), unchanged |
| imp | 1.63 | 1.09 | 1.09 | - | 48% | small, reads at z8 |
| olivier_collector | 1.55 | 1.16 | 1.16 | - | 51% | goblin, designed 1.2 m |
| olivier_miser | 1.88 | 1.16 | 1.16 | - | 51% | goblin, designed 1.2 m |
| watcher | 2.90 | - | 1.21 | - | 53% | X3 floating caged eye, unchanged |
| lost_soul | 1.99 | 1.70 | 1.70 | - | 75% | ghost, unchanged |
| rain_wraith | 2.16 | 1.83 | 1.83 | - | 80% | ghost, unchanged |
| penitent_sister_summon | 2.03 | 1.59 | 1.83 | x1.15 | 80% |  |
| penitent_sister | 1.31 | 1.68 | 1.93 | x1.15 | 85% |  |
| possessed | 2.02 | - | 1.96 | x1.15 | 86% | X9 ghost nun, x1.15 as asked |
| olivier_beggar | 1.62 | 1.72 | 1.98 | x1.15 | 87% |  |
| olivier_waster | 1.83 | 1.72 | 1.98 | x1.15 | 87% |  |
| flagellant | 2.16 | - | 1.98 | x1.15 | 87% | X6, merged at the old human scale: given the same x1.15 |
| skel_minion | 1.91 | - | 1.99 | - | 87% | MB1 at 0.8988 (x1.15, applied at merge) |
| tormentor | 2.28 | 1.73 | 1.99 | x1.15 | 87% |  |
| oathbreaker | 2.10 | 1.73 | 1.99 | x1.15 | 87% |  |
| harpy | 2.25 | 1.75 | 2.01 | x1.15 | 88% |  |
| huntsman | 2.24 | 1.73 | 2.03 | x1.15 | 89% |  |
| cultist | 2.13 | 1.80 | 2.07 | x1.15 | 90% |  |
| madeleine | 2.39 | 1.81 | 2.08 | x1.15 | 91% |  |
| skel_rogue | 2.17 | - | 2.10 | - | 92% | MB1 at 0.8988 |
| confessor | 2.17 | 1.85 | 2.12 | x1.15 | 93% |  |
| drowned_monk | 2.23 | 1.98 | 2.27 | x1.15 | 100% |  |
| knight | 2.63 | 1.99 | 2.28 | x1.15 | 100% |  |
| druid | 2.72 | 1.94 | 2.33 | x1.15 | 102% |  |
| candle_bearer | 2.62 | 2.11 | 2.42 | x1.15 | 106% | candle on top |
| skel_warrior | 2.79 | - | 2.42 | - | 106% | MB1 at 0.8988 |
| reaver | 2.70 | 2.05 | 2.66 | x1.30 | 117% |  |
| executor | 3.69 | 2.44 | 2.74 | x1.40 | 120% | body (axe low in this Idle frame); the first audit's 2.44 m "old new" was the raised axe tip, body was about 1.96 |
| glutton | 2.35 | 1.98 | 2.76 | x1.40 | 121% |  |
| soldier | 2.45 | 2.47 | 2.85 | x1.15 | 125% | spear tip; body about 2.28 m like the knight |

## Held props
- Every held prop hangs on a BoneAttachment3D under the scaled model, so it scales with the body. This covers the
  executor's axe, the soldier's spear and shield, the candle pole, the censers, the rosary and the beggar's bowl
  (CUP_AT_TRIPO is handslot-local). No script places a hand offset in metres.
- The in-game GRIP probe (mob_heights shot) shows every attachment at 0.0000 m off its posed bone, with bone-local
  offsets unchanged. The beggar's bowl is at (-0.032, 0.024, -0.044), 0.051 m in the world at scale 0.857.
- No prop offset changed, so prop_gate only needed re-running where clips changed (MB6) and for the executor.

## Collision (gameplay unchanged)
mob_models' scale does not touch collision. The capsule (r 0.5 × mobs.json scale, h 2.1 ×), hit_radius (0.45 ×) and the
HP bar (2.7 × + 0.2) all use only mobs.json's "scale" (Enemy._build_body, hit_radius()).

| big mob | body m | reach off middle m | capsule r | capsule h | hit_radius |
|---|---|---|---|---|---|
| executor | 2.74 | 2.31 | 0.650 | 2.730 | 0.585 |
| glutton | 2.76 | 0.93 | 0.625 | 2.625 | 0.563 |
| reaver | 2.66 | 1.13 | 0.575 | 2.415 | 0.517 |

The glutton's and reaver's bodies now stand taller than their capsules. Their widths are inside a reasonable reach.
No gameplay number changed.

## Doorways
`doorway_z8_s1.jpg` and `doorway_z8_s2.jpg`: the executor, glutton and reaver walk out of a 4-cell corridor through a
doorway (2 seeds). Doorways here are open 4 m cells with no lintel. The heads stay under the wall tops, and nothing
passes through a wall at z8.

## Executor ×1.40
- The first audit's 2.44 m was his raised axe tip; his body was about 1.96 m. ×1.25 made him only 2.45 m (107%).
- At ×1.40 he stands 2.74 m (120%).
- Blender prop gate: 0 floor frames. face_occlusion: all clips under 15%, Death 13.6% at most.

## Death-floor fixes (tools/probe/mob_death_floor.gd, game metres; the probe's reference floor is y 0, Ground.TOP 0.05)

### Huntsman crossbow: −0.069 → +0.023
- gmoves_mb6 Death now lays the right fist at 0.16 (was 0.09; new params lay_z_r, lay_turn_r, lay_spread_r). Turning
  the fist about the crossbow instead didn't help (−0.08 to −0.63). Above ~0.18 the arm can't reach and the hold flips
  the prop under him.
- Rebuilt mb6_clips (60 fps) with the MB6 pipeline: forearm twist, wrist fix, gate B 0 failing, elbow and wrist PASS.
- Prop gate: crossbow −0.109 → −0.001, Oathbreaker sword −0.021 → 0. The Tormentor's hookchain is the spring chain the
  game floors (DeadFloor), unchanged. The body's −0.047 at f71–76 mid-fall was already in the shipped bake.
- face_occlusion: Huntsman Death fright peaks 17.5% at f10 (named exception, cap 18%). Tormentor and Oath PASS.

### Madeleine rosary: −0.086 → +0.057
- A code fix with no clip change, so the hand stays planted. HangingChain now rests on the floor's drawn top
  (FloorPieces.surface_at) instead of the feet's y.
- The rosary cross has end_drop 0.115, so it lies on its foot; the cross's post was what went into the tiles.

`death_end_before_after.jpg` shows the last Death frame before and after: the Huntsman close, Madeleine as a z8 crop,
and both at z8. The before and after runs drew different rooms.

### Other death-floor numbers (lowest held mesh, m)
candle_bearer 0.256, confessor 0.324, cultist 0.040, druid 0.288, executor 0.717, flagellant 0.053, knight 0.103,
oathbreaker 0.059, reaver 0.379, soldier 0.086, tormentor −0.235 (the skinned hookchain; springs floored, as before).
drowned_monk censer −0.42: the probe doesn't call rise(), so the monk is still sunk in it.

## face_occlusion and scale
The Blender check is a ratio of the head box to the props, which scale together, so it is scale-invariant. It was
re-run only where clips changed (MB6) and for the executor, as asked.

## Tests
`--only=mob_models,own_clips_only,guardian_tripo,first_circle,second_circle_mobs,third_circle_mobs,olivier_mercy,olivier_weights,olivier_collectors,variety`:
- ALL TESTS PASSED. 0 SCRIPT ERROR / Parse Error, 0 "couldn't resolve track".
- The soldier's "man-tall" check was widened to 1.95–2.35 m (approved).

---

# Tripo mob heights audit (worker mob_heights, 2026-12-16)

DoH branch `tripo-mobs-heights` at 5df79862 (from local tripo-mobs 50b9b929, O-M1 merged). Measured in game in one Godot hold with
the new shot scenario `--scenario=mob_heights` (scripts/main.gd). For each look, both Mob look and Guardian look
are set to it, and every mob_models.json id with a "tripo" entry is made and left 0.6 s in its Idle. **Height** is the
highest posed vertex over the mob's floor, with skinned meshes baked in the current pose (`bake_mesh_from_current_skeleton_pose`).
It includes held props and, for floaters, the hover. `new scale` is the model node's final scale (entry scale x mobs.json / DEF scale).

**Ajvar (hero): 2.28 m**, crown included (rest AABB 2.29, as O-M1's `--heights` printed).

Criteria (coordinator): judge against Ajvar, not classic. Flag a human-sized mob more than 10% shorter than Ajvar
(< 2.06 m), a small mob that no longer reads at z8, or a big mob that is not clearly bigger than Ajvar (flagged here under 115%).
The classic column is for reference only.

![lineup](lineup_z8_new.jpg)

`lineup_z8_new.jpg`, Mob look New, z8, left to right: Ajvar, Beggar, Waster, Debt Collector, Miser, soldier (MB4), reaver (MB5),
glutton (X4), executor (X5), imp, larder rat, gloom.

## Mobs (Mob look)

| mob | kind | classic m | new m | new/classic | new/Ajvar | new scale | flag / note |
|---|---|---|---|---|---|---|---|
| larder_rat | small | 0.66 | 0.49 | 74% | 21% | 1.733 |  small; long not tall (top of back 0.49 m); reads at z8 as a rat |
| swill_hound | small | 0.98 | 0.95 | 97% | 42% | 1.000 |  hound, spec 0.85 m at the shoulder |
| gloom | small | 1.60 | 0.98 | 62% | 43% | 0.550 |  small, about half a man by design; reads at z8 |
| imp | small | 1.63 | 1.09 | 67% | 48% | 0.468 |  small (spec 1.1 m); reads at z8 (still) |
| olivier_collector | goblin | 1.55 | 1.16 | 75% | 51% | 0.511 |  O-M1 goblin, designed 1.2 m hunched |
| olivier_miser | goblin | 1.88 | 1.16 | 62% | 51% | 0.511 |  O-M1 goblin, designed 1.2 m hunched |
| penitent_sister_summon | human | 2.03 | 1.59 | 78% | 70% | 0.687 | **SHORT** (<90% of Ajvar) summoned sister, mobs.json 0.95 |
| penitent_sister | human | 1.32 | 1.68 | 127% | 74% | 0.723 | **SHORT** (<90% of Ajvar) classic stands hunched/kneeling in Idle (1.32 m); new spec 1.7 m |
| lost_soul | human | 1.99 | 1.70 | 85% | 74% | 0.950 | **SHORT** (<90% of Ajvar) MB7 ghost floats |
| olivier_beggar | human | 1.62 | 1.72 | 106% | 75% | 0.745 | **SHORT** (<90% of Ajvar) O-M2, designed 1.75 m (README / MODEL-SPECS); DEF 0.75 already divided out (0.993 x 0.75 = 0.745) |
| olivier_waster | human | 1.83 | 1.72 | 94% | 75% | 0.745 | **SHORT** (<90% of Ajvar) O-M2, designed 1.75 m; DEF 0.85 already divided out (0.876 x 0.85 = 0.745) |
| tormentor | human | 2.28 | 1.73 | 76% | 76% | 0.766 | **SHORT** (<90% of Ajvar)  |
| huntsman | human | 2.24 | 1.73 | 78% | 76% | 0.766 | **SHORT** (<90% of Ajvar)  |
| oathbreaker | human | 2.10 | 1.73 | 83% | 76% | 0.766 | **SHORT** (<90% of Ajvar)  |
| harpy | human | 2.25 | 1.75 | 78% | 76% | 0.745 | **SHORT** (<90% of Ajvar) MB11, spec 1.75 m |
| cultist | human | 2.13 | 1.80 | 84% | 79% | 0.766 | **SHORT** (<90% of Ajvar)  |
| madeleine | human | 2.39 | 1.81 | 76% | 79% | 0.781 | **SHORT** (<90% of Ajvar)  |
| rain_wraith | human | 2.16 | 1.83 | 85% | 80% | 1.000 | **SHORT** (<90% of Ajvar) MB7 ghost floats; top over floor |
| confessor | human | 2.17 | 1.85 | 86% | 81% | 0.766 | **SHORT** (<90% of Ajvar)  |
| druid | human | 2.72 | 1.94 | 72% | 85% | 0.766 | **SHORT** (<90% of Ajvar)  |
| drowned_monk | human | 2.23 | 1.98 | 89% | 87% | 0.843 | **SHORT** (<90% of Ajvar) measured risen (rise()) |
| knight | human | 2.63 | 1.99 | 75% | 87% | 0.827 | **SHORT** (<90% of Ajvar) MB4 knight, spec 1.85 m |
| candle_bearer | human | 2.62 | 2.11 | 81% | 92% | 0.766 |  MB2 + its candle on top |
| soldier | human | 2.45 | 2.47 | 101% | 108% | 0.787 | spear tip measured; body about 1.9 m (see the knight) |
| glutton | big | 2.35 | 1.98 | 84% | 86% | 0.851 | **NOT BIG** big (MB5 brute + belly, spec 2.1 m) but under Ajvar |
| reaver | big | 2.70 | 2.05 | 76% | 90% | 0.893 | **NOT BIG** brute (MB5, spec 2.1 m) at 90% of Ajvar |
| executor | big | 3.69 | 2.44 | 66% | 107% | 0.768 | **NOT BIG** big; only 7% over Ajvar (spec: hulking on the large rig) |

Not measurable: `mob_mb6`, `mob_mb6_tormentor` and `mob_mb6_oath` are gate-only ids (no def in the game). Cherub and Maw have no "tripo" entry on this tip.

## Guardians (Guardian look; outside the Mob look switch, for reference)

| guardian | classic m | new m | new/classic | new/Ajvar | new scale |
|---|---|---|---|---|---|
| ravus | 3.91 | 4.55 | 116% | 199% | 1.709 |
| aria | 3.79 | 3.69 | 97% | 161% | 1.586 |
| lucia | 3.96 | 4.24 | 107% | 186% | 1.663 |
| olivier | 5.25 | 4.10 | 78% | 180% | 1.715 |
| cerberus | 2.71 | 2.69 | 99% | 118% | 0.880 |
| abbess | 3.40 | 4.57 | 134% | 200% | 1.452 |
| gorger | 4.23 | 3.97 | 94% | 174% | 1.417 |
| inquisitor | 3.30 | 3.28 | 99% | 143% | 1.425 |
| bell_ringer | 4.12 | 3.59 | 87% | 157% | 1.546 |
| lazarus | 4.97 | 4.38 | 88% | 192% | 1.924 |
| lilith | 3.06 | 4.21 | 138% | 184% | 1.344 |
| malakar | 4.47 | 4.01 | 90% | 176% | 1.343 |
| isaac | 4.48 | 5.60 | 125% | 245% | 1.789 |
| evelyn | 3.53 | 3.60 | 102% | 158% | 1.544 |
| lazarus_chained | 5.24 | 4.60 | 88% | 202% | 2.034 |
| evelyn_judged | 3.76 | 4.33 | 115% | 190% | 1.863 |
| gideon | 5.40 | 3.84 | 71% | 168% | 1.627 |
| gideon_hoh | 3.96 | 4.09 | 103% | 179% | 1.680 |

## Findings
- **Small mobs read at z8.** In the still, the imp (1.09 m), larder rat (0.49 m at the back, long body) and gloom (0.98 m) all read.
  The hound is 0.95 m.
- **Human-sized mobs are 70-87% of Ajvar.** This is every Tripo humanoid; the soldier (108%) and candle bearer (92%)
  pass only because the spear tip and the candle are measured. The cause is systemic, not a DEF multiply. MODEL-SPECS sizes the bodies as real people (1.7-1.85 m).
  Ajvar and the classic KayKit mobs are drawn about 2.2-2.6 m (KayKit proportions plus the crown). Fixing this means one
  design decision (a common factor of about 1.15-1.2 on the Tripo humanoids, or a smaller Ajvar). This audit changes no scales.
- **Big mobs are not clearly bigger than Ajvar.** The glutton is 1.98 m (86%), the reaver 2.05 m (90%), and the executor 2.44 m
  (107%). Against the KayKit hero none of them reads as a big mob. The same real-metre sizing is the cause.
- **The soldier's 2.47 m is the tip of its upright spear.** Its body is MB4 like the knight's (1.99 m, mobs.json scale 1.05). So
  the soldier's body stands about 1.9 m, also short of Ajvar. The candle bearer's 2.11 m likewise includes its candle.
- **O-M2 verdict: no DEF-multiply fix needed.** The Beggar and Waster both stand 1.72 m (1.75 m rest AABB), which is the designed 1.75 m.
  The entry scales already divide out the DEF scales (0.993 x 0.75 = 0.876 x 0.85 = 0.745 = 1.75 m / 2.35 rig units).
  No scale was changed, so the bowl (CUP_AT_TRIPO, handslot-local) is unchanged and sits in his hand in the still.
- O-M1 collector and Miser: 1.16 m posed (1.20 rest), as designed.

## Tests
`--only=mob_models,own_clips_only,olivier_mercy,olivier_weights,olivier_collectors`: ALL TESTS PASSED. 0 SCRIPT ERROR / Parse Error
(import, shots, tests), 0 "couldn't resolve track".

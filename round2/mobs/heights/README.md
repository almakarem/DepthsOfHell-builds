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

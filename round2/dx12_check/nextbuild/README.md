# W3 Gideon drops on next-build (df93ae41): the Dawn Arc glint and the Sun Sigil riposte streak

**Renderer:** DirectX 12 (Forward+): `--rendering-method forward_plus --rendering-driver d3d12`, cinematic look (exposure 2.5, Filmic). Worktree E:/gf_work/w3_nb, detached at df93ae41.

**Why check.** next-build carries fx-colour 8526da67. The stock particle_mix / particle_add / fx_sprite now turn COLOR linear on Forward+ and multiply by the global `fx_gain` (mixed, 1/exposure = .400) or `fx_gain_add` (added, 1/sqrt(exposure) = .632). The glint's copy of particle_mix and the riposte's copy of fx_sprite inherit that, on top of their own FP_GAIN (glint .75, streak .5), which was tuned without it.

## A/B stills (`ab/`): one frame, three ways
Top row: a lone glint mote (DawnArc._glint_material). Bottom row: the riposte streak card (PaintedFx STREAKS, BossGemFx.fogless_card). Columns: approved code (05954e47) | next-build as built | next-build with a candidate gain. Glow = sum of light above the background.

| | approved 05954e47 | next-build as built | 1.0 / .55 | 1.1 / .6 | **1.15 / .62** |
|---|---|---|---|---|---|
| glint glow | 745 | **484 (65%)** | 666 (89%) | 709 (95%) | **731 (98%)** |
| glint centre | (255,225,104) | (214,166,63), browner | (251,208,86) | (251,221,96) | (251,227,101) |
| streak glow | 1461 | **1189 (81%)** | 1301 (89%) | 1409 (96%) | **1451 (99%)** |
| streak shaft | (191,147,77) | (168,125,68) | (179,135,71) | (189,144,74) | (193,148,76) |

**Verdict: clearly dimmer on next-build** (glint 65%, streak 81% of the approved light).

The gain scales the sRGB colour before it is taken to linear, so restoring the approved light needs the glint factor above 1. **Proposal: glint 1.15, streak .62** (`ab/ab_g1.15_s0.62.png`: 98% / 99%), commit **549fd082** on branch **`drops-dx12-gain`** off df93ae41 (pushed; not next-build, nothing merged). It changes only those two FP_GAIN entries, and the gideon_drops test's bound so these two may stand above 1.

## Takes (`pairs/`): full size, DX12, floor 12 / seed 52, fx_capture --fixed-fps 60, all PASS with full frame counts
Each shot twice: `_pair` = approved 05954e47 | next-build as built; `_after` = approved 05954e47 | drops-dx12-gain (via `--fp-tune=glint:1.15,streak:0.62`, the same values the branch sets).

| sheet | shot | measured (box glow: approved / as built / 1.15-.62) |
|---|---|---|
| 05 | Dawn Arc charge, game cam f17 | glint box 760,440-960,580: 89.5 / 78.6 / see after |
| 06 | Dawn Arc charge, close-up f17 | glint box 620,380-920,580: 130.9 / **99.2 (76%)** / **123.8 (95%)** (the box holds the unchanged blade gleam too) |
| 14 | Sun Sigil riposte, game cam f22 | the streak is a few px at z8, inside the stock burst: judge by eye |
| 15 | Sun Sigil riposte, close-up f23 | streak tip box 1615,340-1690,420: f22 211 / 194 / 223, f23 191 / **147 (77%)** / 216 (next-build's stock burst is brighter and overlaps the tip, so the A/B still is the clean measure) |

Other next-build changes show in every frame and are not W3's: the floor reads warmer, the stock charge motes (SwingPose ChargeEnergy) are now gold, not cream (fx-colour), and the stock hit burst / white ring changed.

**Tests on 549fd082** (gideon_drops, during a loaded hold): 96 ok, 1 FAIL: "...burst out: its blades stand 0.4 m and more round him (0 of 12)". That check waits on a wall-clock `_until` (1 s) for the Sun Sigil wheel's own clock, so under load the wheel had not opened yet; FP_GAIN only scales colours. A re-run (and df93ae41 beside it if it fails again) is queued.

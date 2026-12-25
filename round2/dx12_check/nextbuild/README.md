# W3 Gideon drops on next-build (df93ae41): the Dawn Arc glint and the Sun Sigil riposte streak

**Renderer:** DirectX 12 (Forward+): `--rendering-method forward_plus --rendering-driver d3d12`, cinematic look (exposure 2.5, Filmic). Worktree E:/gf_work/w3_nb, detached at df93ae41.

**Why check.** next-build carries fx-colour 8526da67. The stock particle_mix / particle_add / fx_sprite now turn COLOR linear on Forward+ and multiply by the global `fx_gain` (mixed, 1/exposure = .400) or `fx_gain_add` (added, 1/sqrt(exposure) = .632). The glint's copy of particle_mix and the riposte's copy of fx_sprite inherit that, on top of their own FP_GAIN (glint .75, streak .5), which was tuned without it.

## A/B stills (`ab/`): one frame, three ways
Top row: a lone glint mote (DawnArc._glint_material). Bottom row: the riposte streak card (PaintedFx STREAKS, BossGemFx.fogless_card). Columns: approved code (05954e47) | next-build as built | next-build with a candidate gain. Glow = sum of light above the background.

| | approved 05954e47 | next-build as built | 1.0 / .55 | 1.1 / .6 |
|---|---|---|---|---|
| glint glow | 745 | **484 (65%)** | 666 (89%) | 709 (95%) |
| glint centre | (255,225,104) | (214,166,63), browner | (251,208,86) | (251,221,96) |
| streak glow | 1461 | **1189 (81%)** | 1301 (89%) | 1409 (96%) |
| streak shaft | (191,147,77) | (168,125,68) | (179,135,71) | (189,144,74) |

**Verdict: clearly dimmer on next-build** (glint 65%, streak 81% of the approved light).

The gain scales the sRGB colour before it is taken to linear, so restoring the approved light needs the glint factor above 1. Proposal: **glint 1.15, streak .62** (about 98% / 99% by the two points above), on branch `drops-dx12-gain` off df93ae41 (not next-build, nothing merged).

Takes (f17 Dawn Arc charge, f22/f23 riposte; as built vs the proposal) follow in `pairs/` once the hold has run.

# W3 Gideon drops on next-build (df93ae41): the Dawn Arc glint and the Sun Sigil riposte streak

## Update: drops-dx12-gain **4b003202** (pushed, on top of 549fd082; no amend, no force)
- **9307d4d0, glint hue.** At 1.15 the glint's sRGB ramp colour stood above 1 (R 1.15). Where a colour is clamped (the A/B tool's 8-bit mesh vertex colour) its red clipped and the rim went lemon: R/G 1.13 / 1.18 / 1.23 at r25 / r45 / r58, against approved 1.22 / 1.30 / 1.39. Now the ramp keeps GLINT as is and `DawnArc._glint_material` multiplies its light in linear by a `gain` uniform beside the stock fx_gain: `ALBEDO = c * fx_gain * gain`, with FP_GAIN glint **1.3** (1.3 x .4 = .52, the light of the approved .75 gold). OpenGL: gain 1, unchanged. The streak stays at .62 (its colour stays at or below 1).
- **4b003202, test only.** The Sun Sigil wheel's "blades stand 0.4 m" read now waits frame by frame (capped at 300) on the wheel's own clock, with its window held long for the read and then put back. Before, a 1 s wall clock could run out across one long frame before the wheel had stepped once.

| `ab/ab_lin_g1.3_s0.62.png` (DX12) | approved 05954e47 | next-build as built | **4b003202** |
|---|---|---|---|
| glint centre | (255,226,104) | (215,167,63) | **(255,225,99)** |
| glint R/G at r25 / r45 / r58 | 1.22 / 1.30 / 1.39 | 1.34 / 1.40 / 1.44 | **1.22 / 1.30 / 1.40** |
| glint glow | 745 | 484 (65%) | **741 (99.5%)** |
| streak glow | 1461 | 1189 (81%) | **1451 (99%)** |

Takes as the branch draws them (no --fp-tune), PASS 49/49:
- `pairs/06_arc_charge_close_f17_after_lin.jpg`: glint box glow 130.9 approved / 99.2 as built / **138.0**. Puff R/G by brightness band: approved 1.93 / 1.54 / 1.29, branch **1.91 / 1.52 / 1.24**.
- `pairs/05_arc_charge_game_f17_after_lin.jpg`: 89.5 / 78.6 / **90.6**.

Tests on 4b003202:
- gideon_drops: **97 ok, 0 FAIL**. The wheel read gives 12 of 12, read at 0.25 s of its own clock, 25 frames.
- boss_gems: 99 ok, 6 FAIL. These are the Butcher's Fork pin and chain (4) and the Edict stamp (2): the known wall-clock flakes left to W2's `_until` change. They are not in the files this branch touches.

**Sheet 15's cream-white burst is stock.** It is the crit hit cloud, scripts/combat/element_hit.gd:41 (with the starburst at :39 and the ring at :49), called from combat.gd:202. Its colour is `Skills.STATUS_COLOR.get(status, WARM)`, with WARM = (1.0, 0.85, 0.6). The riposte forces the crit at combat.gd:80, which sets the 1.8 m crit size. The Sun Sigil passes no colour: status is "", so it falls back to WARM. Routed.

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

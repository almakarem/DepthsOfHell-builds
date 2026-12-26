# Whole Knight Pit on Forward+, round 2

Built 2026-12-26 00:40Z.

## Branches
- `wk-pit-fwdplus` 442f6e80 (story-systems based)
- `wk-pit-fwdplus-nb` 2d559016 = next-build c6e0c0fc + dx12-c4light afadedea + wk-pit-fwdplus + the fx_gain commit 1a2c88d2. **dx12-c4light merges first** (MERGE_NOTES.md)
- before tree = plain next-build c6e0c0fc (+ the take tools only)

## Merge check (wk_, eclipse, oath_ tests, headless)
- -nb, final values (nbt2): not run yet
- plain next-build baseline (nbtb): not run yet
- result: **pending (nbt2/nbtb not both done)**
- (nbt, an earlier -nb run caught mid-merge: 328 ok / 19 FAIL, lint 0 hits, all scripts compile; superseded by nbt2)

## What changed this round
- **Pit floor light on D3D12 Cinematic** (was crushed near-black round the fighters): ENV_PIT `cine_haze` 0.3 + `cine_falloff` 0.4 (dx12-c4light's per-room keys) and the floor fill at hell 0.25, Cinematic only. The Warden's all-dark Pit: `WkFight.env_pit(true)`, falloff 0.8, no fill (warden_fight brackets 0.8/1.0). No fighter-following glow. OpenGL unchanged.
- Twilight Oath burst disc: alpha^2.2 on Forward+, no solid plate.
- WK floor waves + gap marks: vertex_color_is_srgb, and on Forward+ alpha^2.2 x the exposure's fx gain (the holy ring was a thick cream band, the wedges near solid).
- Lint: vertex colour without srgb; sampler2D without source_color (data maps let through).

## Stills (rcb = before, rca = after; time shot)
| shot | before | after |
|---|---|---|
| C4 recheck, D3D12 Cinematic | 00:20Z | 22:43Z (pre-final: fill 1.0 / old waves) |
| C4 recheck, D3D12 Standard | 00:23Z | 22:48Z (pre-final: fill 1.0 / old waves) |
| C4 recheck, OpenGL | 00:24Z | 22:49Z |
| Twilight Oath disc held, D3D12 Cinematic | 00:31Z | 22:51Z (pre-final: fill 1.0 / old waves) |
| Twilight Oath disc held, OpenGL | 00:37Z | 22:52Z |
| shafts (hero 4,-3 zoom 8), D3D12 Cinematic | **MISSING** | 22:53Z (pre-final: fill 1.0 / old waves) |
| WK waves + gap marks held, D3D12 Cinematic | **MISSING** | 22:54Z (pre-final: fill 1.0 / old waves) |
| WK waves + gap marks held, OpenGL | **MISSING** | 22:56Z |

Sheets: stills/ (before|after), crops/ (1:1), oath/, fx/, shaft/, light_sweep/ (GL | Cinematic before | after | Standard, seed 52, with numbers.txt), gl_compare/.

## Numbers
- light_sweep/numbers.txt: seed-52 floor V. Mid-floor by the hero: GL 37, Cinematic no keys 36 (purple-black), keys alone 47, keys + fill 1.0 92 (hence 0.25).
- numbers.json: ellipse / dark floor and shaft / light floor, before vs after per renderer: {"s52_d3d_cin": {"ellipse/dark floor": [2.52, 1.13], "shaft/light floor": [0.65, 0.89]}, "s52_d3d_std": {"ellipse/dark floor": [2.12, 1.19], "shaft/light floor": [0.68, 0.9]}, "s52_gl": {"ellipse/dark floor": [0.51, 0.52], "shaft/light floor": [0.63, 0.64]}}
- OpenGL before vs after: {"gl_compare_s52": {"max": 246, "pct_gt8": 5.656, "mean": 3.285}, "gl_compare_burst": {"max": 231, "pct_gt8": 20.386, "mean": 4.262}}. The differing pixels sit in the brazier's flicker pool, the line's pulse band and the embers (time-varying, see gl_compare/diff_*.png); the stone, disc and fighters match. No GL code path changed.

## Held / missing
- WK takes 13 / 17 / 19: HELD (no filming), after dusk3, the Warden films and the joint sets.
- AMSA video: waits on the coordinator's round-2 pass.
- Any **MISSING** / pre-final row above: queued in tools/round20.sh; a follow-up push adds them.

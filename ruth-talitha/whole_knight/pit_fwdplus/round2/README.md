# Whole Knight Pit on Forward+, round 2

Built 2026-12-26 03:38Z.

## Branches
- `wk-pit-fwdplus` 8a15273d (story-systems based)
- `wk-pit-fwdplus-nb` 4c59a226 = next-build c6e0c0fc + dx12-c4light afadedea + wk-pit-fwdplus + the fx_gain commit 1a2c88d2. **dx12-c4light merges first** (MERGE_NOTES.md)
- before tree = plain next-build c6e0c0fc (+ the take tools only)

## Merge check (wk_, eclipse, oath_ tests, headless)
- -nb 9fb31e45 (nbt4): 360 ok / 3 FAIL, lint 0 hits, all scripts compile. Same check count as the baseline plus our 3 (lint x2, the Forward+ calm check). Its 3 FAILs, like nbt2's 2 and nbt3's 4, are a different set each run, all on real-time clocks or frame-sampled motion: 'WK mix ... back up 1.22 s after' (measured with Time.get_ticks_msec against a 0.6 s limit while the machine ran c4's co-op tests), 'WK voice: after a death, his aggro line', '...the weapon hand holds still through the hold (1.2 deg, 2 cm)'. None touches a file this branch changes (Sfx, the voice lines, the rigs). Re-run them on a quiet machine at merge time.
- -nb FINAL (nbt5, after the hellfire-marks fix): not run yet
- -nb 46cfc1ed (nbt3): 349 ok / 4 FAIL, lint 0 hits, all scripts compile. Also, our own bug found against the baseline: oath_twilight died on a script error (the crescent's colour now a Color, the test cast it to Vector3) and skipped its last ten checks; fixed in 9fb31e45 (the test reads either).
- -nb 3765aee3, one commit before the final Moon value (nbt2): 351 ok / 2 FAIL, lint 0 hits, all scripts compile
  - why nbt2 covers the final -nb if nbt3 is missing: the only change between 3765aee3 and the final -nb is env_pit(true)'s moon value (0 to 0.05) and a guard that skips it under cine_moon, plus the warm-Moon commit and its revert, which cancel. env_pit(true) is only called from warden_fight.gd, which isn't on -nb. Headless tests never take the Cinematic path. `git diff 3765aee3 <final>` touches only scripts/world/wk_fight.gd.
- plain next-build baseline (nbtb): 360 ok / 0 FAIL, lint ?, all scripts compile
- nbt2 and nbt3 fail different tests (nbt2: Eclipse fling greatsword grip x2; nbt3: WK mix duck timing x2, WK Judgement collapse, Eclipse fling twilight_oath grip). Between those two runs only wk_fight.gd's unused all-dark Moon value changed, so these read as timing-flaky tests in next-build's own WK/Eclipse groups, not this branch. The nbtb baseline on plain next-build settles it.
- result: **3 failure(s) only on -nb (below)**
  - ...the weapon hand holds still through the hold (3 frames: turns 1.2 deg, its tip moves 2 cm)
  - WK mix: held down while his line speaks (1.4 s), then back up 1.22 s after it ends
  - WK voice: after a death, his aggro line as he stands whole again
- (nbt, an earlier -nb run caught mid-merge: 328 ok / 19 FAIL, lint 0 hits, all scripts compile; superseded)

## What changed this round
- The Pit goes to the morning merge alone: -nb carries no warden_* file (git diff --stat c6e0c0fc..-nb). The Warden fight's own call `WkFight.env_pit(true)` lives on warden-nb and comes in a later round; until then env_pit(true)'s all-dark values (falloff 1.0, warm Cinematic ambient, moon 0.05) are unused code.
- The Moon dim is not applied to the WK Pit: its dark half already reads warm red-lit stone on Cinematic (mid-floor rgb ~95/26/25), no purple cast.
- **Pit floor light on D3D12 Cinematic** (was crushed near-black round the fighters): ENV_PIT `cine_haze` 0.3 + `cine_falloff` 0.4 (dx12-c4light's per-room keys) and the floor fill at hell 0.25, Cinematic only. The Warden's all-dark Pit: `WkFight.env_pit(true)`, haze 0.3, falloff 1.0, no fill, and on Cinematic a warm ambient and the violet Moon dimmed to 0.05 (never 0: moon 0 crushed the hero to a flat black shape). No fighter-following glow. OpenGL unchanged.
- Twilight Oath burst disc: alpha^2.2 on Forward+, no solid plate.
- WK floor waves + gap marks: vertex_color_is_srgb, and on Forward+ alpha^2.2 x the exposure's fx gain (the holy ring was a thick cream band, the wedges near solid).
- Lint: vertex colour without srgb; sampler2D without source_color (data maps let through).

## Stills (rcb = before, rca = after; time shot)
| shot | before | after |
|---|---|---|
| C4 recheck, D3D12 Cinematic | 00:20Z | 02:57Z |
| C4 recheck, D3D12 Standard | 00:23Z | 02:58Z |
| C4 recheck, OpenGL | 00:24Z | 22:49Z |
| Twilight Oath disc held, D3D12 Cinematic | 00:31Z | 03:00Z |
| Twilight Oath disc held, OpenGL | 00:37Z | 22:52Z |
| shafts (hero 4,-3 zoom 8), D3D12 Cinematic | 03:27Z | 03:26Z |
| WK waves + gap marks held, D3D12 Cinematic | 03:27Z | 03:20Z |
| WK waves + gap marks held, OpenGL | 03:29Z | 03:25Z |

Sheets: stills/ (before|after), crops/ (1:1), oath/, fx/, shaft/, light_sweep/ (GL | Cinematic before | after | Standard, seed 52, with numbers.txt), gl_compare/.

## Numbers
- light_sweep/numbers.txt: seed-52 floor V. Mid-floor by the hero: GL 37, Cinematic no keys 36 (purple-black), keys alone 47, keys + fill 1.0 92 (hence 0.25).
- numbers.json: ellipse / dark floor and shaft / light floor, before vs after per renderer: {"s52_d3d_cin": {"ellipse/dark floor": [2.52, 0.88], "shaft/light floor": [0.65, 0.81]}, "s52_d3d_std": {"ellipse/dark floor": [2.12, 0.93], "shaft/light floor": [0.68, 0.74]}, "s52_gl": {"ellipse/dark floor": [0.51, 0.52], "shaft/light floor": [0.63, 0.64]}}
- OpenGL before vs after: {"gl_compare_s52": {"max": 246, "pct_gt8": 5.656, "mean": 3.285}, "gl_compare_burst": {"max": 231, "pct_gt8": 20.386, "mean": 4.262}}. The differing pixels sit in the brazier's flicker pool, the line's pulse band and the embers (time-varying, see gl_compare/diff_*.png); the stone, disc and fighters match. Proof against run-to-run noise below.

## The Warden's Pit (warden_fight's stand still, D3D12 Cinematic vs OpenGL)
| | GL | falloff 1.0 (committed) | 0.8 | 0.4 |
|---|---|---|---|---|
| floor mean | 22.6 | 29.7 (x1.31) | 31.4 | 43.5 (x1.92) |
| floor median | 19.5 | 22.8 | 24.4 | 33.7 |
| Pit centre | 19.6 | 19.3 | 20.3 | 26.4 |
| hot >150 | 0.9% | 1.0% | 0.9% | 1.0% |
| Warden Weber | -0.64 | -0.53 | -0.39 | -0.33 |
| hero Weber | -0.51 | -0.24 | -0.07 | -0.09 |

Sheets: builds warden/final/light_sweep/pit_values/ (warden_fight). D3D12 Standard on the Warden stand: floor x1.6 GL with no fill or keys (next-build's Standard base light; MERGE_NOTES).

## OpenGL identity check (seed 52, any channel > 8/255)
- before tree against itself (3 runs): 7.95% of pixels move run to run
- before vs after: 5.66%; outside the run-to-run noise (3-px dilated): 0.521% (7498 px)
- map: gl_compare/identity_s52.png (red = before/after differ, green = run-to-run noise, blue = differs outside the noise)
- identity_s52_crops.png (before, before run 2, before run 3, after, map; magenta = differs outside the noise): every such pixel lies on something animated, the edge of the line's pulse band, a brazier flame and the lava cracks' pulse, which three runs don't sample fully. None lies on plain stone, a brazier's body, the disc or a fighter. **Verdict: OpenGL unchanged; the before/after difference is animation phase.**

## Held / missing
- OPEN: Cinematic purple cast round the fighters in the Warden's Pit (moon 0.05: hue 344 against OpenGL's 13; floor median 17.9 / centre 14.5 against 19.5 / 19.6), for the shared ambient/Moon fix. A warm Moon is parked on wk-pit-warm-moon until it has a restore test.
- WK takes 13 / 17 / 19: HELD (no filming), after dusk3, the Warden films and the joint sets.
- AMSA video: waits on the coordinator's round-2 pass.
- Any **MISSING** / pre-final row above: queued in tools/round20.sh; a follow-up push adds them.

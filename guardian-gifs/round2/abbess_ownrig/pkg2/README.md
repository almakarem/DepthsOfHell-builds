# Drowned Abbess fix round (coordinator's z8 review): round2/abbess_ownrig/pkg2

Branch `tripo-rigs-abbess` 3b672bd (Tune 4; Tune 3 was 60f1385, Tune 2 7d0eea7, fix round 31aa5b1) (on the package b92a9af; her clips are not changed). All checks were made in the game at
the game camera: zoom 8, floor 12, seed 52 (the refectory, a closed room), with real game lighting. The previous package
is in `../pkg/`.

## Files here
- `ba/abbess_<move>_z8.mp4`: before | after for each move. Before is take b1z8 (the stock look, `ABBESS_FX=0`); after is
  the final take f13 (Tune 4; f12 in Tune 3, f11 in Tune 2, f6 in Tune 1). Sound is the new take's.
- `abbess_phone.mp4`: the phone cut, every move before and then after, each with its own sound.
- `abbess_showcase.mp4` and `abbess_showcase_sheet.jpg`: the after fight with the hero hidden (take s17, Tune 4; `--clear=1`) and
  the death in full, held on the body (she lands at death +1.83 s and the take ends at +3.82 s). The death tiles come from `handoff/tools/contact_sheet.py` `death_pick`.
- `sheets/<move>.jpg`: strips at fixed offsets from each move's start (top row b1z8 before, bottom row f13 after), plus
  `sheets/death.jpg`.

## Summon fix (convent bell sisters)

The game commit is 6cf194f on tripo-rigs-abbess. Only her spawn path changed; the Penitent Sister mob is untouched.
- **Model:** the bell already called `penitent_sister`, not Luvart's `penitent_sister_summon`. That mob already wears the
  Third Circle model: `assets/models/third_circle/penitent_sister.glb` on Rig_Medium, scale 1.0, with its own clips.
  No other Penitent Sister model exists on any branch. A new test checks the model, the rig and the scale.
- **Pale flash removed:** the bell rang the sisters it had just raised, and the stock `hear_bell` lit their bodies
  pale yellow-white for 0.2 s. With her own look, the sisters rising now get the bell's charge without the flash. They
  come up dark out of her water pool, with no light, glow or self-lit surface.
- **No pop:** the rise clip was blended in from the standing idle. Its first frame is about 1 m under the floor, so the
  sister showed full height for a frame before she sank and rose. She now rises from the clip's first frame.
- **Showcase:** re-filmed as take u1s (r1s staging plus `--linger_convent_bell=1.6`). Both sisters rise and stay in
  shot for about 2 s before the cut (`tune5_retakes/summon_fix/showcase_rise_u1s_7.95-8.55s.png`).
  - The showcase sheet is re-made from u1s.
- **ba bell:** re-filmed as takes u2b (before: 6644946 clips and data, `ABBESS_FX=0`) and u2a (after), with the same
  linger. Its sheet is `sheets/convent_bell.jpg`; the before row shows the old pale flash at +1.2 s
  (`tune5_retakes/summon_fix/ba_bell_before_after_1.2-2.0s.jpg`).
- **Phone cut:** re-cut with only its bell section swapped to u2b (before) and u2a (after); every other move is still
  b1z8 vs f18. The after bell has no flash (`tune5_retakes/summon_fix/phone_bell_after_10.15-11.75s.jpg`). New contact
  sheet `abbess_phone_sheet.jpg` (two frames per part). Peak -2.0 dBTP.
- The other ba clips are unchanged.
- Peaks: ba bell -1.6, showcase -1.7 dBTP. Tests: her 14 groups plus vfx_abbess ALL PASSED (670 checks, --retries 0), 0 Parse/SCRIPT ERROR; import clean, md5 14/14.

## Tune 5 (after the coordinator's final re-check)

Game 36ccd7b on tripo-rigs-abbess. Her splash and vespers clips are re-keyed (bake k13); everything else is effects.
- The after side is the new take f18 (floor 12, seed 52, refectory, z8); the before side is still b1z8.
- The showcase is take s22 (hero hidden, `--clear=1`, death tiles from `death_pick`).
- Every `ba/` clip, the sheets, the phone cut and the showcase plus its sheet are re-cut from f18 and s22.
- Why takes f14 to f17 were redone is in `tune5_retakes/retakes.md`.
- This section is current where it differs from the ones below it.

### Re-cuts after the final check (no effect or code change)
- **ba splash and ba vespers** are re-filmed in a 2-move take each side: r2b before (6644946 clips and data,
  `ABBESS_FX=0`) and r2a after. Both are staged with `--face=-90 --gap=1.0`. Vespers is filmed first, then splash.
  - Before, at each cut her chase run took her about 4 m into the back wall. The crozier's top half went into it during
    the splash draw (0.45-0.85 s). Now she stands in open floor, side-on, and the crozier stays in the air
    (`tune5_retakes/recut/ba_splash_0.45-1.2s.jpg`).
  - Vespers now starts in a fresh scene, so the earlier move's dark disc no longer sits by the hero at 0-0.9 s
    (`tune5_retakes/recut/ba_vespers_0.1-0.9s.jpg`).
- **Showcase:** re-filmed as take r1s with `--back=-2` (her spot 2 m toward the camera); floor 12, seed 52 and the
  refectory are kept. She now dies in open floor; before, her legs ended in the pillar base
  (`tune5_retakes/recut/showcase_corpse_s22_vs_r1s_38.4-39.6s.jpg`, top s22, bottom r1s).
  - The showcase sheet is re-made from r1s.
- The phone cut and the other ba clips are unchanged.
- **ba splash re-framed:** re-filmed as takes r3b and r3a with the same staging plus `--focus_up=1.3`, which moves the
  camera centre about 1 m up-screen. The whole water fan, from the crook to the hero, is now inside the frame at the
  strike (`tune5_retakes/recut/ba_splash_strike_1.1-1.3s.jpg`). Its peak is -5.3 dBTP.
- Peaks: ba vespers -1.9, showcase -1.7 dBTP.

### 1. Flood target disc (flood about +0.5 to +2.2)
- **Cause:** her flood warnings were stock `Telegraph` circles. In its subtle mode the shader draws a feathered fill and
  a rim, and several of them overlap on the hero. Even recoloured dark blue, that read as a UI reticle.
- **Fix:** in her code only, `AbbessFx.flood_warn` re-skins each of her flood telegraphs (`FloodWarnDrive`). Each one
  is now a dark patch of gathering water with a ragged spreading edge, no rings and no rim. It reads the telegraph's own
  age and length.
- The stock Telegraph is untouched. With the patterned (accessibility) setting on, her warnings keep the stock pattern.
- Test: every flood warning carries the re-skin unless patterns are on (18 of 18).

### 2. Flood columns (flood +1.6 to +2.6)
- **Cause:** `VFX_Abbess_Flood_Fall` dropped thin dark sprites from 6 m up. They ran over the wall tops and into the
  void at the top-left (Tune 4's take f13 at about 31.6 s).
- **Fix:**
  - The recipe's 6 m `Falling water` and `Falling core` are removed. It keeps 10 drops from 2.2 m.
  - The water is now `AbbessFx.FloodColumn`: a 2.4 m column of two sheets facing the camera. It is murky teal with a
    lighter teal mid-tone edge (0.24, 0.40, 0.42), not white, and fades out at its top.
  - At its foot are soft round foam puffs. After f14, the banded edges and square foam cards were softened.
  - The 2.4 m column stays under the wall tops at z8.
- Test: one column per circle, the tallest 2.40 m (2.5 m allowed).

### 3. Vespers (vespers +0.4 to +4.5)
Each of the 12 bell strokes (`AbbessFx.vespers_stroke`) now draws three things:
- The bell's motes, as before.
- `MoteRing`: 44 drowned-green motes on a ring 1.0-1.25 m across. They rise from hip to head height around her body,
  and 10 more rise at the bell. After f14 the ring was made larger, with more motes and more alpha.
- A faint dark-water ripple on the floor (`ClipBand`, dark mode). It is near-black water at alpha 0.5 or less, with no
  pale rim and no bullseye, and it lives 0.34 s, shorter than the 0.356 s between strokes.

The clip now has two slow bows between strokes (`vb_bow`): lean 3, chest 6, head 16 deg. The wrist stays within ±25 deg.
A stronger bow (x1.6) put the crozier through the skirt, so it is x1.0.

Test: 12 strokes give 12 pulses, 12 rings and 12 ripples; the ripple is dark and shorter than a stroke gap.

### 4. Splash windup and fling (splash +0.3 to +1.3)
- **Windup cause:** the old dip hung the forearm down, so the shaft lay forward at hip height and the crook dipped
  toward the floor.
- **Windup fix:** a new draw (`sp_draw`) carries the crozier up and out at her right side. The crook stays at or above
  shoulder height for the whole windup (2.4-3.1 m in the bake) and never points at the floor.
- **Fling fix:** the throw (`sp_throw`) goes forward and up toward her front.
- **The water.** It leaves the crook as a new GDScript `AbbessFx.WaterFan`, which replaces the Effekseer Spray on the
  splash.
  - Three takes (f15 to f17) could not aim the Effekseer Spray's fan at the hero by setting its rotation.
  - The WaterFan is placed at the crozier head and aimed with `look_at` at the hero's circle.
  - It is a torn sheet of murky teal water, lighter teal (not white) along its leading edge, with 26 droplets flying
    out and falling. It is unshaded and depth-tested, and gone in 0.5 s.
  - The Spray effect is still used for the flood's call (thrown up).
- **Aim checked:**
  - `tune5_retakes/abbess_waterfan_4sides.jpg`: the fan at the game camera for a foe on four sides of her. It is off by
    0.00 deg on each side.
  - In f18 at 11.55 and 11.65 s the fan runs from the crook down onto the hero's circle
    (`tune5_retakes/f18_splash_fan_11.45-11.75s.jpg`).
- Test: from the crozier head (gap 0.000 m), the fan is thrown at a foe at 0/90/180/270 deg within 3 deg.

### 5. Hook pull streak (optional)
`PullStreak` is now a wake, not a bar:
- soft Gaussian edges and feathered ends;
- noise-torn gaps;
- 24 segments with a wavering width and a slight sideways drift.

### Clip gates (bake k13; only splash and vespers changed)
- Bake: CAPWARN 0.
- cmpclips against k11: splash 1.308 m, vespers 0.171 m, every other clip 0.00000 m.
- Prop gate (all 15 clips): THROUGH none, FLOOR_TOTAL 0.

| gate | splash | vespers |
|---|---|---|
| abgate under8 / past-cap | 0 / 0 | 0 / 0 |
| head-crozier | 0.437 m @ f57 | 0.291 m @ f104 |
| slide | 0.0 | 0.0 |
| limb, failing (pair, frame) | 20 (worst 2.7 cm; k11 11) | 33 (worst 3.9 cm; k11 23) |
| pops | handslot.r 0.143 m @ f48, start of the fling (k11 0.126) | 0.029 m or less |

- Limb failures are shallow sleeve-to-trunk contacts.
- Strut fails 0. Keys: FLAGGED > 0.9 0.
- Weapon: the crook never tips toward the floor in either clip.
- Events re-derived (`guardian_events.py`):
  - Splash: cast 0.267, swish 0.583, whoosh 0.633, hit 0.917, step_r 0.933. The game strikes at 0.7 of the clip
    (0.91 s), on the hit.
  - Vespers: unchanged.

### Tests (Tune 5)
Her 14 groups plus `vfx_abbess` (`--retries 0`) on 36ccd7b: **ALL TESTS PASSED, 668 checks**. The logs have
0 `Parse Error` and 0 `SCRIPT ERROR` (grepped). Godot import is clean (0 SCRIPT ERROR) and the md5 check is 14/14 ok.
The run logs freed-lambda errors from evelyn_judged's effects, not hers; they were there before this round.

### Peaks (Tune 5)
True peak, measured after encoding (`lim.py`, 4x oversampled), every file under -1.5 dBTP:

| file | dBTP |
|---|---|
| ba/abbess_baptism_z8.mp4 | -2.4 |
| ba/abbess_bell_z8.mp4 | -1.8 |
| ba/abbess_bellall_z8.mp4 | -1.7 |
| ba/abbess_flood_z8.mp4 | -1.9 |
| ba/abbess_hook_z8.mp4 | -1.9 |
| ba/abbess_sink_rise_z8.mp4 | -2.7 |
| ba/abbess_splash_z8.mp4 | -1.8 |
| ba/abbess_vespers_z8.mp4 | -12.9 |
| abbess_phone.mp4 | -1.7 |
| abbess_showcase.mp4 | -1.6 |

### Evidence (full-size frames, `tune5_retakes/`)
- `abbess_waterfan_4sides.jpg`: the fan's aim from four sides.
- `f18_splash_fan_11.45-11.75s.jpg`: the fan going at the hero in the take.
- `f18_s22_flood.jpg`: the flood warnings as dark water and the columns (f18 30.4 / 31.0 / 31.6 s, s22 30.3 s).
- `f18_vespers_hook.jpg`: the vespers ring (23.95 / 24.3 s) and the hook wake (4.6-4.9 s).
- The retake crops from f14 to f17.

## Tune 4 (after the coordinator's Tune 3 check)

Game 3b672bd on tripo-rigs-abbess: effects only, her clips are not changed (bake k11). The after side is the new take f13
(floor 12, seed 52, refectory, z8); the before side is still b1z8. The showcase is take s17 (hero hidden, `--clear=1`).
Every `ba/` clip, the sheets, the phone cut and the showcase plus its sheet are re-cut from f13 and s17, because the hook
and vespers tiles change. This section is current where it differs from the ones below it.

### 1. Hook: the water crook never stands alone (hook +0.95 to +1.2)
- **Cause:** `WaterCrook` read the crozier head in `_process`, before her bones were posed for the frame. On the fast
  pull-back its root was drawn a frame behind the crook. It then took 0.5 s to haul back (eased, the far end lingering
  at the hero), so a thin line stood over the hero after she pulled the crozier back.
- **Fix:**
  - Its root is re-read from the crozier head every frame. It is also rebuilt just before the frame is drawn
    (`RenderingServer.frame_pre_draw`), when her bones have their final pose.
  - When the pull-back starts (0.22 s after the throw), the far end runs back along the line into the crook in
    0.15 s (`BACK`), and the curl shrinks with it. It fades over the last half of that and is gone 0.37 s after the throw.
- The trail and the pull streak are unchanged.
- **New checks:**
  - She moves 0.1 m a frame; on every frame the root is within 0.05 m of the crook (measured 0.021 m).
  - It is gone after 0.37 s, and its tip is 0.18 m from the crook at the end of the haul.

### 2. Vespers: one pulse per stroke, measured
- **Why Tune 3's test said 5 strokes and 10 pulses:**
  - **5 strokes** was the test, not the effect: it played only 0.7 s of the clip (keys 0.42 to 0.62).
  - **10 pulses** was double firing: the test's earlier `vespers()` call left a second stroke driver alive, and both
    fired on every key. In the game only one prayer runs at a time, but nothing guarded it.
- **Fix:**
  - `vespers()` now frees any earlier `VespersStrokes` on her, so there is one driver per prayer.
  - The driver fires one pulse for each stroke key passed in a frame, instead of at most one a frame.
  - `AbbessFx.motes_thrown` counts the pulses.
- **The test** plays her vespers clip the way the game does (`play_once`, sought to 0.415) through to the end. It asserts
  exactly 12 strokes and 12 pulses for the 12 stroke keys, one driver, and each pulse starting at the bell (farthest 0.03 m).
- **In the take:** from f13's FIGHTLOG, the clip runs past all 12 stroke keys (to 0.981 of the clip), at vespers +0.45, 0.80, 1.15, 1.52,
1.87, 2.22, 2.59, 2.94, 3.29, 3.65, 4.00 and 4.35 s. That is one pulse about every 0.35 s.

### Tests (Tune 4)
`vfx_abbess` (`--retries 0`) on 3b672bd, run twice: **ALL TESTS PASSED, 33 checks** both times. The logs have
0 `Parse Error` and 0 `SCRIPT ERROR` (grepped), and no freed-lambda errors.
- The Tune 3 trail check was flaky: one run measured 0.72 m against its 0.70 m limit.
  - **Cause:** it moved her and then waited 3 frames before measuring.
  - **Fix:** it now measures first, against where she stood when the trail last drew, then moves her. Its limit is now
    REACH + 0.05 m (measured 0.62 m and 0.64 m).
- Godot import is clean (0 SCRIPT ERROR); the md5 check is 14/14 ok.

### Peaks (Tune 4)
True peak, measured after encoding (`lim.py`, 4x oversampled), every file under -1.5 dBTP:

| file | dBTP |
|---|---|
| ba/abbess_baptism_z8.mp4 | -1.8 |
| ba/abbess_bell_z8.mp4 | -1.6 |
| ba/abbess_bellall_z8.mp4 | -1.9 |
| ba/abbess_flood_z8.mp4 | -6.3 |
| ba/abbess_hook_z8.mp4 | -1.8 |
| ba/abbess_sink_rise_z8.mp4 | -1.7 |
| ba/abbess_splash_z8.mp4 | -2.4 |
| ba/abbess_vespers_z8.mp4 | -1.9 |
| abbess_phone.mp4 | -2.1 |
| abbess_showcase.mp4 | -1.6 |

## Tune 3 (after the coordinator's full-size check)

Game 60f1385 on tripo-rigs-abbess: effects only, her clips are not changed (bake k11). Every `ba/` clip, every sheet,
the phone cut and the showcase are re-cut. The after side is the new take f12 (floor 12, seed 52, refectory, z8); the
before side is still b1z8. The showcase is take s16 (hero hidden, `--clear=1`; death tiles from `death_pick`). This
section is current where it differs from the ones below it.

### 1. Hook: the crozier trail stays on the crozier (hook +0.8 to +1.1)
- Before: `AbbessFx.CrookTrail` kept 0.26 s of the crook's path and, after its life ended, stopped sampling and let
  the old samples hang for 0.26 s. On the fast whip at +0.95 to +1.1 its three strands were left behind in world space,
  as long thin teal lines standing up off the top of the frame (f11 frames show it).
- Now:
  - it keeps only the last 0.17 s of the head's path (`KEEP`);
  - any sample more than 0.6 m from the head as it is now is dropped, with every older one, and the kept path is cut
    at 0.6 m long (`REACH`);
  - after its life it keeps following the head and fades out in 0.1 s (`FADE`), so nothing is left in the air.
- The WaterCrook and the pull streak are unchanged. The one lash still seen between the crook and the hero at
  +0.9 to +1.1 is the WaterCrook, which starts at the crook every frame.
- Checked on full-size frames of f12 at hook +0.80, +0.85, +0.90, +0.95, +1.00, +1.05 and +1.10. No strands stand in
  the air; f11 had them on every frame from +1.0 on.

### 2. Vespers: each bell stroke throws a pulse (vespers +0.4 to +4.5)
- New `AbbessFx.VespersStrokes` watches her vespers clip. As it passes each of the clip's own 12 stroke keys
  (0.42, 0.47, ... 0.97 of the clip, as keyed in gmoves' vespers), it throws a `BellMotes` pulse at the bell.
- A pulse is 22 drowned-green motes and drips. The motes are round, thrown out about 0.15-0.3 m and slowed by the air.
  The drips are teardrops falling off the bell. They are drowned green (0.27, 0.43, 0.28) over a dark core (0.07, 0.14, 0.09),
  see-through, and gone in 0.75 s.
- No white, no glow, no light on her. They are unshaded, depth-tested and alpha-blended, and the strokes alternate
  sizes 1.0 and 0.85. The clip is not changed.

### Tests (Tune 3)
`vfx_abbess` (`--retries 0`) on 60f1385: **ALL TESTS PASSED, 31 checks**, 0 SCRIPT ERROR, 0 Parse Error. The run is
the parse check too: it compiles abbess_fx.gd and run_tests.gd, and the log was grepped for `Parse Error`.
- New checks:
  - She is moved 0.12 m every 3 frames through the trail's life and its fade. Each kept sample stays within
    REACH + 0.1 m (0.7 m) of the crook as it is now, and none is older than 0.2 s (measured: farthest 0.66 m, oldest 0.14 s).
  - The trail is gone soon after the throw.
  - Her vespers clip played from 0.415: each bell stroke throws a pulse (5 strokes, 10 pulses), and the pulse starts at
    the bell (0.02 m).
- Godot import is clean (0 SCRIPT ERROR); the md5 check is 14/14 ok.

### Peaks (Tune 3)
True peak, measured after encoding (`lim.py`, 4x oversampled), every file under -1.5 dBTP:

| file | dBTP |
|---|---|
| ba/abbess_baptism_z8.mp4 | -2.3 |
| ba/abbess_bell_z8.mp4 | -2.6 |
| ba/abbess_bellall_z8.mp4 | -1.6 |
| ba/abbess_flood_z8.mp4 | -1.6 |
| ba/abbess_hook_z8.mp4 | -1.9 |
| ba/abbess_sink_rise_z8.mp4 | -2.5 |
| ba/abbess_splash_z8.mp4 | -1.7 |
| ba/abbess_vespers_z8.mp4 | -1.8 |
| abbess_phone.mp4 | -2.1 |
| abbess_showcase.mp4 | -1.8 |

## Tune 2 (after the coordinator's second z8 check)

Game 7d0eea7 on tripo-rigs-abbess. Every `ba/` clip, every sheet, the phone cut and the showcase are re-cut. The after side
is the new take f11 (floor 12, seed 52, refectory, z8); the before side is still b1z8. The showcase is take s15 (hero
hidden, `--clear=1`). This section is current where it differs from the ones below it. Times are seconds after each
move starts in f11, as on the sheets.

### Blocks
1. **Rise drops: fixed** (sink_rise +2.9 to +3.35).
   - The eruption drops are now teardrop streaks. They are drawn as camera-facing strips stretched along their
     velocity, with a round head and a thin tail.
   - Colour is murky teal-grey, translucent (alpha 0.5-0.78 per drop), and a third of them are darker.
   - No square cards. Nothing bright cyan: the shell sheen is (0.2, 0.38, 0.42).
   - The Effekseer `Rise` recipe's burst and spray sheets are recoloured to murky teal too.
2. **Flood discs: fixed** (flood +0.2 to +2.5).
   - Her safe discs (`AbbessFx` `WaterDisc`, her code only) are now dark water patches: a noisy murky-teal fill, a
     ragged soft edge, a soft rim and no concentric rings.
   - The pale cream fill and the red bullseye are gone.
   - The falling columns (`VFX_Abbess_Flood_Fall`) are murky teal (58,96,106) over a dark core (28,50,58).
   - After the review, the crash ripple, glint and glow were also darkened. They had read as a pale target ring.
3. **Bell vs bellall: fixed.**
   - convent_bell is LOCAL: a peal at the handbell (plus a softer second peal 0.22 s later), and a dark water pool
     (`well()`, 2.6 s) under each sister as she rises. No floor ring (the test now checks that the bell draws no
     `ClipBand`).
   - bellall keeps its big wall-cut ring wave (bellall +1.0 to +1.8).

### Should fix
4. **Vespers: re-keyed** (vespers +0.4 to +4.8).
   - She plants the crozier, raises the bell out at her left side at shoulder height, and rings it in 12 strokes
     (0.42-0.97 of the clip). Each stroke swings the arm and tips the bell, and her body sways with the strokes
     (lean, chest, head and turn).
   - The first full bake had the bell tipping back into her own forearm, which the prop gate caught (536 faces at f90).
     The wrist range is now -25..+25 deg.
   - After the review said it still read as a held pose, the stroke reach (x2.5) and the sway (x2) were raised. The
     crozier then crossed its forearm at f165, so the sway was set to x2.0.
5. **Splash: crown added.** `AbbessFx.crown()` is a lathed 3D water crown of 14 teeth with thrown tip drops, lit water
   (no emission glow), FloorClip'd and centred on the target (splash +1.1 to +1.5). It rises in 0.13 s, holds, then
   falls. This is the same idea as the Inquisitor's crown; his files are untouched.
6. **Hook: crozier kept and water crook added.**
   - The draw is re-keyed. The crozier is drawn up and out at her right side, a little before her, instead of behind
     her back, where her body and the wall hid it. It is visible on every frame (hook +0.15 to +0.9).
   - `AbbessFx.WaterCrook` is a murky water lash with a hooked curl. It shoots from the crozier head to the caught hero
     (or to the first wall along her aim) and retracts.
   - The pull streak and the trail are murky teal ((0.05,0.11,0.13) to (0.2,0.37,0.41)), and the `Hook` recipe's
     lash, pull and foam are recoloured to match.
7. **Sink: whirlpool follows her.**
   - Every frame, the whirlpool and the Effekseer sink handle follow her hips bone.
   - Its radius grows so that the crook and the ferrule both lie inside it, up to 2x the base radius. After the review,
     the cap went from 1.6x to 2.0x.
   - A near wall still bounds it, so in a tight corner the crook can reach past the rim.
8. **Baptism: font and knock.**
   - A tall crown with a 1.9 m water column (the font) rises at the hero (baptism +1.0 to +1.5).
   - Her knock: after the review, `baptism()` also calls `knock()`, so water jumps off the stone under the crozier's
     butt at her end (a 0.63 m crown plus the Knock effect). Before, the knock crown played only on the bell move, and
     at 0.42 it did not read.

Rules held: every effect starts at its casting part, is real 3D, depth-tested and FloorClip'd. Nothing is pure white or
bright cyan, and she never glows (no light, and the crown water is lit with almost no emission). The stock red telegraphs
stay.

### Vespers and hook gates (final bake k11)
- Bake: CAPWARN 0.
- cmpclips against the Tune 1 bake k7: every clip 0.00000 m except abbess_hook (1.328 m) and abbess_vespers (1.447 m).
  Every other clip is bone-identical.
- Prop gate including 8 cm clearance:
  - All 15 clips: under8 0, past-cap frames 0, THROUGH none.
  - hook: head-crozier 0.192 m.
  - vespers: head-crozier 0.354 m and head-bell 0.435 m.
  - FLOOR_TOTAL 0.
- Strut fails 0. Slide 0.0 on hook and vespers.
- Limb: LIMB_TOTAL 730 (k7 879).
  - hook 13 (k7 15). arm_l>trunk went from 8 to 12 frames, all at the rest pose at the start (worst 4.3 cm at f0).
  - vespers 23 (k7 170).
- Pops: hook handslot.r 0.147 m (k7 0.208), vespers handslot.l 0.026 m (k7 0.006; the bell strokes).
- Keys: FLAGGED > 0.9 0.
- Weapon up: the crozier is held up at her side through the hook draw and planted upright through vespers.
- Events re-derived (`guardian_events.py`). Vespers is unchanged. Hook loses only its f1 whoosh, now that the draw no
  longer swings behind her.

### Self-review (section 13): one fresh reviewer, given only the sheets, the gate pages and the checklist
The reviewer saw take f9 (k10 clips); the fixes are in k11 and the final take f11. I checked each flag in the frames myself:

| flag | verified | fix |
|---|---|---|
| Vespers reads as a held pose | real: the strokes were too small at z8 | reach x2.5, sway x2.0 (k11), re-gated |
| Sink: crook head past the whirlpool rim | real, near a wall | cap 1.6x to 2.0x; a near wall still bounds it (FloorClip) |
| Baptism: no knock at her end | real: baptism never called the knock | `baptism()` now calls `knock(g, 0.9)`; knock crown 0.7, height 0.85 |
| Flood: pale ring or target under the hero at the crash | real: the Flood_Fall ripple, glint and violet glow | ripple (44,82,92) at alpha 200, glint and glow darkened |
| Bell: no sister pool seen; sisters near-white | pool is there (dark patch where she rises, bell +1.5 to +1.9); the sisters are the mob's own model | none (out of her scope) |
| Bellall ring lavender | it is her stock force ring (violet underlay), unchanged by the brief | kept |
| Hook crook close to the veil at yaw 90 | gate: head-crozier min 0.192 m, under8 0 | none |
| Death: under 1.4 s on the body | not real: the sheet only picks 2 tiles; the take holds about 2.0 s after landing (land +1.85, end +3.82) | none |
| Key silhouettes vespers vs bellall alike | partly: both hold the bell out; vespers now rings and sways, bellall is a single raise | none |
| Hero tinted red or blue on hits | the hero's hit flash, not hers | none |

### Tests (Tune 2)
Her 14 groups plus `vfx_abbess` (`--retries 0`) on 7d0eea7: **ALL TESTS PASSED, 658 checks**, 0 SCRIPT ERROR.
- New and changed vfx_abbess checks:
  - the convent bell draws no floor ring;
  - a sister's water pool appears where she rises;
  - water crowns appear at the splash and the font spots;
  - a water crook appears on the hook;
  - the whirlpool is centred on her body.
- Godot import clean; md5 check 14/14 ok.

### Peaks (Tune 2)
True peak, measured after encoding (`lim.py`, 4x oversampled, ceiling -1.6), every file under -1.5 dBTP:

| file | dBTP |
|---|---|
| ba/abbess_baptism_z8.mp4 | -2.8 |
| ba/abbess_bell_z8.mp4 | -2.5 |
| ba/abbess_bellall_z8.mp4 | -1.8 |
| ba/abbess_flood_z8.mp4 | -1.9 |
| ba/abbess_hook_z8.mp4 | -1.9 |
| ba/abbess_sink_rise_z8.mp4 | -1.7 |
| ba/abbess_splash_z8.mp4 | -1.8 |
| ba/abbess_vespers_z8.mp4 | -13.1 |
| abbess_phone.mp4 | -1.9 |
| abbess_showcase.mp4 | -1.8 |

Showcase death: the tiles come from `contact_sheet.death_pick` (mid-fall +1.73 s, on the ground +2.43 s). She lands at +1.83 s and the take ends at +3.82 s, so the cut holds about 2.0 s on the body.

## Tune 1 (after the coordinator's z8 check of 31aa5b1)

Game c8f4663. The `ba/` clips, sheets, phone cut and showcase are all re-cut from the new takes: f6 for the after side
(before is still b1z8) and s10 for the showcase. The sections below this one describe the fix round; where they differ,
this section is current.

1. **Rise (blocked): fixed.**
   - She now comes up in an eruption that reads by shape (`AbbessFx.Eruption`, a real 3D mesh, depth-tested, unshaded,
     no light).
   - Three open shells of murky teal-black water burst up round her: 0.5, 0.8 and 1.1 m across, rising to 1.5, 1.2 and
     0.8 m, with ragged crowns and teal sheen streaks. They rise in 0.16 s, hold, then fall back.
   - 56 drops are thrown up off the crown and fall back under gravity, each a streak stretched along its flight.
   - A dark wet patch is left on the floor (`WaterDisc`, 3.5 s), and the habit drips are kept.
   - Her model now comes up from 1.4 m below the floor over 0.28 s, so she rises out of the water instead of appearing.
     The floor hides the part still below it.
   - **The faint red ring was hers:** her rise warning in `abbess.gd _update_burrow` used the stock red. It is now dark
     water blue (`FLOOD_WARN`), as in the flood fix.
2. **Sink: fixed.**
   - `AbbessFx.Whirlpool` is a dark water disc (about 1.7 m radius, kept on the floor) with teal spiral arms turning
     inward over black and a black throat at the middle.
   - A raised teal lip, 0.16 m at the crest, ripples round it. The whirlpool opens in 0.25 s and closes in over its
     last 0.45 s.
   - She now visibly goes down through it: her model sinks 2.4 m over 0.6 s and the floor hides her below it. Her clip
     is unchanged; only the model's height is tweened.
   - The Effekseer spiral, motes and bubbles stay on top.
3. **Hook ribbon: fixed.**
   - The CrookTrail is now 3 thin strands along the head and the upper shaft. Each strand tapers to about 15% of its
     width at the tail and fades along its length.
   - The strands always face the camera, and the sampled arc is smoothed (Catmull-Rom, 4 steps per frame), so they
     follow the crozier's swing in a soft curve. Nothing reads as a flat bent strip now.
4. **Vespers (optional): done.** The wide cloud is cut: the haze is half the count, smaller and lower alpha. The motes
   are gathered round her and the bell (80 motes in place of 56, a little larger), and the hand motes are a little
   larger.
5. **voice_death_wake_abbess: no request.** In `data/voice_script.json`, `death_wake_abbess` has `"voice": "king"`.
   It is the narrator's after-death line about her ("The Abbess rang and every sister came running..."), like every
   other `death_wake_*` line, not a line in her old voice. Re-recording it in Lily would put her voice in the King's
   mouth, so it is left as it is.

Tests (Tune 1): her 14 groups plus `vfx_abbess` (`--retries 0`) on c8f4663: **ALL TESTS PASSED**, 653 checks, 0 SCRIPT ERROR. The 2 new checks: she rises in a crown of dark water and leaves a wet patch; she sinks through a whirlpool at her feet.

## The 8 items: before and after

1. **Hook.** Before: the only read was a thin teal streak at the hero.
   After:
   - The crozier's head trails drowned-teal water through the windup and the throw (`AbbessFx.CrookTrail`). It is a real
     3D ribbon, depth-tested and unshaded (no light), running from the crook 0.75 m down the shaft and sampled at the head
     every frame. It fades 0.2 s behind the head and ends 0.2 s after the strike, so it does not hang in the air after
     the crozier comes back.
   - The pull is a teal streak on the floor along her aim (`AbbessFx.PullStreak`). Its far end starts at the line's end
     and is drawn back to her feet over 0.5 s (0.95 m wide, teal over dark). Water streaks also race back along the line (Hook recipe, `Pull water`).
   - The outward lash is kept.
2. **Vespers.** Before: nearly invisible, a faint violet halo that read as a red ring on this floor.
   After:
   - The halo is gone. A low haze of drowned teal-green water rises round her, over a dark disc and a teal band, with
     drowned-green motes drifting up.
   - Her handbell and her crozier hand each carry their own motes, haze and drips (new `VFX_Abbess_Vespers_Hand`, kept on
     the bell and on the hand through the hold, freed with the floor's).
   - Nothing is white.
3. **Baptism.** Before: only a faint pale ring (the pool decal and the geyser columns hardly showed).
   After: a font of murky grey-blue water, a solid disc (new `disc()` helper) with a deeper middle and a thick dark teal
   rim. Dark-cored teal water spikes are thrown up, and teal drops and bubbles rise out of the pool while you are held.
   The pale ripple and the wax glint are removed.
4. **Splash.**
   - Before: pale-white crystal spikes. After: murky teal water spikes, each layer paired with dark cores
     (`Crown` + `Crown cores`).
   - Before: pale-white outline rings. After: her own teal rings, thick and low alpha over a dark rim (`water_ring()`).
   - The lingering pool's warning mark was the pale `#8fb8d8`. It is now her teal `#2e7484` (data/mobs.json
     minibosses.abbess abilities.abbess_splash.color, her data only).
   - Drops and mist across all her effects are now murky teal-grey instead of pale silver (`water_ramp`, `droplets`,
     `mist`).
5. **Flood.**
   - Safe spots: before, cream outline rings (`Effects.ring`, a UI reticle). After, filled teal discs at low alpha with a
     darker rim (`AbbessFx.WaterDisc`, no wider than the floor there).
   - **The big red disc under her at +1.8-2.2 s was hers.** It was her flood's danger warnings: `abbess.gd _flood_tele`
     draws each circle as a stock `Telegraph` with the stock saturated red `Color(1.0, 0.12, 0.05)`, and several land
     round her. They are now dark water blue (`AbbessFx.FLOOD_WARN`, 0.12/0.42/0.6). The Telegraph shader, its patterns
     and the player's telegraph-colour setting still apply.
   - The rain streaks are unchanged.
6. **Bellall.** Before: the violet bands (an Effekseer ring, which cannot be cut) crossed the walls into the void.
   After:
   - Her rings are `AbbessFx.ClipBand`, a floor annulus cut at the walls. There are 96 rays from the centre at
     FloorClip's height against the walls' layer.
   - Each ray is also held to the nearest wall of its +-5 neighbours, so a ray through a doorway behind her does not
     paint the passage beyond.
   - This is her code only: `abbess.gd _fire_ring` calls `AbbessFx.ring`. The shared `first_guardian.gd` hellring is
     untouched, and `VFX_Abbess_Toll_Ring` is removed.
   - The convent bell's toll ring uses the same cut band.
7. **Sink and rise.** Before: the sink used the bell's violet closing rings, and the rise read as plain water.
   After:
   - **Sink:** a whirlpool. Teal and soft black spiral arms turn inward over a black pool, a dark funnel draws down, and
     teal motes and bubbles are pulled under. There is no violet. The wake under the floor is teal too.
   - **Rise:** a burst of dark water thrown out round her (dark and teal spikes, dark spray, a black pool, thick teal
     rings). There is no column round her body (a column tinted her habit, which read as a glow).
   - **Drips:** water runs off her habit as she comes up (new `VFX_Abbess_Drips`, kept on her body).
   - The sink and the rise share the teal and black, so they read as one move and not as the bell's violet.
8. **Convent bell.** The ring at bell +1.30 s was the Peal. It was already kept on the bell every frame (it follows the
   handbell's mesh centre as she swings it up and behind her), but at 1.3 m and 1.9 m it hung in the air like a reticle.
   It is now 0.55 m and 0.85 m, tight round the bell. The toll band on the floor is cut at the walls (item 6).

Rules: every effect starts at the casting part or on the floor where her water lands. Everything is depth-tested. Warnings
and rings are cut at the walls. No Light3D and no light flash. The near-white glints and flashes are now dim wax or teal,
and the tests check that there is no pure white.

## Voice: her 2 older lines re-recorded in Lily

- Request: builds `claude/project-thread-mccams` dba233a (`audio_req/abbess_voice3/abbess_voice3.json`). Voice Lily
  `pFZP5JQG7iQjIQuC4Bku`, eleven_v3, 3 takes each, short tags. Full text is from data/voice_script.json.
  - `abbess_bark`: "[cold, devout] Kneel, child. The water is only cold at first."
  - `death_abbess_back`: "[cold, admonishing] You left your cell without leave, child. The bell calls you back."
- The coordinator ran the TTS (takes abce268, `audio_req/abbess_voice3_out/`). Nothing on this PC called an API.
- Picked by measurement (`vox_import3.py`): no clipping, no gap over 0.6 s (a read-aloud tag shows as a long gap), then
  loudest. Trimmed to speech (-42 dB gate, 30 ms lead, 120 ms tail), then her voice_fx and loudnorm -19 LUFS / -2 dBTP.

| line | takes (speech s, longest gap s, rms dB) | picked | in game |
|---|---|---|---|
| voice_abbess_bark | t0 0.06-4.00, gap 0.48, -17.3; t1 0.08-4.22, gap 0.74, -17.8; t2 0.08-4.62, gap 0.78, -20.5 | t0 | 4.55 s, peak 0.71 |
| voice_death_abbess_back | t0 0.04-4.32, gap 0.50, -15.1; t1 0.16-4.88, gap 0.50, -17.0; t2 0.12-5.44, gap 0.64, -15.2 | t0 | 4.93 s, peak 0.71 |

- The files keep their names (`assets/audio/voice_abbess_bark.mp3`, `voice_death_abbess_back.mp3`), so data/voice_lines.json
  needs no change. The raw takes replace `tools/voice/raw/abbess_bark.mp3` and `death_abbess_back.mp3`.
- `voice_death_wake_abbess` was not in the request and is still the older voice.

## Self-review (section 13): one independent reviewer, given only the sheets and the checklist

A fresh agent that had not seen the code reviewed take g3 (the first full after-take) against the 8 items and the rules.
It passed baptism, splash and the convent bell. It marked vespers borderline, hook, flood and sink/rise weak, and
bellall a FAIL. I checked each flag in the frames myself, fixed the real ones and recorded again (f5, s9):

| flag | verified | fix |
|---|---|---|
| Bellall: violet band over the far wall top and in the passage beyond (+1.4 to +2.0 s) | real: rays went out through a doorway gap behind her | each ray held to the nearest wall of its +-5 neighbours; in f5 the bands stay on her floor |
| Hook: the ribbon hangs in the air after the crozier returns, with a hard kink | real | trail ends 0.2 s after the strike and fades in 0.2 s |
| Hook: the pull does not visibly link the hero to her | real (only Effekseer sparks) | new `PullStreak`: a wide teal floor streak from the line's end drawn back to her feet |
| Flood: safe-disc fill near invisible; danger discs still maroon-red | real | safe fill alpha 0.38 to 0.55; `FLOOD_WARN` now dark water blue |
| Rise: no visible burst; her habit tinted teal | real (the column washed her body) | column removed; spikes thrown out round her; larger drips |
| Sink: hard-edged black wedges | real | black arms at lower alpha and narrower |
| White star sparkles at the crozier and bell; pale grey mist | real (the wax `glints`, the `flash` glints, the grey `mist`) | glints dim teal-violet; flashes dim wax (150,132,92,150); mist teal-grey |
| Vespers haze not clearly from her hands; tints her | partly | hand haze lighter and smaller; the hand motes stay. Still the weakest read |
| Death looks the same before and after | true, out of scope | stock death effect; listed below |
| The Penitent Sisters render as pale cream ghosts | true, not her effect | the mob's own model; listed below |

## Tests

Her 14 groups plus `vfx_abbess` in one run (`--retries 0`), on 31aa5b1: **ALL TESTS PASSED**, 651 checks, 0 SCRIPT ERROR.
The groups: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips, clip_events,
guardian_death_props, second_circle_guardians, second_circle_movesets, third_circle_mobs, third_circle_guardians,
third_circle_movesets, vfx_abbess. `vfx_abbess` checks the wall-cut rings stop at the walls, the hand motes, the drips
and that the crook trail follows the crozier head. After the import the 14 effect md5s matched.

## Peaks

True peak, measured after encoding (copied `lim.py`, 4x oversampled), every clip under -1.5 dBTP:

| clip | dBTP |
|---|---|
| ba/abbess_baptism_z8.mp4 | -1.80 |
| ba/abbess_bell_z8.mp4 | -1.80 |
| ba/abbess_bellall_z8.mp4 | -1.60 |
| ba/abbess_flood_z8.mp4 | -1.70 |
| ba/abbess_hook_z8.mp4 | -1.90 |
| ba/abbess_sink_rise_z8.mp4 | -1.90 |
| ba/abbess_splash_z8.mp4 | -1.90 |
| ba/abbess_vespers_z8.mp4 | -12.90 |
| abbess_phone.mp4 | -1.60 |
| abbess_showcase.mp4 | -1.70 |

## Known weak spots
- Vespers is still the softest read: drowned-green motes round her and the bell, no strong shape.
- The rise drops are small square-ish streaks up close (they read as spray at z8).
- The flood's danger discs are dark blue over a dark red floor, so they read less strongly than the stock red did. The
  telegraph-colour setting still overrides them.
- Her death is the stock death effect (gold sparks and red gib cubes), unchanged in this round.
- The summoned Penitent Sisters render as pale cream ghosts (the mob's own model and material, not her effect).
- The bellall and convent-bell rings share one violet band (by design: one bell, two sizes).

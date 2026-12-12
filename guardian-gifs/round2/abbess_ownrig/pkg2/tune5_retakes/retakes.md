# Abbess Tune 5: why f15, f16 and f17 were retaken

All takes: floor 12, seed 52, refectory, z8. The splash runs from 10.36 s in every take (strike at about +1.2 s = 11.55 s).
Crops are full-size frames from each take. The showcases s19 and s20 were recorded alongside f15 and f16 with the same
code. They were not the reason for any retake.

## f14 + s18 (bake k12): retaken as f15
Visual checks on full-size frames, against the brief's items:
- **Flood columns** (`f14_flood_columns_31.6s.jpg`, 31.6 s): hard banded column edges and square foam cards at the foot. Fix: softer column edge, round foam puffs (effect only).
- **Vespers ring** (`f14_vespers_ring_24.0_24.15s.jpg`, 24.0 and 24.15 s): the per-stroke mote ring was too faint to read at z8. Fix: 44+10 motes, radius 0.5-0.62 m, more alpha (effect only).
- **Splash windup** (`f14_splash_windup_10.8-11.55s.jpg`, 10.8-11.55 s): the crook swung back behind her during the draw, and the fling pointed toward the camera. Fix: re-keyed draw and throw (clip; bake k13, all gates clean).
- Hook wake was too faint after softening (effect only).

## f15 + s19 (bake k13): retaken as f16
- **Splash fling direction** (`f15_splash_fling_10.7-11.65s.jpg`, 11.55 and 11.65 s): the water fan left the crook toward
  screen-left, while the hero stands screen-down from her. Everything else checked out: the flood (`f15_flood_ok_31.6s.jpg`),
  vespers (`f15_vespers_ok_23.95-25.5s.jpg`) and the hook wake (`f13_vs_f15_hook_wake_4.6-4.9s.jpg`). The windup crook stays above shoulder height.
- Change: yaw +90 deg, assuming the fan is along the effect's local -X, plus the recipe's drops moved to -X.

## f16 + s20: retaken as f17
- **Splash fling direction** (`f16_splash_fling_11.2-11.65s.jpg`, 11.55 s): the fan now went screen-UP, away from the hero.
- Change: the recipe was reverted to HEAD and the yaw set to atan2(-dx, dz), on the theory that the handle mirrors yaw.

## f17 (last take, no showcase)
- **Splash fling direction** (`f17_splash_fling_11.2-11.65s.jpg`, 11.55 and 11.65 s): the fan goes screen up-left, still not toward the hero.
- That is the same failure for the third time. Three yaw formulas gave left, up and up-left, which no single mirror
  or axis-swap model fits. The aim is being worked out from guesses about the effect's axes, without a controlled render.

## Option (c): the GDScript water fan (before any new take)
`abbess_waterfan_4sides.jpg`: the new `AbbessFx.WaterFan` (it replaces the Effekseer Spray for the splash's fling) is
placed at the crozier head and aimed with `look_at` at a foe 4 m away on each of four sides of her (0/90/180/270 deg).
It is rendered at the game camera (orthographic, pitch -38, yaw 45) 0.22 s after the throw. The yellow dot is the crook,
the red capsule is the foe. All four fans go from the crook to the foe, and the measured throw direction is off by
0.00 deg on each side. The vfx_abbess test asserts the same within 3 deg.

## f18 + s22 (the one take after the water fan)
`f18_splash_fan_11.45-11.75s.jpg`: at 11.55 and 11.65 s the fan runs from the crook down onto the hero's circle. Passed;
no further take. The other items were checked on the same take: `f18_s22_flood.jpg`, `f18_vespers_hook.jpg`.

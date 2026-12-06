# Isaac VFX i2: sunburst from his chest in 3D, ray as a wide flash of light

This answers AMSA's review of round2/vfx/isaac. Game branch `vfx-isaac` at fc6e663, not merged.
"Before" is i1, the round AMSA reviewed. "After" is i2. Both are real-game captures with sound (`guardian_fight --mob=isaac --open=4 --face=0 --seed=11`), on the pale floor 1 at zoom 8 and the dark floor 7 at zoom 12.

- Phone: `isaac_i2_before_after.mp4` (11 MB). It plays sunburst then ray, before then after, first on the pale floor and then on the dark one.
- `clips/`: one before/after clip per attack and floor.
- `stills/`: `sunburst_origin_*.jpg` show the shafts leaving his chest. `*_strip_*.jpg` are timed strips.

## What changed
- **Sunburst.** The look is the same; the placement is fixed.
  - Each shaft now starts at his chest bone, not high up at the staff head.
  - Each shaft runs out low along its telegraphed lane to about 0.3 m over the floor, and a wall in the lane stops it there with its flash.
  - The real cause of the "wrong position / not 3D" look was that every Isaac effect was drawn on top of the room, because the Effekseer compiler's default is no depth test. Every Isaac effect now tests depth, so walls and bodies hide his light like any 3D object. The one exception is the wind-up glow at his chest, which would otherwise be hidden inside him.
- **Ray.** The thin beam is replaced by a wide flash of light from his chest.
  - It is a flat wedge, about 3.5 m across at the far end, white-hot at its heart and gold at its edges, over a dark umber body.
  - It opens with a bright ignition at his chest.
  - As it sweeps, every slice stays where it was and fades over about 0.6 s, so the telegraphed 120-degree cone fills with a fan of fading light. Sparks, burns and soot are left where it touches.
  - Damage area and timing are unchanged.
- **Wind-up.** The light gathers and flares at his chest, at 1.6x size so it reads at zoom 12.
- **Other attacks.**
  - Pages now leave from him, not from high up at the staff head.
  - Ring, brimstone impacts, rapture and sermon pillars were already on the floor; with the depth test they now sit in the room in 3D too. Brimstone still falls from high above, on purpose.

Open question, for AMSA and the coordinator: the ray is still a 2.4 s sweep. A single 0.5-0.8 s flash would mean changing its hold, from a swept line hitting over time to one hit over the whole cone. Per the coordinator's rule that was not changed without an OK.

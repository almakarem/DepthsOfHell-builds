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

---

# i3: the ray is one flash of light

The coordinator approved this change. Game branch `vfx-isaac` at a7f8712, not merged.

**For the phone:** `isaac_i3_before_after.mp4` (10.7 MB, 30 s, with sound). It shows sunburst then ray, each before then after, first on the pale floor at zoom 8 and then on the dark floor at zoom 12.
"Before" is aee5c69, the version AMSA saw in round2/vfx/isaac. "After" is i3, which includes the i2 sunburst changes.
Per-attack clips are in `i3/clips/`. Strips are in `i3/stills/`, and review scores are in `i3/review_scores.json`.

**Ray**
- **Telegraph:** unchanged. Same soft 120-degree, 14 m cone and the same 11 s cooldown.
- **Wind-up:** the same 1.0 s warning. Light gathers at his chest from 0.3 s into it, then flares at the strike.
- **The flash:** one flash fills the whole cone on the floor, with a pale-gold heart, a gold fan over a dark umber fan, rising glints and the light breaking up. Sparks, cracks and scorch land across the cone, with a 0.3 shake. It fades in about 0.7 s.
- **Damage:** one hit to each hero in the cone, at 1.0x damage.
  - The old sweep ticked 0.5x every 0.3 s while its 1.4 m line was on you. Standing still, that was about 3 hits at 3 m, 2 hits at 4-8 m and 1 hit beyond 8 m (about 1.5 on average over the cone's area).
  - 1.0x matches a hero standing at the usual 4-8 m.
- **Clip timing:** the hold is now 0.7 s instead of 2.4 s. The rest of the clip, from the braced aim through the recovery steps, plays at 1.55x instead of 0.9x across the hold plus the 0.8 s recovery, so he no longer stands frozen. The clip's own event times are unchanged.
- **The yellow player:** that was the i2 additive wedge drawing over him. It wasn't a stuck tint: his hit flash is the normal red 0.15 s. With the floor flash, he is lit only while it is on.

**Fresh independent reviews**, scored out of 27. All are "iterate".

| Effect | Score | Notes |
|---|---|---|
| Sun_Shaft | 14 | Short tail, and it reads as a plain laser in the lab. |
| Light_Flash | 16 | Was 13 before it was laid on the floor. The fan fades rather than erodes. |
| Staff_Charge | 15 | |
| Staff_Flare | 17 | |

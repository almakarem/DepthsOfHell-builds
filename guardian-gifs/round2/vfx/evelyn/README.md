# Evelyn VFX: her own dusk light (round 2)

Game branch `tripo-rigs-evelyn` at fc0750c, not merged. Her colour is a pale violet-white (#e8e0ff, the colour of her parry and crusade in mobs.json) that cools to deep violet over a dark plum body. Isaac's is gold.
"Before" is her old look (the same build run with `EVELYN_FX=0`). "After" is the new one. Both are real-game captures with sound (`guardian_fight --mob=evelyn --open=4 --face=0 --seed=11 --strike_parry=1`), on floor 1 at zoom 8 and floor 7 at zoom 12.

- **Phone:** `evelyn_vfx_before_after.mp4` (with sound). It plays each attack before, then after: first floor 1 at zoom 8, then floor 7 at zoom 12.
- `clips/`: one before|after clip per attack and floor, side by side, with the after sound. `evelyn_rush_long_*` are after-only takes where she rushes down the longest clear line of the room (`--face=long --gap=6 --back=4`), so the whole wake shows.
- `review_scores.json`: the independent review of each effect, scored on in-game captures, with the earlier review totals as history.

## What changed in round 2
- **Wings.** Back to about 3 m across (the test measures 3.2 m). Feathered, opening from her shoulder blades, one beat with a soft second dip while they hold (0.75 s), then they break into falling diamond motes of light. Darker plum underlayer and a deeper violet vane, so they read against a pale floor. Depth-tested; nothing lights her.
- **Rush.** A violet wake: bright scours on the floor with a dark plum underlayer, short ghost ribbons of her silhouette, and her dust. The ribbons are short (0.16 s) so she stays visible.
- **Combo.** Narrower, brighter violet ribbon arcs from mid-blade to the tip, with a short trail (0.22 s) and a dark rim. Each blow lands about 1.3-2.4 m ahead of her (off her body) with cracks, sparks and dust. The last blow's arc and impact are the biggest.
- **Parry / charge.** Two rings close in on the sword's point one after the other, with specks streaking inward, then the star lets go.
- **Bash.** A forward cone shockwave from the shield face toward the target, and a bigger impact.
- **Oath cross and landings.** Kept as they were. The oath's plant now lands just before the four lines start.
- **Death flare.** Unchanged (the shared gold burst).

## Rules kept
- **Placement and depth.** Every effect starts at the part that casts it (sword point, sword path, shield face, her back, her feet). Every layer is depth-tested, so walls and her own body hide it.
- **No glow on her.** Nothing lights her body. No effect adds a light, and her materials are untouched (the vfx_evelyn test checks both).
- **Gameplay unchanged.** Damage, areas, timing and cooldowns are the same.
- **Fallback.** Without Effekseer (the Classic look), or with `EVELYN_FX=0`, her old look is drawn.

## Scores (independent review, out of 27, on in-game captures)
| Effect | Review A | Review B | Review C (final) |
|---|---|---|---|
| Charge | - | 16 | **19** |
| Oath_Line | 16 | 17 | **18** |
| Oath_Plant | 16 | 18 | 17 |
| Shield_Bash | 19 | 17 | 17 |
| Wings | 14 | 20 | 17 |
| Rush_Wake | - | 12 | 16 |
| Leap_Impact | 16 | 17 | 16 |
| Blade_Arc | - | 15 | 15 |
| Blade_Impact | 10 | 14 | 15 |

Each review was a fresh reviewer that had not seen the others. The same effect moved by up to 6 points between reviewers (Wings 14, 20, 17), so treat single points with care.

## Notes
- Floor 7 is a storm floor: the white flashes that light the whole room are its lightning, not her.
- On floor 7 the rush is cramped by walls; the wall crash debris and the STUNNED text are the shared game feedback.
- The oath cross and the landings were kept as they were, as asked.

## Open (next round)
The reviewer's fixes for those still under 18:
- Blade_Arc: a hotter edge and darker rim on the ribbon.
- Blade_Impact: cracks read as lightning; more dust and chips.
- Rush_Wake: the afterimage is flat; it is faint on floor 7.
- Oath_Plant: its tail is covered by the cross.
- Shield_Bash: the rings go too fast; a longer tail.
- Leap_Impact: no light splash seen.
- Wings: a clearer beat. The reviewer also flagged, unsure, that her armour might be lit as they open. Nothing adds a light and the test checks it, so this is most likely the wings' own glow showing past her.

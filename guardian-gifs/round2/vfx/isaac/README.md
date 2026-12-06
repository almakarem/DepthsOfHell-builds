# Isaac: attack VFX, before / after

Game branch `vfx-isaac` (77f1aa0 plus a follow-up commit), cut from tripo-rigs f194861.
"Before" is f194861 as it was. "After" is vfx-isaac. Both are recorded in the real game (Compatibility renderer) with
`guardian_fight --mob=isaac --open=4 --face=0 --seed=11`, with sound, on the pale floor 1 at zoom 8 and the dark floor 7 at zoom 12.

**For the phone:** `isaac_vfx_before_after_phone.mp4` (12.5 MB, 94 s). It plays every attack before then after: first the pale floor at zoom 8, then the dark floor at zoom 12.
Per-attack clips are in `clips/<attack>_<floor>_before_after.mp4`. In-game strips are in `strips/*_after_*.jpg`, and the effect lab sheets are in `strips/lab_*.png`.

Review scores are independent vfx-review passes, scored out of 27 (9 criteria x 3). All of them are **iterate**: the effects' last frames in the lab are mostly empty. That shows in the lab, not in the game camera. Full JSON is in `review_scores.json`.
The 7 effects marked (r1) got a fix round after their review (longer tails, shorter lengths, a rebuilt crown, a floor-flat scorch, the rock drawn on top) and were not re-scored.

| Attack | What changed | New effects (score /27) | Clips |
|---|---|---|---|
| Sunburst | Real shafts of light: the staff head gathers light during the wind-up, then a gold beam with a white core travels out to the floor along each ray in 0.1 s and lands with a flash, sparks and glowing cracks. The second set keeps its timing, at half-angle offsets. Camera shake 0.25. | Sun_Shaft 18 (re-scored after fixes), Light_Impact 17 (r1), Staff_Charge 12 (re-scored), Staff_Flare 14 (r1) | `clips/sunburst_*` |
| Pages | Burning pages are flung from the staff head along an arc and land on their circles as each one resolves. Each lands in a burst of fire and scraps, with a small shake. | Page 16 (r1), Page_Burst 16 | `clips/pages_*` |
| Sermon | The staff charges and flares. His followers arrive in columns of light. The zealots get a warm tint that does not glow. The old 4-second light flash is gone. | Light_Pillar 18 (r1) | `clips/sermon_*` |
| Ring | Each wave is a wall of holy fire: ring bands, 40 flame tongues, a flash that runs round the ring, sparks, embers and rising smoke. It is sized to each wave's radius, with a 0.2 shake. | Fire_Ring 17 (r1) | `clips/ring_*` |
| Brimstone | Burning stones fall from high above onto each circle. Each lands with a crater, debris, cracks, smoke and a 0.3 shake. | Brimstone 16 (r1), Brimstone_Impact 22 | `clips/brimstone_*` |
| Rapture | A column of light where he leaves and another where he arrives. He now lands 6 to 9 m from the player, with a shake and a holy impact sound. | Light_Pillar | `clips/rapture_*` |
| Ray | A held beam of gold light from the staff head that sweeps across the floor and scorches it, with fire, soot and sparks where it hits. | Holy_Ray 17 (r1) | `clips/ray_*` |

Rules kept: the telegraphs are unchanged, no character glows, the old look is the fallback when Effekseer is missing, and no new audio (existing sounds only).
Known nits: the robe looks orange-lit near the fire zones, which comes from the existing DamageZone fire light and was not touched. Lab tails are short, as noted above. The staff charge is small at zoom 12.

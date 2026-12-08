# Evelyn, the Judged: VFX in tarnished gold and bone-white

Game branch `tripo-rigs-evjudged` at 85f1d14, not merged.

Her colour is tarnished gold with bone-white: a bone-white core, a gold body, and dark brass and soot under it. Evelyn's is violet and Isaac's is warm gold.

"Before" is her old look: the same build run with `EVJUDGED_FX=0`. "After" is the new one. Both are real-game captures with sound (`guardian_fight --mob=evelyn_judged --open=4 --face=0 --seed=11`), on floor 1 at zoom 8 and on floor 7 at zoom 12.

- **Phone:** `evelyn_judged_vfx_before_after.mp4` (with sound). It plays each attack before, then after: first floor 1 at zoom 8, then floor 7 at zoom 12.
- **`clips/`:** one before|after clip per attack and floor, side by side, with the after sound.
- **`review_scores.json`:** the independent review of each effect, scored on in-game captures.
- **`evelyn_judged_dropped_sword_side.png`:** a low side still after her death (see "Her dropped sword").

## Final review fixes (2026-12-08, game a4c2859 on `tripo-rigs-evjudged`)
- **Her gold shield read as a flat black disc in game.** It showed gold only in Blender and, in game, for a moment when the death flash lit it.
  - **Cause:** the shield's own metal map is almost all fully metallic (66% of its pixels are metallic above 0.8; roughness about 0.29). A fully metallic surface shows almost only what it reflects. The game's rooms have no reflection probes or sky, and their environment reflects its near-black background colour (0.02, 0.01, 0.03), so the metal reflects black. Blender's studio world gives it something to reflect.
  - **Fix (Judged only):** the shield is tuned in her `mob_models.json` "held" entry (`"metallic": 0.4, "roughness": 0.6`, applied by `MobModels.hold`). Metallic now scales its metal map to at most 0.4 and a flat 0.6 roughness replaces its roughness map, so its gold albedo shows under the room light. It now reads as tarnished gold with its emblem visible. No light was added, no emission, and her body is unchanged.
  - Her sword (the same `evelyn_sword.glb` as Evelyn's, 41% fully metallic) gets `"metallic": 0.5` in her entry only, so its hilt and blade read a little lighter. Her crown is part of her body mesh, which is not metallic (metallic 0, roughness 0.8), so it is unchanged.
  - Evelyn's own shield and sword entries are untouched.
- All clips, the phone video and the showcase are re-rendered from new takes.
- **Before/after stills** of the shield on both floors: `round2/vfx/final_fixes/4_judged_shield_*.jpg`.
- **Shared cause, not changed for other Guardians:** every held prop whose metal map is mostly fully metallic will read dark in game for the same reason. Share of pixels with metallic above 0.8: evelyn_judged_shield 66%, abbess_crozier 59%, ravus_sabre 51%, abbess_bell 48%, evelyn_sword 41% (Evelyn and the Judged), lucia_sword 40%, gorger_cleaver 38%, evelyn_shield 30% (its gold sun). The rest are 0-14%. The Tripo bodies are not affected: every body material is metallic 0, roughness 0.75-0.9 (malakar_iron 0.35).
- **Landing scorch (game `641caaf`).** Her seal slam and the pan of the scales no longer leave the stock lasting black mark. They now leave her own dull bronze scorch with a soft rim, at about half opacity, gone by 3.5 s. It has no light and no emission, and it reads as a stain on the stone, not a hole. Before/after stills (floor 1, zoom 8, the scales at +2 s and +5.5 s): `round2/vfx/final_fixes/5_judged_scorch_*.jpg`.

## Each attack
- **Lunge.** A gold streak scours the floor under her stride, with short afterimage ribbons behind her and grit kicked up.
- **Verdict.** Light gathers at the sword's point during the wind-up. It is drawn a little toward the camera from the point, so it reads in front of her body, not behind it. She cleaves the floor at the point, and a thin cut of light runs to the hero. Then the cross comes down: two gold lines with a bone-white core run out both ways from the middle and crack the stone as they go. A shock burst lands at the middle. Every line stops at the first wall.
- **Seal slam.** Her shield slams down with a bone-white flash and a shock ring. A ring of gold runes is branded into the stone round her and cools to brass. Cracks, sparks, dust and chips follow.
- **Scales.** A blade of light falls on the struck circle: a ring, glowing cracks and chips. The pale-gold safe circle stays on the floor, and it now stops at walls too.
- **Bound.** Light gathers at the sword's point, in front of her body. Then two gold chains on a soot strip lash out along the floor from the point to the first wall, biting the stone as they go.
- **Crown bash.** A flash and three tilted rings drive forward from the shield's face, with a wedge of dust and grit on the floor in front of her.
- **Two-handed.** Each blow cuts a gold crescent with a white edge over a trailing soot band and lands on the stone with an impact. The third crescent and impact are the biggest.
- **Sentence.** A faint gold listening ring lies on the floor round her and stops at walls; it replaces the old bright ring that showed over walls. Each spot she heard is judged: a blade of light drives down into it and a bone-white column stands there for a moment over a floor flash. Then a gold ring, glowing cracks, sparks and a skirt of dust follow.

## Rules kept
- **Placement and depth.**
  - Every effect starts at the part that casts it: the sword's point, the sword's path, the shield's face, or her feet.
  - Every layer is depth-tested, so walls and her own body hide it.
- **No glow on her.** No effect adds a light, and her materials are untouched. The `vfx_evjudged` test checks both.
- **Telegraphs stay subtle**, and hers no longer draw past walls. This fix applies only to her (see below).
- **Gameplay unchanged.** Damage, areas, timing and cooldowns are the same. The only data change is an `"fx"` key on each of her moves in `mobs.json`.
- **Fallback.** Without Effekseer (the Classic look), or with `EVJUDGED_FX=0`, her old look is drawn.

## Warnings over walls
The stock warnings were flat planes that ran past low walls and showed over the dark beyond them. This hit the verdict's red bands, the two-handed cone and the sentence's ring.

A new `FloorClip` node fixes this for her only. It re-cuts a warning's mesh at the first wall along each ray from the warning's origin; the warning's hit test, timing and look are not changed. It is opt-in: only her moves (`"fx": "evjudged*"`) attach it. `Telegraph` itself is untouched, so no other boss changes. The shared fix would be a one-line opt-in per boss, but it was not applied to the other bosses.

## Her dropped sword
After her death her sword lies flat beside her body. The low side still (pitch -14, zoom 6; the same moves as the gate-B take) shows it flat on the stone next to the flat shield. In the iso view, a flat sword pointing along the screen's depth can look upright, and that is what the earlier still showed. No change was needed.

## Scores
Scored by an independent vfx-review subagent on in-game captures, out of 27. The aim was 18 or more.

| Effect | Attack | Score | Verdict |
|---|---|---|---|
| Verdict_Impact | verdict, cross centre | 23 | ship |
| Blade_Impact | two-handed blows | 22 | ship |
| Crown_Bash | crown bash | 22 | iterate |
| Verdict_Line | verdict cross lines | 20 | iterate |
| Seal_Slam | seal slam | 20 | iterate |
| Rush_Wake | lunge | 18 | iterate |
| Scales_Strike | scales | 18 | iterate |
| Sentence_Strike | sentence | 18 | iterate |
| Blade_Arc | two-handed crescents | 17 | iterate |
| Bound_Line | bound chains | 17 | iterate |
| Charge | sword-point wind-up | 15 | iterate |

All 11 read clearly at zoom 8 and zoom 12 in game.

The Sentence_Strike and Charge scores are from before the last pass (below). They were not re-scored; the coordinator approved that pass by eye.

## Open
Three effects are below 18. They are accepted as minors, because each reads clearly at the game camera:
- **Blade_Arc (17).** The crescents are crisp, and the last is the biggest, but there is little secondary motion. A fix would add sparks shed along the arc.
- **Bound_Line (17).** It reads as two gold rails, not as true chain links. A fix would need a link texture.
- **Charge (15).** The build on the sword's point is short. In the last pass it was moved in front of her body (see below); it was not re-scored.

Smaller reviewer notes: the seal's rune disc is a little opaque; scales and sentence strikes look alike; the crown bash's tail is short.

## Last pass
- **Sentence.** At zoom 8 it showed only a faint ring and then very little. It now has a clear payoff when it lands: a bone-white column of light stands over the struck circle for a moment, over a floor flash, with a bigger contact flash, more sparks and a skirt of dust. The listening ring and the red warnings are unchanged.
- **Charge.** The sword point is often behind her body from the game camera, so the light was hidden. It is now drawn 0.9 m toward the camera from the point, and it follows the blade each frame. The `vfx_evjudged` test checks that it sits nearer the camera than the point.
- Everything else is unchanged. The before/after video, the sentence, verdict, scales and bound clips (all clips were re-cut from the new takes), and the showcase were re-rendered.

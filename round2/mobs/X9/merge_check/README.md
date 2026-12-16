# X9 merge check: Tripo ghosts vs the MB6/MB7 mobs (2026-12-16)

Branch `tripo-mobs-x9`:
- 50a7d17b merges origin/tripo-mobs 689c4f69. Its one conflict was in enemy.gd (the ghost block next to the tip's horns change); both sides are kept.
- 280b4d1c adds the entry overrides.

## How it was filmed
- One glock hold. Mob look New, zoom 8, 1600x900, `--scenario=guardian_look --solo`, the floor's own light, no key light.
- Three states:
  - **BEFORE:** the tripo-mobs tip's enemy.gd, ravus.gd and character_model.gd, so there is no `ghost()` and alpha is ignored.
  - **AFTER:** merged code, each mob at its mobs.json alpha.
  - **ALT:** candidate overrides: gloom 0.8, lost_soul 0.75, rain_wraith 0.9.
- Launches:
  - A: floor 6 (2-1 cells), gloom and oathbreaker
  - B: floor 8 (2-3 cloister, dark, rain), lost_soul and gloom. Gloom stands behind the fountain here.
  - C: floor 12 (3-1, refectory light), rain_wraith and lost_soul
  - R: floor 7 (2-2), Ravus
- Poses: idle and attack (frac 0.42). The side-by-sides are crops of the full frames.

## Verdicts
| mob | mobs.json alpha | entry override | verdict |
|---|---|---|---|
| gloom | 0.6 | none | Readable. On floor 6 it reads as a shadow figure: head, arms and robe are clear, and the eyes glint. On floor 8 the fountain hides it in both states. |
| rain_wraith | 0.8 | none | Readable on floor 12, close to before. Its own rain fade (rain_wraith.gd) still runs on top. |
| lost_soul | 0.55 | **1.0** | Unreadable on dark floor 8. Its head, chest and arms go dark and vanish; only the robe shows, and in the wail the arms are gone. At 0.75 (ALT) the head is still black. On lit floor 12 it is faint but readable. Kept opaque, the approved MB7 look. |
| oathbreaker (MB6) | 0.8 | **1.0** | mobs.json says "a soul chained in Verrier's galleries"; the 0.8 belongs to the old Rogue_Hooded stand-in's look. MAPPING shows him as a man in a torn knightly tabard with broken chains. At 0.8 he goes muddy and darker, and his face is lost. Kept opaque. |
| Ravus | own ghost | none | **Unchanged.** Before and after match; the only pixel differences are rain streaks (mean diff 0.5/255). |

### Finding for the manager: ghost() darkens bodies under the floor light
- A `ghost()` body comes out darker than its opaque self, even over a lighter floor.
- MB6 has no `_inner` lining and still darkens, so the lining is not the cause.
- The likely cause is the double-sided Tripo habit: its back faces draw dark in the Compatibility renderer's transparent pass.
- Dark bodies (gloom, possessed) hide this. A pale body (lost_soul) loses its head and arms.
- Separately, MB7's `_inner` shell sits only 0.3-0.5 mm inside the outer surface (X9's sits 2 mm in), so a depth-only lining may also z-fight there.
- A material fix would let lost_soul turn see-through again; until then it stays opaque.

## Godot (one hold): 0 SCRIPT ERROR, 0 Parse Error, 0 "couldn't resolve track" in every log
- Tests `--only=guardian_tripo,mob_models,own_clips_only,tripo_ghost,third_circle_mobs,second_circle_mobs,vfx_ravus`: 368 ok, 0 FAIL, ALL TESTS PASSED.
- `vfx_ravus` alone: run 2 had 40 ok, 0 FAIL; run 3 had 40 ok, 0 FAIL.
- "his guilty mark is not drawn on the floor while the hero is unseen" passed in all 3 runs. g2's single failure did not repeat.

## Files
- `{A,B,C,R}_*_{idle,attack}.jpg` are the before | after (| alt) side-by-sides.
- `zoom_*.jpg` are close crops of the same frames.

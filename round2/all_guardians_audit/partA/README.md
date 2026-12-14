# All-Guardians mesh audit, part A (read-only)

Malakar, Lilith, Lazarus, Lazarus chained, Isaac, Evelyn, Evelyn judged. **Behemoth is not included.** He has no `rig_a` FEAT entry (he was built by `fit_behemoth.py`), so he never went through `replace_hands` or `cut_contacts`.

- SHIPPED = `assets/characters/guardians/<id>/<id>_tripo.glb` plus `<id>_clips.glb` on the game's integration branch **tripo-rigs cf4f60f8**. They were read with `git show`; no worktree was touched.
- RAW = `tripo-models/M<n>_front_*.glb` (the `fit_guardians.py` codes M3 / M2 / M1 / M6 / M4 / M5 / M10). RAW was aligned onto SHIPPED by 90-degree rotation + scale + similarity ICP. Mean distance: 0.7-8 mm (see data/*_audit.json).
- **Removed** = a raw face with no shipped surface within 6 mm.
  - The wrist plane passes through the `wrist.*` head, normal elbow -> wrist.
  - Arm zone = within 0.09 x height of the shoulder-elbow-wrist-hand line.
  - Areas are in glb units (m), reported as cm². In game, multiply by the scale squared (0.81-1.13).
- **Build logs found:** Evelyn b19, Evelyn judged b25, Lilith r193 and Lazarus chained b8. None were found for Malakar, Isaac or Lazarus.
- **Raised pose:**
  - Clip pick: the most-raised frame (upperarm angle from straight down) across all non-death shipped clips.
  - Test pose: `shoulder_raise` 140 to the side, elbow bent about 90 forward, rendered for both sides.
- **Coverage:** 48 rays from the bone axis at t = 0.3 / 0.5 / 0.7 of the upper arm and forearm, out to 0.08 x height. "Body side" = rays toward the chest.
- **Renders:** the game camera (ortho 8 / mob_models scale, pitch -38: facing / FL / FR at 1080p, crop 1:1), plus close-ups at the elbow, armpit, armpit-from-below, and the forearm and upper arm seen from the body side. Materials are double-sided, as in the game. Every view was also rendered on green, and enclosed green blobs were flagged (`data/*_holes.json`). Each flagged blob was checked by eye.

## Table

| Guardian | 1. replace_hands-type loss above wrist (cm² L / R; islands) | 2. cut_contacts | 3. other removed limb geometry | 4. old Tripo hand shell left (forearm-skinned) | 5. coverage, arm raised (body side, min) / see inside? | 6. visible at z8 / close-up | raw defect vs ours | severity |
|---|---|---|---|---|---|---|---|---|
| Malakar | 145 / 161. The 1,122 cm² wrist piece islands lost 39-60 cm² within 4 cm of the wrist. The rest is specks on the forearm skin (fit/remesh drift, align 8 mm), with no island taken whole. | no log; 25 cm² per side at the hip/shackle | upper arm 10, elbow 0. Shackles and chains rebuilt. | no. The 338 / 342 cm² past the wrist that is not CC0 is the wrist chains (spring_chain bones). | 100 % upper arm and forearm, test pose and chop f20 (raise 158) / no | no / no (green blobs = gaps between arm and head) | old hands removed = ours, intended | OK |
| Lilith | 1,162 / 704. L: the long hanging left sleeve drape is removed (forearm 1,051). R: a 231 cm² armpit scrap is removed whole (93 %) and the armhole is lined (`lilith_inner`). | 3 faces (r193 log); the 347 cm² "contact zone" on L is the removed sleeve hem | R upper arm 624, part of the same armhole work | no (8 cm² hips-weighted robe fleck) | upper arm 47 % at t = 0.3 (L, test 140, armhole edge), else 100 % / no see-through in the renders | no / no | OURS, **by design**: the short-sleeve decision (r136, coordinator) and the armhole fix (r140-r148) | OK |
| Lazarus | 679 / 736. Nearly all at the shoulder, 79-85 cm above the wrist: the raw humeral head, scapula pieces and shoulder rags, replaced by the modelled rigid joint. Hand island part 118 / 184. | no log; 0 cm² | forearm 12, elbow 14 | no. His own bony hands (`bony`), no CC0. | forearm 39 % (a skeleton: radius and ulna with a gap between them) / gaps are anatomy | no / no | ours, intended (rigid skeleton rebuild) | OK |
| Lazarus chained | 764 / 928. Shoulder 563 / 632 (joint rebuild and rags, as Lazarus). Forearm 192 / 285: bits of the radius surface and a chain ring by the wrist. | 21 faces (b8 log); 0 cm² measured | elbow 9 / 11 | no. The 291 / 375 cm² skinned to lowerarm past the wrist are the wrist shackles and chains. | forearm 21-33 % (bones and chains) / anatomy | no / no | ours, intended (bone_hand removed 469 / 322 old-hand verts) | OK |
| Isaac | 244 / 285. A 1,060 cm² old-hand piece inside the cuff, 86 % removed, reaching only 6 cm above the wrist. The rest is slivers at the shoulder from the remesh (coat and sleeves re-meshed, A6). | no log; R 41 cm² by the hip | upper arm 135 / 143 (remesh drift, not a hole) | no | upper arm 0 % body side at t = 0.3-0.5 on the test pose. **The ray metric fails here** (remeshed wide sleeve, axis near the armhole). The renders of both arms raised show no see-through. | no / close-up only: a small dark slit at the L elbow crease of the sleeve (test pose) | the L coat armhole is open on the body side in RAW and in ours alike = **RAW** | OK |
| Evelyn | 293 / 342. In the 20,096 cm² body island, the gauntlet cuff above the wrist is removed up to 17 cm (`replace_hands` / `keep_cuffs`). Small trims (5 %) of 3 vambrace plate islands reach 28-33 cm. No island was deleted whole. | 83 faces (b19 log); 0 cm² measured | upper arm 0 / 26, elbow 0 | no (kept cuff pieces past the wrist are skinned to the hand) | upper arm 100 %; forearm 56 % (t = 0.7, test) and 67 % (roar f14). The plates have gaps between them. / The body-side renders show plates over mail, no green through. | no / no | ours (cuff trim; the gauntlet was replaced by a CC0 hand), **hidden** | HIDDEN-LOSS |
| Evelyn judged | 518 / 492. The gauntlet cuff is removed up to 18 cm (R) / 44 cm (L: a few bits near the elbow), inside the 37,404 cm² body island (3 %). The CC0 bare-forearm stub fills it. | 60 faces (b25 log); 0 cm² measured | upper arm 28 / 0 | no (20 cm² of chain links) | forearm 83 %, upper arm 39 % (roar f12, pauldron edge) / **yes, close-up only**: with the elbow bent to 90 you can look into the elbow cop from the inner elbow and see green through it (`evelyn_judged_inner_elbow.jpg`). | no at z8 (the z8 green blobs are the gaps between arm and helmet and between cloak and leg) / yes in the inner-elbow close-up | elbow cop = **RAW** single-sided plate, open on the inner side (raw inner view, `evelyn_judged_diff.jpg`), opened by the bend. Cuff trim = ours. | HIDDEN-LOSS (close-up only) |

**No VISIBLE-HOLE was found in part A.** None of these Guardians shows Gideon's bug, where `replace_hands` deleted a whole arm island:
- the largest raw island removed above the wrist that is not by design is Isaac's 1,060 cm² old-hand piece, which reaches 6 cm up the arm;
- every loss reaching more than 10 cm up the forearm is a partial trim of the body island, at most 12 %.

None was built with `delface` (Olivier's k44 step).

## Files
- `crops.jpg`: one row per Guardian. z8 facing, FL, FR (1:1 crops of the 1080p game-camera frame) and one close-up.
- `evelyn_judged_detail.jpg`: every close-up. Magenta = enclosed green, meaning see-through or a gap.
- `evelyn_judged_inner_elbow.jpg`: the elbow seen from the body side, test pose and roar f12, normal and green.
- `evelyn_judged_diff.jpg`, `evelyn_diff.jpg`, `lilith_diff.jpg`: per arm, raw with removed faces in yellow, next to shipped. 4 views each.
- `data/<id>_audit.json`: every number above, including per-island data, coverage per section, clip picks and alignment. `data/<id>_holes.json`: green-blob pixel counts.
- `scripts/`:
  - `audit.py` is one Blender script per Guardian (align, diff, islands, hand shell, poses, coverage, renders);
  - `diffrender.py`, `sheet.py`, `dsheet.py`, `crops.py`, `summ.py`;
  - `run1.sh <id> <Mcode> <scale>` and `runall.sh`.
  - Run: `blender -b --factory-startup -P audit.py -- <id> <raw.glb> <id>_tripo.glb <id>_clips.glb <scale> <outdir>`.

## Recommended fixes (not done)
1. Evelyn judged, inner elbow (low priority, close-up only): add a closed inner elbow gusset, a mail patch skinned `lowerarm`/`elbow_h`. Use the §21 `sleeve.py` style, adding primitives with nodes, skins and IBMs byte-identical. Evelyn's arm uses the same plate model, so check it at the same time.
2. Evelyn and Evelyn judged forearm: nothing is needed while the bare CC0 stub reads as the forearm. If AMSA wants the gauntlet look back, restore the removed cuff faces with `restore.py`.
3. Isaac: optionally close the left coat armhole on the body side (a raw defect, never seen in the clips).
4. For the next rigs, re-run `scripts/audit.py`. It is the §21 gate generalised and takes about 20 s per Guardian.

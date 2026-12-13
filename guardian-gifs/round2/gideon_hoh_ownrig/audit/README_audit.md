# Gideon Hand of Heaven (fight 2): body mesh audit (read-only)

- RAW = `tripo-models/front_Armored_knight_with_a_sun_emblem_Tripo_P2_Game_Ready_82d08ece.glb` (40,332 verts and 31,774 tris; 18,822 after the coincident verts are welded).
- CURRENT = the game's `assets/characters/guardians/gideon_hoh/gideon_hoh_tripo.glb` at tripo-rigs-gideon-hoh 50abc17d (64,912 glTF verts; 40,211 welded; 73,672 tris). This is rig build b6 (gideon_h).
- Raw was aligned onto current by a 90-degree turn, x2.281, then ICP. Mean surface distance is 3 mm.
- Page: `gideon_hoh_mesh_audit.jpg`. Pieces: `arms6_R/L.jpg` (6 sides x cull OFF with red backfaces / cull ON / X-ray, raw vs current), `diff_R/L.jpg` (yellow = raw faces we removed, cyan = faces we added), `sections.png`, `coverage.png`, `body_cull*.jpg`. Numbers are in the json files; the scripts are in `scripts/`.
- R = weapon (hammer) arm, L = shield arm. The character's right side is at -x.

## Findings

| # | Issue | Where | Size | Raw or ours | Step |
|---|---|---|---|---|---|
| 1 | Upper-arm armour open on the BODY side; no arm inside | Both arms, from the pauldron down to mid upper arm, inner (body-facing) side | Ray coverage at the shoulder end: R 67% / L 76%; at t=0.2: 83% / 86%; mid-arm t=0.5: 78% / 85%. In the "inner" view you look straight into the shell (large red area) | **RAW Tripo**. Current is the same (R 74% / 76%, 100%, 79% / 87%) | Tripo output. Hidden against the torso at rest; shows when the arm lifts away |
| 2 | Armour is a single surface with no limb inside | Upper arm body side, forearm body side, thighs, shins (orange in coverage.png) | Raw: 189 pieces, only 15 closed; 5,544 open edges (100.8 m). Current: 153 pieces, 15 closed; 6,526 open edges (103.8 m) | **RAW** | Tripo output |
| 3 | Holes cut in the inner elbow / couter | Both arms, x 0.36, z 1.38-1.40, inside of the elbow; also the torso flank and the thighs | Raw faces removed: R forearm 204 cm2 (37 tris), L 233 cm2 (49 tris). The largest single hole is about 44 cm2 (R) / 56 cm2 (L). Torso 279 cm2, thighs 85 / 46 cm2. R forearm open-edge length 1.41 -> 2.92 m (L 1.42 -> 3.02 m). Forearm section t=0.2: enclosed 70 -> 20 cm2 (R), 233 -> 19 (L). t=0.4: L 181 -> 36 (R unchanged). Upper arm elbow end (t 0.7/0.8): R 96/100% -> 92/96%, L 100/100% -> 96/90% | **OURS** | `rig_a.cut_contacts` (FEAT contact_cut, x_max 0.43). Log: "207 faces where a hand touches the body opened". The faces are bmesh-deleted |
| 4 | Gauntlets replaced | Both hands | Raw hand faces removed: about 1,371-1,377 tris, 0.126 m2 per hand. CC0 hand added: 4,744-4,756 tris, 0.11 m2. The cuffs are kept on wrist.* | OURS, on purpose | `hands: cc0` (3,033 verts removed: old hands, cuffs, chains, 37 loose pieces) |
| 5 | Thigh open edges | Leg caps, z 0.73-0.88 | Open-edge length +1.0 m per thigh | OURS | `open_tears` (101 faces opened) + contact cut |
| 6 | Re-mesh / densify / smoothing | Whole body | Subdivide 18,822 -> 35,453 verts; cloth remesh -> 40,239 verts. Cape open edges 7.90 -> 7.87 m, shins unchanged, neck 3.08 -> 2.79 m | OURS, harmless | No new holes found from these steps |
| 7 | Normals | Whole body | 0 winding-flip edges (raw and current); 0 inside-out closed pieces; faces turned against raw: at most 0.007 m2 (torso) | - | OK |

Note: the forearm_twist bands and later weight edits (k13 re-weight) change weights only. Current welded by position+weights gives exactly the same open-edge count as by position alone (6,526), so no split seams open under the skin.

## Left vs right (current; raw in brackets)

- Geometric regions: within 15 cm of the arm chain.
- Area cm2, R / L:
  - upper arm 4,448 / 4,482 (4,527 / 4,548)
  - forearm 3,422 / 3,414 (3,515 / 3,499)
  - hand 1,340 / 1,341 (1,994 / 1,993)
- Mirror test (R surface with no L surface within 2 cm): 0 cm2 on every R part. L upper arm 21 cm2 (raw 14).
- Welded verts per weight-region, R / L:
  - upper arm 3,102 / 3,770
  - forearm 934 / 925
  - hand 4,651 / 4,646
  - The upper-arm gap is labelling only: the pauldron weights differ. The geometry is mirror-equal.
- Open edges, R / L:
  - upper arm 379 / 537
  - forearm 134 / 140
  - hand 206 / 206
- "Volume" by section (enclosed litres; the shells are open so this is a lower bound):
  - upper arm 0.70 / 0.67 (raw 0.77 / 0.86)
  - forearm 2.72 / 2.51 (raw 3.37 / 3.62)
  - Hull litres are unchanged: upper arm 11.7 / 12.5, forearm 7.0 / 7.0.

**Conclusion:** the weapon arm is not thinner or more open than the shield arm. Both arms carry the same Tripo flaw: an open, hollow upper-arm shell on the body side. Both also carry our contact-cut holes at the inner elbow.

## Recommended fix approach (not done here)

1. Give the upper arm a real body-side surface:
   - either cap/bridge the open body-side rim of the rerebrace/pauldron (bridge the boundary loops; one closed shell per plate),
   - or add an inner "arm sleeve": a simple tube or capsule on upperarm/upperarm_tw, about 0.07 m radius, mail/gambeson texture, inside the plates from the shoulder to the elbow, weighted like the arm's inner skin.
   - The sleeve is the robust option. Tripo plates stay single-surface, and the sleeve fills every "looking into the armour" view. Do the same for the forearm body side under the vambrace, which is orange (one layer).
2. Replace the face deletion in `cut_contacts` for gideon_hoh: split the joining faces instead (rip them, then cap each side), or keep those faces and give their trunk corners the arm's weights (`x_whole`-style). The sleeve from step 1 would also hide what is behind the cut. Re-check the couter backs (the reason x_max 0.43 exists).
3. After the fix, re-run this audit:
   - coverage at 100% on the body side;
   - no new open edges vs raw in the forearm;
   - then gate B with the arm raised (shoulder_raise 140) to check the inside no longer shows.

## Follow-up: what `replace_hands` (FEAT hands: cc0) removed

Method: the raw faces that have no current face within 6 mm, grouped by raw island (verts welded at 0.01 mm). Each face is placed above or below the wrist plane: the plane through the wrist bone head, normal along elbow->wrist. Data: `hands_followup.json`.

- **HoH is NOT like fight 1.** The arms are not one island with the gauntlet. The old hand is about 20 small islands per side, and `replace_hands` removed only pieces past the wrist.
- **Removed near each hand:** 21 islands on R, 22 on L.
  - Hand-side total, contact-cut faces excluded: **R 1,240 cm2, L 1,251 cm2.**
  - The largest piece is the gauntlet shell/palm island: R 345 verts, 983 cm2 island, 665 cm2 removed (483 of 676 tris); L 378 verts, 1,011 cm2, 686 cm2 removed.
  - The next pieces:
    - the knuckle/back plate: 94 verts, 128-129 cm2;
    - the thumb plates: 56 verts, 81 cm2; 76-78 verts, 62 cm2; 37 verts, 42 cm2;
    - finger plates and rivets: 28-35 verts, 7-38 cm2 each.
  - Bones they sat on: handslot, thumb_1, the finger *_1 bones, and the wrist end of forearm_tw.
  - 9 small pieces per side were removed whole; the rest were removed in part, with their wrist-side faces kept as the cuff.
- **Above the wrist:** `replace_hands` removed **0 cm2** on either arm. Every removed hand piece lies at least 1.3 cm past the wrist plane. The kept cuff pieces (5-6 per side, up to 16 cm up the forearm) are still there.
- **The only faces removed above the wrist are the contact-cut faces** (finding 3), not the hand step:
  - R 271 cm2: 206 cm2 from the big body/arm island at x 0.45, z 1.31, plus 65 cm2 at the inner elbow, x 0.37, z 1.41.
  - L 293 cm2: 203 cm2, plus 90 cm2 at the inner elbow, plus 1 cm2.
- **Sleeve and forearm limb: intact.** No mail sleeve, forearm limb or inner vambrace was taken by the hand step.
- **Can the gauntlets be restored with their raw UVs? Yes.**
  - The kept faces still use the raw UVs: 576 of 580 sampled current corners match a raw corner's UV.
  - The game texture (`gideon_hoh_tripo_gideon_hoh_Color.jpg`, 2048 px) still holds the raw gauntlet texels. The mean difference from the raw 4096 texture, scaled down to 2048, is 1.6 of 255 over the 44,585 gauntlet texels (1.1 on the kept faces), and 0% of texels differ by more than 20. So the hand bake did not paint over that atlas area.
  - The removed raw islands can be copied back from the raw glb: same transform as the alignment, same UVs, `gideon_hoh` material. They would then need hand and finger weights. The CC0 hand would also have to go, or be hidden inside, because the two overlap.

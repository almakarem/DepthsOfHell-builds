# Gideon (fight 1) mesh audit: RAW Tripo vs CURRENT (rig19, as shipped in tripo-rigs-gideon 7967d12f)

AMSA: "the arm holding the sword is missing the arm part, it is only an armor piece and that armor piece is missing one side".
He is right, and it is OUR build, not Tripo: on BOTH arms (the left is hidden by the shield).

## Images
- `gideon_sword_arm_6views_raw_vs_current.jpg` (+ `_half`): right arm isolated (x < -0.20), front/back/outer/inner/top/bottom;
  rows RAW culling OFF / ON, RAW with the deleted faces in RED, CURRENT culling OFF / ON, RAW x-ray, CURRENT x-ray.
- `gideon_body_raw_vs_current.jpg`: whole body, same rows (red = raw faces with no surface left in CURRENT).
- `gideon_arm_sections_raw_vs_current.jpg`: sections perpendicular to the bone, upper arm t .30/.50/.65/.80 and forearm
  t .20/.40/.60/.80 (yellow thick = RIGHT, blue = LEFT mirrored under it). `closed` = enclosed area (cm2), `cov` = angular coverage.

## Findings (per issue)
1. **The whole Tripo ARM under the armour was deleted** (mail sleeve of the upper arm, the elbow/forearm limb under the vambrace,
   the gauntlet hand). In the raw file it is ONE connected shell per arm (668 verts, 5,173 cm2, z 0.98-1.91).
   STEP: `rig_a.replace_hands` (FEAT gideon `"hands": "cc0"`): after cutting the old hands off it deletes every "loose piece" of the
   old hand; because Tripo's arm is one island from the armpit to the fingers, the whole arm went with the hand
   (rig log gideon_a b8: "removed loose piece r 1531 verts at [-0.48, 0.04, 1.35]", l 1542, + 109/107-vert pieces).
   Surface check (raw faces with no current surface within 6 mm): R arm island 3,955 cm2, L 3,851 cm2 gone.
2. **The vambrace "missing one side"**: the inner (body-side) vambrace plates were small separate islands deleted in the same
   step (R 64 + 30 verts, L 64 verts at z 1.30-1.40, 158-227 cm2 per arm). What is left of the vambrace is a front half-shell.
3. **Upper arm empty**: under the pauldron/rerebrace lames there is nothing (section upper arm t .50: raw closed 235 cm2 -> current
   0.5 cm2 hull 8 cm2; t .65: 230 -> 1). Forearm t .20-.60: raw closed 173-184 cm2 -> current 0 (open C-shells, cov 53-69 %).
4. **Gauntlets**: the Tripo gauntlets were replaced on purpose by CC0 rigged hands (finger bones); they read as bare grey hands
   (694 cm2 of gauntlet plate per hand gone).
5. **RAW is not perfect either**: even in Tripo the upper-arm shell is OPEN on the body side at the pauldron (t .30: cov 67-69 %,
   closed 0) and the raw arm shell is single-surface (culling ON, inner view: see-through). So "restore the raw arm" is not enough:
   an inner closed sleeve is needed too (same as the HoH audit's finding).
6. Other deletions are tiny / hidden: inner neck cap 111 cm2 (inside the gorget), cape-hem slivers 20 cm2. `cut_contacts` opened
   147 faces in the b8 build, but the surface check finds < 5 cm2 of body skin missing (the faces were mostly on the arm shell
   that replace_hands removed anyway).
7. NOT the cause: subdivide (shoulders), cloth re-mesh (cloak/tabard), plate_smooth, forearm_twist band (rig19 = weights only),
   decimation (none). Legs, cape attach and neck sections are identical raw vs current (thigh/shin closed areas within 1 %).

## Left vs right
| | raw L | raw R | cur L | cur R |
|---|---|---|---|---|
| arm-region verts (x>0.28, z .95-1.95) | 5,998 | 5,509 | 9,568 | 8,333 |
| arm-region surface cm2 | 15,025 | 14,539 | 10,425 | 9,983 |
| forearm t .40 closed / hull cm2 | 182 / 287 | 183 / 286 | 2 / 227 | 0 / 159 |
| upper arm t .50 closed / hull cm2 | 239 / 317 | 235 / 310 | 0.3 / 8.5 | 0.5 / 7.5 |
Both arms were damaged the same way; the left only looks better because the shield covers it. Per-height numbers: `sec.json`.

## Method (repeatable on HoH / any Guardian): scripts/
1. `dump.py` (Blender): raw + rigged glb -> npz (triangles, uv, dominant group, boundary/non-manifold edges after a merge).
2. `fit.py` + `fit2.py`: raw -> rig similarity transform (4 rotations x flips, then ICP with scale; Gideon median error 0.14 mm).
3. `sec.py` / `secimg.py`: sections along every limb (closed area by flood fill, hull, angular coverage, layers), L vs R mirrored.
4. `islands.py` + `surfmiss.py`: raw connected islands, and raw faces with no current surface within 6 mm (dense surface samples
   + a 1 cm hash) = what our build deleted, grouped by island and body region. `newbnd.py`: new open edges vs raw borders.
5. `rend.py` + `sheet.py` (Blender workbench, ortho): isolated limb 6 views, culling on/off, x-ray, deleted faces in red.

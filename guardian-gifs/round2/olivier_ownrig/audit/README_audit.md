# Olivier: body mesh audit (read-only)

- RAW = `tripo-models/front_Majestic_angel_in_ornate_robe_and_wings_Tripo_P2_Game_Ready_ff581d2d.glb` (48,177 glTF verts, 34,359 tris; 18,944 welded).
- CURRENT = `assets/characters/guardians/olivier/olivier_tripo.glb` at tripo-rigs-olivier adfa08df (k46). Mesh `olivier`: 59,899 verts, 56,221 tris, materials `olivier` + `malakar_hands` (the CC0 hands).
- PRE-k43 = `olivier_b/k43/rig/olivier_tripo_k42.glb` (63,857 verts, 60,108 tris). It still has the old Tripo hand shell.
- Raw was aligned onto current by scale + ICP (mean surface distance 2.3 mm). k42 and current share a frame (no alignment).
- Three comparisons separate the steps:
  - raw -> k42 = the rig build (`replace_hands` "cc0_cuff", `cut_contacts`, open_tears and similar);
  - k42 -> current = the k43 collapse plus the k44 `delface.py`;
  - raw -> current = the total.
- Removed = raw faces with no surface in the other mesh within 6 mm. Wrist plane = through the `wrist.*` head, normal elbow->wrist.
- R = Balance arm, L = ledger arm. The character's right is -x.

Pages:
- `olivier_mesh_audit.jpg` is the main page.
- `arms6_R/L.jpg`: 6 sides x (cull OFF, backfaces red / cull ON / X-ray), raw vs current.
- `diff_R/L.jpg`: yellow = removed, cyan = added.
- `sections.png`, `coverage.png`.
- `visibility_z8_close.jpg`, plus `visibility_green_bg_check.jpg` and `visibility_green_holes_flagged.jpg` for see-through.
- Numbers are in `data/`; scripts are in `scripts/`. They are the HoH audit scripts, plus `delz.py`, `vis.py`, `vsheet.py`, `holes.py`, `olpage.py`.

## Findings (columns per all_guardians_mesh_audit_plan.md)

| Column | Result | Raw or ours |
|---|---|---|
| 1. Body-side coverage, upper arm / forearm (arm raised) | **100 % on both arms at every height, raw and current.** Upper arm: one layer (the sleeve) with no limb inside, raw and current alike. The robe's armhole is open inside (the big red area in the "inner"/"top" views). Forearm: raw 2.3-3.0 layers -> current 1.7-2.5. The forearm limb inside the bell sleeve is gone (finding A). No open side anywhere. | Upper arm and armhole: **RAW**. Forearm layer: **OURS** |
| 2. Faces deleted by `rig_a.cut_contacts` | **0** in the shipped build: the build log says "0 faces where a hand touches the body opened". Earlier trial builds b2-b6 opened 62-216 faces. raw -> k42 shows no removed arm surface above the hands (forearm 9-11 cm2 of old-hand scraps, upper arm 0). | - |
| 3. Arm surface lost to `rig_a.replace_hands`, above the wrist plane | **0 cm2 R / 0.2 cm2 L.** "cc0_cuff" removed only 319 verts of old finger pieces past the wrist: R 10.9 cm2, L 9.1 cm2, all at least 12 cm past the wrist. | OURS, harmless |
| 3b. Arm surface lost to the k43/k44 hand-shell deletion (`delface.py`), above the wrist plane | **R 388 cm2, L 407 cm2.** That is 1,576 / 1,571 tris of one 2,052-tri, 1,762 cm2 raw island (forearm + hand skin in one piece). The removal reaches **32.6 cm above the wrist**, the whole 32.2 cm forearm up to the elbow. It sits 2-6 cm from the forearm axis, so it is the bare forearm limb inside the bell sleeve. By forearm quarter, elbow -> wrist: R 121 / 120 / 40 / 101 cm2, L 125 / 129 / 54 / 92 cm2. Another 7 cm2 per side lies just above the elbow. Total removed by delface: R 1,104, L 1,122 cm2. The rest is the old hand shell, which was the intent. **delface did NOT remove only the old hand.** The k43 hidehand collapse had moved the whole island, and delface drops every triangle that uses a moved vertex. Sections: forearm t=0.6 closed limb 51.8 cm2 -> open (0 closed loops); t=0.8 42.5 -> 31.7 cm2; t=0.4 188 -> 177 cm2. Forearm open-edge length +2.4 m (L) / +2.7 m (R) vs k42. The sleeve, cuff and upper arm are untouched. | **OURS** (k44 delface.py) |
| 4. Old Tripo hand shell left over the posable hands | **No.** delface removed it. A few pale shard fragments of the old forearm/hand island remain inside the sleeve: 476 tris kept of 2,052. One shows as a small pale sliver inside the R sleeve in the judgement/tithe "cuff" close-ups. | OURS, cosmetic |
| 5. Hole visible at z8 with the arm lifted? | **NO.** 8 clips at their most-raised frame (R arm raise 80-138 deg, elbow 3-94 deg): interest f44, slam f12, tithe f13, judgement f57, hook f16, ledger f23, coins f30, sweep f11. Each at z8 facing / FL / FR, plus 4 close-ups: game pitch, side, from below, and straight into the cuff. Green-background renders: every enclosed green blob is a real gap between feathers, hair locks, or the arm and the body. None is on a sleeve, the armhole, the wing roots or the neck. Looking straight into the cuff shows the sleeve's own lining behind the CC0 hand, with no see-through. | - |

Other (raw vs current, whole body):
- Feet: 52 cm2 removed per side (foot_strays).
- Wing roots: 27-36 cm2 of tiny feather bits, removed in the rig build (raw -> k42). Wing-root coverage is identical raw vs current; the red there is the flat wing plane, as expected.
- Neck: the collar is open toward the chest (55 % at the chest end), raw = current.
- Head/hair: 40 cm2 of loose hair specks.
- Torso: 54 cm2 of scattered small pieces, removed in the rig build (raw -> k42; open_tears and drop_specks are in the log).
- Thighs under the robe: 61-98 % coverage, raw = current.
- Normals: 12 winding-flip edges in raw, 12 in current; 0 inside-out closed pieces.
- Mirror test: R forearm 41 cm2 with no L counterpart (L: 24 cm2). This is a small asymmetry; the cause was not traced.

## Verdict

Nothing you can see is wrong. At the game camera, and in close-ups on raised-arm frames, Olivier shows no hole and no see-through. His bell sleeves are double-sided cloth (material `use_backface_culling` False, as in the game), so their single layer reads as a lined sleeve.

We did repeat Gideon's mistake in a different step, though. The k44 `delface.py` removed the bare forearm inside each sleeve from wrist to elbow: about 400 cm2 per arm above the wrist. The CC0 hand now sits at the mouth of an empty sleeve. You only notice this by looking straight up the cuff, and even then it reads as dark lining.

## Recommended fix (not done)

Low priority: invisible at z8. Do it only if AMSA wants the inside of the sleeve correct.

1. Restore the raw forearm limb faces above the wrist. Option A: re-run delface with the island test applied to the moved set. Drop only triangles more than 3 cm past the wrist plane (the §21 `hand_cut.island_cut` rule: keep any island that reaches more than 10 cm up the forearm). Option B: add the removed raw faces back as a primitive (§20/§21 `restore.py` style), weighted to lowerarm/forearm_tw/elbow_h like the kept cuff.
   - Either way, nodes, skins and IBMs stay byte-identical, so the clips are unaffected.
   - The CC0 hand's wrist must meet the restored forearm end, with no overlap past the wrist.
2. Remove the leftover pale shard fragments inside the sleeves at the same time.
3. Re-run this audit afterwards:
   - forearm section t=0.6 closed again (about 50 cm2);
   - forearm layers back to about 3;
   - the "cuff" close-ups show the forearm.

# All-Guardians mesh audit, part B (read-only)

Guardians: Lucia, Abbess, Aria, Bell Ringer, Gorger, Inquisitor, Ravus. Part A covers the rest.
No game file, asset or branch was changed.

## Inputs

- **Shipped glb:** `assets/characters/guardians/<id>/<id>_tripo.glb` and `<id>_clips.glb`, read with `git show` from each `origin/tripo-rigs-<g>` tip. The blob IDs are in `data/shipped_sources.txt`. Each one is byte-identical to the blob on the `origin/tripo-rigs` integration branch (cf4f60f8).
- **Raw Tripo files**, by code from `fit_guardians.py`: Lucia M9, Abbess M12, Aria M8, Bell Ringer M15, Gorger M13, Inquisitor M14, Ravus M7.
- **Build logs:** the newest rig_a log for each Guardian (`data/build_log_excerpts.txt`). These are the last logged builds, not necessarily the exact shipped build.

## Method

Generalised from the Olivier audit scripts. The code is in `scripts/`: `audit.py` (Blender), then `sheet.py`, `inner.py`, `lostview.py` and `crops.py`.

1. The raw file is fitted onto the shipped mesh by height scale and ICP. Mean surface distance: 2.9 to 5.7 mm.
2. **Lost faces:** raw faces with no shipped surface within **15 mm** count as lost. Faces between 6 and 15 mm count as moved or smoothed.
3. **Zones:** each lost face is placed in a zone using the shipped bones. The wrist plane runs through the `wrist.*` head, with its normal along elbow -> wrist.
   - forearm: above the wrist plane, by quarter from elbow to wrist;
   - elbow: within 7 cm of the elbow;
   - upper arm;
   - hand: past the wrist;
   - contact_body: non-arm faces below the elbow next to the forearm or hand. This is where `cut_contacts` acts.
4. **Old Tripo shell past the wrist:** shipped faces more than 2 cm past the wrist that still match the raw surface and are not the CC0 hand material. They are split by their dominant bone.
5. **Coverage:** 72 rays around the upper-arm and forearm axes at t = 0.2 to 0.8, using arm-weighted faces only. The figure is the share of body-side rays (45 to 180 deg) that hit a surface, for raw and shipped.
6. **Renders:** these use the clip_shots.gd camera: ortho 8 / the model's scale, pitch -38. Every material is double-sided, as in the game. Two poses are rendered:
   - the most-raised frame across all of the Guardian's shipped clips;
   - a test pose: both upper arms at 140 deg from straight down, elbow bent about 75 deg.

   Each pose gets z8 facing / FL / FR, plus elbow, elbow-side, armpit-from-below and armpit-side close-ups. Each view is rendered three ways: normal, green background (enclosed green = background seen through the model, marked magenta) and backfaces red (looking into the inside of a shell).
   - Every crop was viewed at full size.
   - Every enclosed-green blob turned out to be a real gap: hat brim to shoulder, wing to body, tail, halo ring, arm to head.

## Table

All areas are in cm² of raw surface. R = the character's right (-x).

| Guardian | 1. replace_hands-type loss above the wrist (R / L) | 2. cut_contacts (log) and the area gone at the body next to the hand | 3. Other removed limb geometry | 4. Old Tripo hand shell over the CC0 hands | 5. Body-side coverage, arm raised (shipped; raw) | 6. Visible at z8 / close-up | Raw defect or ours | Severity |
|---|---|---|---|---|---|---|---|---|
| **Lucia** | R 7.6 more than 2 cm above the wrist (reach 4.4 cm). **L 352** (reach 12.4 cm, wrist-side half of the forearm). L: 256 cm² is a few large sliver triangles *inside* the gauntlet (2-4 cm off the axis, inside the kept shell); the rest is cuff scraps. The islands were kept (not whole-island deletion). | 122 faces. Area gone beside the hands: R 322, L 581. That includes `drop_islands`/`drop_late` palm scraps and the old hand's loose pieces (560/552 verts). | `armpit_cut` opened 613 crease faces, but they are backed, so no upper-arm area is lost. Elbow 0, upper arm 0. | No forearm-only shell. 157 / 161 cm² of the kept gauntlet cuff runs to 5 cm past the wrist, skinned to wrist/hand (`keep_cuffs`, intended). | Upper arm 15-26 % at t 0.2-0.65 (raw the same). The inner arm is fused to the breastplate in the raw file. Forearm 100 %. | No hole. In `lucia_starfall` f18 (R arm 136 deg), the dark armpit backing under the raised arm shows as a dark patch at z8 FR and in the close-up. It is not see-through. | L sliver loss: ours (rig build cleanup; step not identified, not `replace_hands`). Open inner upper arm: raw. | **HIDDEN-LOSS** |
| **Abbess** | **R 243 / L 212** (reach 11 cm). These are faces at the sleeve cuff, 2.5-11 cm above the wrist: part of the 937-tri old-hand/wrist island (80 / 75) and the robe-sleeve island's cuff lip (162 / 137). About 95 cm² per side lies inside the sleeve. | 66 faces. 0 cm² in the contact zone. | Elbow 0, upper arm 0. | No. The cuff "old hand piece" (815 verts each side) was removed. | Upper arm 19-26 % at the top third (raw 26-30 %). Bell sleeve forearm 85-100 %. | No. The bell sleeves are double-sided cloth; their insides show as lining. | Ours (`cuff_hands` trimming the sleeve mouth). Sleeve top open to the body: raw. | **HIDDEN-LOSS** (minor) |
| **Aria** | R 0 / L 0 (5.2 / 3.1 cm² within 2 cm of the wrist). | 0 faces. | None. | No. | Upper arm R 33-100 %, L 74-100 % (raw 44 / 85 %). Bare arms. | No. The red in the close-ups is the single-plane wing membranes, as expected. | - | **OK** |
| **Bell Ringer** | R 13 / L 29, all within 3 cm of the wrist (wrap ends). | 135 faces. Area gone beside the hands: R 130, L 159. | None. An armpit gusset was added (448 faces). | No. | 100 % on both limbs (raw 100 %). | No. The red is the inside of the sleeve hems and rope wraps (cloth). | Ours, harmless | **OK** |
| **Gorger** | R 0 / L 0 on the forearm. 11 cm² of robe edge at the upper arm (`robe_soften` moved it). | 102 faces. Area gone beside the hands: R 43, L 35. | None. | No. | Upper arm 26-37 % at the top third (raw the same); 89-100 % below. Forearm 100 %. | No. | Raw (open sleeve top) | **OK** |
| **Inquisitor** | **R 60** / L 0: three patches at the forearm band about 20 cm above the wrist, 7-9 cm off the axis, partly inside the sleeve. R only. | 153 faces. 0 cm² in the contact zone. | Elbow 0, upper arm 0. | No. The kept cuff stub reaches 8.8 cm up the arm by design (log). | Upper arm 56-100 % (raw 78-100 %). Forearm 85-100 %. | No. The magenta in `inquisitor_pyre` f31 is the gap between the hat brim and the shoulder. | Ours (step not identified) | **HIDDEN-LOSS** (minor) |
| **Ravus** | **R 199 / L 104** (10-30 cm above the wrist): the cuff band ring, plus forearm patches near the elbow (54 cm² per side) on the 6,018-tri coat island. About 46 cm² per side is inside the sleeve. Ravus has a `ravus_remesh` material, so some of this may be remesh shift (>15 mm) rather than deletion. | 42 faces. 0 cm² in the contact zone. | Elbow 0, upper arm 0. | No. The "old hand piece" (486 verts each side) was removed. | Upper arm 22-41 % at the top third (raw the same). Forearm 70 % at the elbow end (raw 100 %), 100 % below. | No hole. In the test pose (140 deg, side views) you look into the inside of the coat's shoulder/armhole (large red backface patch). Double-sided, it reads as coat cloth. The shipped clips do not show it. | Ours (remesh/cuff); open coat armhole: raw | **HIDDEN-LOSS** |

**No VISIBLE-HOLE was found in part B.** Nothing like Gideon's cut-off elbow happened here: no whole arm island was deleted, the elbow and upper arm lost 0 cm² on every Guardian, and no forearm-only Tripo hand shell was left. Each Guardian's single largest island loss above the wrist is listed in `data/<id>_audit.json` (`islands_lost_above_wrist`, `whole_island` false everywhere).

## Pages

- **`crops.jpg`**: one row per Guardian at its most-raised clip frame. It shows z8 facing / FL / FR at game pixels, plus the armpit-side and elbow close-ups.
- **`detail_<g>_<side>_*_lost.jpg`**: yellow = raw faces lost more than 2 cm above the wrist.
  - Left four views: over the shipped mesh (front / back / out / in).
  - Right four views: X-ray, with the kept raw faces in faint blue.
  - Files: Lucia L, Abbess R, Ravus R, Inquisitor R. Each Guardian's other side is similar or smaller.
- **`detail_lucia_closeups.jpg`, `detail_ravus_closeups.jpg`**: all close-ups for both poses (normal / backfaces red; magenta = see-through). They show the Lucia dark armpit and the Ravus coat armhole in the test pose.
- **`data/`**: `audit.json` and `render_stats.json` for each Guardian, `lost_above_wrist_inner_vs_outer.json`, the build-log excerpts and the shipped blob IDs.

## Recommended fixes (not done; all low priority, none is visible at z8)

1. **Lucia L forearm** (352 cm²): restore the lost sliver faces inside the L gauntlet as an added primitive, using the §21 `restore.py` style. Nodes, skins and IBMs stay identical. Only do this if AMSA wants the gauntlet interior correct.
   - Separately, if AMSA dislikes the dark patch under the raised arm in starfall, re-paint the armpit backing (the g6 `armpit_cut` back) with the breastplate's cloth tone.
2. **Abbess cuffs and Inquisitor R band:** no action needed. The losses sit at the sleeve mouth or inside the sleeve. If they are restored, use `restore.py` on the cuff-lip faces only, with the wrist end kept clear of the CC0 hand.
3. **Ravus:** check whether the cuff-band and forearm "losses" are remesh shift. Re-run `audit.py` with the 15 mm limit raised to 25 mm. If they are real, restore them as above.
   - His coat armhole is open toward the body (raw). A raise to 140 deg seen from the side shows the coat interior. Add a closed inner sleeve (`sleeve.py`, §21) only if a future clip lifts his arm that high in a side view.
4. **Gate for future rigs:** run `scripts/audit.py` (one Blender run, about 20 s per Guardian) and fail any row with more than 50 cm² lost more than 2 cm above the wrist that is not inside the kept shell.

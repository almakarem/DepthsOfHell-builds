# Gideon, Hand of Heaven: stage 2b (close-up fixes)

Branch `tripo-rigs-hoh`:
- e0a39929: merge of origin/tripo-rigs 1fbd6f0c (run_tests.gd group list: union).
- 71bf32f9, 58daf544, abbb3b8b and the final commit: the fixes below.

Rests, skins, IBMs and clips are byte-identical to stage 2 (verify3). There is no clip rebake and no wrist change.

## 1. Fists: `fists/`
- **Cause.** The shards were holes, not bad geometry. The CC0 hands are dropped, so raw fist faces that the old mask counted as "covered" were simply missing.
- **Fix.** `fistmiss.py` adds every raw triangle in the fist/cuff region with no rig surface within 3 mm to the restore mask. `hoh_restore` then rebuilds the whole raw fist, rigid on `hand.l` / `hand.r`.
- **Mesh audit.** Hand loss went from L 219 / R 225 cm² to 0 / 0. Arm loss stays 0.
- **Silhouette.** It is the raw Tripo fist, which is a half-closed hook, not a tight fist (see the reviewer findings).

## 2. Inner sleeve: `sleeve_cuff_tube/ba_test_upper_in_g.png` and others
- The mail rings are a third larger, the iron is brighter (0.55) and the material is metal 0.55, roughness 0.5.
- The tile is in `mail_texture_tile.png`.
- The sleeve geometry is unchanged, still tucked under the lames.

## 3. Wrist cuff: `ba_clip_elbow_g.png`
- The sawtooth band was the same holes as the fists (raw cuff faces missing). Restoring them removes it.

## 4. Gauntlet tube: `ba_test_fore_in_g.png`, `godot_closeups/`
- The sleeve's wrist end cap now reads as mail and closes the opening.
- Checked in Godot on a green background: no green shows through anywhere (`godot_closeups/*`).

## 5. Left pauldron vs hood at 140-160° forward raise
- Not changed. It is not cheap to fix, and no clip reaches that pose.
- Gate A still shows 21/18 intersecting pairs at flex 140/160 only.

## 6. Halo: `halo/`
- The halo is held 3 cm higher (`pos` y 0.30 → 0.33). Motion is untouched.
- Hammer-to-halo minimum, every 60 fps frame, all hammer verts: walk 0.090 → 0.101 m.
- The full per-clip table is in `halo_table.txt`. A value of 9.000 means the hammer never comes within about 0.5 m.
- `clear_before_all_props.txt` holds the exact values for every prop.

## 7. Grip, option A: `grip/`
- **Handle.** `grip_handle.py` builds a 3.4 cm wrapped dark-leather handle in the shield's own strap texels.
  - It follows the left fist's own grip tunnel: r 1.76 cm, 22/24 sectors enclosed, world direction about lateral.
  - The straight run goes from 2 cm before the fist to 3.5 cm past it.
  - Both ends bend into the board, with posts sunk 4 mm.
- **The 5 cm strap sleeve is dropped**, since it sat beside the fingers.
- **Contact** (per 10° sector around the axis, the gap from the fist to the handle surface):

  | Measure | Value |
  |---|---|
  | Sectors with fist | 30/36 |
  | Within 0.6 cm | 15 |
  | Within 1.2 cm | 22 |
  | Least gap | 0.06 cm |
  | Median gap | 0.55 cm |
  | Worst sector | 2.80 cm (the open side of the hook) |
  | Fist verts inside the handle | 0 |
  | Body verts inside the handle | 0 |

- **Before** (stage 2 sleeve): 16/31 sectors within 1.2 cm, but the sleeve sat beside the fingers.
- **Visibility.** The fist's own axis is nearly along the side camera, so in the side close-up the handle is end-on and hidden in the hook.
  - It reads as passing through the hand from below or along the board: `handle_red_with_fist_6views.png`, bottom row.
  - `across_grip_axis_before_after.png` shows the same.

## Checks: `checks/`
- `clippen`: 0 intersections in all 21 clips.
- Shield gaps are unchanged from stage 2: helm ≥ 0.106, halo ≥ 0.363, legs ≥ 0.027.
- Gate A, by intersection: shield>forearm never; other pairs as in stage 2.
- Import: 0 errors. `RESTS_DIFFER` 0. `PROBE_CMP` PASS.

## In game: `ingame/`
- Game camera z8, floor 12, seed 52.
- Contents: idle / walk / run clips, stills, `stills_zoom_grid.png`.
- In Godot, side views cut past the body (`grip/godot_side_closeups_sheet.png`, idle/walk/run): the handle's wrapped round
  end shows inside the fist hook, end-on (tile 2's grey disc is the camera's near-clip cut, not geometry).

## Reviewer (independent, close-up checklist): BLOCKER 0 / SHOULD-FIX 3 / MINOR 4
- Fixed: finger shards (both fists, no holes in Godot), wrist-cuff sawtooth, see-in gauntlet tube, halo overlap (game camera).
- Improved: inner sleeve reads as mail now; but it still rises above the top upper-arm lame / over the elbow cop (should-fix).
- Should-fix: the grip handle does not read as through the fist in the normal side/back/front views (axis is end-on to the
  side camera; only the round end shows in the fist hook); the left hand reads as an open hook, not a tight fist (raw Tripo).
- Minor: gauntlet mail cap reads as a lid; thin seam slivers at the upper arm/elbow (present before too); a small cuff mark;
  cape flares as a dark blob at the game camera.

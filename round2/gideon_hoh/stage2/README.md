# Gideon, Hand of Heaven: stage 2 (body + shield)

Game branch `tripo-rigs-hoh` (DepthsOfHell), commit 080c3224 (WIP b31a180a, README 2031d260). Bone rests, clips, wrists and the -60 deg shield yaw are unchanged. Stage-1b motion is unchanged.

## What changed
1. **Arms** (`gideon_hoh_tripo.glb`).
   - The raw Tripo arm faces that the rig had deleted are back. That covers the cut_contacts cuts plus 89 large triangles whose corners survived but whose interiors were gone.
   - Arm loss above the wrist (mesh audit) went from L 351 / R 307 cm2 to **0 / 0**. Coverage with the arm raised is 100 %.
2. **Tripo gauntlets.** The raw closed fists are rigid on hand.l/r and blended over the cuff. The CC0 hands are removed.
3. **Inner sleeve.** A dark mail sleeve sits under the open pauldron/rerebrace side.
4. **Rests.** Nodes, skins, IBMs and animations are byte-identical to stage 1 (verify3). In game: RESTS_DIFFER 0, PROBE_CMP PASS.
5. **Shield** (`gideon_hoh_shield.glb` + `data/mob_models.json`).
   - Height 1.30 m: scale 1.1192.
   - Mount: pos [0.0171, 0.0069, -0.0367], rot [0, -60, 0].
   - A round, wrapped grip sleeve was added to the shield's own grip. It is a second primitive on the shield's own material, with UVs on the strap's dark-leather texels (metal 0, rough 0.7).
   - The sleeve has helical cord wraps and two end collars. It is 5.0 cm across and 14.3 cm long, and the strap's hand section is pulled inside it.

## The grip, before -> after
`grip/`:
- `grip_ba_{idle,walk,run}.png`: six views each; top row is BEFORE (flat strap), bottom row is AFTER.
- `grip_axis_views_before_after.png`: views along the grip.

Contact, measured on the same axis through the fist hollow, per 10-degree sector around it:

| | sectors with fingers within 1.2 cm | worst sector gap | least gap | fist verts inside |
|---|---|---|---|---|
| BEFORE (flat strap) | 5 of 30 | 6.05 cm | 0.56 cm | 0 |
| AFTER (sleeve) | 16 of 31 | 3.33 cm | 0.13 cm | 0 |

Within 2 cm, the AFTER figure is 25 of 31 sectors. Sector gaps are in `contact_*.json`.

**Caveat.**
- The Tripo left fist is a closed fist. Its own grip axis runs about 80 degrees to the shield's strap (`fist_tunnel.py`, see `left_fist_along_its_grip_axis.png`).
- So the sleeve sits in the ring made by the thumb, fingertips and heel of the hand. It does not run through the curled fingers.
- A real through-the-fist grip would need one of two things:
  - the mount turned about 80 degrees, which changes the look and the wrist;
  - a separate handle along the fist axis.

## Gate A (every arm joint through its range; FL / FR / 45 game camera / facing; 900 px tiles)
`gateA/gateA_<sweep>.jpg` covers abd, flex, back, elbow, roll, wflex and wdev. `gateA_intersection_table.txt` gives intersecting triangle pairs per pose.
- **Pauldrons.** Side raise to 158 deg: no pauldron-head or pauldron-torso intersection from 80 deg up.
  - Forward raise 140 and 160: the left pauldron touches the hood (21 / 18 triangle pairs). This is the same mesh as stage 1, and no clip reaches it (see below).
- **Shield vs forearm.** No intersection anywhere, including wrist flex ±35 and deviation ±25.
- Shield vs legs/torso intersects only with the arm hanging at 0 deg or at forearm roll -80. No clip reaches either pose.
- The static arm-torso and pauldron-torso overlaps at the neutral pose are layering in the Tripo mesh. They are equal in stage 1.
- `gateA_behind_surface_table.txt` is the older "behind the nearest surface" metric. Thin open shells make it misread, for example the forearm behind the board.

## Clips (every clip, with the 1.30 m shield)
`checks/`:
- `intersections_per_clip.json`: 0 intersecting triangles in all 21 clips for:
  - pauldron.l/r vs head;
  - shield vs forearm.l, torso, legs and head.
- `shield_gaps_per_clip.json`: the least vertex distance from the shield to the helm, the halo and the legs.

| clip | shield>helm | shield>halo | shield>legs |
|---|---|---|---|
| catch | 0.464 m (f12) | 0.838 m (f12) | 0.097 m (f20) |
| combo | 0.499 m (f90) | 0.738 m (f124) | 0.027 m (f116) |
| death | 0.509 m (f12) | 0.512 m (f70) | 0.149 m (f20) |
| empty | 0.943 m (f40) | 1.224 m (f108) | 0.241 m (f122) |
| groundstorm | 0.214 m (f48) | 0.579 m (f150) | 0.167 m (f180) |
| heaven | 0.105 m (f144) | 0.503 m (f146) | 0.107 m (f206) |
| hit | 0.528 m (f0) | 0.799 m (f10) | 0.217 m (f0) |
| idle | 0.572 m (f70) | 0.970 m (f150) | 0.402 m (f190) |
| javelin | 0.469 m (f88) | 0.722 m (f88) | 0.173 m (f94) |
| lunge | 0.470 m (f34) | 0.740 m (f64) | 0.116 m (f92) |
| parry | 0.438 m (f54) | 0.864 m (f54) | 0.298 m (f46) |
| prayer | 0.415 m (f44) | 0.868 m (f44) | 0.084 m (f258) |
| rain | 0.269 m (f40) | 0.447 m (f42) | 0.099 m (f26) |
| rapture | 0.483 m (f226) | 0.757 m (f208) | 0.225 m (f0) |
| run | 0.304 m (f0) | 0.638 m (f0) | 0.089 m (f38) |
| shieldthrow | 0.252 m (f40) | 0.345 m (f32) | 0.225 m (f0) |
| stagger | 0.436 m (f42) | 0.693 m (f52) | 0.030 m (f46) |
| swordcombo | 0.415 m (f104) | 0.664 m (f118) | 0.056 m (f38) |
| throw | 0.466 m (f94) | 0.723 m (f92) | 0.169 m (f102) |
| thunderstep | 0.336 m (f38) | 0.703 m (f38) | 0.070 m (f34) |
| walk | 0.400 m (f2) | 0.765 m (f2) | 0.154 m (f58) |

The tightest are helm 0.106 m (heaven) and halo 0.345 m (shieldthrow). Legs come within 8 cm in combo 0.027, stagger 0.030, swordcombo 0.056, thunderstep 0.070 and run 0.089, but nothing intersects (the triangle test above). The shield passes close in front of the thigh.

## Mesh audit (guardian_lessons §21)
`audit/`: `audit_after.json`, plus `audit_before_stage1.json` for comparison. The crops are on a green background (see-through check).

## In game (z8, floor 12, seed 52)
`ingame/`: `s2_{idle,walk,run}.mp4`, `stills/`, `stills_grid.png` and `stills_zoom_grid.png` (rows: idle, run, walk). Import gave 0 errors; RESTS_DIFFER 0; PROBE_CMP PASS (walk 0.17 cm / 0.19 deg, run 0.16 cm / 0.10 deg).

## Independent review (stills only)
No BLOCKER at the game camera.

SHOULD-FIX, close-up only:
1. The inner sleeve shows as a black tube above the upper-arm lames (`audit/test_upper_in_g.png`), and black mail fills the elbow opening (`test_elbow_g.png`).
2. The raw Tripo fists have jagged triangle shards on the fingers.
3. There is a sawtooth dark band at the wrist cuff, between the gauntlet and the vambrace.
4. You can see into the open gauntlet tube from inside the forearm (`test_fore_in_g.png`).
5. The grip sleeve reads as wrapped cord and is better than the flat strap. But it sits against or beside the fingers rather than inside the fist (see the caveat above).

MINOR:
- The hammer overlaps the halo at flex 140-160 and elbow 130, and from the camera in some walk and run stills. This predates this round.
- At the extreme gate poses (back 15/30, abd 0, wflex -35) the shield crosses the thigh or cape, and at abd/flex 160 the shield top meets the halo.
- There is a small notch on the pauldron edge (`clip_pit_g.png`).

The reviewer found that the shield size reads well in game, with no clipping in any in-game still.

## Tests
`--only=gideon`: 195 ok, 0 script errors, ALL TESTS PASSED.

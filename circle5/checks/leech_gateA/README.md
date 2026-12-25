# Mire Leech (M5-L): gate A (rig `mire_leech`)

Branch `c5-rig-mire-leech` (DepthsOfHell), commit `8118a620` (pushed; the previous gate build was `9da88d47`, whose mesh, skin and caps are unchanged).
glb: `assets/characters/mobs/mire_leech/mire_leech_tripo.glb`.
Built from `tripo-models/mobs/M5L_mire_leech_tex.glb` (leech paint v2), which was only read.
Scripts: `tools/character_fit/mire_leech/` (`build.sh` runs it end to end). No clips keyed.

## What is in this pack
- `00_tail.jpg` .. `12_head.jpg`: one sheet per spine bone.
  - Columns: rest, then each direction at its cap.
  - Rows: top, side (creature's left), game camera (45 yaw, 38 down), and a close-up of the inside of the bend.
- `13_lips_blender_native.jpg`: the same sucker sheet with Blender's own normals, for comparison with `13_lips.jpg`.
- `13_lips.jpg`: the eight sucker petals together (rest, flare +25 cap, flare +12, close -25 cap, one petal alone).
  - Views: front, 3/4 above, side, game camera.
- `14_zz_combined.jpg`: rest plus 7 combined poses, from the side, game camera, top and front:
  - S-curve slither;
  - inchworm loop;
  - rear-up strike;
  - latched drain;
  - death curl;
  - lunge (new);
  - defensive coil (new).
- `15_zz_bar_game_zoom.jpg`: the same poses at the game's pixel size (Blender emulating Godot's orthographic 720 px for 12 m and 8 m;
  pixels enlarged x2.5). The real-Godot version is `godot/godot_combined_game12.jpg`.
- `aa_audit_rest.jpg`: mesh audit of the shipped glb at rest, six sides plus the game camera.
  - Row 1: textured.
  - Row 2: back faces culled on green, so a hole or a flipped face shows green.
- `godot/`: Godot 4.7.2 shots, **Forward+ on D3D12**, hidden desktop, the shipped glb posed through its own Skeleton3D
  (`tools/character_fit/mire_leech/godot/`):
  - `godot_sucker.jpg`: rest, flare 25, close 25 and one petal, from the front, 3/4 and game angle;
  - `godot_attack_suckers.jpg`: the sucker in the strike, latch and lunge;
  - `godot_combined_game12.jpg`: the 8 combined poses at the game's own pixels;
  - `godot_combined_game4.jpg`: the same poses closer.
  - Lighting there is a plain key + fill + ambient, not the Circle 5 floor's.
- `cmp/`: comparisons that settle the reviewer's two sucker flags:
  - `cmp_sucker_shading.jpg`: Blender native vs Godot-skinned normals vs real Godot;
  - `cmp_cup_zoom_native_vs_godot.jpg`: the cup at 3 o'clock, zoomed;
  - `cmp_cup_paint.jpg`: the cup paint before and after;
  - `cmp_cup_unwrap_before_after.jpg`: the cup texels unwrapped to angle x radius.

Renderers:
- Sheets: Blender 5.3.1 Workbench, STUDIO light, TEXTURE colour, exposure 0.4, back faces drawn; mesh posed by its armature, shaded with Godot-skinned normals (n' = normalize(sum w R n)).
- The `*_blender_native` comparison pages: Blender 5.3.1 Workbench, STUDIO light, TEXTURE colour, exposure 0.4, back faces drawn (glTF doubleSided, as the game).

Every sheet shows the shipped glb, imported fresh and posed through its own armature. Tiles are 700 px.

The numbers on each sheet are measured on the mesh Blender evaluated:
- max edge stretch vs rest, and edges past x2.2;
- flipped faces;
- the ring radius kept at the worst vertex (LBS girth loss);
- self-contact: skin closer than 1 cm that was more than 6 cm apart at rest;
- "glb-numpy": the largest gap between Blender's mesh and the numpy rig the caps were measured on.

## Body and frame
- Size: 2.53 m long, 0.58 m wide, 0.50 m tall.
- Facing: the mouth faces -Y in Blender (+Z in Godot). The belly lies on z 0; the origin is under the middle of the body.
- Rest pose: lying on its belly. The Tripo body is a spindle that touched the ground only in the middle, so both ends
  floated 8-10 cm. Small bends are baked into the rest so the belly lies on the mud from the tail stalk to the neck:
  - the stalk is 4 cm up at the disc;
  - the mouth's lowest rim is 1 cm up;
  - the tail disc's rim is on the ground.
- All bones are at zero in the glb. Bake angles (degrees, local up):
  - front: seg_07 -1.8, seg_08 -6.0, seg_09 -1.2, seg_10 +0.7, seg_11 +1.9, head +8.5;
  - rear: seg_05 -7.3, seg_04 +1.8, seg_03 +4.3, seg_02 +5.5, seg_01 +5.2, tail +5.8.

## Skeleton (22 bones, armature `Rig_Medium`; 21 deform, `root` does not)
- `root` (origin, no skin).
- `seg_06` (the middle; chain base, whole-body tilt):
  - front: `seg_07` > `seg_08` > `seg_09` > `seg_10` > `seg_11` > `head` > `lip_1` .. `lip_8` (the 8 sucker petals);
  - rear: `seg_05` > `seg_04` > `seg_03` > `seg_02` > `seg_01` > `tail` (the tail disc).
- Joints sit on the ring grooves of the body (file x -0.440 .. 0.391); the head runs to the sucker cup.
- Bone names avoid hips/spine/chest (the game's PoseLayer flinch and JointLock look those up), except `head`.
- No bone scale anywhere: pulsing and inchworm moves are done with bends.

## Caps (`rig["joint_caps"]` in the glb, degrees about each bone's own axes)
- Axes on the spine bones:
  - x+ raises the far end;
  - z+ swings the far end to the creature's left on seg_06..head, and to its right on seg_05..tail;
  - y is the twist.
- Axes on the lips: x+ flares the sucker open, x- purses it.
- How a cap is picked: per bone and direction, the largest 5° step that passes all three tests:
  - the ring keeps at least 95% of its radius;
  - no edge stretches past x2.2;
  - no face flips.
  - The lips must also not fold past 60°.

| bone | up | down | left | right | twist | sheet |
|---|---|---|---|---|---|---|
| tail | 30 | 35 | 30 | 30 | 35 | 00_tail |
| seg_01 .. seg_05 | 35 | 35 | 35 | 35 | 35 | 01 .. 05 |
| seg_06 (whole-body tilt) | 20 | 20 | 45 | 45 | 90 | 06_seg_06 |
| seg_07 .. seg_11 | 35 | 35 | 35 | 35 | 35 | 07 .. 11 |
| head | 35 | 30 | 35 | 35 | 35 | 12_head |
| lip_1 .. lip_8 | flare 25 | close 25 | - | - | - | 13_lips |

## Mesh surgery (before any bone)
- 5 slits and holes closed (vertex pairs 0.49 mm and 1.2 mm apart merged).
- The 2.4 mm hole inside the mouth fan-filled: it is the open base of the inner tooth that Tripo fused into the skin.
- 17 teeth: the base ring pulled along the tooth's own axis until 1 mm inside the skin (pulls of 0.2-4.4 mm on 7-8 mm
  teeth; tips and visible length unchanged).
- The back crease (texture review flag 8): the ring groove at file x 0.05 on the creature's left set onto the mirror of
  its right side, faded at the edges (move max 3.0 mm). Max dihedral there went from 136° to 94°.
- Result:
  - 7,963 welded verts, 15,322 tris;
  - body closed (0 boundary edges), 0 non-manifold edges, 0 orientation conflicts;
  - 54 islands: the body, 6 eye spots, 47 teeth.
- Normals: the Tripo normals are kept through every step as custom normals (the normal map was made against them).

## Sucker cup paint (new in this round)
- Problem: the texture projection painted the 16 outer teeth onto the cup surface behind them. Those teeth lie flat
  across the cup at rest, pointing inward, so the paint shows as cream "ghost teeth" in the colour map, with faint copies
  in the normal and ORM maps.
  - At rest the real teeth hide them.
  - On flare (latch, strike, lunge) the teeth turn forward and the wedges show as pale streaks in the cup.
  - They are in Blender and in real Godot alike, so this is paint, not shading.
- Fix: `tools/cup_paint.py`, swapped into the glb after the Blender build by `glb_swap_image_leech.py`.
  - Each cup texel gets its (angle, radius) about the mouth axis; the cup's UVs are spread over many islands, so the
    work is per texel by 3D place.
  - Texels clearly paler than the cup colour at the same radius move to a neighbouring cup texel's colour, with a
    soft mask, inside the band the teeth cover. Normal and ORM texels move the same way.
  - Nothing outside that band changes.
- Numbers:
  - 21143 texels changed of 70321 cup texels (this count includes gutter texels next to cup triangles);
  - band r 0.0135-0.0395 file units;
  - how much paler than the cup colour the band is (95th percentile, luminance): 29.2 before, 3.3 after.
- Unchanged:
  - the normal map is still 8-bit RGB PNG, with 12,023 texels changed and the rest lossless;
  - colour and ORM are re-encoded as JPEG q95 (no change elsewhere).
- The glb is 3.05 MB, down from 3.54 MB, because the normal PNG compresses better. Mesh, skin and caps are
  byte-for-byte the same.

## Weights
- Along the body: smooth hats over the bone's length, Gaussian-smoothed (sigma 1/4 bone length), at most 3 bones per
  vertex. Left and right are symmetric by construction.
  - Bone heat on a tube gives the same falloff, only noisier and asymmetric.
- Sucker:
  - the head's share near the cup goes to 8 petals by angle, blended 11° either side of each border;
  - the inner cup ramps from radius 0.0225 to 0.0285 (file units);
  - the outside of the lip only from radius 0.038 outward.
- Rigid parts:
  - teeth and eye spots: 100% on one bone (each outer tooth on its petal; the rest on `head`);
  - the tail disc: 100% on `tail`.
- At most 4 influences per vertex; influences under 0.2% dropped.

## Checks and what I looked at myself
- Numbers on every sheet: 0 edges past x2.2 and 0 flipped faces in every pose; ring radius >= 95.4% everywhere;
  glb-numpy gap <= 0.01 mm.
  - Worst edges: x2.14 (tail down 35), x2.13 (tail left/right 30), x2.04 (head down 30 and latched drain).
  - Self-contact: only seg_10 up 35 (4 verts, top crests 9.1 mm apart: touching, no pass-through).
- The glb's own skin data (JOINTS/WEIGHTS/inverse binds, `glb_pose.py`) posed in numpy matches Blender's mesh to
  0.00 mm. The bind check (rest global x inverse bind) is the identity to 3e-7.
- Godot (Forward+ D3D12): every combined pose posed through the Skeleton3D matches the Blender and numpy shapes.
- I opened full-size crops (700 px tiles, rest beside pose) of:
  - the tail at each cap (down 35, left 30, twist 35);
  - head up 35 and down 30;
  - seg_10 up and down 35;
  - seg_05 and seg_07 up 35;
  - seg_09 left 35;
  - seg_04 down 35;
  - the sucker at flare, half flare, purse and one petal (front, 3/4, side, game);
  - the lunge and the coil in all 4 views.
  - Godot shots: the flared and pursed sucker (front, 3/4, game angle) and all 8 combined poses at game zoom 12 and 4.
- At the game camera (zoom 12, mob about 150 px long) every pose reads cleanly. The sucker interior is a few pixels, so
  all sucker findings below are close-up only.
- Mesh audit page: no green (no hole, no flipped face) from any side; 54 islands as listed under surgery.

## Reviewer flags (one independent Opus reviewer on run1's sheets: PASS WITH FLAGS, no blocker), my verdict at full size
- MAJOR 1, "hard-edged pale wedges in the inner cup on flare": two different things.
  - The hard-edged polygonal bright patch is Blender's shading only. Blender re-derives custom normals per split side
    of the UV-seam-split deformed mesh. The patch is absent with Godot-skinned normals and absent in real Godot (see
    `cmp/cmp_sucker_shading.jpg`).
  - The soft pale streaks were real: paint (the "ghost teeth", see Sucker cup paint above).
  - FIXED by repainting the cup (`cmp/cmp_cup_paint.jpg`). The teeth's footprint is gone from colour, normal and ORM,
    and only a faint trace is left at full zoom.
- MAJOR 2, "blocky hard patches behind the upper rim on purse": Blender's shading only.
  - Godot-skinned normals and real Godot show a smooth puckered ridge where the petals meet: a real, mild fold that
    reads as a pursed sucker.
  - Invisible at the game camera. No change.
- MINOR, tail stalk crease on twists: not present with Godot-skinned normals (Blender shading).
- MINOR, dorsal shading step on seg_05/seg_07 up: ring crests bunching on the compressed side. Natural; close-up only.
- MINOR, belly crease on down bends: the belly stays smooth in the Godot-normal tiles.
- MINOR, seg_09 left notch: at the single-joint 35° cap the inner corner reads slightly angular. Close-up only, and
  clips spread a turn over 2-3 joints (clip rule below). Accepted minor.
- MINOR, neck ring tuck on seg_10/11 up: ring bunching with no pass-through (closest skin 9.1 mm at seg_10 up 35).
  Accepted minor.

## Open faults (accepted minor, close-up only)
- Purse cap (-25): the outer tooth tips meet and two cross at 12 o'clock; the mouth still gapes slightly. Close-up
  only.
- seg_09 (and any single neck joint) at its 35° side cap: a slightly angular inner corner. Close-up only.
- Cup paint: a faint trace of the old tooth footprint is left on the right half of the cup at full zoom.
- Not rig faults, for the texture owner:
  - The glb material has no roughness factor, so the ORM green (~0.45) makes the body glossy in Godot (see the Godot
    shots).
  - Blender's Workbench sheets are matte by design.

## Clip rules (for whoever keys the clips)
- A head or tail bent down on its own sinks below the ground. Pair every down-bend with a lift (raise the bones behind
  it, or lift the root).
- Closing the sucker at the -25 cap still leaves it slightly open (a small gape). That is the tightest purse the skin
  takes.
- Spread a big turn over 2-3 joints (for example 15 + 15 + 10). One neck joint alone at its 35° side cap shows an
  angular inner corner.
- At the purse cap the outer tooth tips meet and cross at 12 o'clock. Fine for a snap; don't hold it.
- The rear-up strike (front ups summing to about +100°) points the sucker straight up. For the lunge, aim it forward:
  the front ups must sum to about 0 to +10°, as in the lunge pose here (seg_11 and head bend down against the rise).
- The latched drain reads close to rest without motion: give it the pulse (seg_07/08 and seg_04/05 up-down waves,
  lips 10-20).
- seg_06 is the whole-body tilt bone (it has no skin bend of its own). Turn the body with it, not with the root.
- The death curl and the coil are grounded poses: any curl past these needs the lift as well.
- Eyes: the eye spots are rigid on `head` (no lids). There is no blink to key on this mob.

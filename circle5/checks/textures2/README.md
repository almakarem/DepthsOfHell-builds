# Circle 5 texture checks, round 2: the Washer's "square patches" and the Cantor's bell

Worker c5tex2, 2026-12-25. Blender + numpy only, no Tripo calls. Every image here is a still render. **No Godot shots** are in this pack.

| Images | Renderer |
|---|---|
| `washer/softrender/`, `cantor/softrender/` | numpy software rasteriser (`locate3.py`, modes `studio` / `game`): albedo, Godot-style double-sided shading (the normal flips on back faces, as with Godot's `cull_disabled` and side check), and numpy copies of the studio and game light rigs from `proof2.py` (same sun angles, colours and energies, game torch, linear light). No normal map, no shadows. |
| `washer/blender/`, `cantor/blender/` | Blender 5.3.1 EEVEE (`proof2.py`, a copy of c5tex's `proof_render.py`), rest pose, orthographic; `*_wb` = Workbench (STUDIO light, texture colour, no back-face culling), the look of the gate A sheets |
| `cantor/c1_robe_front_ortho_before_after.jpg` | numpy front orthographic image of the robe texels around the bell (the working view of the C1 fix) |
| `cantor/uv_before_after_changed_outlined.jpg` | the 4096 Color texture itself, before / after, with every changed texel region outlined in red |

Lights: **game** = the level's moon (0.55, 0.45, 0.85) plus purple ambient and a torch. **studio** = a neutral 3-point rig.
`game_*` shots use the game camera: yaw ±45 (front) or 135 / 225 (back), 38 degrees down. Each pair is BEFORE on the left and AFTER on the right, at the same camera and light.

## The Washer (G5-1): the "square patches" were mesh normals, not texture

Gate A (`circle5/checks/washer_gateA/`) listed two "raw texture" faults: a pale/black square patch on the back of the skirt near the hem, and a small square on the apron front.

- **The texture is clean at both places.** Unlit renders show neither patch. The texels under the patch match the cloth around them, and the rig's `washer_Color` equals the raw Tripo Color resized (mean difference 0.9, jpeg noise).
- **Skirt back:** a few faces near the hem have vertex normals that oppose their winding (one rig vertex normal points into the skirt). Under a double-sided material (Godot's `cull_disabled` flips the normal on back faces; Workbench does the same), those corners shade as if lit from behind. That gives the dark bar and the pale block. The raw Tripo mesh has the same fault at the same place.
- **Fix:** `glb_fix_normals.py` rewrites only the NORMAL values of the vertices whose normal opposes the winding. Each such normal becomes the angle-weighted mean of its faces' winding normals. Indices, UVs, skin, images and the JSON are untouched, and the file size is the same. On the rig glb: 612 faulty corners before, 277 after. 217 vertices were fixed. 189 were left alone because their own faces disagree in winding: 53 on the brush, 4 at the hem, and the rest at the face, neck and cuffs. None of those show in these checks.
- **Result** (`washer/softrender/`): the bar and the pale block are gone in studio and game light: back, front, both back 3/4 game angles, close-up and game zoom. `hem_back_game_changed_pixels.jpg` maps every pixel the fix changes in that view (red >20 levels, yellow 8-20). Only the two patches and a few brush-bristle edges change.
- **Blender** (`washer/blender/`, 24 of the 46 pairs rendered; EEVEE studio + game, and Workbench): `back_hem_*` and `back_q3l_game_*` show the bar and the pale block in BEFORE and clean cloth in AFTER, in all three looks. Pairs away from the hem (front, apron, head, shoulders, brush) change by at most a few hundred pixels at mesh edges, with no visible difference.
- **Workbench only:** a soft dark smudge stays where the left (dark) patch was, in BEFORE and AFTER (`back_hem_wb.jpg`). It is not in EEVEE studio or game, and not in the numpy renders. The numpy view-space light (`softrender/hem_back_viewlight_rig_nfix_nfixflat.jpg`: rig, nfix, nfix with flat face normals) does not show it either, so it does not come from the stored vertex normals. Most likely it is Blender's own custom-normal handling around the few mixed-winding hem vertices. Godot reads the vertex normals directly, as the numpy renderer does. See the open list.
- **Apron front square:** this is a quad whose winding AND normals both point inward. It does not show under the double-sided material (Godot, the gate A Workbench sheets, these renders), only in a renderer without the back-face flip. Left as is.
- **Deliverable:** no image changed, so there is no `washer_tex.glb`. The fixed file is `washer_nfix.glb` (the rig glb with only the NORMAL values changed). Every export can be fixed with `glb_fix_normals.py <in.glb> <out.glb>`, which is idempotent and works on plain glbs only. Paths and hashes are in the handoff notes.

## The Cantor (G5-4): bell paint and C1

Body (local, not in this repo): `tripo-models/characters/c5_cantor_tex.glb` (c5tex fin4, new UVs), unchanged. The new file
`c5_cantor_tex_bell.glb` is a copy with only the `cantor_Color` image swapped. Mesh, UVs and `cantor_ORM` are byte-identical.

- **Bell paint (flag C8):** procedural from 3D position, so it is seamless across the bell's 29 UV charts.
  - Base: aged bronze from the G5-4 concept's colours, with worn light-gold and dark-bronze patches. The old paint's dark drawn lines (bands, small cracks) are kept, faded.
  - Verdigris: teal-green blotches, heavier on the waist, sound bow and lip, covering 38% of the outer surface. The albedo mean (88, 106, 86) matches the concept's (89, 107, 89).
  - Grime: dark grime in the mesh recesses and under the crown. The inner mouth and the clapper are darker.
  - Crack: the concept shows one. It runs from the lip at front-left up past the waist, with one branch and a short spur, and has a verdigris/grime halo.
  - The chain was left as it is: it is already rusty brown, like the concept.
  - `bell_concept_vs_after.jpg` shows the concept beside the result.
- **Checks:** numpy pairs in `cantor/softrender/`. Blender EEVEE studio/game pairs in `cantor/blender/` (24 pairs: bell close-ups front, 3/4 and side, bell at the game angles, chest, full front, game camera full and zoom). The EEVEE pairs include the normal map and ORM. In both renderers the bell reads as aged bronze with verdigris, and the halo, the ghost bell and the ghost lip shadow are gone.
- **C1 (white halo, ghost bell lip):** this was bigger than "close-up only". The robe behind the bell carried a white bell-shaped area, plain from the side views and at the game camera (BEFORE in `game_full45_*`, `bell_side_l_*`). It also had a white/black rim around the bell and chain, and a drawn grey shadow of the bell's lip below it.
  - Repainted: the robe texels hidden behind the bell and chain in the front view, their rim, the drawn outline bits, and the grey ghost-lip shadow.
  - Method: a smooth fill from the robe around them, in the front orthographic view. The olive drips under the bell are kept.
- **JPEG:** a lossless block splice with libjpeg-turbo (`jpeg_splice2.py`). Only the 16×16 blocks that touch changed texels are re-encoded, with the original tables. Every other block is bit-identical. Inside the re-encoded blocks, the texels that were not meant to change move by jpeg noise only: 111k texels, mean 2.6 levels, 2.7k of them more than 8, at most 28.

## Open / accepted

| Item | Status |
|---|---|
| Washer right-wrist pale square (gate A reviewer flag 11) | Shows only in the bent-wrist close-ups (extend 35 / side +30). It is not in the texture at rest and is not a normal fault at rest; most likely the crease folds over in that pose (weights). **Accepted minor**, for the rig worker if it shows in clips. |
| Washer: 189 mixed-winding vertices left (brush, face/neck, cuffs) | Not visible at the game camera or in the close-ups here. |
| Washer apron-front inward quad | Invisible under the double-sided material. Left as is. |
| Cantor: tiny dark specks near the bell's right lip, and the smooth (painterly) robe fill behind the bell | Close-up only. |
| Cantor: the old paint's faint drawn lines on the bell read as small extra cracks beside the main crack | Close-up only; kept on purpose. |
| Washer: soft dark smudge at the old left hem patch, **Workbench only** (BEFORE and AFTER) | Not in EEVEE, numpy or the game-light renders. Worth one look in Godot when the clip worker has her in the level. |

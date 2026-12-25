# Circle 5 texture checks (free fixes: Blender + numpy, no Tripo credits)

Worker c5tex, 2026-12-25. Every image here is a still render. **No Godot shots** are in this pack.

| Images | Renderer |
|---|---|
| `phlegyas/`, `cantor/`, `leech/` pairs, `lineup/` | Blender 5.3.1 EEVEE (`proof_render.py`, 32 TAA samples) |
| `*/ghost_hand_fix/`, zoom checks | numpy software rasteriser (`softrender.py`, albedo + simple shading) |
| `ragnar/` raised-arm sheets | Ragnar's own gate A tool (`gate_a.py` at 1d6f677a, Blender Workbench, textured) |

Lights: **game** = moon (0.55, 0.45, 0.85) plus purple ambient, as in the level. **studio** = a neutral 3-point rig.
Each pair is BEFORE (the Tripo body as delivered) on the left and AFTER on the right, at the same camera and light.

## Phlegyas (G5-3) and the Cantor (G5-4)

Bodies (local, not in this repo): `tripo-models/characters/c5_phlegyas_tex.glb`, `c5_cantor_tex.glb`.

- **Why they were smeared:** Tripo's own UVs on these two bodies are broken, not just the paint. Phlegyas: median stretch 78:1,
  9,558 of 32,433 UV triangles have zero area, 13% of the atlas is used. Cantor: 50:1, 15,493 of 33,219 zero-area, 6% used.
  (The Washer, for comparison: 1.3:1, 22 zero-area, 64% used.) Anything painted into those UVs stays streaked.
- **What was done:** a new UV layout on the same geometry (positions unchanged; the vertex split differs because of the new
  seams). The clean turnaround views were projected onto the body, blended by facing angle, then cleaned with material masks.
  Tripo's original texture fills what no view sees and adds fine detail. Tripo's normal map is kept where it is good.
  **The `_tex` glbs have new UVs, so any rig or weight step must start from the `_tex` glb, not from the raw one.**
- Versions: Phlegyas **fin6b** in the pairs here (fin5 plus the ghost-hand fix), Cantor **fin4**.
- `lineup/`: the game camera (yaw 45, pitch 38 down, and the mirror view) with Ragnar, the Washer and the Fury at game scale,
  BEFORE and AFTER. The new bodies sit level with the three finished ones. The Cantor is the brightest by design (pale, white ruff).

### Independent review (Opus reviewer, given only the images and the concept files) and status

Verdict: both **PASS WITH FLAGS**.

| Flag | What | Status |
|---|---|---|
| P1 | Ghost fingers (with nails and red outlines) painted on the coat beside both hands. You can see them as a small flesh patch at the game camera. | **Fixed in fin6b.** The pairs and lineup now show fin6b; `phlegyas/ghost_hand_fix/` has the 4096 close-ups and a whole-body map of every changed texel (red). |
| P2 | Faint ghost of the chain/hook outline and a lighter panel seam on the coat | Open, close-up only |
| P3-P5 | Grey blotches on the lower coat in the studio light; pink hair strands; pale boot patches | Open, close-up only |
| P6 | A dark triangle | Mesh hole, also in BEFORE: for the rig/cleanup step |
| P7 | Soft hair at the crown | Open, close-up only |
| C1 | White halo and a ghost bell lip around the bell and chain | Open, close-up only |
| C2 | Straight line across dark facets, lower front | The facets are mesh holes, also in BEFORE: for the rig/cleanup step |
| C3-C7 | Box seam on the lower back; smear on the side hem; white toenails; hem line a little low; hands/sleeve swirl | Open, close-up only |
| C8 | The bell is plain brass, not cracked verdigris bronze | Open, a paint pass on the bell if wanted |

Fix in fin6 (finish.py `hand_guard`): the coat and boots are found as mesh shells whose original texture is almost never
skin-coloured. Per view, wherever that view paints skin colour on one of those shells, the view is dropped there, with a
1.2%-of-height margin so the drawn outline and nails go too. The coat there is filled from the surrounding coat.
The whole-body check showed that fin6 also smeared the crown's front band (gold counts as "skin-coloured") and the boot rims.
So **fin6b** keeps fin6 only in the hand height band (about 25-63% of body height, soft edge) and fin5 everywhere else. The crown and
boots are identical to fin5. Only the coat beside the hands changed.

## Mire Leech (M5-L)

Body (local): `tripo-models/mobs/M5L_mire_leech_tex.glb`. The Tripo leech came untextured (white). It now has a procedural
texture (`leech_paint.py`, 2048): dark olive-black wet skin, ring bands from the mesh rings, a paler ringed underside, a
reddish-brown rim along the sides, a dusty-pink sucker mouth with a darker throat, and gloss that varies across the body.
Normal and height maps come from the same paint. The pairs cover the side, top, underside, bands, both mouth views, the tail
sucker and a 3/4 view, each in game and studio light. `lineup/` has it at game scale beside the others.

The independent review (Opus reviewer, images and concept only) of the first version gave **PASS WITH FLAGS**. Fixed in v2 (the one
in the pairs):
- The underside was not paler and had dark ovals. The ring test was marking the flat belly as a groove. The belly now takes
  its rings from the flank's ring profile, is paler yellow-grey and has small mottling.
- The stripes read as thin drawn lines. They are now about 1.7x wider, broken along their length, muted and wavering.
- The studio colour was a little light and green (partly agreed). The back is now slightly darker and browner, still readable
  at the game camera.
- There were pale specular ovals on each segment, and the gloss was even everywhere. The crest sheen is halved, the roughness
  varies wet/dry, and the mud patches are matte.
- A pale smear in the throat (a mesh flaw lit by the gloss). The throat is matte now.
- The lip and tail were candy pink in studio light. Slightly desaturated.

Still open, close-up only: glassy rings near the lens and a mesh crease across the back (reviewer flags 7 and 8, left as they are),
and the big pale blotches on the back read a little like camouflage.

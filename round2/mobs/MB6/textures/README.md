# MB6 shared body textures (worker mob_mb6_tex, branch tripo-mobs-mb6-tex)

The base and the three variants (Huntsman, Tormentor, Oathbreaker) now use one copy of the body textures.
`tools/mob_tripo/mb6/share_tex.py` runs after variant_body.py. It writes each image that appears in two or more
glbs once, as mb6_body_*.jpg/png next to the glbs (same bytes, no re-encode), and the glbs point to it by uri.

## Size (bytes)
| file | before | after |
|---|---|---|
| mb6_tripo.glb | 11,836,768 | 4,643,492 |
| mb6_hunt_tripo.glb | 12,081,428 | 4,816,164 |
| mb6_torm_tripo.glb | 12,082,880 | 4,803,412 |
| mb6_oath_tripo.glb | 12,101,000 | 4,907,712 |
| mb6_body_* (5 shared images, once) | - | 7,189,123 |
| whole mb6 folder (tracked files) | 49,700,190 | 27,958,017 (+5 small .import) |

Before: 5 body images x 4 glbs = 20 copies of 5 payloads (15 duplicates, 21.6 MB). There were also 2 duplicates
inside single glbs: the hood paint = the quiver paint, and the key ring paint = the belt chain paint.
In Godot, the imported textures went from 4 x 5 body .ctex to 5.

## Same look
- Every accessor, node, skin, material and sampler is byte-identical. Each texture resolves to the same image bytes.
- Blender renders (EEVEE with normal maps, and workbench) of all four glbs, front and game camera, before vs after:
  max pixel difference 0 in every image. `*_before_after.jpg`: front before, front after, game before, game after.
- Godot: the shared textures' .ctex files are byte-identical to the old per-glb extracted ones
  (the committed .import files keep mipmaps on, as the extraction had them).
- `ingame_z8_huntsman_tormentor_oathbreaker.jpg`: guardian_look --mobs=huntsman,tormentor,oathbreaker, zoom 8,
  Mob look New, no --light. Bodies are textured, and the hood, quiver, keys, chains and tabard are all there.
- Import: no Parse/Compile Error and no "Couldn't load image". Tests guardian_tripo, mob_models, own_clips_only,
  second_circle_mobs, third_circle_mobs: ALL TESTS PASSED (327 ok, 0 fail, 0 "couldn't resolve track").

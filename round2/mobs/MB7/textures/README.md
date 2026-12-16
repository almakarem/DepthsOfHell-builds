# MB7 shared body textures (worker mob_sharetex, branch tripo-mobs-sharetex)

The base (Lost Soul) and the Gloom and Rain Wraith variants now share one copy of the body's normal and ORM maps:
mb7_body_NormalGL.png and mb7_body_ORM.jpg sit next to the glbs, with the same bytes and no re-encode. Each variant's
repainted colour map is in one glb only, so it stays embedded there. The tool is `tools/mob_tripo/share_tex.py --family`
(moved from mb6/ and generalised). variant_mb7.py runs it at its end.

## Size (bytes)
| file | before | after |
|---|---|---|
| mb7_tripo.glb | 10,312,036 | 3,903,520 |
| mb7_gloom.glb | 8,443,644 | 2,035,132 |
| mb7_rain_wraith.glb | 9,069,064 | 2,660,556 |
| mb7_body_* (2 shared images, once) | - | 6,408,373 |
| whole mb7 folder (tracked files) | 30,333,738 | 17,516,575 (+2 small .import) |

## Same look
- Every node, skin, mesh, material, sampler and accessor is byte-identical before vs after, and each texture resolves to the same image bytes.
- Blender renders of every glb at rest, front and game camera (38 deg down, 45 deg yaw), EEVEE (base colour + normal maps) and workbench, before vs after. `*_before_after.jpg` shows front before, front after, game before and game after.
- Godot: each shared texture's .ctex is byte-identical to the old .ctex extracted per glb. The committed .import files keep mipmaps on, as the extraction had them, with the same params as MB6's.
- Rebuilding from source: running the variant script again gives byte-identical glbs and shared files, and a second share_tex run changes nothing.
- Import (two passes, in one glock hold): 0 Parse/Compile Error, 0 "Couldn't load image", 0 "p_blend_shapes.size() != blend_shapes.size()". The tracked *_clips.glb.import files are left unchanged at animation/fps=60.
- Tests in the same hold, after a compile gate with 0 SCRIPT ERROR and 0 Parse Error. Groups: guardian_tripo, mob_models, own_clips_only, first_circle, second_circle_mobs, third_circle_mobs, tripo_ghost, variety, warmup. Result: ALL TESTS PASSED, 484 ok, 0 fail, 0 SCRIPT ERROR, 0 Parse Error, 0 "couldn't resolve track", 0 "Couldn't load image".
- Pixel diff, 24 renders: workbench gives max 0 everywhere. EEVEE gives max 0, except 1-2 px out of 512,000 at 1/255 in 3 images: gloom front, rain_wraith game and base front. The same "before" glb rendered twice shows the same noise (1-3 px at 1/255), so this is EEVEE's run-to-run noise on the 4k textures, not the change.
- `ingame_z8_lost_soul_gloom_rain_wraith.jpg`: guardian_look --mobs=lost_soul,gloom,rain_wraith, zoom 8, Mob look New, no --light. All three bodies are textured; none came in white.

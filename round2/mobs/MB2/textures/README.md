# MB2 shared body textures (worker mob_sharetex, branch tripo-mobs-sharetex)

The base (Candle Bearer) and the four variants (Cultist, Druid, Confessor, Drowned Monk) now share one copy of the
body's normal map and the hands' texture: mb2_body_Normal.png and mb2_body_malakar_hands.png sit next to the glbs,
with the same bytes and no re-encode. Each body's colour map is unique, so it stays embedded in its own glb.
The tool is `tools/mob_tripo/share_tex.py --family`. variant_mb2.py runs it at its end.

## Size (bytes)
| file | before | after |
|---|---|---|
| mb2_tripo.glb | 3,667,928 | 1,926,024 |
| mb2_cultist.glb | 3,742,568 | 2,000,664 |
| mb2_druid.glb | 3,736,260 | 1,994,356 |
| mb2_confessor.glb | 3,669,636 | 1,927,732 |
| mb2_drowned_monk.glb | 3,807,432 | 2,065,528 |
| mb2_body_* (2 shared images, once) | - | 1,741,777 |
| whole mb2 folder (tracked files) | 19,849,090 | 12,881,347 (+2 small .import) |

## Same look
- Every node, skin, mesh, material, sampler and accessor is byte-identical before vs after, and each texture resolves to the same image bytes.
- Blender renders of every glb at rest, front and game camera (38 deg down, 45 deg yaw), EEVEE (base colour + normal maps) and workbench, before vs after. `*_before_after.jpg` shows front before, front after, game before and game after.
- Godot: each shared texture's .ctex is byte-identical to the old .ctex extracted per glb. The committed .import files keep mipmaps on, as the extraction had them, with the same params as MB6's.
- Rebuilding from source: running the variant script again gives byte-identical glbs and shared files, and a second share_tex run changes nothing.
- Import (two passes, in one glock hold): 0 Parse/Compile Error, 0 "Couldn't load image", 0 "p_blend_shapes.size() != blend_shapes.size()". The tracked *_clips.glb.import files are left unchanged at animation/fps=60.
- Tests in the same hold, after a compile gate with 0 SCRIPT ERROR and 0 Parse Error. Groups: guardian_tripo, mob_models, own_clips_only, first_circle, second_circle_mobs, third_circle_mobs, tripo_ghost, variety, warmup. Result: ALL TESTS PASSED, 484 ok, 0 fail, 0 SCRIPT ERROR, 0 Parse Error, 0 "couldn't resolve track", 0 "Couldn't load image".
- Pixel diff, 20 renders (EEVEE and workbench, front and game): max 0 in every image.
- variant_mb2.py was also checked when rebuilding from the old embedded base: the result is byte-identical.
- `ingame_z8_candle_bearer_cultist_druid_confessor.jpg`: guardian_look with the five MB2 mobs, zoom 8, Mob look New, no --light. Four are in frame and all are textured. The Drowned Monk spawned outside the frame; its Blender before/after diff is 0.

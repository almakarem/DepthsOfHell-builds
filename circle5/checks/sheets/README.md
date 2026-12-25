# Circle 5 (Wrath): still check sheets of the 7 raw Tripo bodies (2026-12-25)

Raw Tripo files as downloaded, before any fix. Rendered in Blender 5.3 (EEVEE). Pictures for each body:

- `<name>_4view.jpg`: front, right, back and left in studio light.
- `<name>_4view_game.jpg`: the same four views in the game light (purple moon and ambient, warm torch).
- `<name>_game.jpg`: the game camera (45 deg yaw, 38 deg down) from four sides.
- `<name>_closeup.jpg`: both hands, both armpits, feet, face, back 3/4 and hem.
- `<name>_closeup2.jpg`: the face large, face 3/4, chest, upper back, back-left and back-right wide (wings), belt from both sides.
- `_<name>_stats.txt`: triangles, texture sizes, facing, real height and loose parts.

Every Tripo file faces +X; the sheets turn it to face the camera. Heights are scaled to MODEL-SPECS.md.

| Body | Code | Triangles | Textures | Height (game) | Notes |
|---|---|---|---|---|---|
| Gressil | P5 | 41,830 | 3 x 4096 (Color, ORM, NormalGL) | 2.40 m, wings span 1.89 m | Strong. White porcelain face with black cracks and tar tears, white robe soaked black from the hem, wings white with tar-black tips. Fingers are separate, with long dark claws. Floating tar drips sit under the wing tips and beside the hands; they will be removed, and the attached drips kept. 15 loose parts: the body with its wings, the head band, the legs under the robe, the eyes, drips and feather pieces. |
| The Washer | G5-1 | 31,342 | 3 x 4096 | 1.90 m | Strong. Old face, wet grey hair, headscarf, apron, rope belt with clothes pegs, scrubbing brush on the belt (kept as is), red raw hands with separate fingers, bare muddy feet. 50 loose parts (clothing layers, hair, brush, pegs). |
| Ragnar | G5-2 | 32,160 | 3 x 4096 | 2.40 m | Strong. Bear-head hood and fur cloak, studded bracers, broken wrist chains hanging free (to be rigged as dangling chains), mail and leather kilt, fur boots, braided beard. Separate fingers. 128 loose parts (cloak, bracers, chain links, belt, kilt pieces). |
| Phlegyas | G5-3 | 32,433 | 3 x 4096 | 2.40 m | Shape good (crown, ponytail, rope coil and hook on the belt, rolled sleeves). The Color texture is SMEARED: brush-like streaks across the coat, shirt and back. A repaint from the turnaround views is in progress. |
| The Cantor | G5-4 | 33,219 | 3 x 4096 | 2.80 m (bloated) | Shape good (ruff collar, bell on a chain, torn surplice over a black cassock, grey forearm sleeves, bare feet). The Color texture is badly SMEARED across the surplice and cassock. A repaint is in progress. |
| The Fury | G5-5 | 31,443 | 3 x 4096 | 2.20 m | Strong. Snake hair, grey-white skin with black tear streaks, black torn dress, a belt of live snakes, wrapped legs, bare feet, separate clawed fingers. One body for the three sisters; their looks come later. 75 loose parts (snakes, dress layers, bracelets). |
| The Mire Leech | M5-L | 15,312 | none (no material, no UVs) | ~2.5 m long | Shape good: a ringed body, a toothed round sucker mouth at the head end (+X in the file) and a flared disc at the tail. The material (dark olive-black wet skin, bands, paler belly, reddish mouth, glossy) is being made in Blender and baked to a texture. The 53 small loose parts are the teeth in the mouth. |

Close-up note: the first Gressil close-up sheet framed the wing tips instead of the hands (the wings reach wider than the hands). The script now looks for the hands only in front of the back, and Gressil's close-ups were rendered again.

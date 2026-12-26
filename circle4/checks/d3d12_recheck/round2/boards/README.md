# c4-dx12 before/after boards (partial; filled in as items finish)

- **BEFORE**: next-build c6e0c0fc (worktree DoH_d3d12vc).
- **AFTER**: the LOCAL trial 476279e9 = c4-dx12 826f65f2 + dx12-c4light afadedea + dx12-shots d387e993 (DoH_c4trial, not pushed).
- Each row shows OpenGL | D3D12 default (Cinematic, High) | D3D12 Graphics: Standard at 1920x1080, through hiddesk.
- Every dx/dxstd log says "D3D12 12_0 - Forward+".
- Shots carry an end marker (--shot).
- Files: `*_ba.jpg` is an overview at 640 per panel; `*_crop_*_ba.png` is 1:1.

## wayon (4-6: gold piles, altar, portal)
- Takes: 6 of 6 rc=0, 0 SCRIPT ERROR, 0 ERROR.
- Boards: wayon/wayon_still_ba.jpg, wayon/wayon_crop_gold_ba.png.
- Gold piles on D3D12 default: improved. Before they were pale-yellow flat blobs; after they are a darker gold with some shading, closer to OpenGL's shaded bronze.
- They are still flatter than OpenGL. A retune is planned: less emission floor on Forward+.
- On Standard, the after piles are no longer near-white.
- The chests are not in this frame. They come in the floors and knight boards.

## close (Knight and Calf bodies, zoom 4)
- Takes: 12 of 12 rc=0, 0 SCRIPT ERROR. The only ERROR is "resources still in use at exit". The after side ran on trial e78c4c36 (the gild retune is in; the bodies don't use gild).
- Boards: knight_close/*_ba.jpg, calf_close/*_ba.jpg.
- **Gilt Knight** on D3D12 default: fixed. Before, he was a dim brown in the dark room. After, he reads as gold under the brighter c4light room, with no glow and no cutout look. On Standard he is close to OpenGL.
- **Golden Calf** on D3D12 default: much better. Before he was a dull bronze; after he has a shiny gold sheen. He is still a touch browner than OpenGL, and not self-lit. On Standard he is gold and not blown out.

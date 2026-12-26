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

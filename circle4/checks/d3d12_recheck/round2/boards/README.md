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

## wayon_v2 (gild retune 80368eba: no lift, no emission, gold metallic 0.3 / roughness 0.45)
- Takes: after side only (3 of 3 rc=0, 0 errors), boarded against the same next-build before.
- Boards: wayon_v2/wayon_v2_still_ba.jpg, wayon_v2_crop_gold_ba.png, wayon_v2_crop_chest_ba.png.
- **Overcorrected.** The piles now have a dark side and two distinct mounds, but they read near black and purple, with no gold, on both D3D12 default and Standard. The metal reflects the violet ambient, and the texture is dark without its lift.
- The chests are dark oxblood: no longer pink, but too dark on D3D12 default.
- **Next: v3 = a49aff1c.** The gold keeps its GILD lift and its own metallic, takes roughness 0.45, and has no emission. The wood keeps half its lift. v3 is shot at the start of the knight job.

## wayon_v3 (gild a49aff1c: the gold keeps its lift, roughness 0.45, no emission; the wood keeps half its lift)
- Takes: after side only (trial 8c5960db), 3 of 3 rc=0, 0 errors.
- Boards: wayon_v3/wayon_v3_still_ba.jpg, wayon_v3_crop_gold_ba.png, wayon_v3_crop_chest_ba.png, wayon_v3_crop_chest2_ba.png.
- **Chests: pass.** Oxblood with grain on D3D12 default and Standard, close to OpenGL. No pink.
- **Gold piles: half there.** They have shading (two mounds, a lit side and a dark side) on dx and dxstd, but they read copper-brown, darker than OpenGL's golden bronze.

## olivier + F11 (after side = trial 8c5960db: c4-dx12 a49aff1c + c4light + shots; gold piles in frame have the copper a49aff1c look, which is not being pushed)
- Takes: 12 of 12 movie takes rc=0, D3D12 in the logs, 0 SCRIPT ERROR. The probe takes printed no PROBE lines (no probe points were passed), so the source was traced in code instead.
- Boards: olivier/olivier_*_ba.jpg (every move plus death), olivier/F11_column_crop_ba.png (death, 1:1).
- **F11: NOT fixed, and not the altar.** The red column (and the yellow one beside it) are **loot beams** over Olivier's drops: scripts/items/pickup.gd:386 `_add_beam`, shaders/loot_beam.gdshader (unshaded, blend_add, x fx_gain_add). They also show on OpenGL, but faint. On D3D12 default they are saturated and opaque, the same before and after, and still visible on Standard. The cursed_altar volumetric-fog change in c4-dx12 does not touch them. The fix lies in the loot beam's strength on Forward+, in the drops/effects thread (pickup.gd / loot_beam.gdshader), not in c4-dx12.

## calf (game camera, zoom 9; after side = trial 8c5960db)
- Takes: 6 of 6 rc=0, D3D12 in the logs, 0 SCRIPT ERROR, no reaps.
- Boards: calf/calf_*_ba.jpg (idol_charge, gilded_stomp, worship, calf_gore, death).
- **Body: pass.** The Calf reads as shaded gold on D3D12 default and Standard, close to OpenGL, and not self-lit.
- The after-side frame picks land at different moments from the before side (e.g. gilded_stomp after has no rings in frame), so these boards judge the body only. The stomp rings are the effects thread's.

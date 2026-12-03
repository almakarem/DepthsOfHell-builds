# Lilith, gate A3c (rig r94; the bones and caps are as passed in A3)

Both pages are rendered with back faces culled, as the game draws her.

## 1. `A3c_1_right_armhole_r74_vs_r94` (r74 on top, r94 below)

The columns are fwd 60, fwd 90, fwd 110, up 110 bent, across 30 and out 110 from the side, then out 110 from the back and from the game camera.

What I did, by your three points:

1. **Back to r74.**
   - `open_back_seam`, `torso_side` and `back_scraps` are off.
   - The pocket is pushed onto the ribs and relaxed over 6 passes, as in r74, with its r74 texture.
   - The ribbed side shows again. The flat beige surface is gone.
2. **The blade, removed the small way.**
   - The blade was one scrap of the armhole lining behind the armpit: 30 faces, half on the chest and half on the arm (`blade_scrap`). Only that scrap is deleted.
   - Nothing else is reweighted.
   - **Black:** in r74 the black slot under the arm was the inside of her robe, seen through the opening with back faces culled.
   - **Backing:** the robe is now backed on the inside (`inner_lining`):
     - Its trunk faces, plus the sleeved left shoulder and upper arm, are copied and turned to face inward.
     - They are painted the robe's shadowed purple, with the texture's own light and dark kept (its own 512 px texture). They keep their weights.
     - From outside the copies face away and are never drawn. Through any opening you see the inside of her clothes.
   - **Not lined:** hanging cloth on drape bones (the cap strips, the sleeve hem, the spring chains) and anything that lies on the robe's outside (hair, tatters). Lined, they showed as dark shards from behind.
   - No skin-coloured geometry was added.
3. **Out 110 ledge.** It is left as r74 had it.

### What I saw in each column at full size (bottom row, r94)

| Column | r94 |
|---|---|
| fwd 60 side | No blade. The slot under the arm shows dark purple cloth, not black. Ribbed side as r74. |
| fwd 90 side | No blade, no black. |
| fwd 110 side | No blade, no black. |
| up 110 bent side | No blade, no black. |
| across 30 side | No blade, and no black inside the armhole. One thing is left: a dark sliver 2 px wide at the front edge of the armhole, by the chest. I picked it. It is a strand of her hair, dark in the texture, not a hole. It moved there with `hair_off_arms` (r85), which you asked me to keep. |
| out 110 side | No torn edge at the top of the pocket. The ledge is as in r74. |
| out 110 back | r74's floating purple sliver behind the armpit is gone (it was the blade seen from behind). The dark ends there are the twig decoration, as in r74. |
| out 110 game | As r74. |

Other differences from r74 come from r85 changes you kept: the hair strands behind her shoulder hang a little differently (`hair_off_arms`), and so do the twig leaves on the cap.

Counted by script in the armhole of each side tile, pixels darker than 12/255 out of 255:

| | fwd 60 | fwd 90 | fwd 110 | up 110 bent | across 30 |
|---|---|---|---|---|---|
| r74 | 937 | 1427 | 1580 | 1580 | 1053 |
| r94 | 0 | 0 | 0 | 0 | 20 (the hair strand) |

## 2. `A3c_2_left_sleeve_r85_vs_r94` (r85 on top, r94 below)

The shard at elbow 140 side was a loose speck of 5 vertices on the lower arm. The A3b changes left it cut off. It is now removed (`drop_specks` runs once more after the cuts). The columns are elbow 140 side, back and game, then elbow 90 side.

## Whole rig

- I rendered the full sheet set for r94 again and compared it with A85, tile by tile.
- The changes are in the right armhole and right shoulder (back to r74), the left shoulder's armhole (dark cloth where r85 showed black through the sheet under the sleeve), and the cap strips on her right shoulder.
- I opened every changed tile and found no new hole, shard or flat face.
- The tests pass.

Rig r94 is committed over 085a10a (DoH_rigs f65b75f).

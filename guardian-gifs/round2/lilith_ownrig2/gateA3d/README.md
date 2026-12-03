# Lilith, gate A3d (rig r96; bones, caps, wrists, blade_scrap, inner_lining and the left sleeve unchanged)

Every page is rendered with back faces culled, in 700 px tiles.

## Pages

| Page | What it shows |
|---|---|
| `A3d_1_right_shoulder_back_r74_vs_r96` | Right shoulder from the back. |
| `A3d_2_right_shoulder_side_r74_vs_r96` | Right shoulder from the side. |
| `A3d_3_right_shoulder_game_r74_vs_r96` | Right shoulder from the game camera. |
| `A3d_4_armhole_side_r96` | r96 alone: the six armhole side tiles (fwd 60, fwd 90, fwd 110, up 110 bent, across 30, out 110). |

On pages 1 to 3, r74 is on top and r96 below. The columns are rest, fwd 60, fwd 90, up 110 bent, out 110 and across 30.

## What changed from r94

1. `hair_off_arms` is off on both sides. The hair strands are back on their r74 weights.
   - I found nothing on the left side that it improved in a tile, so I did not keep it there.
2. r85's sweep of "loose scraps" left by the cap-strip cut is off (`CAP_DROOP["scrap"]` 0). It had taken pieces of the twig on the cap and the cloth under it. The cap strips and the twig ride on r74's mesh and weights again.
3. **A hole I found in the diff against r74.** It had been there since r75, and I had missed it.
   - **What it was:** the front of the left sleeve at the elbow had a hole you could see through. It showed at rest from the front: `14_upperleg_l` rest front, and every front tile that shows the left elbow.
   - **Cause:** `cut_contacts` opens faces that join the forearm to the body below the elbow. It did not count the sleeve's new drape bone (`sleeve.l`) as part of the arm. So two faces between the forearm skin and the sleeve's hem were taken for a hand touching the body and opened.
   - **Fix:** the drape bone now counts as the arm. Both faces are back, and the tile matches r74.

## Your points

- **Spikes behind the right shoulder (page 2, every side tile):** gone. Only the twig shows there, as in r74.
- **Twig at out 110 back (page 1, column 5):** one clean branch lying on the cloth, as in r74.
  - No zigzag, no pale folded shard and no loose leaf.
  - r74's floating purple sliver behind the armpit (the blade, seen from behind) is gone too.
- **Hair strand at across 30:** gone. Script count of pixels darker than 12/255 inside the armhole of each side tile:

| | fwd 60 | fwd 90 | fwd 110 | up 110 bent | across 30 | out 110 |
|---|---|---|---|---|---|---|
| r96 | 0 | 0 | 0 | 0 | 0 | 0 |

## Worse than r74: a notch in the cap's back edge

**Where:** page 1, from the back, columns fwd 90, up 110 bent and across 30.

**What it is:** where the cap's lower edge meets the arm, a step-shaped notch about 15 px deep is cut out of the cloth's outline. r74's edge there is straight.

**Cause:** it is the lining scrap that `blade_scrap` deletes. From the back, the scrap was part of the cap's lower edge. From the side, it was the blade.

**Fix tried:** I built r97, which keeps the scrap and pins all 26 of its vertices to the chest's weights.
- From the side the blade stays gone.
- From the back the scrap hangs below the cap as a pointed tongue with a pale highlight. That is a shard, which is worse than the notch.

**Where it stands:** I kept the deletion as you asked. The notch is a regression against r74, and I am not calling it fixed.

**If you want it gone:** cut the scrap only where it reaches forward into the armhole, and keep its back strip, which forms the cap's edge. That needs its own pass through this page.

## Diff of the whole sheet set, r96 against r74

I compared every tile pixel by pixel. Any tile with more than 300 pixels changed by more than 40/255 was opened at full size. Each changed area is below.

| Sheets and tiles | What differs | Verdict |
|---|---|---|
| `10_upperarm_r`, `09_shoulder_r`, `11_lowerarm_r` (back) | The right armhole: no blade, the inner lining where r74 showed black, and r74's dark notch under the cap at rest is filled with robe. Plus the cap-edge notch above. | Better, except the notch. |
| `05_upperarm_l`, `06_lowerarm_l`, `04_shoulder_l`, `02_chest` / `01_spine` / `00_hips` (posed tiles that show the left arm), `99_zz_combined` | The left sleeve's hem on its drape bone (A3b, accepted): from the elbow down it hangs toward the ground. At out 90 and across 30 it hangs from the forearm as a curtain. The tile stretch numbers are higher there (x7.6 to x30) because the hem's top edge stretches as it falls. The left armhole shows the inner lining where r74 showed black. | As accepted in A3b. Judge the out 90 curtain in `05_upperarm_l` column 4 and `99_zz_combined` "both out 90". |
| `90_wrist_l`, `91_wrist_r`, columns roll and elbow | A3b's fix to the gate tool: each pose built from rest. r74's pages had the elbow column carry the roll. | Not a rig change. |
| `03_head` back row (all poses) | The right cap's back corner: r74 showed a dark gap below it, r96 shows robe (the lining). | Better. |
| `12_hand_r`, `13_fingers_r` side and game rows | The cap edge and lining behind the right hand's tiles, as above. | Same as r74 at the hand. |
| `07_hand_l`, `08_fingers_l`, legs, feet, toes | No tile over the threshold. | Unchanged. |

Rig r96 is committed (DoH_rigs 350dbdc). Tests pass.

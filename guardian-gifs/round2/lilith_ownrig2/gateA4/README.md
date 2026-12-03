# Lilith, gate A4 (rig r98, the final gate A candidate)

All renders cull back faces (as the game draws). Tiles are 700 px. The bones and caps have not changed since A3.

## `sheets/`: the complete set for r98

| Sheets | What they cover |
|---|---|
| `00`–`21` | Every deforming bone through its range. |
| `90_wrist_l`, `91_wrist_r` | The wrists. |
| `99_zz_combined` | Combined poses. |

Each sheet has rows for front, back, side and the game camera; the first column is rest.

## Cap corner (which of your two options I used)

**Option 1:** I deleted only the part of the scrap that reached forward into the armhole. The strip that forms the cap's back corner is kept.

How:
- `blade_scrap` now deletes only the scrap's tip: 12 of its 30 faces. These are the faces with a corner carrying more than 30 % of the arm (upper arm, pit, deltoid). Their weights ran up to 60 % arm, and that is what drew the blade forward.
- The other 18 faces are kept. They take the averaged weights of the cloth they hang from: chest 0.72, plus the same small arm share as the cap edge round them.
- Nothing is pinned to the chest.

**`A4_1_cap_corner_back_r74_r96_r98`** (rows r74 / r96 / r98; columns rest, fwd 60, fwd 90, up 110 bent, out 110, across 30, from the back):
- r98 has the hanging corner of r74 in all six tiles: no staircase, no step, no tongue.
- At out 110, r74's floating sliver behind the armpit is gone too.

**`A4_2_armhole_side_r98`** (the six side tiles): no blade. Script count of near-black pixels (<12/255) in the armhole, per tile:

| fwd 60 | fwd 90 | fwd 110 | up 110 bent | across 30 | out 110 |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |

## Your question: the dark shape under the drape at out 110, side

I picked it (pixels x 215–220, y 485–490 in that tile). It is the robe's inner lining (material `lilith_inner`) on the inside of her upper back, left of her spine.

- The lined faces sit at rest at x 0.09 to 0.13, y 0.19 to 0.20, z 1.69 to 1.70.
- They are weighted to the chest (0.52–0.56) with some left upper arm, so it is part of her trunk, not a piece that hangs free.
- With the arm at out 110, the cap's drape swings away from her side. The gap between drape and torso opens a view across the inside of her body to her back.
- In r74 that gap showed straight through her: empty in the render, but in the game it would show the floor behind her.
- I left it lined. If you would rather that gap read as something else, tell me.

## `A4_3_left_sleeve_elbow_hole`

| Column | What it shows |
|---|---|
| 1 | Rest front, r74 |
| 2 | Rest front, r94: the hole |
| 3 | Rest front, r98: closed, as r74 |
| 4 | Elbow 90 front, r98 |

**What I see in column 4:** the elbow joint itself is closed. But under the forearm, a dark slanted panel hangs below the book hand, longer than the forearm and nearly black.
- It is the sleeve's hem on its drape bone. It hangs straight down from the bent forearm, and from the front you see its inner side edge-on.
- It reads as a dark plank, not as cloth. I do not like it, and I am not calling it clean.

## `A4_4_left_sleeve_curtain_r98` (row 1: out 90; row 2: across 30; columns front, back, side, game)

What it looks like, in my own words, before you look:

**Out 90** (past her left raise cap of 85, so no clip reaches it):
- From the front, the hem drops from the whole length of the forearm into a broad triangular sheet down to her waist.
- Its texture is drawn out top to bottom: the tile's worst edge reads x30.6, and that edge is at the hem's top.
- It reads as a wide sleeve sagging, but it is too long and too smooth.
- From the side and the game camera the sheet hangs below the arm. From the back it is mostly hidden by the mantle.

**Across 30** (inside the caps):
- The hem hangs under the forearm as the same dark slanted plank as at elbow 90. It is clearest from the front, where it crosses her chest diagonally. Worst edge x34.4.
- From the side it sits under the forearm. From the back it shows as a fold below the shoulder. In the game view it shows little.

**My verdict:** the hem drape (A3b) fixed the wing at elbow 140. But when the forearm is level or across her body, the hem falls as a long flat dark panel. I would reject that tile myself.

**Fix I propose:** cap how far the drape bone turns, from "80 % toward the ground, max 120" to about 45. When the forearm is level, the hem then hangs as a short fold under it, not a full plank. That needs its own check on the elbow 90 / 140 tiles. I have not made it, because you passed the hem at elbow 90 and 140 in A3b and this changes those tiles. Tell me to go ahead and I will bring it through this page.

## Diffs of r98

**Against r96:** only the back row around the right cap changes, plus one wrist-back tile (`91_wrist_r` elbow 140 back), where the kept corner now covers the arm's back edge as in r74.

**Against r74:** everything listed in A3d still holds. The left sleeve hem drape is the open point above.

Rig r98 is committed as DoH_rigs cd9cd0d. Tests pass.

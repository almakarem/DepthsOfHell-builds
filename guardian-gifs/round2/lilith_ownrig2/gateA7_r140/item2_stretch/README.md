Item 2: the stretch behind the right armpit
===========================================
Files:
- `sheet_<state>.jpg`: one sheet per state. Rows: back, side (camera on her right), game.
  - Column 1: the gate framing (upperarm.r head, ortho 0.85, 700 px). The yellow box marks the 3x window.
  - Column 2: the 3x window, rendered natively at ortho 0.283 and 700 px (not upscaled). It is centred on the five worst edges.
  - Column 3: a copy of column 2 with the worst edges drawn on it.
    - Solid red: the edge is seen in that view.
    - Dashed pink: a front-facing surface of her mesh lies between the edge and the camera (a ray test on the posed mesh). Held props are not counted.
    - Numbers: the edge's stretch ratio against the rest mesh.
    - Seam duplicates (split vertices) are merged, so there are 6 to 7 distinct edges out of the top 10.
- `<state>_<view>_3x.jpg` and `..._3x_marked.jpg`: the single tiles.
- `states.json`: every marked edge with rest and posed ends, top 3 weights, stretch ratio, pixel ends per tile, and visibility per view. Also a scan of the right arm's height in every frame of both clips.

States:
- `up140`: gate A "up 140" on the right arm, the same pose as the upperarm.r sheet.
- The clips' highest right-arm frames, from a scan of every frame:
  - `lilith_roar` peaks at frame 50 (upper arm 97 deg from hanging). Frame 52 (96.8 deg) is also shown.
  - `lilith_skycurse` peaks at frame 41 (97.1 deg). Frames 44 (96.6) and 100 (88) are also shown.
- Neither clip raises the arm above 97 deg. So no clip reaches the gate's 140.

Numbers. "Near" means within 22 cm of the right shoulder joint at rest.

| state | worst edge | near edges > ×2.2 | near edges > ×5 |
|---|---|---|---|
| up 140 | ×29.5 | 133 | 36 |
| roar f50 | ×16.3 | 73 | 12 |
| roar f52 | ×16.2 | 73 | 12 |
| skycurse f41 | ×16.3 | 71 | 12 |
| skycurse f44 | ×16.2 | 68 | 12 |
| skycurse f100 | ×14.1 | 59 | 11 |

In every state, the worst edge is the same 8.8 mm edge:
- From rest (-0.204, 0.089, 1.683), weighted chest 0.95.
- To a vertex weighted upperarm.r 0.39 / pit.r 0.28.
- So it is the strip where the back of the robe (on chest) meets the under-arm (on the arm and pit). It runs down the back of the armpit.

What I see, plainly:
- Back view: hidden.
  - At up 140 and at every clip frame, the mantle's shoulder flap (with the twig) covers the stretched strip.
  - All the edges are dashed except one (×13.5 at up 140). That one sits right at the mantle's torn edge and reads as a thin seam line, not a smear.
- Side view (her right): NOT hidden. Every marked edge is seen.
  - At up 140: a long, thin, pale skin-brown band runs diagonally from the armpit down across the purple robe, below the opening's rim. It is the ×29.5/×15/×12 edges laid side by side. It reads as a stretched sliver at 3x and is still visible at the gate framing.
  - On the clip frames (about 97 deg): smaller but visible. A brown-beige wedge of fanned triangles (×16, ×8.5, ×7.7, ×6.9) hangs under the armpit into the opening, about 5 cm long at 3x. At the gate framing it is a darker notch under the armpit.
- Game view: mostly hidden.
  - At up 140: her head and hair cover the strip. The edges are dashed except the ×12.3 edge, whose midpoint passes through a gap between hair cards. In the plain 3x I see no artefact there.
  - On the clip frames: the edges sit under her loose hair strands over the robe. The ray test calls most of them seen through gaps in the hair, but the plain 3x shows only robe purple and hair, with no visible smear.
- Overall: the stretch is hidden from behind and from the game camera, but not from her right side, at both the gate's 140 and the clips' 97 deg peaks.

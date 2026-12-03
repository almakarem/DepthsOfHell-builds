# Lilith, gate A3 (rig r74, before any clip)

The layout is the same as A2. On top of it:

- `90_wrist_l.jpg` and `91_wrist_r.jpg`: the wrist fills each 700 px tile. Rows are front, back, side and the game camera. Columns are rest, flex 35, extend 35, side +30 and -30, roll at both caps (left ±60, right ±80), elbow 90 and elbow 140.
- The wrist pages hide the props. The hand still holds the grip it uses for them.
- **Every sheet is now rendered with back faces culled**, as the game draws. A black hole there is a missing or flipped face.

The four `before_after_N_*.jpg` pages put rig r63 (gate A2) on the top row and r74 below. Each column is the same pose and camera.

## What changed, by the coordinator's points

### 1 and 2. Both wrists (`before_after_1_right_wrist`, `before_after_2_left_wrist`)

I stopped cutting and patching. `wrist_join` now makes one continuous skin:

- Her own forearm skin is kept down to 3 cm above the wrist joint. Everything of her old wrist and hand past that point goes. That includes the old palm's flaps out to 12 cm, found by their skin colour.
- The CC0 hand's own forearm stub is cut back to 1.2 cm above the joint. It used to stand inside her forearm with a flat cut end.
- The two open rims are zipped together by angle round the forearm, with faces turned outward. No hole is left. The zip lies under the band.
- The roll is spread from elbow to wrist. The forearm's skin grades from the lower arm's swing to the twist bone's full roll along its length. The hand's weight eases in only over the hinge (-1.2 cm to +2 cm).
- The sleeve's forearm part rolls with the skin it is sewn to. Before, it tore at roll 60 into the thin dark spike across the band.
- The band is built on the skin itself:
  - A ray from the forearm's axis finds the skin at every place of the band.
  - The cloth sits 2.8 to 4.5 mm over the skin and closes onto it at both ends.
  - It is 26 rows along the forearm and 32 round it.
  - Its faces turn outward. The old wrap's faces pointed inward: with back faces culled it was invisible from outside, and you saw its far wall. That was the cup.
  - Each band vertex carries the weights of the skin right under it.
- Leg weight left on her forearms (her hands hang by her thighs) is taken off.

### Book and thumbs

The CC0 thumb, curled about its bone's X axis, swung out of the palm and folded its web.
- For Lilith, the thumbs now close toward the middle of the palm (`gmoves.thumb_axis`, set by the rig's `thumb_hinge` property).
- `fit_book.py` solves the book grip again: fingers curled on the near cover, the thumb straight along the far cover, pads 9.1 cm apart round a 7.8 cm book.
- New book slot in mob_models: pos [0.0591, 0.0517, -0.0149], rot [26.65, 66.43, -57.51]. This is uncommitted until the rig ships.

### 3. Right armhole (`before_after_3_right_armhole`)

- **(a)** The torn cap's hanging strips are cut away (131 vertices, `cut_strips`). The cap's rim stays.
- **(b)** The pushed ribs, plus two rings round them, are relaxed 6 passes into the robe round them.
- **(c)** The front of the shoulder at fwd 90 (front row) no longer shows the pale polygon.

### 4. Knee (`before_after_4_knee`)

- **Knee cap 60** for every standing pose. The page shows r63 at knee 100 above and r74 at knee 60 below.
- How the death kneel will be handled: the coordinator decides at gate B. My proposal is that her death does not kneel. She crumples to one side, knees under 60, then lies on her side with the legs drawn up. If a kneel is wanted, it needs its own back-hem drape first, and I would bring that through gate A.

## What I looked at in each row of the wrist pages (both opened tile by tile)

**Right wrist (`91_wrist_r`)**

| Row | What I saw |
|---|---|
| front | The band lies on the skin in every pose. The skin runs on from the forearm under the band into the hand. The fist is closed (staff hidden), so the dark slot in the palm is the empty grip. |
| back | No hole and no notch above the band. The forearm's skin has its own texture. Flex and extend bend at the wrist. In the roll and elbow tiles the elbow faces the camera and hides the wrist. |
| side | Roll ±80: the forearm twists along its length. No shards, and the band follows the skin. |
| game | No gap between forearm and band and no cup. In side ±30 the band's lower edge follows the hand. |

**Left wrist (`90_wrist_l`)**

| Row | What I saw |
|---|---|
| front | The forearm's own textured skin runs from the sleeve's torn end into the band. The band is no thicker than a few millimetres over the arm. No pink flap at extend 35. |
| back | The band is closed. In the roll and elbow tiles the sleeve's back panel hides the wrist. |
| side | Flex and extend bend at the wrist (it used to bend like a hose). |
| game | No pale box, no step at the band's top, no flap. The thin lines below the hand are the belt's hanging cords behind it. |

**What I can still see**

- **Thumb tip:** seen end-on (rest front, side -30 front and back), the CC0 thumb's blunt tip and nail read as a flat round end. With culling off it is the same, so it is the hand's own shape, not a hole. I would rather you judge it than call it clean.
- **Right armhole:**
  - At out 110 the pocket's old rim still shows as a small torn edge where the ribs meet the robe.
  - One of her hair strands hangs behind the armpit and shows as a thin dark line under the raised arm (up 110 bent).
- **Skirt:** open_tears still opens 77 faces in the skirt's lower tatters (z 0.38–0.91), where the legs at their caps draw them past 3x. These are hem tatters, as in A2.

## Caps in the rig (r74 joint_caps)

| Joint | Cap |
|---|---|
| shoulder raise | 115 right, 85 left |
| shoulder back | 30 |
| elbow | 140 |
| forearm roll | 80 right, 60 left |
| wrist | 35 |
| hip forward | 30 |
| hip back | 25 |
| hip out | 25 |
| knee | **60** |
| arm in | 30 |
| arm across | 0 |
| head turn | 25 |

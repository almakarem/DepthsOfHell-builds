# Lilith gate A5, round 7: short sleeve under the arm (r128s)

The new build is r128s, on lilith-short-sleeve. Nothing is merged into tripo-rigs.

Every page header is read from the build: the glb's `gate_switches` extras, or, for r117s, its build log. The generator
is `make_pages.py`. The worst-edge pages come from `worst.py` (the gate's fwd 90 pose: grips, helpers, correctives) and
`markw.py`.

## 1. The long wedge at fwd 90 front (`spot_under_arm_3x.jpg`: r117s, r120s, r128s)

What it was: one big triangle (face 20779/20813), rest (0.241, 0.182, 1.598). It sat just outside the first trim, half
on the arm and half on the drape. Seen from the front it made a finger-long, one-face-wide wedge running down-right.

The fix is a second trim in `under_tip`: the faces within 1.2 cm of that point, below z 1.61, cut the same way as the
first.

r128s: the wedge is gone. The corner ends in a short ragged step like the hem beside it, plus one small thin sliver
(about 2 cm). That sliver is still there.

## 2. The 10 worst edges at fwd 90 (`worst10_r120s.jpg` before, `worst10_r128s.jpg` after)

Both pages show the front and game views, with the edges in red and numbered by rank. The header's max edge went from
x18.6 (466 edges over x2.2) to x7.5 (407).

**What the r120s worst 10 were, and what was done**

| rank | stretch | rest place | what it was | change (new switch `under_fix`, left only) |
|---|---|---|---|---|
| 1 | x18.6 | (0.178, -0.108, 1.861) | a 0.6 mm sliver edge by the front hair lock (chest 0.95 at one end, deltoid 0.10 at the other) | edges under 1.5 mm round the shoulder share their ends' weights (89 edges) |
| 2-5, 8 | x9.6-15.7 | (0.14-0.18, -0.16..-0.20, 1.70-1.82) | **hair cards**: the hair lock lying on her chest. It was left out of the shoulder field and kept up to 0.31 deltoid + 0.2 upper arm from the mantle's old weights | hair on her chest in front of the shoulder carries no arm: 22.8 weight moved to chest/head on 353 hair vertices. The hair lock no longer follows the arm |
| 6 | x12 | (0.16, 0.21, 1.57) | robe on her back, medial of her side, which held 0.43 upper arm. It is a 43 mm edge, so it showed as a long line across the back of the sleeve in the game view | robe behind the armpit, medial of her side, goes back to the trunk, eased (64 vertices) |
| 7, 9 | x11, x9.4 | (0.23, -0.10, 1.62-1.63) | the front of the armpit, where the sleeve meets the robe: 4-5 bones per vertex, including the new drape bone | under_drape kept off the front of the armpit, and the weights there eased (40 passes over a 8 cm ball) |
| 10 | x9.2 | (0.17, -0.18, 1.61) | robe front below the armpit | eased with the above |

**What the r128s worst 10 are (all x7.5 or less)**

The list counts some edges twice: the lining's copy of a face has the same edge.

- **#1, x7.5, (0.25, -0.10, 1.613):** the sleeve's front edge where it meets the robe at the front of the armpit. A 5 mm
  edge stretches to about 4 cm, between 0.74 and about 0.5 upper arm. The smoothing did not reach it. It sits behind the
  book from the front. **Still open.**
- **#2, x6.9, (0.12, -0.17, 1.65):** the mantle front under the hair lock (0.11 upper arm). It is under the hair from
  the front.
- **#3-4 and #7-8, x6.1-6.2, (0.21, 0.01-0.03, 1.60):** the robe in the hollow under the arm (spine, chest, pit). It is
  hidden under the raised arm in front view and shows only as a small fold in game view. Easing it as well made it worse
  (x7.9), so I left it.
- **#5-6 and #9-10, x5.9-6.1, (0.08-0.10, -0.07..-0.10, 1.84-1.86):** the collar at the middle of her chest, where the
  left mantle meets the right (0.12-0.17 deltoid against deltoid.r). It lies under the hair lock in front view. **Still
  open.**

## Pages

`fwd90.jpg`, `fwd110.jpg` and `reading.jpg` show front and game at 3x, r120s above and r128s below. Apart from the trims
and the hair lock no longer following the arm, they match r120s.

## Checks

Lining audit, r128s, px outside openings:

| set | px |
|---|---|
| full gate set | 0 |
| shoulder + sleeve pages | 0 |

r127s showed 4 px on the full set and 3 px on the pages, near the collar and the sleeve. I merged those 5 faces into the
lining list (284 -> 289) and rebuilt as r128s.

Tests: all nine pass with r128s temporarily in assets. The committed glb was restored and re-imported.

## Still not right

- A small 2 cm sliver at the end of the trimmed corner at fwd 90 front.
- Front-armpit edge #1 (x7.5) behind the book.
- The collar seam at mid-chest (x6) under the hair.
- The robe in the hollow under the arm (x6.2).
- `worst10_r127s.jpg` is left over from the r127s build, which has the same weights as r128s. I could not delete it
  here.

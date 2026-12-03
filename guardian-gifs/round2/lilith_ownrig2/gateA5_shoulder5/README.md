# Lilith gate A5, round 5: the piece under the upper arm (LIL_SHORT, r117s)

This change is on lilith-short-sleeve, behind the switch `FEAT["lilith"]["under_drape"] = {"l": (0.35, 0.03, 0.15)}`.
elbow_panel is kept.

## Which it was

It was not a loose flap of the cut. PICK at fwd 90 front puts every grey piece under the book on the sleeve's underside,
under the upper arm. Rest positions are (0.24-0.33, 0.08-0.18, 1.49-1.60), all on upperarm/elbow weights and connected
to the sleeve. The short-sleeve cut is a hand's width below the forearm, so these pieces are nowhere near it.

## What changed

- **`under_drape` (rig_a):** the sleeve's underside along the upper arm gives up to 35 % of its weight to the cap drape
  bone `capdrape.l`.
  - It covers 35-100 % of the way down the upper arm, the rows below the arm's line, and cloth hanging 3 cm (none) to
    15 cm (full) off the line.
  - The share is eased over 10 rings of the sleeve's own edges.
  - 291 vertices take a share.
- **`capdrape.l`:** placed as for the right cap. It is hinged at the shoulder joint and rides the upper arm.
  `helpers_drive.sleeve` turns it back toward the ground by the upper arm's forward angle. The new
  `CAPDRAPE_MAX = {"l": 30.0}` caps it at 30 degrees.
- **inner_lining:** that drape bone no longer counts as a "hanging strip" on a side with under_drape, so the underside
  stays lined. Unlined, it opened a view into the sleeve.

## Tuning I tried first

At 60 % share, from 8 cm off the line, with no easing, the underside broke into shards with a spike and a gap. 45 % with
6 rings of easing was still torn. The final values make the whole underside turn together.

## Pages

Each page shows the front and game views at 3x. Top row is r112s, bottom row is r117s.

- `fwd90.jpg`
- `fwd110.jpg`: the upperarm.l sheet tile, cropped to the shoulder page's 3x framing.
- `reading.jpg`

What the pages show:

- **fwd 90 front:** the piece hangs lower and closer to the arm, in one piece.
- **fwd 110 front:** it hangs toward the ground instead of standing forward. A dark area inside the sleeve's opening gets
  a little larger. PICK there hits the robe's inner lining by the back collar seen through the opening, not the void;
  r112s shows it too (77 -> 93 near-black px in that area).
- **Game views and reading:** about the same as r112s.

## Still there

- A thin tatter point under the arm at fwd 90 and fwd 110 front, as in r112s.

## Checks

The lining audit and test results are below.

Lining audit, r117s, short sleeve, px outside openings:

| set | px |
|---|---|
| full gate set | 0 |
| shoulder + sleeve pages | 0 |

Tests: all nine pass with r117s temporarily in assets (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning,
mob_models, first_circle_guardians, guardian_clips, clip_events). The committed assets glb is unchanged.

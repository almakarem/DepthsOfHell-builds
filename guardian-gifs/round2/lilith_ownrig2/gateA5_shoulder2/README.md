# Lilith gate A5: left shoulder rebuilt (r104)

Commits: tripo-rigs `af9d1e3` (rig_a.py + lilith_tripo.glb, long sleeve), merged into
lilith-short-sleeve as `b877d4e`. The uncommitted hair_drape work was reverted and is not in either commit.

## What changed

One new switch, left side only: `FEAT["lilith"]["shoulder_field"] = "l"` (rig_a.py `shoulder_field`).
Nothing else in her FEAT changed. No geometry was added, nothing is pinned, no faces were added or removed.

Why it tore: her left shoulder is cloth in layers. The mantle's torn hem lies over the sleeve's head, the sleeve lies over
the arm's skin, and the bodice sits under the armpit. Each layer had been weighted on its own surface. The mantle took
the skin under it, the sleeve took its place along the arm, and the armhole field ran over the cloth's own edges. Two
layers a centimetre apart could hold the arm in very different shares (for example, the mantle hem at half arm over a
sleeve at full arm). When the arm moved, the lower layer came through the upper one. That is what showed as torn points,
grey-purple fragments and the flat grey fold at across 30.

The fix: every vertex within 0.30 m of the left shoulder joint now takes its weights from one function of where it is.
Hair strands and the hood are left out of this, and keep their own weights. Layers lying together get the same weights,
so they move together. The rules, as the bare right shoulder and Malakar's v6 used them:
- **Over the cap, every layer alike:** the arm's round the joint and down the arm. This fades toward the neck, off the
  pec, and off the collar where it meets the hood.
- **Under the armpit,** the cloth is split by what it is:
  - the sleeve and the arm go with the arm;
  - the robe goes with her trunk;
  - the mantle's hem over the sleeve, out past her side, goes with the arm.
  - The seam between them is blended over a band of 14 edge rings.
- **Trunk > helper > arm:** the in-between share goes to the pit helper below the joint and to the deltoid helper above
  it (each turns half the arm's turn). Nothing else is mixed in. Each vertex has at most trunk bones by height, the
  collarbone, one helper and the upper arm, so there are no mixed 4-bone faces under the arm.
- **Rim:** the field eases into the old weights over its last 7 cm, and over 5 edge rings from anything it is joined to
  outside (the hood's rim, hair).
- The shoulder's twigs are re-pinned (rigid_bits) to the cloth under them afterwards.

The earlier left-side switches (mantle "l", sleeve_geo, pit_back "l", front_hair "l", sleeve_drape "l") are still on.
Inside the field they are overridden; outside it they act as before.

## Files

Pose pages (`long_*` is the long sleeve; `short_*` is LIL_SHORT, built from lilith-short-sleeve after the merge):
- `long_0_rest.jpg` .. `long_7_elbow140.jpg` and `short_0_rest.jpg` .. `short_7_elbow140.jpg`: one page per pose.
  - The 8 poses are rest, fwd 60, fwd 90, out 85, across 30, reading, up 85 elbow 90, elbow 140.
  - Top row is r101 (for short: the side branch before this change); bottom row is r104.
  - Columns are front, back, side (her left) and the game camera.
  - Tiles are the gate's shoulderpage close-up (3x a body tile, 700 px, back faces culled as the game draws).
  - The across 30 pages and tiles are marked "out of clip range (left forearm crosses her front hair lock)". They are
    kept so the shoulder can be seen.

Armhole pages: `long_armhole_side.jpg` and `short_armhole_side.jpg`.
- They show the six raised poses from the side (fwd 60, fwd 90, out 85, across 30, reading, up 85 elbow 90).
- Blue is the mask: the robe's armhole faces (rest centre within 0.13 m of the armpit point (0.24, 0.04, 1.69), x > 0.12)
  projected into the tile.
- Red is near-black pixels (max channel < 24) counted inside that mask only.

## Numbers

Near-black pixels inside the armhole mask, r101 -> r104:

| sleeve | fwd 60 | fwd 90 | out 85 | across 30 | reading | up 85 el 90 |
|---|---|---|---|---|---|---|
| long | 346 -> 0 | 1008 -> 68 | 5663 -> 2610 | 514 -> 183 | 8 -> 0 | 1317 -> 54 |
| short | 16 -> 0 | 636 -> 68 | 3976 -> 2892 | 184 -> 183 | 7 -> 0 | 489 -> 54 |

Edges stretched past x2.2 within 0.34 m of the left shoulder, r101 -> r104 (long):

| pose | edges |
|---|---|
| fwd 60 | 374 -> 321 |
| fwd 90 | 525 -> 506 |
| out 85 | 231 -> 158 |
| across 30 | 567 -> 614 |
| reading | 383 -> 321 |
| up 85 el 90 | 518 -> 486 |
| elbow 140 | 34 -> 46 |

The worst edge in every pose is the hood's rim at the front hair lock (0.20, -0.08, 1.93), which is outside the field.
Most of the stretched edges are hidden faces inside the armhole and the hair on her chest. The pictures decide.

Lining audit (LINING_MARK, views front, back, side, lside, game, top, full gate set):
- r101: 753 px outside openings.
- r104: 557 px outside openings.
- shoulderpage + sleevepage: 247 -> 220 px.
- It is not 0 in r101 either. The largest offender, 373 px, is a lining face of the sleeve tube by the elbow at
  (0.416, 0.039, 1.526), seen on the lowerarm and wrist sheets. That face is on the exclude list, but the "sleeve tube
  lined whole" rule keeps it, and it lies outside the new field.
- No excludes were merged.

Whole-set diff against r101 (25 sheets): identical or changed only on her left shoulder/arm.
- The sheets that change outside the left arm (hips, spine, chest, head, right shoulder and arm, legs) change only in
  two things: the left shoulder's twig and the left mantle's outline at the edge of those tiles. The book-holding left
  arm is posed in every gate rest, so that shoulder shows everywhere.
- The right arm, the legs, the head and the hands are otherwise pixel-identical.

Tests with the long glb in assets: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models,
first_circle_guardians, guardian_clips, clip_events all passed.

## What is still wrong (judged at 3x)

- **fwd 90, reading, front:** grey shards below and behind the forearm and book. These are the sleeve's hanging hem on
  its drape bone (rest z 1.07-1.23), far below the shoulder and unchanged from r101. The short sleeve removes most of
  them.
- **up 85 elbow 90, long sleeve:** the hanging sleeve forms a dark sheet off the forearm (sleeve drape). It is unchanged,
  and gone in the short version.
- **out 85, front:** a dark patch stretched at the front of the armpit. This is Tripo's painted dark tear in the texture,
  which is visible at rest too.
- **out 85, side armhole:** 2.6k near-black pixels. The side view looks straight down the raised arm into the sleeve's
  open end, so the dark is mostly the inside of the tube.
- **across 30 (out of range):**
  - a crease line along the collar where the mantle meets the hood's edge, smaller than in r101;
  - a cloth sheet under the forearm beside her hair, from the front;
  - the hair lock crosses the forearm (the separate hair item).
- **The cap's back edge (fwd 90, across 30 back):** a few small torn tips and the twig's leaves still stick out. The
  twig is real geometry riding the cloth.
- **elbow 140, back:** a pink sliver of forearm at the sleeve's elbow opening, as in r101.

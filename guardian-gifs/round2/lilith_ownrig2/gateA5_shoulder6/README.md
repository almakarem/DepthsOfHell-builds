# Lilith gate A5, round 6: the short sleeve under the arm (r120s)

r120s is the r117s build plus one new switch, `under_tip`. Everything is on lilith-short-sleeve. Nothing is merged into
tripo-rigs.

## 1. Page headers come from the build

Every page header is now read from the build itself.
- The rig tag is the glb's file name.
- The switch values (under_drape, under_tip, LIL_SHORT) are read from the glb's armature extras `gate_switches`, which
  rig_a now writes into every build.
- r117s was built before those extras existed, so its header is read from its build log (`r117s.log`) instead.
- The generator is `make_pages.py`, copied next to these pages.

The r117s pages in gateA5_shoulder5 had a typed header that said "r114s ... up to 60%", but that build was made at 35 %.
These pages show the real values:
- Top: r117s, under_drape up to 35 % on 291 vertices, under_tip off.
- Bottom: r120s, under_drape up to 35 % (hanging 0.03-0.15 m off the arm's line), under_tip trimming faces within 0.045 m
  of (0.21, 0.198, 1.56) below z 1.60.

## 2. The thin point under the arm, trimmed

What it was: the medial end of the sleeve's back hem behind the armpit, at rest (0.17-0.24, 0.18-0.21, 1.53-1.60). Its
small faces were half on her chest and half on the arm and its drape. At fwd 90 and fwd 110 they were stretched into a
long thin point, with edges stretched up to x4.9.

New switch `under_tip` (rig_a, run after blade_scrap, the same way). It removes every cloth face of that texture island
within 4.5 cm of the seed and below z 1.60, 37 faces in all.
- It took three tries. The first two cuts (14 faces, then 21) left a small dash below.
- The opening left behind looks into the robe, which the inner lining backs.
- From the back at rest the hem is still ragged. I see no notch and no hole.

## 3. The bottom edge of the hanging underside: a fold, not a cut

At fwd 90 front, the straight-looking lower edge (about x 250-470 in the bottom-left tile) is not a mesh border. There
are no border edges within 4.5 cm of it (0 of 25 faces). It is the sheet folding over, where the panel turns between
the part on the arm and its drape and the part sewn to the robe. That robe part carries 0.2-0.5 chest.

Because it is not a straight cut, I did not cut it ragged. Cutting there would open the sleeve.

## 4. `spot_under_arm_3x.jpg`

The spot under the arm, at 3x of the 3x tiles, r117s above and r120s below, for fwd 90 front and fwd 110 front.
- **fwd 90:** the long thin point is gone. The sheet's own corner still ends in a short point.
- **fwd 110:** the small strip is gone.

## Pages

`fwd90.jpg`, `fwd110.jpg` and `reading.jpg` each show front and game at 3x, r117s above and r120s below. fwd 110 is the
upperarm.l sheet tile, cropped to the shoulder page's framing. Apart from the trimmed point they match r117s.

## 5. Checks

Lining audit, r120s, px outside openings:

| set | px |
|---|---|
| full gate set | 0 |
| shoulder + sleeve pages | 0 |

Tests: all nine pass with r120s temporarily in assets (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning,
mob_models, first_circle_guardians, guardian_clips, clip_events). The committed assets glb was restored afterwards.

## Still not right

- The fold line under the arm at fwd 90 front reads as a hard edge.
- The panel corner still ends in a short point at fwd 90.
- At fwd 110 the dark view into the sleeve's opening is still there. It is the robe's lining far inside, not a hole.

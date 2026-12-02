# Malakar round 7, part 1: shoulder skeleton (for review before the clips)

**Hierarchy.** It is now chest > shoulder (collarbone) > upper arm. Before, the upper arm hung from the
chest, so the joint never moved.

**Joint.** The joint moved from (0.42, 0.15, 1.99) to (0.43, 0.15, 2.05), into the deltoid's ball: about
one deltoid radius under the top of the shoulder (2.15-2.17) and inside its outer surface (0.50). It is
centred front to back (the deltoid spans y -0.01 to 0.305).

**Shoulder rhythm (helpers_drive.clavicle).**
- **Absolute.** The same arm always gives the same collarbone.
- **Lift.** The collarbone lifts from 45 degrees of arm raise, one degree per 3 of arm, at most 28.
- **Forward and back.** It swings forward with a reach ahead (up to 15) and back with an arm drawn behind
  (up to 10).
- **Hands stay on target.** The clip tools set the collarbone before every arm solve, so the hands still
  land where the clip wants them.
- **Values.** I tried the first suggestion (from 30 degrees, 1 in 2.5, up to 38). At 120 degrees it shrugged
  the shoulders into one long slope from the neck, which AMSA's target does not show, so I eased it to the
  values above.

**Weights.**
- **Shoulder top.** It now rides the collarbone, blending into the chest toward the neck. Most of it sits
  under the leather collar.
- **Deltoid cap.** It belongs to the arm. Its top half, over the joint, is on the deltoid helper, which
  turns half as much as the arm, so the cap stays a ball over the joint.
- **Pec.** It stays on the chest with zero arm weight.

## Pictures

- `skeleton/`: the collarbone, the joint and the upper arm drawn over the mesh. Rest and a flex (arms out,
  forearms up), front and three-quarter, before beside now.
- `shoulder/r7_arms_up_front_vs_target.png`: AMSA's target pose (arms out and up, elbows bent), on round 6,
  on now, and AMSA's target.
- `shoulder/r7_front_closeup_vs_target.png`, `shoulder/r7_from_above_vs_target.png`: the raised-axe
  close-up and the view from above. Round 6 (AMSA's IMPROVED), now, and AMSA's TARGET at the same size.
- `shoulder/r7_up120_vs_target.png`: arms at 120 with elbows bent, a higher pose than the target's.
- `shoulder/poses/`: arms out 90, up 120 bent, up 160 and the flex, at 700 px from front, both
  three-quarters, back, top and game camera.
- `range/`: the range test (raise 150 and 160, knee 92 and 112 with the kilt hidden).
- The caps are still to be re-proved on this skeleton, and the clips re-baked.

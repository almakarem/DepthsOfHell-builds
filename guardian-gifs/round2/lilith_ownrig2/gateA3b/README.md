# Lilith, gate A3b punch list (rig r85; mesh and weights only, the bones and caps are as passed in A3)

Each page has rig r74 (A3) on top and r85 below, in the same pose and camera, with back faces culled.

## 1. `A3b_1_right_armhole_blade` (fwd 60, fwd 90, fwd 110, up 110 bent, across 30; side)

The blade was a scrap of the armhole's beige lining behind the armpit. Its colour reads as skin, so it held half the arm and half the chest and was drawn out forward.

The fix, in two steps:
- That robe and lining behind the armpit now keep to the chest (`back_scraps`). Their faces sewn to the arm's skin are opened (`open_back_seam`, 14 faces).
- Opening those faces showed a black hole into the robe's empty inside. That is now filled by a skin-toned side of her ribs a little inside the robe (`torso_side`). The pushed pocket still lies in front of it.

Hair strands no longer take any of the arm's weight (`hair_off_arms`).

## 2. `A3b_2_right_armpit_out110` (side, back, game)

The ribs and two rings round them are relaxed over 12 passes, up from 6. The torso_side body now sits behind the armpit, so the skin runs into her side.

## 3. `A3b_3_left_sleeve_hem` (elbow 90 and 140; side, back, game; book in hand)

The sleeve's hem from the elbow down is weighted to a drape bone, `sleeve.l`, hinged at the elbow. `helpers_drive.sleeve` turns it 80 % of the way toward the ground, at most 120°. The hem hangs under the raised forearm and no longer stands out behind the elbow.

## 4. `A3b_4_wrist_roll_vs_elbow90` (both wrists, front and side)

The bug was in `gate_a.py`: each pose is built from rest, but `helpers_drive` handed the previous pose's forearm roll back into the next one, so the elbow 90 column carried roll -cap. `settle()` now clears that memory before every pose. The roll and elbow columns now differ.

The full sheet set for r85 was rendered again (A85). Nothing outside these four points changed.

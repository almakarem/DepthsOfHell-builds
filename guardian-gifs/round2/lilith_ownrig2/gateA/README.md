# Lilith, gate A (rig r41, before any clip)

These are pictures of the rig only. Every deforming bone is turned on its own through its range, starting from rest, with her staff and book in her hands. The helper bones are driven the same way the clips drive them.

- **Sheets:** one per bone (`NN_bone.jpg`). The columns are rest followed by each pose. The rows are front, back, side and the game camera. Each tile is 700 px on the joint.
- **Tile numbers:** each tile shows the worst skin or cloth edge stretch against rest, and how many edges go past 2.2x. Use these numbers to find where to look. Only the pictures can pass or fail a pose.
- **Before and after:** `before_after_right_arm.jpg` and `before_after_left_arm.jpg` show the rejected rig r17 on top and r41 below, in the same poses and from the same cameras.
- **Data:** `report.json` holds the same numbers per pose.
- **Driven bones:** these are not posed on their own. The helpers deltoid, pit, upperarm_tw, elbow_h, forearm_tw and wrist appear on the upperarm and lowerarm sheets. thigh_tw and knee_h appear on the leg sheets.

## What was wrong in r17, and the fix in rig_a.py

1. **Shoulder and elbow joints.** Both sat 4 cm in front of the arm's own line (see the side x-ray). The skin on the back of the arm lay far off the bones and took the trunk's weight. Raising the arm thinned it to a ribbon. The shoulder joint moved from y 0.00 to 0.04 and the elbow from 0.02 to 0.055.
2. **Spine weight on the forearm.** The inner forearm carried up to 47 % spine weight, because the voxel heat proxy merged her forearm with her side. Lifted, the arm turned into a flat blade. `limb_core` now gives the arm its own weights past the armpit valley. Arm skin is found by its place, not its colour, because her red scars fail the colour test. It also moves the pit helper's weight off the elbow.
3. **Side skin under the armhole.** This skin carried 40 % of the upper arm and hung off the raised arm as the beige flap AMSA saw. It is now the trunk's alone (`limb_core`, trunk side).
4. **Robe at the shoulders.** Neighbouring vertices at the armhole's rim held very different arm and torso shares and tore apart (36x one edge). The robe from the shoulders to the armpits now gets one smooth weight field (`armhole_rim`):
   - Cloth that shares an edge with her skin follows that skin.
   - The sleeve's cloth keeps the arm.
   - The bodice below the armpits keeps the torso.
5. **Left sleeve.**
   - The sleeve picked up weights from the skin nearest it: the old hand near her wrist and the robe near her hip. Neighbours on the hem then tore 53x apart.
   - Each sleeve vertex is now weighted by where it lies along the arm (`sleeve_geo`): the upper arm's weight, then a blend over the elbow, then the forearm's swing with no roll.
   - The sleeve's tatters and beige lining are found by what their cloth connects to (`sleeve_flood`).
6. **Small loose pieces.** The herbs and the pouch on her belt had taken the hands' weights, and the twigs on her shoulders the arms'. These were the spikes at 7.2 and 15.2 s. Each small loose piece now moves whole with what it sits on (`rigid_bits`).
7. **Hair springs on cloth.** The back hair's spring bones carried the purple mantle on her back, which crumpled when they swung. Only her dark hair keeps the hair weights now.
8. **Armhole lining.** It was baked beige, and there is no body under the robe. It is repainted in a shaded tone of her own arm, keeping the texture's light and dark (`paint_lining`). It is not hidden: with an arm raised, it shows from the side as a shaded hollow.

## Caps written into the rig (joint_caps)

The game and the clip builder refuse any key beyond these limits:

- **Shoulder raise:**
  - Right (bare arm): 115. It is clean from the front, back and side at fwd 110 and out 110.
  - Left (sleeved): 95. Past about 95 the sleeve's seam under the arm drags the bodice's side into a sheet (out 110 side, up 140).
- **Forearm roll, left:** 60. At ±80 the sleeve's wrist opening tears (x28). The right forearm is clean at ±80.
- **Head turn:** 25. This is a new measure in helpers_drive. At 45 the hair lying on her chest stays put and strands cross her cheek, while the hood itself follows fine.
- **Arm across the chest:** 30. Arm reaching across the chest at chest height (arm_across): 0.
- **Unchanged:** elbow 140, wrist 35, hip forward 45, hip back 25, hip out 25, knee 100.

## Sheet by sheet: what each bone drags with it, checked against AMSA's rig-qa-1 chart and the shoulder target pictures

- **hips, spine, chest:** The robe and belt follow cleanly. The worst edge is 3x on the bodice at chest twist -25. These poses have no pull on the arms.
- **head:** Nod and up 25 are clean, and the hood follows the head. At turn 45, the hair strands on her chest cross her cheek. This is capped at 25.
- **spring_hair_b_1:** It now moves only the dark hair under the hood, and the mantle stays still. spring_hair_b_2 has no weights left (its sheet is dropped).
- **shoulder.l / shoulder.r (collarbone, raw):** At lift 25, the top of the shoulder and the mantle rise together, with no tear.
- **upperarm.r:** Matches the chart's "correct" panel from fwd 60 to fwd 110 and out 110:
  - The upper arm rises from the outer shoulder cap.
  - The deltoid stays round.
  - The armpit is a valley.
  - The pectoral and the bodice do not follow.
  - Still wrong, seen from the side: the armhole's inside shows as a shaded hollow, and a torn strip of the sleeve cap crosses it. up 140 is beyond the cap.
- **upperarm.l:** The sleeve rises with the arm and its hanging part stays under the arm. Still wrong:
  - From fwd 90, the sleeve seam under the arm draws a sheet down to her side (side views).
  - At 110 it is plainly visible.
  - The cap is 95.
- **lowerarm.l:** Elbow 90 and 140 are clean. The sleeve's back panel hangs below the raised forearm, which is cloth behaviour, not a tear. Roll ±80 tears the wrist opening, so it is capped at 60.
- **lowerarm.r, hand.r:** Clean (worst edge 2x).
- **hand.l:** Flex, extend and side bend are clean, and the wrist wrap follows.
- **fingers.l, fingers.r:** Fist and each finger curl are clean, with knuckles bending on their own joints. The 9x figure comes from the fingertip's short edges.
- **The book's grip is wrong in every hand.l pose.** The book's slot puts the book through her palm. This is the prop's offset, not the rig. It is fixed and measured in gate B (book-to-palm gap, fingers on the cover).
- **legs and feet:** Clean (1-3x). The robe on her legs follows the thighs and shins.
- **combined:**
  - Both arms overhead and up-and-in are beyond the caps; the left sleeve sheets show there.
  - Both fwd 90 and both out 90 are at the limit of the left sleeve.
  - Elbows 140 and squat are clean.
  - The staff passing her head in some combined poses comes from the bare gate pose, not from a clip. In gate B, every frame of every clip goes through the prop gate.

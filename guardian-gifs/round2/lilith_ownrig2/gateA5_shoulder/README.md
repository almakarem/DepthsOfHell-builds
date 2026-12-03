# Lilith, gate A5: left shoulder, items (4) and (5) (rig r102, switches on tripo-rigs f311d13, merged into lilith-short-sleeve 0a05043)

## What changed

Both changes are FEAT switches. They apply to the long-sleeve rig and to the side branch alike.

- **(5) `front_hair` (left side only).** The hair and hood faces within 8 cm of the strand I picked, in front of the left shoulder, give up their arm weight: 41 units over 112 vertices. Above the neck it goes to the head, below the neck to the chest. Nothing else of her hair changes. `hair_off_arms` stays off.
- **(4) `pit_back` (left side only).** This works in a box behind and under the left armpit, not on the arm's own skin:
  - the forearm, elbow and wrist share goes to the upper arm;
  - the spine share goes to the chest;
  - then the weights are eased over the band with the same smoothing the rig uses at the joints.
  - 214 vertices change. Nothing is pinned and no geometry is added.

## Pages

- **`A5_left_shoulder_<view>_r101_vs_r102.jpg`:** the left shoulder close up (about 3x a body tile) in rest, fwd 60, fwd 90, out 85, across 30, reading, up 85 with elbow 90, and elbow 140. r101 is on top, r102 below.
- **`A5_fragments_3x_r101_vs_r102.jpg`:** the fragments from your note at 3x. Up 85 with elbow 90 in the game view is on the left; across 30 front is on the right.

## What I see, plainly

- **Up 85 with elbow 90, game view:** fewer dark shards round the shoulder than r101. The worst cluster at the lower left is gone, but a few small grey points remain along the sleeve's back edge.
- **Across 30, front:** **not fixed.** The dark strand and hood flap above the arm look the same as r101: a dark ribbon crosses the upper sleeve. The front_hair change moved the strand's root, but its lower part is weighted to the robe and still crosses the raised arm in front.
- **Out 90 (bone sheet 05), front:** the dark sheet that hung under the arm in r101 is smaller. The back panel now lies closer to the side.
- **Twist in 40 (05), front:** the sleeve edge under the arm now shows a sharper torn point than in r101. I would not call that better.
- **Stretch numbers on the sleeve page:**

| Pose | r101 | r102 |
|---|---|---|
| Elbow 45 and 90 | x4.1 | x6.3 |
| Out 85 | x12 | x16.5 |
| Across 30 | x18 | x23 |
| Reading | x14 | x20 |
| Up 85 with elbow 90 | x35 | x35 |

  The worst edge is still the hair/hood strand in front of the shoulder. Taking the arm off it makes it stretch between the arm-carried sleeve and the hood instead.

## Whole sheet set, r102 against r101

Every tile was compared by script. Tiles with more than 150 pixels changed:
- `02_chest` (twists and bends, at the left shoulder);
- `04_shoulder_l`, `05_upperarm_l`, `06_lowerarm_l` (back and game);
- `90_wrist_l` (roll back views);
- `99_zz_combined` (the left arm).

All of them are at the left shoulder, the armpit or the left sleeve. No tile changes on the right side, the head, the legs, or the right armhole.

## Left armhole near-black

| Pose | r101 | r102 |
|---|---|---|
| fwd 60 | 49 | 21 |
| fwd 90 | 262 | 315 |
| fwd 110 | 0 | 0 |
| up 110 bent | 0 | 0 |
| across 30 | 5 | 5 |
| out 110 | 5082 | 5074 |

My box for the left side catches the background beside the arm, so these are not clean armhole counts. I have not yet made a proper one, as I did for the right side.

## Verdict

(4) is partly better and (5) is not solved. I am not asking for a pass on this. The strand needs a different approach: give that hair/hood strip its own short drape, or keep it on the hood with a blend toward the chest so it neither follows the arm nor stretches. I would rather agree that with you before going further.

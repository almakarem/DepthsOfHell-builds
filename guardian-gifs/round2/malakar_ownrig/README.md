# Malakar: his own rig, range-of-motion proof (no clips re-keyed yet)

The rig is built by `tools/character_fit/rig_a.py` (DoH_rigs `tripo-rigs`, commit 83eed64). It is **not installed** in the game yet.

## How it was built

- Every joint was placed by hand on his mesh from orthographic x-ray views (front, side and top). He is bound in the A-pose he was modelled in, so nothing is unbent.
- Helper bones:
  - a deltoid helper and an elbow helper, each turned half as far as its joint;
  - twist bones in the upper arm, forearm and thigh;
  - a knee helper.
- Weights are painted per joint.
- The skirt panels lift with the thigh that swings into them.

## Files

- `range/<bone>__<pose>__<view>.jpg`: rest on the left and the pose on the right, each 600×600, in front, back and side views.
  - Shoulder: forward 90, up 150, out 90, back 30.
  - Elbow: 0, 90, 140.
  - Forearm roll: ±80.
  - Wrist: ±30 and ±60.
  - Knee: 0, 90, 130.
  - Hip: forward 90, out 45.
- `grip/`: the haft (yellow bar, radius 0.034) in each hand's slot, in four views along the slot axes.
  - `whole`: the full mesh.
  - `cut_through_fist`: the camera clips through the hand, so the bar is seen inside the fist.
- `girth.txt`: girth at the deltoid (25% down the upper arm), mid upper arm, mid forearm and mid thigh, measured between the real joints in every pose.

## Girth: worst change in each ring (limit 10%)

| Ring | Worst change | Pose |
|---|---|---|
| Deltoid | -9% | forward 90 and up 150 |
| Mid upper arm | 0% | |
| Mid forearm | -2% | roll -80 |
| Mid thigh | 0% | |

## Known problems, shown plainly

1. **Wrist at 60° tears** at the back of the hand (`hand_l__wrist+60__side`, `hand_l__wrist-60__side`).
   - His hand has only about 60 skin vertices past the wrist.
   - At ±30° the back of the hand creases a little but holds.
   - Proposal: cap wrist bend at 30° in his clips.
2. **No finger bones.** His fingers are one fused piece of about 30 vertices, so they cannot be bent cleanly.
   - His modelled half-fist is kept, and the slot sits in its hollow.
   - Clear radius around the haft: 0.056 in the left fist, 0.037 in the right.
3. **Up 150:** a fold in the armpit and lat (`upperarm_l__arm_up150__front` and `__side`).
4. **Forward 90:** a crease at the back of the armpit (`upperarm_l__arm_fwd90__back`).
5. **Knee 90 and hip forward 90, front view:**
   - The front skirt panel lifts over the thigh as one piece.
   - A few hanging belt straps and hem pieces still shard near the knee.
6. A lighter square patch on the forearm comes from his texture, not from deformation.

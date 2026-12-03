# Lilith, left sleeve option 1: preview only (rig rS1, side branch `lilith-short-sleeve`)

This is a preview for AMSA to look at. No clips have been baked on it, and `tripo-rigs` (rig r101) is untouched.

## What changed

The wide sleeve's long hanging flap is torn off a hand's width below the forearm (`shorten_sleeve`, turned on with `LIL_SHORT=1`):
- **What is cut:** hem cloth farther from the forearm's line than a ragged limit goes (374 faces).
- **The edge:** the limit wanders between about 7.5 and 14 cm from the line in irregular points along the forearm, so the new edge is torn, not straight. The texture is unchanged, with no new faces and no flat fill.
- **What is left:** the rest of the hem rides on the forearm. The drape bone is no longer needed for it.
- The sleeve tube stays lined inside.

## Pages

- **`option1_sleevepage.jpg`:** the 9 poses (rest, elbow 45, 90, 120 and 140, out 85, across 30, reading, up 85 with elbow 90), shown front, back, side and game at 700 px.
- **`option1_torn_edge_rest_2x.jpg`:** rest at 2x, from the front and side, r101 next to option 1.

## What I see

**No sheets or planks.** In every one of the 9 poses the sleeve now stays a loose torn sleeve round the forearm:
- elbow 90 and the reading pose: nothing hangs under the forearm;
- across 30: no plank across her chest;
- up 85 with elbow 90: no sheets behind the raised arm.

**Still visible:**
- At up 85 with elbow 90, a small torn point stands off the back of the upper sleeve (side view).
- The tiles still report worst edges of x14 to x20 at across 30, reading and up 85. Those are on the upper sleeve at the elbow's inner side, the same area as r74. I have not yet looked at those edges at 3x.

**At rest from the front,** the new edge shows as a row of irregular torn points along the inner side of the forearm, where the long flap used to hang. From the side, she looks as before.

## Clean-up after the coordinator's review (rig rS2)

1. **Up 85 / elbow 90, side: loose sliver behind the forearm.** Fixed. After the cut, `shorten_sleeve` now removes every piece left on its own by the forearm (10 vertices).
2. **Across 30, side: small dark shard under the forearm.** Fixed by the same step. Both are gone in the new `option1_sleevepage.jpg`.
3. **Pale patch at the new edge, rest front.** I picked it. It is her own forearm skin (faces weighted 0.9 to 1.0 to the lower arm), seen in the gap between the sleeve's panels on the inside of the forearm. It is not lining or a flat face, and r101 shows the same lighter area at the same spot (`option1_torn_edge_rest_2x.jpg`, front and game, r101 next to option 1). It reads as skin under a torn sleeve. I did not change it.
4. **Grey-purple fragments round the left shoulder at up 85 and across 30** (`option1_shoulder_3x.jpg`). I picked them:
   - They are the upper sleeve's back panel: faces weighted fully to the upper arm, at rest z 1.57 to 1.70.
   - Under the armpit, one face carries a mix of upper arm 0.29, chest 0.24, spine 0.16 and lower arm 0.15. It is stretched where the sleeve meets the robe's side.
   - They look the same on r101, so they are not new with option 1.
   - **Still wrong:** they read as broken cloth and should be fixed with the left armpit's weights (sleeve back panel kept off the chest and the forearm). I have not done that yet.
5. **The x14 to x20 stretch.** It is not at the inner elbow, as I had guessed. The gate's report puts the worst edge at rest (0.206, -0.10, 1.85): the hair strand and hood edge in front of her left shoulder, which the raised arm drags. At 3x it is the dark strand beside her face at across 30, the same in r74 and option 1. No worse than r74, but it is a hair strand on the arm.

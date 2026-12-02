# Malakar, own rig, proof 6 (shoulder fix first, then round 6)

Installed on `tripo-rigs`: `malakar_tripo.glb` and `malakar_clips.glb`. Guardian game tests pass here.
All 14 clips are inside the caps on every key plus three in-betweens per gap (0 frames over).

## Shoulder (AMSA: "the arm grows out of the middle of his chest")

**Joint measured against the mesh, left side.** The joint was left where it was:
- Upper-arm head: (0.42, 0.15, 1.99).
- Below the top of the shoulder cap: about 11 cm. The cap top over the joint is about z 2.10; the
  trapezius rises to 2.16 nearer the neck.
- Inside the outer deltoid surface at that height: 7.8 cm (outer edge at x 0.498).
- Front to back: centred. The deltoid spans y -0.01 to 0.305 there, midpoint 0.149 against the joint's 0.15.

That is roughly one deltoid radius down and in, at the lateral joint centre. The clavicle runs from
(0.07, -0.04, 2.11), beside the sternum under the collar, out to that point.

**The cause was the weights.** The colour map from before (`shoulder/weightmap_vs_chart.png`) is the
fixed one; the cause is described here:
- The whole deltoid cap was weighted to the clavicle bone. It sits above the joint along the arm's line,
  and the shoulder painting gave everything above the joint to the trunk side. When the arm rose, the dome
  stayed on the torso and the arm left from underneath it at pec height. That is exactly the BAD panel of
  chart 1.
- Since round 5 parented the clavicle, the driven clavicle also lifted that dome into a hump.

**Fix (rig_a).**
- The whole deltoid cap is the arm's: full within 15 cm of the joint, fading by 26 cm, and fading out
  over the trapezius toward the neck.
- The clavicle keeps only the trapezius slope.
- The pec and sternum get no share of the arm's cap (cut off medially in front of the joint).

**Sheets in `shoulder/`.**
- `weightmap_vs_chart.png`: the chart's weight map next to his, from front, three-quarter, side, back
  and top. Red is upper arm, blue is clavicle; the deltoid helper takes almost no weight, so little green
  shows. Arm influence is on the deltoid cap, fading over the shoulder edge, and zero on the pec.
- `raised_vs_good_panel.png`: arms up 120 with bent elbows, next to the chart's GOOD panel.
- `up120_before_after.png`, `out90_before_after.png`: before and after side by side.
- `amsa_view_chop_top_before_after.png`: AMSA's exact view, proof 4, proof 5 and now.
- `poses_new/` and `poses_before/`: arms out 90, forward 90 and up 120 bent, both sides, front, both
  three-quarters, back, top and game camera, at 700 px.

## Round 6

1. **Shackles fitted.**
   - His forearm's last hand's-breadth is drawn in and the CC0 hand's wrist let out, so both meet at one
     girth (forearm 7.1 cm, hand 4.4 cm, both now 5.7 cm round). The join lies inside the band.
   - The band follows the wrist angle by angle: 4 mm over the skin under it, no longer a hoop.
   - Skin inside the band moves with the band; the hand bends just past its far edge.
2. **Thumb.** The weights now cover the whole thumb, fade over the ball of the thumb and are smoothed
   across the web. The grip thumb is re-angled to wrap the haft.
3. **Forearm roll.** The twist bone takes the whole roll, and the forearm skin grades from the elbow to
   the band. Forearm skin is relaxed too.
4. **Back flecks.** The fold flattening now covers the edges of his skin above the belt, so it also
   reaches the hem side.
5. **Charge.** The axe rides his shoulder as he runs and the free fist pumps, mostly in front (shoulder
   back 25, cap 30). The haft across his body was what opened the armpit pocket.
6. **Death.**
   - The blow rocks him back. His knees give to 62, then 68, and his hips fold before the trunk tips.
   - The spine curls and the head lags up, then drops.
   - He lands chest first, then head, with a small rebound. Arms settle late and the fingers open on the
     haft.
   - Floor-safe in-between keys keep him on the floor, every third frame checked (`angles.txt`).
7. **Boots.** Every standing pose is planted from the lowest sole point, not the ankle.
8. **Empty fist.** The thumb folds over the index and middle fingers.
9. **Chop top.** The counterweight left arm is further forward and out.

**Chains (chart 2).** Each lower chain bone now hangs nearer straight down than the one above it, so the
chain curves instead of standing as a rod. In the game the spring bones add the swing and follow-through.

## Video

`malakar_round6_all_clips.mp4`: all 14 clips and the death, game camera and front side by side, real speed
(24 fps), 1920x1020 with 960 px per view, labelled. Hit, block and charge play twice.

## Still visible

- A small dark crease low on his left back when his arm is raised (roar shoulder_l back). It is not on
  the rest mesh, so it is a fold that appears under the pose.
- A tiny pale speck at the tip of the right elbow in the charge back view.
- Boot soles dip up to 1.5 cm between keys of the stagger at the start of the death.

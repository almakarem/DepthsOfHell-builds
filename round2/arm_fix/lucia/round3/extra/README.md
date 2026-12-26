# Lucia round 3, extra: the clip changes outside the re-grip windows

**Verdict: confirm c23.**
- At the game camera, lance and constellation look the same as round 2: at most 0.02% of pixels change in any frame.
- At the game camera, kneel and standup change only in the re-grip windows the round3 page already shows (kneel f8-23,
  standup f34-49), by up to 0.4% of pixels. Outside them, at most 0.1% change.
- The close-ups show different finger wraps and the hand sitting at a slightly different place along the hilt. I found
  nothing that looks worse than round 2 at the game camera. Two close-up-only differences are listed below.

**Renderer for every take here: DX12 Forward+.** That's Godot 4.7.2 with `--rendering-method forward_plus
--rendering-driver d3d12`, on an AMD RX 9070 XT. Frames are 1280x720, the take window.

Every video shows **ROUND 2 (before) on the left and ROUND 3 (c23, what ships) on the right**. Both play at half speed:
each clip frame is one image at 30 fps, with 8 frames held at each end. Each image is labelled with its version and clip
frame. Each take has its full frame count: 1357 images per version, every segment the expected f1 - f0 + 1 + 16, 0 SHORT.
Both versions logged `D3D12 12_0 - Forward+`.

These takes ran with their own Godot user folder (the new rule). An earlier round-2 kneel game-camera frame and the new
one match to 0.004% of pixels, so the game-default settings didn't change the look.

The round3 page shows the re-grip windows. These takes show the rest of what changed in c23:

| clip | what changed against round 2 | takes |
|---|---|---|
| lance (f0-96) | right-hand finger keys (the wrap on the shaft). Right arm and sword: identical (0.00000°). Left forearm twist: re-keyed, at most 0.0007° from round 2's | right-hand close-ups at turns 0 and -90, left-forearm close-up, game camera |
| constellation (f0-132) | the same: fingers wrap the shaft; left forearm twist within 0.017° of round 2's | the same four |
| kneel (f0-60) | right arm: the round-3 base arm (re-slide, smoothing, IK), plus the re-grip at f14-15. Left forearm twist within 0.62° of round 2's (f19) | game camera, left-forearm close-up |
| standup (f0-60) | the same, re-grip at f41-42. Left forearm twist within 0.62° (f47) | game camera, left-forearm close-up |

The left forearm twist is listed as "re-keyed" because its key arrays differ. Played per frame, it stays within 0.62° of
round 2's in every clip, which doesn't show at any camera. The left upper arm, elbow, wrist and hand are exactly round 2's
in all four clips. Files: gates/x23/trk23_*.

## The finger wrap (lance and constellation)

Per finger, over the clip's grip window (lance f8-83, constellation f5-41), against the clip's frame-0 grip:
- the most verts inside the grip;
- the deepest penetration;
- the farthest the finger gets from the grip axis.

The source tool is tools/fingsum.py.

| clip, finger | round 2: verts / depth mm / farthest from the shaft cm | round 3 |
|---|---|---|
| lance, index (rest grip 71 / 13.5) | 90 / 19.2 / 2.0 | 83 / 18.6 / 1.5 |
| lance, middle (rest grip 16 / 4.7) | 72 / 19.6 / 1.5 | 16 / 5.3 / 2.0 |
| lance, ring (rest grip 58 / 13.3) | 57 / 13.1 / 1.3 | 65 / 13.8 / 1.0 |
| lance, pinky (rest grip 100 / 18.6) | 102 / 18.6 / 3.3 | 114 / 18.6 / 0.9 |
| constellation, index (rest grip 71 / 13.5) | 88 / 19.6 / 2.6 | 89 / 18.3 / 1.5 |
| constellation, middle (rest grip 16 / 4.7) | 75 / 18.8 / 1.5 | 16 / 5.6 / 1.9 |
| constellation, ring (rest grip 58 / 13.3) | 58 / 13.2 / 1.3 | 68 / 13.2 / 1.0 |
| constellation, pinky (rest grip 100 / 18.6) | 101 / 18.6 / 3.6 | 106 / 18.6 / 0.9 |

- In round 2 the middle finger went **into** the shaft, and the pinky stood off it by up to 3.3-3.6 cm.
- In round 3 the middle finger stays at the rest-grip depth and every finger stays within 2 cm of the shaft.
- The ring and pinky show slightly more verts inside the grip (lance 57 → 65 and 102 → 114). Their depth is the same:
  13.1 → 13.8 mm and 18.6 mm, which equals the rest grip.

Image difference from round 2, max over the clip, as the share of pixels off by more than 24 (diff_x23.txt):
- lance: game camera 0.01%; right-hand close-ups 0.49% (turn 0) and 0.47% (turn -90); left-forearm close-up 0.39%.
- constellation: game camera 0.02%; right-hand close-ups 0.51% and 0.42%; left-forearm close-up 0.37%.

## Gates on these clips (every frame of every clip, round 2 vs round 3)

Every gate already covered every frame of every clip. These are the per-clip numbers for the four clips, run the same way
on round 2 (c15) and round 3 (c23).

| clip, arm | arm_a r2 / r3 | elbow flex max | wrist total (joint) | flex / dev | flipscan flags | fastest upper / fore / hand °/frame (r2 -> r3) |
|---|---|---|---|---|---|---|
| lance R (held) | PASS / PASS | 84.6 | 67.0 (19.4) | 21.8 / 16.5 | 0 / 0 | 20.5@f60 / 17.2@f60 / 12.4@f38 |
| lance L (empty) | PASS / PASS | 5.2 | 0.1 (0.0) | 7.9 / 17.6 | 0 / 0 | 12.0@f38 / 11.9@f38 / 11.9@f38 |
| constellation R (held) | PASS / PASS | 91.9 | 67.0 (19.4) | 27.0 / 16.1 | 0 / 0 | 14.1@f30 / 20.9@f20 / 17.7@f28 |
| constellation L (empty) | PASS / PASS | 65.8 | 1.7 (0.5) | 7.9 / 17.6 | 0 / 0 | 8.3@f52 / 10.5@f13 / 10.4@f13 |
| kneel R (held) | PASS / PASS | 102.8 -> **102.0** | 72.3 -> **73.4** (21.0 -> **21.3**) | 29.7 -> **30.1** / 23.9 -> **23.5** | 0 / 0 | 8.6@f33 / 10.8@f34 -> 10.9@f34 / 17.9@f13 |
| kneel L (held) | PASS / PASS | 118.7 | 62.2 (18.0) | 7.9 / 20.5 | 0 / 0 | 13.6@f35 / 11.1@f34 / 11.4@f35 |
| standup R (held) | PASS / PASS | 102.0 -> **102.7** | 73.3 -> **74.5** (21.3 -> **21.6**) | 29.8 -> **30.2** / 23.4 -> **23.0** | 0 / 0 | 8.3@f24 -> 8.2@f24 / 11.0@f21 -> 11.4@f20 / 18.7@f45 |
| standup L (held) | PASS / PASS | 119.6 | 61.7 (17.9) | 7.9 / 20.4 | 0 / 0 | 10.9@f24 / 9.2@f60 / 8.5@f24 |

- arm_a: every clip-arm PASSes on both, 0 of 32 failing. arm_b: 0 of 32 failing on both.
- Elbow gate: 0 of 16 failing on both. It judges arms whose elbow flex peaks above 110°; of these four clips that's kneel L
  and standup L, and their numbers are the same on both.
- flipscan: 0 flags on both.
- wsflip: 0 frames over 45°/frame, 0 over 30 outside strikes, and 0 reversing spikes, on both.
- Files: gates/x23/r2/ and gates/x23/c23/, including arm_b_frames (per frame).

## What I saw at full size

I looked at the most-changed frames of every take at full size, and at frame grids through each clip. The crops are in
crops/.

- **Lance and constellation, right hand (close-ups):**
  - Round 2's middle finger sank into the grip and its fingers bunched under the shaft.
  - In round 3 the fingers lie on and around the grip. The pinky and ring stay on it.
  - Two close-up-only differences:
    - In the lance side view (turn -90, f40-56), round 3's index finger curls less, so its tip shows just below the
      grip.
    - At constellation f26 (turn 0), round 3's index finger lies straighter along the grip toward the guard; round 2's
      wraps it.
  - Neither shows at the game camera (at most 0.02% of pixels change).
- **Left forearm (all four clips):** the same as round 2 in every frame.
  - The left-forearm close-ups of kneel and standup change only because the right hand is in shot. It sits at a slightly
    different place along the hilt: up to 5.4% of pixels at kneel f37, 3.8% at standup f20.
  - Both grips close round the hilt. Neither looks worse: crops/kneel_lf37.jpg, crops/kneel_lf_sheet.jpg,
    crops/standup_lf20.jpg, crops/standup_lf_sheet.jpg.
- **Kneel and standup at the game camera:** the only visible change is at the re-grips (kneel f15-17, standup f39-41),
  which the round3 page already covers. Outside the re-grip windows (kneel f8-23, standup f34-49), at most 0.1% of pixels
  change.

## Files

- video/: one side-by-side mp4 per take (2560x720).
- stills/: full-size round 2 | round 3 frames, at the frames with the largest image difference in each take and at the
  finger-wrap peaks.
- crops/: hand crops at 2x and frame grids, round 2 left, round 3 right.
- diff_x23.txt: the per-frame image difference between the two. The camera is placed the same way in both, and the label
  rows are left out.
- gates/: round 2 (r2/) and round 3 (c23/) gate outputs for the four clips, plus trk23_* (per-frame arm comparisons).

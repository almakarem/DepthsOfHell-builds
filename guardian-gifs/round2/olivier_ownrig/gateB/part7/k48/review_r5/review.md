# Olivier fix round 5, review r5 (fresh animator eye)

Folder for all frames: `olivier_pkg/rev/fix5_r5/`. Contact sheets are labelled with clip time in the top-left of each tile.
Helper: `sheet.py` (extract range, crop, tile). Raw extracted frames are in the `*_tmp` folders next to each sheet.

## VERDICT: FAIL

3 of 5 checklist items now pass (slam book, Tithe, Judgement). Two still fail: the ledger-flick hand does not
wrap the pole, and in Hook a pan swings across his head for about 3 frames.

## Checklist (last review's 5 HIGHs)

| # | Item | Result | Frames |
|---|------|--------|--------|
| 1 | SLAM BOOK | PASS | slam_0.0-0.4.png, slam_upper_0.0-0.4.png, slam_upper_every_0.18-0.40.png, slam_hold_0.4-1.6.png, slam_book_hold_0.9-1.5.png, slam_1.6-2.0.png, slam_book_hand_cmp.png, slam_book_inhand_0.0_2.0_2.5.png, ci_0.0-0.35.png, ci_1.9-2.35.png, ci_book_return_2.0-2.12.png |
| 2 | LEDGER FLICK hand wraps pole | FAIL | lf_hand_0.4-2.2.png, lf_hand_1.6-2.0.png, sc_flick_hand_20.0-21.0.png, sc_flick_hand_zoom6x_20.1_20.5_20.8.png |
| 3 | TITHE book below chin, no face press | PASS | tithe_overview.png, tithe_upper_0.3-1.85.png, sc_tithe_23.6-26.0.png, sc_tithe_book_24.55-25.05.png |
| 4 | JUDGEMENT arm bend, sway, no head contact | PASS (one near-miss, see MED) | judg_overview.png, judg_arm_0.45-2.85.png, judg_head_1.2-2.6.png |
| 5 | HOOK nothing over face/torso | FAIL | hook_overview.png, hook_upper_0.8-1.5.png, hook_head_1.13-1.32.png, hook_gamecam_1.21_1x.png |

1. **Slam book: PASS.** I stepped through 0.183-0.400 frame by frame. The book (dark slab, pale page edge) travels from
   beside the chest down to the left hip over about 0.25 s with no one-frame jump, then stays at the hip and moves
   with him (visible at 0.6 and 0.8). While he is bent over at 1.0-1.3 his body hides it; it does not pop. Coming back
   at 1.68-1.73 it rises smoothly to the chest-side carry, and the 2.0 pose matches the 0.0 pose. Compound Interest is
   the same: hip carry by 0.3, and the book goes back up to the hand over 5 frames (2.033-2.117). It is always against
   his side, never in the air.
2. **Ledger flick: FAIL.** The pole hand is a stubby pale fist next to the pole, not around it. In the clip there is a
   steady gap of about 4-6 px at 1280x720 between the knuckles and the pole (0.4, 0.6, 1.0, 1.2, 2.0, 2.2), and it is
   widest at 1.70-1.85 (lf_hand_1.6-2.0.png), where the pole is clearly standing on its own beside the hand. In the
   showcase (20.0-21.0) the fingertips stop at the pole's edge. No finger curls around it at any point.
3. **Tithe: PASS.** The open book is held well below the chin at every angle: in the clip at 0.8-1.1 it is out at chest
   height on his left; in the showcase at 24.55-24.85 it is in front of him at belly height. After the snap
   (clip 1.5-1.8, showcase 25.4-26.0) the closed red ledger sits at his chest with its top edge at shoulder line, not on
   his face.
4. **Judgement: PASS.** The raised arm keeps a clear elbow bend, about 90 degrees at 1.85-2.45: upper arm out, forearm
   up. The pole angle changes between samples, so it sways. The shoulder does not hike. The Balance does not go through
   his head, but the upper pan hangs within a few px of his ear at 2.0-2.4 (see MED-3).
5. **Hook: FAIL.** On the overhead wind-up, the upper pan crosses his forehead and headband at about 1.20-1.25
   (hook_head_1.13-1.32.png, 1.216). At 1x game camera (hook_gamecam_1.21_1x.png) you can see the pan sitting on top of
   his head. The crossbar at 1.18-1.20 stops just short of the head.

## HIGH

- **H1. Ledger flick, olivier_ledger_flick_z8.mp4 0.4-2.2 (worst at 1.70-1.85); showcase 20.0-21.0.** The pole hand
  does not grip: blocky fist with a visible gap to the pole, and the pole stands on its own beside the hand.
  Frames: lf_hand_1.6-2.0.png, lf_hand_0.4-2.2.png, sc_flick_hand_20.0-21.0.png.
- **H2. Hook, olivier_hook_z8.mp4 about 1.20-1.25.** A brass pan swings across his forehead and headband on the overhead
  wind-up. It only lasts about 3 frames, but at game scale the pan clearly covers the top of his head.
  Frames: hook_head_1.13-1.32.png (1.216), hook_gamecam_1.21_1x.png.

## MED

- **M1. Weighing slam, olivier_weighing_slam_z8.mp4 1.75-1.88.** On the recovery, a pan swings up and hangs right in
  front of his chest and belly for about 8 frames, covering the torso. Frame: slam_1.6-2.0.png (1.767-1.867).
- **M2. Tithe, olivier_tithe_z8.mp4 1.2-1.4; showcase 24.95.** After the snap, the Balance crossbar and a pan sweep
  across the front of his torso. Frames: tithe_upper_0.3-1.85.png (1.2, 1.3), sc_tithe_book_24.55-25.05.png (24.95).
- **M3. Judgement, olivier_judgement_z8.mp4 2.0-2.4.** The upper pan rests against the side of his head, touching or
  almost touching the ear and hair. There is no clear pass-through, but it reads as the pan touching his head.
  Frame: judg_head_1.2-2.6.png (2.3, 2.4).

## LOW

- **L1. Tithe, olivier_tithe_z8.mp4 0.8-1.1.** The open book is held out to his left side rather than squarely in front
  of him. It still reads as presenting the ledger. Frame: tithe_upper_0.3-1.85.png.
- **L2. Sweep, olivier_sweep_z8.mp4 0.7-1.2.** The Balance arm is almost fully straight through the sweep. That is
  acceptable for an extension, but there is little wrist or elbow give. Frame: sweep_upper_0.7-1.2.png.
- **L3. Hands generally.** The hands are small, pale and low-detail (blocky fists). At these crops (4-6x) I saw no pale
  slivers, flaps or gaps at the wrist-forearm joint: the dark cuff ring hides the seam. Frames: lf_hand_0.4-2.2.png,
  wrists_judg2.2_coin1.15_hook1.0.png.

## General questions

- **Holds:** book and quill holds read correctly. The Balance hold fails in Ledger flick (H1). In Judgement, Sweep and
  Coin spray the pole sits in or in front of the fist and reads as held.
- **Pops, floats, pass-throughs:** no prop pops anywhere I sampled. Pan crossings: H2, M1, M2, M3.
- **Frozen limbs or bad hinges:** none in the samples I checked; Sweep is near-straight but acceptable (L2). No inverted
  elbows or wrist snaps.
- **Wrist slivers:** none visible (L3).

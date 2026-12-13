# Olivier fix round 5, review r7

Judged at the game camera (z8). A and B were checked frame by frame at 60 fps. The spot checks use 10-30 fps sheets. All frame files are in this folder.

## Verdict: PASS

r6's HIGH (the Tithe book vanishes and pops back) is fixed. The open book is replaced on the next frame, in the same place, by a smaller closed red book. The closed book then grows and rises to the chest with the hand. Nothing is empty for 0.3 s any more, and nothing pops in at full size.

What remains: at the game camera, the dark red closed book is hard to see for about 5 frames, while it sits behind the swinging pans on the dark red floor (MED-1). r6's MED-1 (the Compound Interest snap) is also fixed: the hand goes down to the book at the hip and carries it up.

## Table

| # | Item | Result | Frames / note |
|---|------|--------|---------------|
| A | Tithe ledger swap | PASS (MED-1) | Dev shots, ts_k50i_swap_1.17-1.25_x2.png: the open book is in the hand at 1.20. At 1.22 the closed red book is in the same spot, smaller and partly behind the pan. ts_k50i_yaw-45.png: the book is in the hand on every frame from 1.22 to 1.50, growing and rising smoothly to the chest, with no empty hand. Game clip: tithe_closedbook_1.20-1.32_x5.png and tithe_swap_1.117-1.25_x3.png show the open book (pale pages) up to 1.200 and the swap at 1.217, matching the dev timing. tithe_hidden_1.217-1.317_x4.png: from 1.217 to 1.300 the closed book is mostly hidden behind the pans and blends with the floor. It reads clearly from 1.317 (tithe_carry_1.20-1.45_x3.5.png). tithe_1.40-1.75.png: it is steady at the chest from 1.40 to 1.73. Showcase sc_tithe_swap_24.87-25.10_x3.5.png and sc_tithe_25.00-25.40.png: the open book is visible until about 24.90, dark book shapes stay in the hand area, and the book is at the chest by 25.08. r6's empty stretch from 25.0 to 25.2 and the pop at 25.217 are gone. |
| B | Compound Interest book return | PASS (LOW-1) | ci_return_1.85-2.25.png and ci_grab_1.98-2.18_x6.png: from 1.88 to 2.02 the left hand hangs down along the front of the book at the hip. From 2.03 to 2.15 it is behind the book while the book tips and lifts. At 2.166 the fingers show under the book. From 2.20 the book is at the chest (ci_return_2.25-2.55.png). There is no teleport and no floating book. The dev shots (ts_k50ci_yaw0.png, ts_k50ci_yaw-45.png) show the reach, the grab and the lift clearly. |
| 1 | Slam book | PASS | spot1_slam_0.0-0.4.png and spot1_slam_1.6-2.0.png: the book goes from the hand to the hip and back, always held. |
| 2 | Flick: hand wraps the pole | PASS | spot2_sc_grip_20.1-20.6_x4.png: the fingers curl around the pole. |
| 3 | Tithe: open book below the chin; closed ledger clear of the face | PASS | spot3_tithe_0.2-1.0.png and tithe_1.40-1.75.png. |
| 4 | Judgement: elbow bend and sway; Balance clear of the head | PASS | spot4_judg_0.6-2.6.png: the pans stay above and left of the head. |
| 5 | Hook: no pan or pole over the face or torso | PASS (LOW-2) | spot5_hook_0.2-1.6.png: the face is always clear. A pan hangs at the waist from 0.4 to 0.6 (see LOW-2). |
| 6 | Flick: fist on the pole (1.70-1.85) | PASS (marginal, as in r6) | spot6_flick_grip_1.70-1.85_x4.png. |
| 7 | Hook wind-up: no pan over the head | PASS | spot7_hook_head_1.0-1.4_x2.png. |
| 8 | Forearms at the cuffs | PASS | spot7, ci_return_2.25-2.55.png and spot2_sc_grip: the cuffs are clean. |

## HIGH

None.

## MED

- **MED-1: The Tithe closed book is hard to read just after the swap.** olivier_tithe_z8.mp4, 1.217-1.300 (tithe_hidden_1.217-1.317_x4.png, tithe_closedbook_1.20-1.32_x5.png). The bright open pages vanish and the dark red book sits behind the swinging pans on dark red tiles. For about 5 frames it does not read; it then shows clearly and larger at 1.317. This is a soft "book appears" beat, not a pop. A lighter cover edge, or keeping the book in front of the pan for those frames, would sell the snap shut.

## LOW

- **LOW-1: The Compound Interest lift is quick and the hand is hidden.** olivier_compound_interest_z8.mp4, 2.03-2.20 (ci_grab_1.98-2.18_x6.png). The hand is behind the book for the first half of the roughly 0.12 s lift. Separately, the dev shots put the grab and lift about 0.2 s later (2.25-2.40) than the game clip (2.08-2.20). Confirm that the clip and the dev shots come from the same bake.
- **LOW-2: In the Hook, a pan hangs in front of the waist.** olivier_hook_z8.mp4, 0.4-0.6 (spot5_hook_0.2-1.6.png). The face and chest are clear, so this is only clutter.

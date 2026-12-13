# Olivier fix6, review r8

**VERDICT: FAIL.** The three focus fixes hold up at the game camera. The fail comes from spot check 3: in Judgement the Balance covers his head for about 0.8 s.

All frames were pulled at 60 fps. Every frame in the A, B and C windows was checked on the contact sheets. The spot checks were sampled.
Files are in this folder. `*_N.jpg` are the contact sheets, and each tile is stamped with its time.

| # | Item | Result | Evidence |
|---|------|--------|----------|
| A | Slam wind-up: nothing over the head or face | PASS | A_clip_0/1.jpg (clip 0.00-0.583), A_show_0/1.jpg (showcase 5.150-5.683). The pans stay at his side, at shoulder height or lower, on every frame. The crossbar never rises above his head. |
| B | Ledger Flick exit: Balance travel | PASS with notes | B_clip_0/1, B_show_0/1, B_phone_0/1, B_dev.jpg. The crossing now takes about 20 frames (clip 2.15-2.50), with no one-frame jump and nothing over his chin or face. Two short issues remain, see MED-1 and MED-2. |
| C | Ledger Flick fist (clip 1.70-1.85) | PASS (game camera) | C_ctx_0.jpg, C_fist_0.jpg. The sleeve cuff sits on the pole, with no gap and no open hand. At x4 the knuckles show as a pale patch on top of the sleeve, set back from the pole (LOW-1). |
| 1 | Tithe: Balance clear of the head; open book to shut book | PASS | S1_tithe_0.jpg (0.90-1.567). The pole stays to his side. The book closes and then stays in his hand at his chest. |
| 2 | Slam book to his left side and back | PASS | S2a_slam_0.jpg, S2b_slam_0.jpg. The book goes from chest to hip by 0.27-0.33 and comes back up by 1.73. It never reaches his face, and no pop shows at this sampling. |
| 3 | Judgement: elbow natural, Balance clear of the head | **FAIL** | S3z_judg_0.jpg, S3_judg_head_0.40_0.82_1.07.jpg. See HIGH-1. |
| 4 | Compound Interest: takes the book at the hip and carries it up | PASS | S4_comp_0.jpg. The book is at his hip at 1.80-2.00, carried up over 2.07-2.20, and at his chest by 2.33. |
| 5 | Hook: no pan over the head or face | PASS | S5_hook_0.jpg (1.00-1.40). The pans swing at belly and hip height. |

## HIGH
- **HIGH-1, judgement_z8, about 0.57-1.45 s** (frames S3_judg_head_0.40_0.82_1.07.jpg; sheet S3z_judg_0.jpg). The raised Balance sits right on top of his head. The pole crosses diagonally through his head, and the crossbar and chains drape over his face. One pan hangs at face level from 0.82 to 1.07, and the head is almost completely hidden. This is the same "pan over the head" problem that fix6 removed from the Slam, now in Judgement. It is held for about 0.8 s, so a player will see it at z8.

## MED
- **MED-1, ledger_flick, close view 2.15-2.22 and game camera about 2.20-2.25** (B_dev_pole_free_2.18.png, B_devboth.jpg). For about 4-5 frames during the hand-over the pole touches neither hand. The left hand has let go above the shaft, and the right hand, still holding the quill, sits just above the pole's end. The crossbar only hooks into the right hand from 2.23 on. At the game camera this is brief, about 70 ms, and only just visible as a pole floating across his front at 2.213 (B_clipz_0.jpg).
- **MED-2, ledger_flick clip 2.20-2.27 / phone 14.13-14.18** (B_clip_pan_chest_2.217.png, B_phone_pan_chest_14.167.png). As the Balance crosses, the pan cluster passes in front of his belly and lower chest for about 4 frames. It never reaches the chin or face. It is most noticeable in the closer phone framing.

## LOW
- **LOW-1, ledger_flick 1.75-1.88** (C_fist_0.jpg, C_ctx2_0.jpg). On the left arm, a skin-coloured patch shows on top of the sleeve, set back from the cuff that holds the pole. It looks like the knuckles poking through the sleeve, rather than a fist wrapped round the pole. It cannot be seen at x1.
- ledger_flick close view 2.20-2.28 (B_devhand.jpg): the quill drifts slightly clear of the right fingers while the hand takes the crossbar. It only shows in close-up.

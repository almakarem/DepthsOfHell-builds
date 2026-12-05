Lilith r147: final set (re-mesh off, clip fixes only)
=====================================================

Bar (AMSA and the coordinator): "really good, not perfect". A fault is fixed if it shows at the game camera (zoom 12 and 8) or in a medium close-up of the whole upper or lower body. Faults seen only in 3x crops are listed as "accepted minor".

Versions
- Rig: build r185, the same as r146 (tripo-rigs c483b06, unchanged). The regional re-mesh (build r191) was turned off: its self-pass re-baked the front hair lock into blocks and the capelet highlight into square patches at every view. That commit was never pushed. The tool is kept locally for later.
- Clips: lilith-clips c0e66c2 (gmoves_c1.py plus lilith_clips.glb, baked on r185). Events are unchanged.
- Bake: CAPWARN on, 0 warnings. Prop gate on every 60 fps frame: 0 crossings in all 16 clips (`gateB/prop_gate_60fps.json`). In death the forearm comes within 4 mm of the hair lock but does not cross it.
- Tests: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events and guardian_death_props: ALL TESTS PASSED.
- Caps: unchanged.
- Gate A: the rig is unchanged, so see `../gateFINAL_r146/gateA`.

What changed (clips only)
- Book 47-65: the book is held lower and closer, and the left shoulder raise drops from 87 to 72.
- Death 80-91: the left arm stays low, with the forearm across her middle (item 10).
- Death 80-91: the right forearm rests down by her right hip, so it stays clear of the left hand (the new r147 fault, below).
- Every other clip is unchanged from r146: `gateB/changed_tiles_vs_r146.json` lists changed tiles only in book and death.

Items
-----
New r147 fault: hands through each other at the knee, death 81-87, game view: FIXED.
- The first r147 try (with the left arm lowered for item 10) stacked the left hand on the right hand at the knee, with the fingers interleaving.
- The right forearm now rests down by her right hip on those frames, then eases back to its lying pose by f96. The smallest screen gap between the hands is 0.26 m at the game angle (the first try: 0.007 m at f85).
- Proof: `proof/hands_death83_85_86_87_game.jpg` (top: first try; bottom: final) and `proof/hands_ingame_fall_60fps.jpg` (the in-game take, every frame of the fall).
- The item-10 gain is kept.

10. Left sleeve fins, death 86-94: FIXED at game zoom and in medium close-up.
- The big dark fins are gone: `proof/item10_sleeve_fins_death86_88_90_side_3x.jpg` (top r146, bottom r147).
- Accepted minor: a small dark wedge on the sleeve edge at f88-90, side view, visible only at 3x.

9. Facets under the left arm, book 47-65: accepted minor.
- With the book lower (raise 72), the book covers part of the area and the facets are softer. What remains shows only at 3x: `proof/item9_underarm_book52_56_front_3x.jpg`.
- They are crease facets on the coarse Tripo mesh. The re-mesh that would remove them broke the hair lock, so it is off.
- Accepted minor: a small dark chip on the hood cape, book 47-65 game view, now exposed by the lower arm (an old cape hole). It shows only in close crops.

4. Pale under-skirt crease (ashstep 47/50, ashstep_in 5/8) and the pale "M" strokes from behind: accepted minor.
- The rig is unchanged, so this matches r146: `proof/item4_underskirt_ashstep47_50_front_3x.jpg`.
- It is the robe's dark back hem lit pale by the review renderer's studio light. It does not read pale in the in-game take.
- The re-mesh of the back hem gained very little and added pale specks, so it is off.

1. Thighs past the hem, death 84-92: NOT FIXED (one try made, as agreed).
- Try: the planted right foot rolls on its heel (15 and 25 degrees) or its ball (20 and 30 degrees) over f82-95, with the contact point fixed. The fall, step and landing are unchanged.
- Result: no visible gain in the side or game views: `proof/item1_try_footpivot_none_heel15_heel25_ball20_ball30_f84_88_92.jpg`. The bare thigh comes from the hip flexion against a robe weighted only to hips and thighs (no panels), not from the foot. The hook stays in the code, off (D_PIV=0).
- The earlier try, the right foot sliding out (D_SLIDE_R), showed more thigh, so it is also off.
- The robe-panel bones (2-3 per thigh driven at 0.6 of the thigh) need a rig change across every clip. They were not tried this round. This is the next step if the side view matters.
- In the game view the hood and body hide the thighs at these frames (`gateB/death/death_every_frame_*`). They show in the side view and the side lower-body medium close-up (`gateB/medium_closeups/death_every8_lower_body_*`, f88).
- Proof that it remains: `proof/item1_death_thighs_f84_88_92_side_3x.jpg`.

Death checks
- Curves: `gateB/death/death_curves_hips_head_feet.png`. One smooth fall, the hips land at f93, and both feet stay planted until then. The right foot steps 51 cm at f63-79, as in r146. The legs are unchanged from r146, so there is no foot slide over 2 cm a frame.

Pages
- `gateB/frames`: every clip every 8 frames, front/side/back/game.
- `gateB/medium_closeups` (new): every clip every 8 frames, upper body (front/game/lside/back) and lower body (front/game/side/back).
- `gateB/death`: every 4th frame 60-100, every frame 70-100 side/game, and the curves.
- `gateB/fwd80`: book 47-65 and death 77-85 at 3x.
- `gateB/knees`: knee pages.
- Videos: `gateB/lilith_r147_review_30fps.mp4` (game plus front) and `gateB/lilith_r147_ingame.mp4` (the in-game fight with sound, ending in the death), with a sheet.

Own pass at the bar
- Book and death game pages, and the medium close-ups: no limbs through the body or robe, no holes, no stretching and no hand overlap.
- Known and listed above: the item 1 thighs, side view only; the item 4 pale hem, review renderer only.
- The in-game fall at 60 fps shows the hands apart and a clean landing.

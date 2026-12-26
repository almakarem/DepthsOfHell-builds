# The Fury (G5-5): base rig, gate A2 re-gate on build b11 (render queue A5)

This is one body for the three Furies: Alecto (torch), Megaera (whip) and Tisiphone (sickle). Each carries her prop in her RIGHT fist; the left hand is free. **She has no wings**: neither the design nor the mesh has any, so there are no wing sheets.
- Branch `c5-rig-fury` at de98e340 (DepthsOfHell). The rig code is `tools/character_fit/rig_c5_fury.py`; the body is `assets/characters/guardians/fury/fury_tripo.glb` (b11).
- Renders are Blender gate_a.py (matte), made 2026-12-26 03:55-04:03Z.

## Verdict
**PASS at the game-camera bar.** The open items below are all medium-shot or close-up only, or need a game-side fix.

The check was in three parts:
1. I looked at every sheet myself.
2. Two independent Opus reviewers covered the arms and the body. Both were briefed with the sheets and the open list, not with my conclusions.
3. I re-checked every flag of theirs at full size.

What was found:
- **Shoulders and armpits:** clean on both sides, front, side and at the game camera, through raises to 160.
  - The deltoid cap holds. Nothing pulls from the chest, and the armpit folds.
  - b11's `seam_fade` removed the right-shoulder spike. The right shoulder's worst edge stretch went from x31.0 to x4.7 at fwd 90, and from x41.9 to x7.2 at fwd 140.
  - The left side's worst point (x22 at up 140) is the back of the armpit under the hair. It is covered there at every angle.
- **The right fist on each real prop** (torch, sickle, whip handle):
  - The fingers wrap the haft and the thumb closes over it.
  - No pose inside the caps puts the haft through the hand or the prop through the forearm.
  - See `closeups/fist_r_on_torch_sickle_whip_front_side_game.jpg`.
- **Body:**
  - Clean: hips and groin (rigid), spine, chest, head, both knees at 60 and 100 (no collapse), feet, ankles, and the walk from every gait angle.
  - The kilt panels and spring hair are listed under open items.

## What b11 fixed (from the b10 review)
- **Shoulder seam spike:** `seam_fade()` evens out every short weight step round both shoulders.
- **Fist:** the palm pad and finger pads may sink up to 6 mm into the haft, which hides them, so the fingers close round the haft instead of draping over it.
- **Skirt layering:** the skirt cloth's weights are smoothed over 5 cm (`skirt_layers`, mode `geo`).
- **Placeholder props:** their grips are now as thick as the real props'.

## Open items (none blocks; all are logged for the next owner)
1. **Front skirt tail, medium shot.** At thigh forward 30 or more, and in the run poses, `kilt_f_lo` turns out up to 45 to clear the knee. It then stands as a thin stiff strip ahead of the knee (`closeups/skirt_front_tail_*`, `closeups/gait_walk_run_front_side.jpg`). At the game camera it reads as a rag flap.
   - She never runs: Running plays her walk.
   - Her clips turn `kilt_f` at most 24 and `kilt_f_lo` at most 39, so they stay below these poses. Judge it on the clips pack.
   - The run's skirt flare is the same cause.
2. **Spring hair has no body collision (game-side).** Swung 30 toward the body, the front locks sink into the chest and leave a snake-head stub, which is visible at the game camera (`closeups/hair_front_lock_*`). The back locks sink into the upper back the same way.
   - In game the hair sways on HeroSprings (stiffness 1.6, gravity 0.08), and `hero_springs.gd` gives "hair" chains no collision.
   - Proposed fix for the game owner: give her hair chains the chest sphere the necklace kind uses (or a swing limit toward the body). This was not changed here, because the script is shared.
3. **Snake head `spring_hair_sr_2`** swells x3.3 at a 30 swing forward. It is hidden by the chin at the game camera.
4. **Knee 100, back view:** the back skirt panels show a dark and pale patchwork, and the waist flap stands out about 10 cm. This is the knee cap pose. Medium shot from behind.
5. **Kept from earlier rounds:**
   - weapons dark on her dark dress at yaw 0 (a props and VFX item);
   - kilt swing pages move as stiff boards;
   - hip back 25 dark panel;
   - sleeve rag shards at forearm roll ±60 and at out 140;
   - elbow rags at 140;
   - left thumb stub from behind (close-up);
   - a snake lock through the right hand in some raised poses (springs in game).
6. **Page artifact, not the rig:** `props/torch_rules_elbow_l_3x` columns 4-5 also set `forearm_roll.r` to 90/120, past the cap. That is what lays the torch on the thigh. The left elbow there is fine.

## Clip rules
- Every key of every clip stays inside `joint_caps`: shoulder raise 140, shoulder back 30, arm across/in 30, elbow 130, **right elbow 65**, **right forearm at most 10 above level once the elbow passes 30** (the props' clearance of her head), forearm roll ±60, wrist 35, hip forward 45, back 25, out 30, knee 100, head turn 30.
- The right fist is at `grip_angles` whenever she holds her prop.
- The sickle sister's arm raise stays at 120 or less (its hook reaches the hair at 140).
- Do not key the hair chains or the whip's thong (`spring_whip_s_*`): they are spring chains.
- A leg pose that the capped skirt panels cannot clear is beyond her range.

## The pack
- `bones.md`: every bone, its sheet, the poses it was put through (worst stretch), and its cap.
- `sheets/*_half.jpg`: every gate sheet at half size, with rest in column 0. Rows are front, back, side, game camera. `report.json` has the numbers per pose.
  - Pages: `92_shoulderz_*` (shoulders front and side), `94_robe_*`, `95..98_caps*`, `97_zz_gait`, `99_zz_combined`, `bar_*`.
- `closeups/`: full-size (700 px) tiles of the shoulders and armpits (front, back, side, game), elbows, knees, combined poses, the fist on each prop, and the open items 1 and 2.
- `props/`: the real torch, sickle and whip in her right fist on the hand, fingers, arm, shoulder, caps, weapon and combined pages (half size). `torch_rules_*` holds the elbow and props-clearance pages.
- `audit/`: the mesh audit (z8 see-through views and the clipped elbow and armpit views, `audit.json`).

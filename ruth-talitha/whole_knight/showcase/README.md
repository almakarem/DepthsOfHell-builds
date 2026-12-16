# Whole Knight (mob_wk): the showcase, after the Fable fixes

`whole_knight_showcase.mp4`:
- 66 s, 1280x720, 30 fps, H.264, 20.5 MiB (under 30 MiB, so there is no second copy);
- all footage is in game, under the game's own light, at the game camera;
- `contact_sheet.jpg` shows one frame every 2 s.

| Time | Segment | Zoom |
|---|---|---|
| 0:00 | Title card | |
| 0:04 | Idle | 8 |
| 0:10 | In a fight: the run-in, smash, sweep and slam | 12 |
| 0:21 | Smash, Sweep and Slam, looped side by side | 12 |
| 0:29 | Block, Hit and Bash | 12 |
| 0:37 | Sweep and Slam | 8 |
| 0:44 | In a fight: the attacks, then the death drop (the shield lands face up, the flail beside it) | 8 |
| 1:02 | The death | 12 |

Game repo: DoH_mob_wk, branch `tripo-chars-wk`.
- 33f2147e: the Fable fixes.
- 400741b0: the board kept low in Smash and Slam.

## The Fable fixes (evidence in `../final_c/fable_fixes/`)

1. **Sweep second hit as its own beat.** The ball is carried over to his left and held there, raised, for about 0.2 s. The backhand follows at 0.63, with a wider follow-through, and the chain is flung at that hit too. Each wind-up keeps the ball in sight: the first is held out at his right, a little ahead and raised, no longer behind his back. See `sweep_windup_and_backhand_z12.jpg`.
2. **Smash and Slam: no dark slab above his head.**
   - The fight take showed the real cause. He faces the hero, often turned away from the camera, and at the hit the board stood out beside his bowed helm with its dark back to the camera.
   - The board now stays low in front of his bent body in both hits.
   - From the front, behind and side at z12 it no longer rises past his helm. See `smash_board_front_back_z12.jpg`, `slam_board_front_back_side_z12.jpg` and `fight_z8_strip.jpg`.
   - Side effect: the left forearm roll in these clips dropped from about 80 to 16–26.
3. **Ball glint.** The spikes and ring are now a pale, polished twilight steel (new `iron_glint` palette entry). It is not emissive; the spikes catch the light, so the ball reads on dark floors, including the dark checker floor in the takes. See `props_glint_and_gold.jpg`.
4. **Gold.** The shield's gold half is a sunnier, brighter gold (new `gold_sun` palette entry). It is used only by his shield; the shared "gold" entry is unchanged.
5. **Idle sway.** The chain's idle sway is 60% larger.

## Gates after the fixes, all 10 clips rebuilt

- **Gate B**: no frame over the caps; forearm roll at most 80.3; feet as before (attack slide at most 2.3 cm).
- **Prop gate**: 0 crossings in every clip.
  - The first try at a lower Slam board touched the skirt over his legs at f45–46. The board was moved a little forward and up, and the gate is now clean.
- **Flail chain**:
  - at least 1 cm from body and shield;
  - the ball reaches the floor in Slam (9.3 cm) and Smash (8.8 cm).
- **Tests**: ALL TESTS PASSED; 0 SCRIPT ERROR or Parse Error; 0 "couldn't resolve track"; the clips `.import` keeps animation/fps=60.
- **Godot probe vs Blender**: 9 clips within 0.74 cm. Sweep is 8.6 cm off at one sampled frame (toes.l, f72).
  - Cause: Blender's own Sweep has a 3 cm, four-frame foot pop at the start of the recovery step (f67–72), which Godot's import smooths differently.
  - Mending it by blending the leg keys traded the pop for a 2.5 cm foot slide, so that attempt was reverted.
  - The pop is not visible at the game camera. Accepted as a minor.

## Tool added

`scripts/main.gd` guardian_look has a new mode, `--pose=play --play=own/Idle,own/Hit,... [--every=S] [--base=own/Idle]`.
- Each mob plays its clip live: a looping clip loops, and a one-shot plays again S seconds after it ends.
- It is used for the showcase takes with `--write-movie`.
- Tip: `--ahead=-1.5` centres the row in the camera; `--seed=23` gives an open floor on floor 1.

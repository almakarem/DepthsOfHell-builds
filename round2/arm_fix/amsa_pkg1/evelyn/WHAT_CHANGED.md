# Evelyn: combo sword-arm fix (round 2)

BEFORE is the game as shipped (tripo-rigs ec8a6c43). AFTER is branch `arm-fix-evelyn` (a6c26dc7). Nothing is merged.
All media are in-game Godot takes of her combo between 0.33 s and 1.25 s, with her sword, shield and correctives on. The top row is a close-up that follows her right forearm. The bottom row is the game camera (38 deg down, z8). The section plays twice in each mp4.

## Files
- `evelyn_before_after_60fps.mp4`: the combo's big cut, at game speed.
- `evelyn_before_after_half_speed.mp4`: the same at half speed.
- `evelyn_still_cut_hit_f50.png`: the moment of the hit (0.83 s), close-up. BEFORE: the wrist has flipped and the sword hangs straight down beside her face. AFTER: the blade has cut down across her front to her low left.

## What looked wrong
- In the combo's big cut (the hit at 0.83 s) her sword arm flipped over. The elbow swung right round in one frame and her hand travelled about 3 m in under a third of a second. The cut read as a glitch, not a swing.

## What it does now
- Out of the high guard she winds the sword up over her right shoulder (0.70 to 0.77 s). Then she cuts level at her right and diagonally down across her front to her low left, landing on the hit at 0.83 s.
- The elbow turns at most 23 degrees per frame, spread over several frames, with no flip.
- This round re-made 0.70 to 0.98 s. The high guard before it (0.38 to 0.68 s) and the bash after it (from 1.0 s) also differ from BEFORE: those are round-1 fixes on the same branch, already approved, and unchanged this round. Only her right-arm bones changed. Clip length and hit timing are the same.
- Round 1 also fixed her plant, wings and roar moves. Those are not shown here.

## Honest notes
- **The sweep is gone.** Before, the blade swept down across her front between 0.70 and 0.80 s and ended up at her left. That sweep crossed her face in the front view. The cut needs those same 8 frames for its wind-up, so the sweep was removed and the combo loses that beat.
- The cut is fast: about 0.9 m of blade-tip travel per frame at the hit, close to the speed limits the fix allows.
- At 0.82 s the blade points down toward the game camera, so it looks short on screen for that one frame.
- After the hit, the follow-through is small from the game camera. It mostly moves along the camera's line of sight.

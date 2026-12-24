# Cerberus: front-leg fix (round 2)

BEFORE is the game as shipped (tripo-rigs ec8a6c43). AFTER is branch `arm-fix-cerberus` (0a40ef28). Nothing is merged.
All media are new in-game Godot takes. The top row is a close-up of his right front leg, seen from his right side (wider for the death, so the whole swing stays in frame). The bottom row is the game camera (38 deg down, z8, from his front). Both sides use the same cameras.

## Files
- `cerberus_before_after_60fps.mp4`: his death (0:00 to 0:02.4), a short hold, then his run loop played three times (0:02.9 to 0:04.7).
- `cerberus_before_after_half_speed.mp4`: the same at half speed.
- `cerberus_still_death_leg_f50.png`: his death at 0.83 s, close-up from his right side. BEFORE: the right front leg is still planted on the floor in front of him; on the very next frame it jumps to lying back along his belly. AFTER: the leg has already swung back under his body on its way to that pose.

## What looked wrong
- **Death:** as he collapsed, his right front leg stayed planted on the floor in front of him and slid along it. Then, in a single frame (0.85 s), it jumped to its final pose, lying back along his belly.
- **Run (and rush, lap):** where the loop wraps around, the front paw curled up and then snapped back flat in one frame. On the right leg it stayed curled across the loop seam and then slapped down flat.

## What it does now
- **Death:** the leg lifts off the floor at 0.68 s and swings back under his body while he goes down, reaching the same final pose by 0.93 s. Nothing jumps.
- **Run, rush and lap:** the paw folds and flattens smoothly over 4 to 6 frames, so the loop no longer has a hitch.
- Only the front-leg bones changed. Clip lengths and timings are the same.

## Honest notes
- The death swing is big: the upper leg lifts 63 degrees, more than in any of his other moves (39 at most).
- From the game camera the leg disappears behind his heads about 6 frames earlier than before (about 0.73 s instead of 0.83 s).
- During the swing (0.8 to 0.92 s) the paw rides 0.29 to 0.34 units above the floor. The original's highest was 0.27.
- Unchanged from the shipped game: a short paw settle on landing and at the pounce, and the paw dipping into the floor at the start of run and rush on the left side.
- Please judge the death swing between 0.68 s and 0.93 s in the close-up.

# Gideon, Hand of Heaven: arm fix (round 2)

BEFORE is the game as shipped (tripo-rigs ec8a6c43). AFTER is branch `arm-fix-gideon_hoh` (28e95dd7). Nothing is merged.
All media are new in-game Godot takes, with his sword, hammer, shield and halo exactly as the game holds them. The top row is a close-up of the arm that was fixed (wider for rapture, so the whole shield stays in frame); the bottom row is the game camera (38 deg down, z8). Both sides use the same cameras.

## Files
- `gideon_hoh_before_after_60fps.mp4`: three attacks in a row, with a short hold between them:
  - sword combo, right arm (0:00 to 0:02.6);
  - hammer catch, right arm (0:03.1 to 0:04.5);
  - rapture, left (shield) arm (0:05.0 to 0:09.0).
- `gideon_hoh_before_after_half_speed.mp4`: the same at half speed.
- `gideon_hoh_still_swordcombo_elbow.png`: the sword combo at 0.97 s, close-up. BEFORE: his right elbow points the wrong way and the gauntlet is crushed into his chest, tearing the armour. AFTER: the arm hangs naturally at his side with the sword low.

## What looked wrong
- **Sword combo:** his sword arm snapped through impossible elbow flips on single frames (the worst at about 1.2 s turned 169 degrees in one frame). For 34 frames the elbow bent the wrong way. The elbow guard pushed into his chest, and once the blade swung through his helmet.
- **Hammer catch:** just after he catches the hammer, the arm flailed. The elbow pumped open and shut twice in a fifth of a second.
- **Rapture:** the shield wrist twisted far past what a wrist can do for over a second.

## What it does now
- **Sword combo:** the same swings and the same hit times (0.68 s, 1.25 s, 1.92 s). The elbow stays on its hinge, with no flips, and the blade stays off his helmet.
- **Catch:** the arm takes the hammer and settles without the flail.
- **Rapture:** the twist is spread along the arm, and the shield sits exactly where it did before.
- Only arm bones changed. Clip lengths and event times are the same.
- His game script was also changed for the hammer and spear throws (one prop at a time while thrown, a short hold before the strike, the caught hammer at full size). That does not affect the three moves shown here.

## Honest notes
- In the sword combo between about 0.83 s and 1.33 s, the smoothed swings tilt the blade by up to 15 degrees from the original.
- At the very end of the sword combo (about 2.43 to 2.57 s) the blade stays across his body instead of swinging out, because the original swing there was one of the flips.
- Around 1.53 to 1.62 s the elbow points up to 65 to 83 degrees away from where it naturally bends. That is not visible from the game camera.
- At eye level the sword crosses in front of his face around 0.63 to 0.68 s. That angle is not seen from the game camera.
- Not part of this fix, and tracked elsewhere: the thrown shield's orientation, the hammer's first frame, and the caught hammer landing about 0.6 m short.

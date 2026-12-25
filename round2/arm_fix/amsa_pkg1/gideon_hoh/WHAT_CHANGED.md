# Gideon, Hand of Heaven: arm fix (round 2)

BEFORE is the game as shipped (tripo-rigs ec8a6c43). AFTER is branch `arm-fix-gideon_hoh` (28e95dd7). Nothing is merged.
All media are new in-game Godot takes, with his sword, hammer, shield and halo exactly as the game holds them. The top row is a close-up of the arm that was fixed (wider for rapture, so the whole shield stays in frame); the bottom row is the game camera (38 deg down, z8). Both sides use the same cameras. His three throws have their own files (see Throws below).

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
- His game script was also changed for his throws. Those are shown separately under Throws below; they do not affect the three moves above.

## Honest notes
- In the sword combo between about 0.83 s and 1.33 s, the smoothed swings tilt the blade by up to 15 degrees from the original.
- At the very end of the sword combo (about 2.43 to 2.57 s) the blade stays across his body instead of swinging out, because the original swing there was one of the flips.
- Around 1.53 to 1.62 s the elbow points up to 65 to 83 degrees away from where it naturally bends. That is not visible from the game camera.
- At eye level the sword crosses in front of his face around 0.63 to 0.68 s. That angle is not seen from the game camera.
- The throws have their own honest notes under Throws below.

## Throws
His hammer throw (out, back and caught), his javelin and his shield throw, each played through the game's own throw code: the clip up to the throw, then the game running frame by frame, the flight, and (for the hammer) the catch.

### Files
- `gideon_hoh_throw_before_after_60fps.mp4`: the three throws in a row, with a short hold between them:
  - hammer throw, out and back to the catch (0:00 to 0:02.8);
  - javelin (0:03.3 to 0:05.0);
  - shield throw (0:05.5 to 0:07.2).
- `gideon_hoh_throw_before_after_half_speed.mp4`: the same at half speed.
- `gideon_hoh_throw_still_windup_release.png`: the hammer throw from the game camera. Top, the wind-up at 0.87 s. BEFORE: the hammer head is over his visor. AFTER: it is beside and above his helm. Bottom, the frame drawn right after he lets go. BEFORE: two hammers, the thrown one and a smaller copy still in his hand. AFTER: only the thrown one.
- Cameras: the game's angle (38 deg down). The hammer and the spear are shot from his front-right, where the hammer used to cross his helm. The shield throw is shot from his front-left, because the shield is on his left arm.
- The top row is a close-up that holds him and the prop through the wind-up, the release and the catch. It is wider than the other close-ups so that the hammer in his hand stays in frame.
- On the frame right after the hammer leaves his hand, the BEFORE thrown hammer is partly past the close-up's right edge; the bottom row shows it whole. On the catch, the close-up cuts the edge of his shield.
- The thrown prop leaves the close-up in mid-flight by design. The hammer flies 10 m out and back, and the spear 12 m; no close-up can hold that.
- The game-camera row (z8) loses it in mid-flight too. The hammer is out of that row from just after the release until just before the catch, and the spear and the shield leave it as they fly off.

### What looked wrong
- **Hammer throw:**
  - On the wind-up, the hammer head passed in front of his helm, over the visor and hood, from about 0.80 to 0.93 s.
  - At the release there were two hammers for two frames: the one leaving, and a shrinking copy still in his hand.
  - On the catch, the hammer vanished for a frame, came back small, and then snapped to full size.
- **Javelin:**
  - At the release there were two spears for two frames: the one leaving, and a full-size one still in his hand.
  - During the draw the elbow came off its hinge, and his hand flicked on the release frame.
- **Shield throw:**
  - On the frame before the shield left, it shrank on his arm to under a third of its size.
  - Then a full-size thrown shield appeared beside a small one still on his arm.
  - At the strike, his right (hammer) arm snapped round in a single frame.

### What it does now
- **Hammer throw:**
  - The wind-up was re-made. His whole right arm lays back further round the shoulder, so the hammer passes beside and above his helm and the visor is clear on every frame.
  - The hammer stays full size until it leaves his hand, and his hand is empty while it flies.
  - He catches it at full size.
  - The release frame, the hit time (0.94 s) and the clip length are the same.
- **Javelin:**
  - One spear at a time.
  - The elbow stays on its hinge through the draw, and the release flick is gone.
  - The hit time (0.90 s) is the same.
- **Shield throw:**
  - The shield stays full size until it leaves, and there is one shield at a time.
  - The right arm's strike is spread evenly over the last sixth of a second, with the same hit time (0.68 s) and the same hammer path.
- The prop fixes are in his game script (`scripts/enemies/gideon_hoh.gd`). The arm changes are in his clips, arm bones only.

### Honest notes
- At the release his fist is up to 13 cm from where the original wind-up had it. That is the lay-back that keeps the hammer off his helm.
- From these cameras the javelin's arm change is small. The change you can see is at the release.
- These three come from the shared throw effect (`gideon_hoh_fx.gd`). It is the same on both sides and is tracked separately:
  - The thrown hammer's first frame is already down at his waist, head down.
  - On the catch, the flying hammer's last frame is about 0.6 m short of his fist, head down. On the next frame it is in his hand.
  - The thrown shield starts upright, facing the camera, and turns over as it flies off. On his arm it lies flat over the forearm.

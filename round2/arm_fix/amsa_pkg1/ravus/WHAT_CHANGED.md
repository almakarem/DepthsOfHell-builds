# Ravus: right-arm fix (round 2)

BEFORE is the game as shipped (tripo-rigs ec8a6c43). AFTER is branch `arm-fix-ravus` (7bfeec5b). Nothing is merged.
All media are in-game Godot takes with his real see-through look and correctives on. The top row is a close-up of his right arm (wider for cuts, so his hand and the sabre hilt stay in frame through the strike); the bottom row is the game camera (38 deg down, z8). Both sides use the same cameras.

## Files
- `ravus_before_after_60fps.mp4`: the gallows attack (0:00 to 0:02.6), a short hold, then the cuts attack (0:03.1 to 0:04.7).
- `ravus_before_after_half_speed.mp4`: the same at half speed.
- `ravus_still_elbow_cap.png`: the right elbow, close-up in his count move at 1.33 s, seen from behind his right shoulder. BEFORE shows the open hole as a pointed, torn flap under the elbow; AFTER the sleeve is closed.

## What looked wrong
- **Gallows and cuts:** his right elbow bent the wrong way, like a knee. In gallows this lasted the whole wind-up (42 frames).
- **Cuts:** at the strike his hand and sabre flipped over in a single frame.
- **Both sleeves:** there was an open hole at the elbow tip. You could see into the sleeve, and it read as a pale torn flap. It showed in most of his moves (walk, run, count, nooses, hit and more).
- **Elsewhere:** in 8 moves his wrist twisted past what a wrist can do. The sabre in his carry pose, and his raised left fist in gallows, crossed his face.

## What it does now
- The elbows bend the right way in every move, and the hand still ends up where it did.
- The cuts strike turns the hand smoothly over 4 frames instead of snapping.
- The elbow holes are capped with his own sleeve cloth, so nothing shows through.
- The wrist twists stay within range, and the sabre and fist stay off his face from the game camera.
- Only arm bones were changed. Clip lengths and hit timings are the same.

## Honest notes
- **The sabre in cuts is edge-on.** From about 0.63 s to 0.83 s the blade stays edge-on to the camera. Before, the flat of the blade flashed toward the camera, so the cut now reads a little thinner. This was chosen on purpose over a version that kept the flip.
- In gallows the arm now reads bent. Before, it only looked straight because the wrong-way bend pointed at the camera.
- Unchanged from the shipped game: the sabre crosses his face at eye level (not seen from the game camera), a small torn coat flap at gallows 0.6 to 0.9 s, and a thin 2 to 4 px seam at the armpit.

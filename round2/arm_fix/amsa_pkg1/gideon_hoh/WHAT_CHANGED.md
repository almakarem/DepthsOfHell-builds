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
His hammer throw (out, back and caught), his javelin and his shield throw, each played through the game's own throw code: the clip up to the throw, then the game running frame by frame, the flight, and (for the hammer) the catch. Filmed in Godot 4.7.2 on the Forward+ renderer with Direct3D 12 (D3D12). The game itself is set to the Compatibility (OpenGL) renderer; the renderer sheet below shows the two side by side. For the throws, AFTER is branch `arm-fix-gideon_hoh` at 412e04bc.

### Files
- `gideon_hoh_throw_before_after_60fps.mp4`: the three throws in a row, with a short hold between them:
  - hammer throw, out and back to the catch (0:00 to 0:02.8);
  - javelin (0:03.3 to 0:05.0);
  - shield throw, then his blend back into idle (0:05.5 to 0:07.5).
- `gideon_hoh_throw_before_after_half_speed.mp4`: the same at half speed.
- `gideon_hoh_throw_still_windup_release.png`: the hammer throw from the game camera. Top, the wind-up at 0.87 s. BEFORE: the hammer head is over his visor. AFTER: it is beside and above his helm. Bottom, the frame drawn right after he lets go. BEFORE: two hammers, the thrown one, already down at his waist, and a smaller copy still in his hand. AFTER: one hammer, drawn exactly where his hand held it; it tumbles out from the next frame.
- `gideon_hoh_throw_still_hammer_release.png`, `gideon_hoh_throw_still_hammer_catch.png`, `gideon_hoh_throw_still_javelin_release.png`, `gideon_hoh_throw_still_shield_release.png`: each hand-off from the close-up camera, the frame before it beside the frame after it, BEFORE on the left and AFTER on the right.
- `gideon_hoh_throw_strip_hammer_release_f58-60.png`, `gideon_hoh_throw_strip_hammer_catch_f118-130.png`, `gideon_hoh_throw_strip_shield_ribbon_f374-381.png`, `gideon_hoh_throw_strip_shield_end.png`: the frames main asked about in the last re-takes, from the game camera, BEFORE over AFTER, each labelled with its frame number in the 60 fps video.
- `gideon_hoh_throw_strip_hammer_release_f55-66.png`, `gideon_hoh_throw_strip_shield_release_f370-384.png`: the hammer's and the shield's release and first frames in flight, from the game camera and the close-up, BEFORE over AFTER, cropped on him.
- `gideon_hoh_throw_strip_hammer_return_f121-131.png`: the hammer's way home into his fist, from the game camera and the close-up, BEFORE over AFTER, cropped on him (the two clips differ in timing there).
- `gideon_hoh_throw_strip_hammer_catch_L066-070.png`: AFTER only, the hammer's last frames into his fist, from the game camera and from 45 degrees off his facing (fr45), cropped from the game frame and zoomed on his hammer arm.
- `gideon_hoh_throw_handoff_table.md`: each hand-off measured in the game (position and turn, the prop in his hand against the thrown one), BEFORE and AFTER.
- `gideon_hoh_throw_renderers_gl_dx12.png`: AFTER only, at each throw's brightest frame: OpenGL (the game's setting) and D3D12. Each is shown three times: the game camera, the close-up, and a 2x zoom on the brightest part.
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
  - When it left his hand, the thrown hammer's first frame was already down at his waist, head down: its head jumped about a metre.
  - On the way back it came in head down at knee height. Its last flying frame was about 0.6 m short of his fist, and on the next frame it was in his hand, turned about 130 degrees.
- **Javelin:**
  - At the release there were two spears for two frames: the one leaving, and a full-size one still in his hand.
  - During the draw the elbow came off its hinge, and his hand flicked on the release frame.
  - The thrown spear's first frame was lower and flatter than the spear in his hand, turned 127 degrees at once.
- **Shield throw:**
  - On the frame before the shield left, it shrank on his arm to under a third of its size.
  - Then a full-size thrown shield appeared beside a small one still on his arm.
  - At the strike, his right (hammer) arm snapped round in a single frame.
  - The thrown shield's first frame stood upright, facing the camera. On his arm it lies flat over the forearm.
- **Last re-take, the AFTER side (flagged in its frame check):**
  - Hammer: its first frame in flight was drawn over his visor. Part of that was the take scene, which drew the flight a frame late against his hand; in the game it was clear, but only just.
  - Hammer: on the way back it came in head first, and its head crossed his forearm on its last frames.
  - Shield throw: the broad orange ribbon flashed on his arm, not on the flying shield.
  - Shield throw: as he went back to idle at the end, the hammer grew back in his raised hand, over his face.
  - Hammer: as it left, a small hard-edged orange piece stood still between his legs at knee height for about 8 frames (f58-66).
  - Hammer (found in the full-size check before that re-take was sent): with that piece gone, a softer orange piece of its trail still stood at his right foot for 8 frames (f60-67), and on the way home one hung over his shield after the hammer was in his hand (f125-130).
  - Shield throw: only a few thin, short orange streaks trailed the flying shield. Two more hung at his left hand and thigh as it flew off, and a hard orange chip showed on the shield face by his hand (f373-382).

### What it does now
- **Hammer throw:**
  - The wind-up was re-made. His whole right arm lays back further round the shoulder, so the hammer passes beside and above his helm and the visor is clear on every frame.
  - The hammer stays full size until it leaves his hand, and his hand is empty while it flies.
  - He catches it at full size.
  - On the frame it leaves his hand, the thrown hammer is drawn exactly where his hand holds it. Then it tumbles end over end along its path, its spin building up over five frames. Its lightning crack is laid when the hammer reaches it, not ahead of it.
  - Its first seven frames in flight swing out to his right and forward, away from his face, then it is back on its path.
  - As it leaves, its trail no longer drops a small hard orange piece between his legs (f58-66), and no piece of it is left standing at his feet. On the way home none hangs over his shield or legs (f121-131). Its trail shows only where all of it is clear of him on screen.
  - At the far end its spin slows evenly to a stop over the pause and the way home, so it never hangs still in the air.
  - It comes home grip first, its head up and out to his right, and over its last twelve frames it settles into his grip. Its last flying frame is drawn exactly in his fist. The next frame differs by 7 cm and 10 degrees, which is his hand's own move.
  - The release frame, the hit time (0.94 s) and the clip length are the same.
- **Javelin:**
  - One spear at a time.
  - The elbow stays on its hinge through the draw, and the release flick is gone.
  - The thrown spear starts exactly where his hand holds it and turns point first over its flight, at most 29 degrees a frame.
  - The hit time (0.90 s) is the same.
- **Shield throw:**
  - The shield stays full size until it leaves, and there is one shield at a time.
  - The thrown shield starts flat over his forearm, exactly where it was, and turns into its spin over five frames.
  - The right arm's strike is spread evenly over the last sixth of a second, with the same hit time (0.68 s) and the same hammer path.
  - One broad orange ribbon, about as wide as the shipped one, trails the flying shield, and nothing else does. It rides the shield and starts a little way out from his hand, so nothing is left on his arm, hand or legs after the shield leaves. It fades as the shield lands.
  - Over the clip's last 0.4 s his right arm comes lower, but it is still held out sideways from his shoulder. As he goes back to idle the hammer comes back upright beside him, clear of his face, not over his head. The video now runs on through that blend.
- **All three:** on D3D12 the lightning cracks and trails are now the same orange as on the game's OpenGL. In the videos, the pale yellow lightning on the BEFORE side is how the shipped colours look on D3D12.
- The prop fixes are in his game script (`scripts/enemies/gideon_hoh.gd`), the hand-offs and the effect colours in the shared throw effect (`scripts/combat/gideon_hoh_fx.gd`). The arm changes are in his clips, arm bones only.

### Honest notes
- At the release his fist is up to 13 cm from where the original wind-up had it. That is the lay-back that keeps the hammer off his helm.
- From these cameras the javelin's arm change is small. The change you can see is at the release.
- The thrown spear's last frame, and the thrown shield's, come one frame later than before. The frame each leaves his hand is now drawn in his hand.
- While the spear turns point first, its tip moves up to 1.1 m a frame while its grip moves 0.8 m.
- On the frame before the hammer lands in his fist, its head is drawn over the elbow end of his forearm. That is one frame, a little past where the held hammer's head sits on the next frame: 0.39 against 0.34 of the forearm's length from the game camera, 0.57 against 0.38 from 45 degrees. It never covers his wrist or his hand.
- Seen from his right side, the hammer in his hand overlaps the side of his helm on the wind-up, during the catch hold and as he goes back to idle, as in the approved idle. Nothing passes in front of his face or visor from any game-angle view.
- The javelin's flat orange trail is the same on both sides. The shield's trail is now the one broad ribbon behind the flying shield; BEFORE has two thin streaks behind it and the broad flash at his arm. They are covered by the separate thread on effects that look like overlays.
- On both sides the hammer's lightning crack crosses his front shin on screen for a few frames. Its path was not changed; only its timing.
- Renderer sheet (AFTER, the brightest effect frame of each throw: OpenGL, D3D12 before the colour fix, D3D12):
  - Neither renderer shows discs or white cores, and the effects never blow out.
  - D3D12 used to draw the cracks and trails pale yellow, because their colours were read as already linear. They are now marked as colours and draw the same orange as on the game's OpenGL. OpenGL itself is unchanged.
  - OpenGL blows out his white shield face and the brightest highlights on his armour. D3D12 keeps the shield's marbling. That is the shipped game's own look and was not changed.

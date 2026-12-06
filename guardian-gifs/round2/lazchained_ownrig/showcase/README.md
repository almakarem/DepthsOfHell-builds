# Lazarus, Chained: showcase (clips B_i3, tripo-rigs-lazchained 511a224)

- **lazarus_chained_showcase_small.mp4**: about 12 MB, for a phone, 82.7 s, with sound.
  - 0-47 s, in game: Godot guardian fight, zoom 8, with sound. The floor is open and the hero is hidden from the first cut, so nothing stands in front of him. He does sweep, cross, brand, tripwire, strangle, under (and comes back up), sealbreak and cyclone. Then he takes a hit, dies, lies dead for 2.5 s and rises, ending upright at about 44.8 s.
  - 47-83 s, close shots: Blender EEVEE, the whole body with a slowly orbiting camera. It shows every ability plus emerge, hit, block, the death, 2.5 s of lying dead and the rise.
- **lazarus_chained_showcase_sheet.jpg**: contact sheet of both parts.
- The full-quality mp4 (111 MB) is on the PC: Documents/Projects/LIVE_lazchained/lazarus_chained_showcase.mp4. The tools that made it are in LIVE_lazchained/tools (take.sh, turntable.py, label.py, assemble.sh, snap.py).

## FIXED
- The rise no longer pops. The push-up from all fours to the upright kneel now takes 0.57 s (f29-63) and is eased. The torso turns at most 1.8 degrees a frame (was 4.9), and no tracked point moves more than 6.6 cm a frame (was 17.9). Details are in ../clipsB_i3/README.md.

## Accepted minor
- Under f32-40 and cyclone f12-18: the left thigh and knee still show a little in front of the skirt panels in the lower close-ups. I tried once (a shallower crouch and less knee bend) and it reduced the problem. It is mostly hidden at zoom 8.
- Emerge f13-20: the axe crosses the skirt while he is fully underground, so it is hidden (as before).
- In the take, the small skeleton mobs of the level gather near him after the rise. They stand beside him and do not cover him.

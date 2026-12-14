# Gideon k28c — READY (Oath rate holds tuned; package media re-shot)

k28c is game-side only (game branch commit ea0c46b8). There is no clip, mesh or rest change: clips are k28f (`gideon_clips.glb` md5 d8eee822) and the mesh is fix12d (808bed79), so every k28 clip gate still holds.

## Why
The k28b hold played the Oath turn whole (14 frames). To keep the third blow on time, it played the clip before the turn at about 2.05x. That made the raise after swing 2 (clip about 1.6-1.7) jump from hip to head with the blade popping upright in 1-2 frames.

The clip itself is fastest there: 26-32°/frame for the hand at 1.0x over clip 1.64-1.71.

## What changed (data/test_mobs/gideon.json, gideon.gd `held_rate`)
- `rate_hold_cap: 1.9`: the clip before a hold never plays above 1.9x. If more speed would be needed, the hold gives way a little instead, so the blow still lands on time.
- `rate_holds: [[1.635, 1.715, 1.3], [1.92, 2.15, 1.0]]`:
  - The raise itself plays at 1.3x, so the hand moves about 39°/frame (k28b about 61°, k28 about 51°).
  - The turn plays at about 1.25x up to the blow and 1.0x after it.
- The wind-up clock is untouched, so blow timing is unchanged.

## Per-segment max rate and turn frames, first Oath (in game, z8, floor 12, seed 52; frame_counts_and_rates.txt)
| Clip segment | k28 | k28b | k28c |
|---|---|---|---|
| Recover after swing 2, 1.36-1.60 | 1.70x | 2.05x | 1.90x |
| Raise, 1.635-1.715 | 1.70x (3 frames) | 2.05x (2 frames) | **1.30x (4 frames)** |
| Pre-turn, 1.72-1.92 | 1.70x | 2.05x | 1.90x |
| Turn to the blow, 1.92-2.08 | 1.70x | 1.0x | 1.25x |
| Turn tail, 2.08-2.15 | 1.40x | 1.0x | 1.0x |
| **Turn frames, clip 1.92-2.15** | 9 | 14 | **12** |
| Third blow, after the Oath starts | +1.650 s | +1.650 s | +1.650 s |

The turn-to-blow rows include one 1.40 sample on the blow frame itself; the base sets 1.4x and the hold re-applies on the next frame. The counts are the same in the facing and front-right takes, and both package takes (game camera and showcase) count 12 frames.

## Look at it
- `raise_turn_tiles_f.jpg` and `raise_turn_tiles_fr.jpg`: every frame from clip 1.50 through the cut, k28b | k28c.
- `gideon_oath_raise_turn_k28b_vs_k28c.mp4`: facing above, front-right below, in-game speed then 0.25x. Per-view clips are in `takes/`.

What I saw:
- In k28b the blade goes hip → upright overhead in one frame.
- In k28c it rises over 3-4 frames, then is held overhead with small per-frame steps.
- The turn tilts out and down over about 5 frames into the cut.
- Neither the raise nor the turn shows a 1-2 frame jump, in either view.

## Package media (re-shot on ea0c46b8, holds on; floor 12, seed 52, the refectory, z8; same take recipe as k28)
- `gideon_showcase.mp4`: TP -1.7 dBTP. I scrubbed the Oath at 60 fps: the raise and turn read as above.
- `gideon_phone.mp4`: TP -1.9 dBTP.
- `gideon_showcase_contact.jpg`: showcase_contact.py, one tile per move plus mid-fall and on-the-ground death, 4 columns, cropped, 1920 px wide. I looked at it: all tiles read cleanly.

## Tests
`tests --only=gideon`: ALL TESTS PASSED, 50 ok, 0 SCRIPT ERROR (tests.txt). The Oath check now also requires that clip 1.36-2.15 never plays above `rate_hold_cap` (top measured 1.90x), the turn is at least 10 frames headless (11 headless; 12 in the real game takes), and the blows land on the wind-up clock.

LOWs left as they are: the Consecrate chicken-wing over 4 frames and the swing-2 trail over the face.

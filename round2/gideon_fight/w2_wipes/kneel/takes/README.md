# HoH's kneel in the game: the old frozen kneel vs his own kneel (gf_wipes)

## Game commits on `gideon-fight-wipes`

- `464fe656`: his own kneel (enter, hold, rise), his arms laid down before it.
- `e33a3ba6`: the laid hammer rests on the stone (it used to float 6 cm over it).
- `d52d209c`: the k8 cape, draped over his calves.

**Tests (hold q7, d52d209c):** wipes + kneel, transition, clip events, clip import: **321 ok, 0 FAIL, 0 script errors, ALL TESTS PASSED**.

- The laid hammer: 1.13 m out to his right, 0.31 m tall, its lowest 0.01 m.

## The takes

- **Setting:** field arena, phase 2, floor 12, seed 52. The game's lighting, HUD and sound.
- **Steps** (the wipes take script): `wait=1.5; kneel=6; quit=0.2`.
- **Before:** the 70c6dcda glb, which has no kneel clips. The kneel step falls back to the old story kneel: his death clip held, his halo dropped.
- **After:** d52d209c. In order:
  - he turns 3/4 to the camera (f111);
  - he lays his arms down: the shield in the stone at his left, the hammer flat on the stone at his right;
  - he goes down on both knees (from f140, 0.9 s);
  - he holds, breathing;
  - he rises with his arms (from f400, 1.0 s); the hammer and shield fly back into his hands.
- **Game camera** (`k_*_g`): the game's take zoom (8), focus weight 0.3.
- **Close** (`k_*_c2`): zoom 4, focus weight 0.85, centred on him. The earlier close takes followed the hero and cut him off.

## Files

- `kneel_ba_game.mp4`: before (left) | after (right) at the game camera, 60 fps, from 1.5 s to the end, cropped round him.
- `kneel_ba_close.mp4`: the same, close.
- `kneel_ba_game.png`, `kneel_ba_close.png`: before (top) / after (bottom) at 2.00, 2.50, 2.92, 3.50, 5.50, 7.00 and 7.58 s.
  - 2.00 s: standing.
  - 2.50 s: arms laid, his enter.
  - 2.92 s: mid-enter.
  - 3.50-7.00 s: knelt.
  - 7.58 s: risen.
- `kneel_enter_close.png`: his enter, close, f150-f198 (see "Seen in the takes").
- `after_rise_trail.png`: f452-f472 at the game camera, after the rise (see "Seen in the takes").

## Seen in the takes

- **The laid hammer** lies flat on the stone at his right, resting on it, with its gold crawl of arcs, through the whole hold.
- **The cape (k8):**
  - While knelt it hangs down his back and lies over his calves and boots behind him.
  - At the game camera it reads as cloth over his legs.
- **During the enter** (f165-f180, about 0.25 s), as he bows forward over his folding legs, the cape rides up on his back and over his legs. In the close take it shows as a flared sheet, underside up, then settles on his legs by f184.
  - This lift is the solve's own need, not the smoothing's. To stay clear of his bowed back and legs, the upper link goes 49 deg back at enter f28 and the lower links 50-73 deg. The rate limit and smoothing add at most about 8 deg around those frames.
- **After the rise** (f460-f476, about 0.25 s), the hammer, back in his fist, shows wrapped in a thick orange flame shape.
  - It looks like the wake of the hammer's flight home from the stone (Weapon.recall), the same orange ribbon the thrown hammer trails. It lies along the last stretch into his hand and fades over the hammer.
  - It is not in the kneel clips. It is from take_arms / recall, in the committed kneel (464fe656). Not changed in this round.

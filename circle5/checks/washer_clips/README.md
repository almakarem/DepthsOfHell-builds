# The Washer (Circle 5, G5-1): her own clips, gate B, numeric part

**Latest: round 8, see `r8/README.md` (2026-12-28). This page is the round-4 numeric pack.**

- Game branch: `c5-rig-washer`, round 4 commit `d1e753d1`.
- Clips file: `assets/characters/guardians/washer/washer_clips.glb` (round 4, md5 `1082be34`).
- The shroud is keyed per clip (`held_washer_<clip>`) in `washer_shroud.glb`.
- Clip source: `tools/character_fit/gmoves_c5_washer_clips.txt`. It is turned into `gmoves_c5_washer.py` by `gen_gmoves_c5_washer.py`, which starts from Madame Usury's `usury_own` pipeline in `gmoves_c1.py`.

This pack has only the numbers. AMSA asked for no rendering while he is at the PC, so the frames and the Godot shots are not here. They wait for the render window, as rows A3 (pages and close-ups) and A3b (Godot gate-B shots) in `handoff/c5_render_queue.md`. The independent reviewer runs after those frames exist.

## Clips (60 fps)

| clip | length | notes |
|---|---|---|
| idle | 4.0 s loop | the beater hangs in her right fist, the wet shroud in her left |
| walk | 1.2 s loop | short steps; `ground.walk` 0.66 model units/s at rate 1 (GSPEED3: 0.682 l, 0.633 r) |
| hit | 1.0 s | |
| lash | 1.9 s | the shroud whipped out from her left fist |
| slam | 2.4 s | both fists on the beater; the paddle is heaved up beside her head and driven at the floor; hit at 0.42 |
| throw | 2.1 s | |
| boil | 2.4 s | she stirs, then the burst |
| wrap | 3.0 s | |
| death | 2.6 s | she staggers, her knees give, she drops the beater and falls on her side |

There is no run clip. Every step is short.

## Caps

The caps come from the rig's `joint_caps` and are checked on every frame:
- forearm_roll 80;
- wrist 35. The clips aim for 33, and the floor pass turns back any frame that goes over;
- shoulder_back 27 when eased.

The skirt rule says no clip goes past hip_forward 25. To hold it:
- stances are eased to 22;
- the stance lock, its steps and the floor pass use 24;
- the death has its own thigh clamp at 24.

## Round 4 gate table (every frame)

| clip | frames | caps passed | hip_forward > 25 | beater faces through her | nearest head / body (m) | prop lowest over floor (m) | foot slide l / r (cm) |
|---|---|---|---|---|---|---|---|
| boil | 145 | none | none | skirt 46 @f26 | beater 0.35, shroud 0.24 / 0.005, 0.001 | beater 0.064, shroud 0.190 | 0.0 / 0.0 |
| death | 157 | none | 3 fr (25.6-26.2, f68-70) | none | beater 0.55, shroud 0.33 / 0.040, 0.000 | beater 0.004, shroud 0.164 | 0.7 / 8.2 |
| hit | 61 | none | none | none | 0.56, 0.21 / 0.025, 0.001 | 0.999, 0.185 | 0.0 / 0.0 |
| idle | 240 | none | none | skirt 52 @f109 | 0.35, 0.14 / 0.010, 0.001 | 1.025, 0.260 | 0.0 / 0.0 |
| lash | 115 | none | none | none | 0.56, 0.17 / 0.040, 0.001 | 1.042, see note | 0.0 / 0.0 |
| slam | 145 | none | none | left hand 362 @f85, skirt 89 @f112 | 0.12, 0.45 / 0.001, 0.000 | 0.530, 0.028 | 0.0 / 0.0 |
| throw | 127 | none | none | none | 0.56, 0.00 / 0.011, 0.001 | 0.995, see note | 0.0 / 0.0 |
| walk | 72 | none | none | none | 0.55 / 0.047, 0.001 | 1.014, 0.327 | 0.6 / 3.3 |
| wrap | 181 | none | none | none | 0.15, 0.27 / 0.069, 0.001 | 1.043, 0.199 | 0.0 / 0.0 |

Note on the shroud floor numbers: the gate table measures the unswung shroud prop. The shroud as keyed in the game never goes under the floor. Its lowest point over the floor in each clip (from `swing.json`) is ≥ 0, for example throw 0.009 and slam 0.09.

Other numbers:
- **Feet:** no body lifts; both ankles grounded in every clip (feetz).
- **Stances:** worst hip_forward 21.96 after easing. Hands moved for shoulder_back: worst 26.4.
- **Two-hand grip on the beater:** worst miss 4.8 cm, at one slam key.
- **Curves** (largest per-frame step):
  - boil: wrist.r 24.6°/frame at f21. In round 3 this was a 346.8° spin; it is gone.
  - lash: lowerarm.l 25.9°, the whip.
  - throw: hand.l 22.8°, the release.
  - death: foot.l 17.3° at f61. This one is new.
  - every other clip: 13.9° or less.
- **Loop seams:** idle 0.5°, walk 2.7° (foot.r), hips seam 0.4 cm.
- **Idle shroud:** the keys meet at the loop (0.1°). The cloth's own 38 cm drift is eased over the last 0.5 s, so the shroud no longer pops at the loop (round 3 popped 19 cm).

## What round 4 fixed (against round 3)

- **Right forearm roll in slam and boil:** round 3 reached 104 and 178; round 4 stays inside 80. The arm search now scores roll and wrist, and roll_to has a penalty for leaving the caps.
- **Wrists:** round 3 had wrist 42 at slam f110 and wrist 40 at idle f20. The floor pass now turns any wrist back inside 35.
- **Steps:** round 3's steps lifted the stepping thigh to 26-34 in hit, lash, throw, wrap and death. The stance lock and steps now use the hip cap of 24.
- **Slam heave:** in round 3 the paddle hid her face from the game camera through f27-50. It is now heaved beside her head, about 10 cm off her head's line.
- **Boil start:** in round 3 the beater crossed the skirt at f5 (106 faces) as she began to stir. She now holds it out at her right side first.
- **Idle shroud loop:** fixed as described under "Other numbers".

## Open in round 4 (fixed in the round 5 text, queued)

1. **Slam, f39-44 and f83-85:** the beater's haft goes through her left fingers, 230-362 faces. This happens between two-hand keys whose knuckle turns differ: the fist's bones blend about the wrist, not about the haft. Round 5 keeps the knuckle turn near the last grip's and adds a grip key mid-heave (0.295) and mid-bounce (0.575).
2. **Slam recovery, f99-116:** the paddle sweeps back through her skirt, up to 89 faces. In round 5 she straightens with the beater held out at her right side (0.68-0.76) before she carries it.
3. **Death:**
   - the right foot shuffles 8.2 cm on the floor through f44-62, and the left foot pops at f61;
   - her right thigh is at 25.6-26.2 in f68-70.

   The 24° cap in the death's own stance lock (round 4) shortened and lowered her stagger steps. In round 5:
   - the death's stance lock goes back to the rig's 40, which round 3 used without a slide;
   - a thigh clamp at 24 starts at 0.42 of the clip;
   - in the recoil, the clamp turns back only the leg whose foot is up in its step.
4. **Small skirt touches, not touched in round 5:** boil f26 (46 faces) and idle f109-110 (52 faces). The paddle grazes the skirt hem.

Not yet checked, because they need frames:
- the back-left skirt hem at yaw 135/225 from the game camera;
- the pale square on the right wrist;
- the death skirt while she is lying (round 3's sheets showed a stiff box at yaw 90; to check against the Godot springs);
- the full-size close-ups and the independent review.

## Files here

- `r4/sumnum.md`: the gate table.
- `r4/wagate.json`: every-frame caps, hip_forward, head and body distances, floor.
- `r4/slide.json`, `r4/swing.json`, `r4/stow.json`, `r4/ground.json`.
- `r4/logs/`: clips (search, grip, stance and floor-pass logs), curves, seam, slide, gspeed, swing, wagate, prop and ksmooth.

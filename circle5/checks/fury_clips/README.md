# fury_clips: the Fury's (G5-5) clips, bake k6, gate B

Branch `c5-rig-fury` @ 0617cb23 (pushed): `assets/characters/guardians/fury/fury_clips.glb` (ten `fury_<name>` clips, 60 fps, import fps 60, optimizer off) and `assets/models/guardian_weapons/fifth/fury_whip_held.glb` (Megaera's whip, its thong keyed as `held_fury_<clip>` for PropClipSync). Builder: `tools/character_fit/gmoves_c5_fury.py`. Worker c5fury3 (after c5fury2).

## Verdict by numbers: JUDGE PASS k6 (0 fails, 8 notes), `gates/judge.txt`
- Bake: FURY FAILED [] (every arm key inside its caps), walk 0.835 m/s rig = 0.781 game.
- Gate B (`gates/gateb.json`): caps, elbow rule, fast turns, steps, floor, props off her head, feet on plants, loop seams: all inside the limits.
- Prop gates (torch, sickle, whip handle): no crossing. Notes only: in the death, lying, each prop touches her own forearm (2-7 faces).
- Spike notes (25-45 deg/frame, under the 45 fail): leap's left forearm and hand at f60; swing's right arm at f39 (the blow).

## The whip thong (what changed since k5)
k5 failed: thong links through her body (avenge 15, death 46, lash 12, swing 16 frames) and floor snaps (leap 2, throw 3).
`whip_swing.py` (scratch `E:\doh_work\c5\c5fury\py`) now:
- keeps every link outside capsules fitted to her body and skirt (392 capsules on 91 bones, posed per frame), as a segment, with the lengths kept;
- lets a link that lies on the floor go slack, and moves a lying end no more than 0.8 cm a frame. A taut link may stretch up to 2 cm before it drags the end at once. The cause of the snaps was a steep 16 cm link that was laid flat in one frame.

| clip | links through her | through feet | nearest point to her (cm) | floor snaps | lowest (cm) | swing max (deg) |
|---|---|---|---|---|---|---|
| avenge | 0 | 0 | 2.6 | 0 | 1.2 | 111.7 |
| call | 0 | 0 | 5.3 | 0 | 1.2 | 19.2 |
| death | 0 | 0 | 2.1 | 0 | 1.2 | 102.4 |
| idle | 0 | 0 | 4.3 | 0 | 1.2 | 7.4 |
| lash | 0 | 0 | 2.5 | 0 | 1.2 | 54.5 |
| leap | 0 | 0 | 4.1 | 0 | 1.2 | 176.5 |
| roar | 0 | 0 | 4.1 | 0 | 1.2 | 32.5 |
| swing | 0 | 0 | 2.0 | 0 | 1.2 | 114.4 |
| throw | 0 | 0 | 4.1 | 0 | 1.2 | 156.9 |
| walk | 0 | 0 | 5.4 | 0 | 1.2 | 3.9 |

## What is in this pack
- `pages/<prop>/`: gate B pages (Blender Workbench, every 3rd frame of the attacks and the death; every 4th or 8th of the calm clips). Per frame: the game camera at zoom 12 and 8, then the upper and lower body from the front, the game camera, her right side and the back. Each sister holds her own prop: torch (Alecto) in every clip except lash and leap; whip handle (Megaera) in lash; sickle (Tisiphone) in swing, leap and avenge.
- `fist/<prop>/`: her right fist on each real prop on attack frames, in 700 px tiles (side, game camera, front).
- `look/`: the full-size crops I judged from. `fist_<prop>_<clip>_f<n>_side.jpg` shows the fist from the side on each prop. `<clip>_*.jpg` are page rows at 1:1.
- `take/`: tiles from ONE in-game take (Godot 4.7.2, Forward+, D3D12, springs live, Enemy.create as the game builds her). The take covers the game camera (turn 0, zoom 8) and q / side / back (turn 45 / 90 / 180, zoom 5), for every sister's prop. Alecto's torch is lit the way c5g-gub's `fury.gd` `light_torch()` lights it.
- `gates/`: judge, gate B, prop gates, whip numbers (`whip_slide12.json` = the first k6 whip, 1 snap at 1.54 cm).

## What I looked at, at full size
- **The fist round each haft**, side view on a real attack frame (`look/fist_*_side.jpg`):
  - torch swing f20/f40: the fingers curl round the grip;
  - whip lash f40: closed on the handle above the guard;
  - sickle swing f40: closed on the haft.
- **Extreme frames of every clip**:
  - swing 21/39/42/72/75/96;
  - throw 21/42/45;
  - avenge 21/42/72;
  - lash 21/39/69;
  - leap 63 (deepest knee)/84/120;
  - roar 24/48;
  - call 24/48/96;
  - walk 20/56.
- **The death** from f36 to f156 (f0-30 on the pages).
- **No faults found** in any of these: no stretched or torn skin, no props through her, the feet planted, the death lying flat.
- **In the take:**
  - The torch burns with the game's flame in every frame, upright, and goes with the torch through the swing.
  - The lash's thong flies out and lies along the floor before her (side view f4065-4093).
  - At the game camera the thong hangs and coils at her right hip.

## Gate B list (the coordinator's items)
1. **Skirt front tail**: the frames where `kilt_f_lo` turns 30 or more are avenge 38, 40-41, 69, 71-74; death 90-99; lash 38, 40, 68, 70, 74; swing 40, 42, 70, 72-75; throw 42-43, 80, 82-84. At lo_side it shows as a thin spike ahead of the knee (swing f72/75, leap f63). At the game camera it reads as a rag flap. Known; not fixed.
2. **Knee-100 back skirt**: no clip reaches it. The deepest knee is 61 (leap f62, both legs), and at lo_back on f63 the back skirt is whole.
3. **sr_2 swell**: this snake head swells when the hair spring swings to 30. The Blender pages have the springs at rest, so it cannot show there. At the game camera in the take it is under her chin and I could not see it. It is not checked close-up in game.

## Open faults / notes for the game side (c5gub)
- The in-game thong is HeroSprings' default kind over the held keys: no collision, no owner spheres. The take shows no clear pass through her at the game camera, but nothing in game stops one. A "whip" kind is c5gub's task. `hero_springs.gd` is unchanged.
- The probe lights the torch but never douses it. In the game, `fury.gd`'s `torch_out()` douses it on the fall.
- Hair collision (snake locks into her chest at a 30 deg swing): game side, see MERGE_NOTES_fury.md.
- The death's prop-to-own-forearm touches: notes only.

# Ragnar the Berserker (Circle 5 guardian G5-2): gate B of his ten clips

Branch `c5-rig-ragnar`, commit `WIP, pending bake c5`. Clips file `assets/characters/guardians/ragnar/ragnar_clips.glb`, md5 `pending bake c5`
(bake c5). Rig b11t (gate A, commit 1d6f677a). Axes are the c5-props v3/t6 `ragnar_axe_l` (e50f290c) and `ragnar_axe_r` (b4c03079).

**Status: WIP (2026-12-25 19:30Z).** Everything below was checked on bakes c3 and c4. The last fix (the pelt lifting
off his back in the leap crouch and the death fall, seen in game from behind) is coded in
`gmoves_c5_ragnar.py` (`cape_follow`) and goes into bake c5, which is queued for Blender. Its numeric gates run with the
bake. Its pictures wait for the render window ("no rendering" while AMSA is at the PC, 19:21Z): Blender pages from
behind and in-game takes of the leap and death. The resume command is in `handoff/c5_status.md`. Until then, the leap and
death pictures in this pack show c3 (the pelt fix is not in them).

Pictures decide; the numbers only point at frames to look at. Every clip was stepped through all its frames by the
gates below. Every extreme frame was rendered as a full-size close-up from front, back and the game camera, and every
clip was played in the running game at the game camera from the front, the three-quarter, the side and (c3) from behind.

## Renderers

| Folder | What | Renderer |
|---|---|---|
| `closeups_sh/`, `closeups_hand/`, `closeups_lo/`, `closeups_elb/` | close-ups at the extreme frames of each clip: shoulders and armpits (`sh_`), both hands on the hafts (`hl_`/`hr_`), hips and knees (`lo_`), elbows (`el_`/`er_`); views front, back, side, game | Blender 5.3.1 Workbench, textured, double-sided as in game, 60 fps frames. `sh_game`/`z12`/`z8` = the game camera's angle, zoomed |
| `grids/` | every 3rd frame of each clip at 45 deg either side of the front (`c45`, `c-45`); death also at `c90`; `roar_every_frame_*` = every frame | Blender Workbench, textured |
| `extras/` | twinwhirl wind-up f28-36 in five views; death f78-99 every frame plus the lying hold | Blender Workbench |
| `before_after/` | the roar rise c3 vs final; the leap smash c3 (kept) vs c4 (rejected); the leap crouch and the death fall from behind, c3 (bare back) | Blender Workbench; the `*_back_c3_*` files are in-game frames (Forward+ D3D12) |
| `back/` (after the render window) | the final leap and death from behind (`c180`) and from behind at 45 deg (`c135`): every 3rd frame; `back2_*`: the leap f56-126 and the death f50-155 every 2nd-3rd frame in `c180`, `c135` and `sh_back` | Blender Workbench, textured (no spring simulation: the keyed pose) |
| `ingame/` | `v3_<front,q,side>_ragnar_<clip>_sheet.jpg`: every 6th frame as 1:1 crops; `_mid.jpg` one full frame; `v4r_*_ragnar_roar_*` = the final roar | Godot 4.7.2, **Forward+ on D3D12**, 1280x720 (the game's viewport), the game camera (ortho, 38 deg down), Ragnar built by `Enemy.create` exactly as in the game and turned 0 / 45 / 90 deg; scene `res://tools/probe/clip_take.tscn` |
| `ingame/v3b_back_*`, `ingame/v3b_bq_*` | the clips that did not change after c3 (idle, walk, run, hit, twinwhirl, headbutt, throw), turned 180 deg (from behind) and 135 deg | same as above (Forward+ D3D12, game camera) |
| `ingame/v5_<back,bq,front,q,side>_*` (after the render window) | the final file: the leap and the death at 0 / 45 / 90 / 135 / 180 deg, the roar from behind | same as above (Forward+ D3D12, game camera) |

The pale lining inside the cape that shows at the sides of some Workbench close-ups is a Workbench lighting effect.
In game (Forward+) the cape reads dark in every frame (see `ingame/`).

## Clips

All baked by `tools/character_fit/gmoves_c5_ragnar.py` at 60 fps (keys smoothed), body height 1.621 rig units.

| Clip | Length | Loop | What it does |
|---|---|---|---|
| idle | 3.2 s | yes | ready stance, both axes carried at the belly, hafts up and out |
| walk | 1.3 s | yes | heavy walk, 0.724 m/s ground speed |
| run | 0.8 s | yes | 2.411 m/s ground speed |
| hit | 0.55 s | no | stagger back, fists kept forward |
| roar | 2.2 s | no | gathers low, rises, roars with both axes up (peak 0.8 s) |
| twinwhirl | 2.4 s | no | coil, then a full spin with both axes out (peak 1.008 s) |
| leap | 2.6 s | no | crouch, leap, both blades slammed down at his boots (peak 1.092 s) |
| headbutt | 2.2 s | no | arms flung back, head driven forward (peak 0.924 s) |
| throw | 2.6 s | no | cocks the right axe over the shoulder and throws forward; the axe stays in the hand, the game spawns the projectile (peak 1.092 s) |
| death | 2.6 s | no | falls forward, lies prone, the axes flat beside the hands |

Joint caps (degrees, checked on every frame): shoulder raise 140, shoulder back 30, elbow 125, forearm roll 80,
wrist 35, hip forward 45, hip back 25, hip out 30, knee 100, arm across 30, arm in 30, head turn 30.

## Gate numbers (final file)

`gateb.py` runs on every frame: caps, wrist, the lowest point of the body and the axes, head clearance from the axes, how
much of the face an axe covers at the game views, turn per frame (spikes) and feet. `prop_gate.py` measures the
distance from each axe to every part of the body and checks the floor underneath.

| Clip | Caps over | Wrist max | Lowest axe (m) | Face covered | Worst turn per frame | Feet |
|---|---|---|---|---|---|---|
| idle | none | 3.4 | 1.38 | 0 | 0.2 | no stance slide |
| walk | none | 3.5 | 1.36 | 0 | 1.0 | gate drift 0.67 cm at 0.724 m/s (see Feet) |
| run | none | 4.6 | 1.36 | up to 1.3% | 3.1 | gate drift 1.06 cm at 2.417 m/s (see Feet) |
| hit | none | 5.0 | 1.42 | 0 | 10.1 head f4 (the recoil) | no stance slide |
| roar | none | 6.4 | 1.07 | 0 | 5.1 (no spikes; c3 had 11.6 at f35) | no stance slide |
| twinwhirl | shoulder_back.r 31.4 at f41 (1 frame) | 21.4 | 0.91 | up to 2.7% | 22.7 hand.r f58 (the whole body turns in the spin) | 0 cm drift |
| leap | none | 13.1 | 0.088 | up to 5.2% at f61 | 41.8 hand.l f64 (the strike) | no stance slide |
| headbutt | none | 9.0 | 0.89 | 0 | 10.0 head f52 (the butt) | 0 cm drift |
| throw | none (was shoulder_back 35-39 before c3) | 15.0 | 0.71 | 11.8% at f63 (game view, left) | 19.6 upperarm.l f63 (the release) | 0 cm drift |
| death | none | 12.5 | 0.171 | 0 | 21.4 upperleg.l f43 (the knee buckles) | lowest body point -6 mm = the wrist chain link |

Props (c3, which is byte-equal to the final file for every clip but the roar; roar: the roar's prop gate on the final file runs with bake c5 (pending)):
- No axe passes through the head or the torso in any frame of any clip.
- Closest calls: death axe_l to the kilt 0.7 cm (f42); leap axes to the kilt 1.8 cm (f78) and 2.3 cm (f92); leap
  axe_r to its own forearm 7.6 cm; twinwhirl axe_l to the head 12.1 cm (f33); left forearm to the hair 6.1 cm.
- Floor: in the death hold, a spring chain link at the right wrist lies 8 mm into the floor (f106-147).

Feet: the per-frame FK of both feet is locked at ground speed through the core of every stance (walk -0.72 m/s,
run -2.41 m/s). The larger "slide" numbers that feet_np gives (run 9.7 cm, walk 3.7 cm on the right foot) come from
counting the touchdown and toe-off frames as contact. The right foot's stance sits about 1.5 cm higher, and each
touchdown skims about 1 cm over 3-4 frames.

## History of the bakes

- c1 and c2, by c5ragnar2:
  - c1: first bake of all ten clips.
  - c2: ready carry re-laid (forearm level, hafts up, out and back, so the near axe no longer vanishes end-on at the
    game camera); axe lean taken along the forearm; smash crouch searched until the arms reach; throw cocked with
    the elbow out; fists kept forward in the hit, death recoil and whirl coil; roar gather and leap crouch with the
    fists out past the kilt; lying body cleared 1.3 cm.
- c3, by c5ragnar3:
  - Run stride 0.50, duty 0.42, and `keep_feet()` on walk and run: the feet stay planted through each stance.
  - Throw cock turned so shoulder_back stays inside 30 (it was 35-39); throw and whirl coil fists forward.
  - The c3 smash edits changed nothing visible.
- c4, by c5ragnar3:
  - Smash with the fists driven down ahead and no floor drag: the hafts came out pointing forward like spears, and one
    axe stayed up at 0.9 m. It read as a thrust, not a slam. **Rejected**, and the c3 smash is kept: both blades are
    brought down at his boots. See `before_after/leap_smash_*`.
  - Roar retimed: gather 0.2 / 0.44 s, half-rise at 0.64 s, peak still at 0.8 s. The body rose in about 4 frames
    (f33-36) in c3; now it rises evenly. **Kept.** See `before_after/roar_rise_*` and `grids/roar_every_frame_*`.
- c5 (final), by c5ragnar3: the c4 code with the c3 smash, plus `cape_follow()`. The pelt's back hangs on the cape
  springs from the chest. Bowed 50 deg in the leap smash and pitching forward in the death, the chest swung them up
  off his back. In the leap smash and rise, and in the death buckle, tip and fall, each spring link is now aimed where
  the skin under it carries its rest point: link 1 chest .6 / spine .4, link 2 hips .9 / spine .1, link 3 hips. This
  follows the skin weights of his back by height. The game's springs sway from this keyed pose. `animeq.py` (each
  animation's sampler bytes) shows (pending: bake c5 is queued; expected: the leap and the death differ from c3 only in the `spring_cape_*` tracks, the roar equals c4, every other clip equals c3 and c4), so every page and gate made on c3 and c4 holds for this file byte for byte.

## What I looked at myself (full size, close up)

- Close-ups: sh pages of every clip with an overhead or swung arm (leap, twinwhirl, throw, roar, headbutt); the hand
  and elbow pages of the throw; the lo pages of the leap.
- Grids: the leap and throw at c45, and the death at c90.
- Smash: c3 vs c4 enlarged.
- Roar: every frame f30-45 of the rise, and the close-ups f29-124.
- Twinwhirl wind-up f28-36 in five views: the right blade stays outside the deltoid.
- Death: f88-103 every frame, and the hold.
- In game:
  - the front take of every clip;
  - the death from the front, three-quarter and side, wide;
  - the twinwhirl (front), the walk and run (three-quarter), the leap and throw (side);
  - the headbutt wind-back at 2x.

What I saw:
- Shoulders, armpits and elbows are clean in every overhead frame, and the grips are closed on the hafts.
- The roar rise is even.
- The death falls with weight and lies prone with the axes beside his hands; the cape stays dark in game.

## Independent review

One Opus reviewer, given the frames only and none of my conclusions. Its flags, and what I found when I checked each one at full size:

- **Death hold, a pale blotch growing on the cape (Workbench c45):** a Workbench highlight. In game the cape stays dark
  through the hold (`ingame/death_hold_wide_*`, `ingame/death_fall_hold_front_1to1.jpg`).
- **Death f81-93, arm and axe hanging under the body, then folding at f96:** this is mid-fall; the hips are still coming
  down, and the axe is never under the floor (lowest 0.171 m). The fold on landing turns at most 9.9 deg a frame.
  Kept.
- **Roar f33-36, the body snaps up:** real. Fixed in c4, which the final file keeps.
- **B items (close-up only):**
  - the pale cape lining (Workbench);
  - a pale patch under the bracer rim;
  - a pale kilt sliver;
  - twinwhirl f28-36, the wind-up blade near the right deltoid (`extras/twinwhirl_*`: it stays outside in every view);
  - twinwhirl f44/f65, the left axe head lying across the left bracer;
  - headbutt, the blades in front of the elbows and thigh;
  - throw f78-97, the cross-body blade at the right inner elbow;
  - death f80/89, chain pieces at the crop edge.
- **Motion notes:** the headbutt holds its impact pose about 0.75 s; the run's arms are stiff.

Second pass, given the in-game sheets, the new roar, the leap and the extras. Its A flags, and what I found:

- **Pale cape lining beside the waist in game (front sheets):** not in game. At 4x the in-game front idle and roar show
  the floor's checker between the arm and the torso; the cape's inside is dark. In the final roar's in-game take
  (`ingame/v4r_*`) the arms are out wide and the cape under them is dark in every frame (`ingame/roar_final_hold_x2_front_q.jpg`).
- **Death: the axe "snaps flat" f95 to f96:** not a snap. Frame by frame (`extras/death_axe_turn_f92-99_every_frame_x2.jpg`,
  and in game `ingame/death_axe_turn_q_f108-119_every_frame.jpg`), the axe turns over in about 5-6 frames as the arm
  lands, at most 9.9 deg a frame. It looked like a snap only in a page of every 6th frame. Kept.
- **Throw: the axe never leaves the hand:** this is by design. The move is the Soul Throw: the beard of the left axe scoops a
  soul and throws it. The soul is VFX, so the axe stays in his fist.
- **Leap crouch: the pelt's back rides up to the shoulder blades (Workbench `sh_back` f65-85):** **confirmed in game from behind** (c3 back take, turned 180 deg,
  `before_after/leap_back_c3_*`): in the crouch (take f85-110) a band of bare lower back shows between the pelt and the
  belt. The same back take showed it worse in the death: as he pitches forward (take f96-114) the pelt bunches at the
  shoulders and his back is bare to the belt (`before_after/death_back_c3_*`). Lying, he is covered again. Hit, run,
  throw, twinwhirl, headbutt and roar from behind are covered (`ingame/v3b_back_*`). Fixed in bake c5 (`cape_follow`,
  see History). Its pictures wait for the render window.
- **B (close-up only):**
  - the pale kilt flap and wrist band (both known);
  - the roar's low axe grazing the outer thigh at f29;
  - a shading seam down the spine in the leap crouch;
  - the bracer chain at the floor in the death hold (as above).
- **Checks it asked for:**
  - The leap slam f62-67 frame by frame: in game, every frame (`ingame/leap_slam_*_f76-91_every_frame.jpg`), the strike comes down over 3-4 frames (take f82-85) with a clear in-between in each: fast, as a slam should be, but not a pop.
  - Foot slide in game: the takes play in place, so it can only be judged from the FK numbers above. The game plays the walk and run at the rate the
    new `ground` entry gives.

## Open faults (known, not fixed)

- Death hold: one wrist spring-chain link lies 8 mm into the floor (f106-147). It is not visible at the game camera.
- Death f42: axe_l passes within 0.7 cm of the kilt.
- Twinwhirl f41: shoulder_back.r is 31.4 deg against a cap of 30, for one frame.
- Walk and run touchdowns skim about 1 cm over 3-4 frames; the right foot's stance sits about 1.5 cm higher.
- Idle from straight in front: the blades are edge-on to the camera, so the axes read as short dark hafts. From the
  three-quarter and side they read as axes.
- Throw f63: the left axe covers about 12% of the face at the game view for a few frames.
- Run: the arms swing little (stiff).
- Headbutt: the impact pose holds about 0.75 s.
- The B items listed above.
- Pending the render window: the pictures of the c5 pelt fix (leap crouch and death fall from behind, Blender and in game).

## Merge notes

- `ragnar_clips.glb.import` needs `animation/fps=60` and `"optimizer/enabled": false`. With Godot's default import
  (fps 30, optimizer on) his idle came out with the arms hanging straight and the axes hard to see. The `.import` is
  not committed (Godot rewrites it); set both on the merge.
- `data/mob_models.json`: `ragnar.tripo.ground = {"walk": 0.724, "run": 2.411}`. `Enemy._loop_move` uses it to pick the
  walk or the run and the rate that keeps the feet from sliding.
- The axes in `assets/models/guardian_weapons/fifth/` belong to c5-props and are untracked here on purpose.
- `tools/probe/ragnar_pose_probe.*`: a headless probe that prints the drawn pose of his bones in game (used to find the
  import problem above).

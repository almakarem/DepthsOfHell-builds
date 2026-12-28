# Ragnar the Berserker (Circle 5 guardian G5-2): gate B of his ten clips

Branch `c5-rig-ragnar`, commit `e2882095`. Clips file `assets/characters/guardians/ragnar/ragnar_clips.glb`, md5 `444958e5e4c7fa5e2b81646b9864ff93`
(bake c6), with its `ragnar_clips.glb.import` (animation/fps=60, optimizer off) committed beside it. Rig b11t (gate A, commit 1d6f677a,
`ragnar_tripo.glb` md5 `4112729a73555a7b4a0366bed31f01cd`). Axes are the c5-props v3/t6 `ragnar_axe_l` (e50f290c) and `ragnar_axe_r` (b4c03079).

**Status (2026-12-28): rig c7 (pelt re-weight) is pushed as WIP on `c5-rig-ragnar-c7` (34b16843) and closes the leap strip; see "Round c7". It waits for the coordinator. Before that (2026-12-26 05:26Z): bake c6 is pushed (e2882095) with its gates and pictures. One fault is open; round c7 is under way for it.**
- c6 = c5, plus the pelt's cape springs keyed (c5 had dropped their keys), plus the left wrist chain's first keys eased in
  (at f0 of the one-shots it jumped 30-35 deg in one frame: `before_after/chain_pop_*`).
- **Open:** from straight behind, in the leap's smash and rise (f66-108), a strip of his lower back shows between the
  pelt's hem and the belt (`c6/leap_back_c6_f66-108_x1.5.jpg`). The hem rides up about 23 cm (c3/c4: 42 cm). From
  behind at 45 deg (`c135`) it is mostly hidden. Cause and the c7 fix: see Open faults.
- In-game takes of c6 (`ingame/v6_*`) are queued for Godot.

Pictures decide; the numbers only point at frames to look at. Every clip was stepped through all its frames by the
gates below. Every extreme frame was rendered as a full-size close-up from front, back and the game camera, and every
clip was played in the running game at the game camera from the front, the three-quarter, the side and (c3) from behind.

## Round c7 (2026-12-28, c5ragnar5): the pelt re-weighted, the lower-back strip closed

**Verdict: c7 closes the strip from straight behind in the leap's smash and rise. I found no new fault.**

- What changed: the rig only, and only the weights. `tools/character_fit/pelt_torso_c5_ragnar.py` (v2: alpha 0.8,
  ramp 0.43-0.55 m, at the sides 0.31-0.43 m) runs after `rig_c5_ragnar.final()`'s export (switch
  `RAGNAR_PELTTORSO=off`). Each pelt vertex below the hump takes part of its weight from the torso's back bands
  (hips/spine/chest), so it stretches with his back in the bow. glbdiff: only the pelt's JOINTS/WEIGHTS values changed.
- Files: rig `ragnar_tripo.glb` md5 `42c396478b6ba1cd4ae0ce487c8c7734` (c6 rig `4112729a73555a7b4a0366bed31f01cd`).
  Clips unchanged: `ragnar_clips.glb` md5 `444958e5e4c7fa5e2b81646b9864ff93` (bake c6), so `ragnar_clips.glb.import` is unchanged.
- Numbers: in the smash the hem rides +5.3 cm (c6 +23, c5 +42). 0 vertices go into the back.
  - Gate A, c6 rig vs c7 rig, same poses. Cape poses: equal or better, e.g. cape_r_1 swing fwd 3.4x/5 bad edges -> 2.1x/0.
    Chest poses: max stretch 1.4-1.7 -> 1.7-2.1, with 0 edges over 2.2.
    Spring dead check: 18 spring sheets, 0 dead.
  - Gate B: identical to c6. Motion gate: skin worst stretch identical in all ten clips.
  - Prop gate: 42 frames under the floor, the same death frames as c3/c6, not new.
- Parse check (headless import of the worktree with rig c7, 2026-12-28 12:2xZ): PARSE_CLEAN, 0 errors.
- Pushed as WIP to branch `c5-rig-ragnar-c7`, commit `34b16843` (rig + pelt_torso + rig_c5_ragnar.final hook + tools/probe/ragnar_take).
  `c5-rig-ragnar` stays at c6 (`e2882095`) until the coordinator passes c7.

### What is in `c7/`
| Folder | What |
|---|---|
| `behind/leap_c5_c6_c7_f66-86_c180.jpg`, `..._f88-110_c180.jpg` | the leap from straight behind at game pitch, every 2nd frame f66-110. Rows c5 / c6 / c7, Blender, 1:1 |
| `behind/leap_pelt_c5_c6_c7_*` | the same frames (f62-108) in pairs: game pitch from behind + close behind, c5 / c6 / c7 |
| `behind/leap_c6_left_c7_right_f66_f74_close_x2.jpg` | close behind x2: c6 left, c7 right |
| `behind/run_*`, `behind/idle_*` | run and idle, c6 top, c7 bottom, from behind (c180) and close behind. No change, as expected |
| `behind/twinwhirl_coil_*`, `behind/roar_close_behind_*` | c7 only: the twinwhirl coil (the thinner c6 strip is closed) and the roar from behind |
| `gateA/` | gate A on rig c7 (`c7_*.jpg`: hips, spine, chest, the six cape springs, combined), `report_c7.json`. `gA_*`: c6 top vs c7 bottom, 1:1 |
| `ingame/take_*_v6v7*.jpg` | in game (Forward+ D3D12, game camera, x2 or x4 nearest neighbour), v6 = rig c6 top, v7 = rig c7 bottom, same clip frames: leap 180 / 90 / 45, roar 180, death 45 / 180, twinwhirl 45 |
| `leftovers/` | the two leftovers, at full size: `1_flank_triangles_*` (leap f66-78 close behind, c6 vs c7 at 1:1, and the waist x2) and `2_chest_bendback15_*` (gate A cell, c6 left, c7 right, 1:1, back + game camera) |
| `ingame/v7_sheets/` | every 6th frame of all v7 views: back 180 (leap, roar, death, run, idle), q 45 (all ten), front 0 (seven one-shots), side 90 (twinwhirl, leap, death) |

### What I looked at (full size)
- **Leap f62-110 from straight behind:**
  - c6: a band of bare back between the hem and the belt. In game (`take_leap180_v6v7_*`) it shows plainly at f66-98.
  - c7: the hem reaches the belt in the middle and overlaps it. In game the band is gone at every frame.
  - Close up in Blender, two small triangles of flank still show beside the hem's point at f66-78, above the belt.
    They are much smaller than c6's. I can't see them in game from behind.
- **Leap from the side (90) and the q 45:** c6's pelt flares off his back at f74-98 and shows the strip under it. c7's
  pelt stays along the back. No new clipping.
- **Death:** a side gain. From behind (180), c6's pelt rides up off the lower back as he falls (f84-96); c7 keeps it
  covered. From the game camera (45), c6's pelt sticks up in a spike off his back while lying (f84-108); c7 lies flatter.
- **Roar from behind:** v6 and v7 look the same in game, x4. The dark flap at his left flank is in c6 too.
- **Run, idle, walk, hit, throw, headbutt, twinwhirl:** the same as c6 at the game camera. The pixel diff of the
  game-camera pages and the q 45 takes is small and lies on the pelt; I opened the largest ones.
- **Gate A:**
  - Spine and chest bend forward: c7 covers the lower back, where c6 showed the belt strip.
  - Twist and side bends: clean.
  - Chest bend back 15, from behind: c7's lower-left pelt flap looks flatter, with a hard edge (`gA_chest_bendback.jpg`).
    It shows only in that isolated gate pose; the roar, the clip that bends back, shows no difference in game.
  - Cape swings: no tearing, fewer stretched edges than c6.

### Open (c7)
- Close behind in Blender, the leap f66-78: small flank triangles above the belt beside the hem's point (above).
  The hem is still 5.3 cm over rest. I can't see it at the game camera.
- Gate A chest bend back 15: the flatter lower-left pelt flap (above). It does not show in any clip.
- Everything under "Open faults" below still holds, except the leap's lower-back strip and the twinwhirl coil's
  thinner strip, which c7 closes.

## Renderers

| Folder | What | Renderer |
|---|---|---|
| `closeups_sh/`, `closeups_hand/`, `closeups_lo/`, `closeups_elb/` | (the leap and death pages: bake c6) close-ups at the extreme frames of each clip: shoulders and armpits (`sh_`), both hands on the hafts (`hl_`/`hr_`), hips and knees (`lo_`), elbows (`el_`/`er_`); views front, back, side, game | Blender 5.3.1 Workbench, textured, double-sided as in game, 60 fps frames. `sh_game`/`z12`/`z8` = the game camera's angle, zoomed |
| `grids/` | every 3rd frame of each clip at 45 deg either side of the front (`c45`, `c-45`); the leap and death grids are bake c6; `grid_death_c90_every4_*` = c6 every 4th frame from the side; `roar_every_frame_*` = every frame | Blender Workbench, textured |
| `extras/` | twinwhirl wind-up f28-36 in five views; death f78-99 every frame plus the lying hold | Blender Workbench |
| `before_after/` | the roar rise c3 vs final; the leap smash c3 (kept) vs c4 (rejected); the leap crouch and the death fall from behind, c3 (bare back). Bake c4 vs c6, every frame at full size: `chain_pop_hit_f0-3_*` (hl_front, hl_lside, hl_game), `wrist_flips_<clip>_*` (twinwhirl f26-32, roar f114-120, throw f120-126; hl_front and hl_game), `death_leg_snap_f40-46_*` (game camera, x2) | Blender Workbench; the `*_back_c3_*` files are in-game frames (Forward+ D3D12) |
| `c6/` | bake c6, the leap and the death: `back/` every 3rd frame from behind (`c180`) and from behind at 45 deg (`c135`); `back_close/` the leap f56-126 and the death f50-155, every 2nd-3rd frame in `c180`, `c135` and `sh_back`; `death_every_frame/` every frame at `c45`; `every_frame_game_cam/` every frame of both at the game camera's angle, zoomed (`sh_game`); `leap_back_c6_f66-108_x1.5.jpg` the open fault, enlarged | Blender Workbench, textured (no spring simulation: the keyed pose) |
| `ingame/` | `v3_<front,q,side>_ragnar_<clip>_sheet.jpg`: every 6th frame as 1:1 crops; `_mid.jpg` one full frame; `v4r_*_ragnar_roar_*` = the final roar | Godot 4.7.2, **Forward+ on D3D12**, 1280x720 (the game's viewport), the game camera (ortho, 38 deg down), Ragnar built by `Enemy.create` exactly as in the game and turned 0 / 45 / 90 deg; scene `res://tools/probe/clip_take.tscn` |
| `ingame/v3b_back_*`, `ingame/v3b_bq_*` | c3 clips turned 180 deg (from behind) and 135 deg; idle, walk and run are pose-equal to the final file, and hit, twinwhirl, headbutt and throw differ only in the smoothed wrist chains | same as above (Forward+ D3D12, game camera) |
| `ingame/v6_<q,back,front,side>_*` (queued) | bake c6 in game | same as above (Forward+ D3D12, game camera) |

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
| death | none | 12.5 | 0.171 | 0 | 10.4 hand f95 (c3/c4: a one-frame left-leg snap at f42-43, fixed in c5) | lowest body point -6 mm = the wrist chain link |

Props (`prop_gate.py` on c5 for every one-shot, the roar included, and again on c6 for the leap and the death, with the
same numbers; idle, walk and run are pose-equal to c3):
- No axe passes through the head or the torso in any frame of any clip.
- Closest calls: death axe_l to the kilt 0.3 cm (f43; 0.7 cm at f42 before the leg fix); leap axes to the kilt 1.8 cm (f78) and 2.3 cm (f92); leap
  axe_r to its own forearm 7.6 cm; twinwhirl axe_l to the head 12.1 cm (f33); left forearm to the hair 6.1 cm.
- Floor: in the death hold, a spring chain link at the right wrist lies 8-9 mm into the floor (f106-147). The leap: nothing under the floor.

Feet: the per-frame FK of both feet is locked at ground speed through the core of every stance (walk -0.72 m/s,
run -2.41 m/s). The larger "slide" numbers that feet_np gives (run 9.7 cm, walk 3.7 cm on the right foot) come from
counting the touchdown and toe-off frames as contact. The right foot's stance sits about 1.5 cm higher, and each
touchdown skims about 1 cm over 3-4 frames.

## Motion gate (read back from the exported glb)

`motion_gate.py` (numpy, no Blender) reads every key of the shipped clips file. It skins his body like Godot does
(linear blend, its own weights and inverse binds) and measures every frame:
- key spacing;
- per-joint angular speed: one-frame reversals, dead stops (over 90 deg/s to under 15% of it in one frame, and staying
  there), dead holds (10+ frames with every joint under 0.5 deg/s);
- edge stretch (edges of 3 mm or more) and flipped triangles;
- loop seams.

Body joints and the spring joints are counted apart. Numbers for the final file, bake c6. c6 moves no body bone, so the body columns are c5's.

| Clip | Body peak deg/s | Reversals | Dead stops | Holds | Spring reversals c6 (c5, c3) | Stretch max | Flipped tris (worst frame, main bones) |
|---|---|---|---|---|---|---|---|
| idle | 17 | 0 | 0 | 0 | 0 (0, 0) | x2.7 | 119 f21 (hips, elbow pits) |
| walk | 264 | 0 | 0 | 0 | 0 (0, 0) | x3.7 | 161 f28 (groin) |
| run | 612 | 0 | 1 (foot.l f46, the plant) | 0 | 2 (2, 2) | x4.8 | 227 f7 (groin) |
| hit | 263 | 1 (head f13, 1 deg) | 0 | 0 | 1 (3, 21) | x4.5 | 93 f7 (neck) |
| roar | 393 | 0 | 0 | 0 | 3 (10, 97) | x5.1 | 121 f107 (neck, elbow pits) |
| twinwhirl | 1275 | 0 | 4 (left arm f40-44, the stop at the end of the swing) | 0 | 1 (3, 131) | x5.6 | 150 f34 (chest, groin) |
| leap | 2195 | 0 | 3 (both forearms and right shin f68: the slam lands) | 0 | 2 (2, 93) | x7.3 | 412 f67 (chest fold in the crouch) |
| headbutt | 826 | 2 (chest/head f23, under 0.3 deg) | 10 (left knee f31 and f107: the step lands) | 0 | 1 (1, 87) | x4.2 | 200 f58 (neck, hips) |
| throw | 1184 | 0 | 7 (left knee f68 and f122, right knee f55: steps land) | 0 | 0 (0, 152) | x6.5 | 255 f66 (left shoulder, chest) |
| death | 549 (c3/c4: 3939) | 3 (right leg f42, 1.5 deg kink) | 0 (c3/c4: 6) | 0 | 0 (0, 48) | x5.1 | 300 f135 (neck in the lying hold) |

- Every key is 1/60 s apart. The tracks with 2 keys are constant tracks, and the seams of idle, walk and run are exact
  (0.0 deg, 0 mm).
- The **death's one-frame left-leg snap** at f42-43 (thigh 21, shin 30, foot 66 deg) was found here, after the c3
  pictures had passed it. It shows in the every-frame grid (`before_after/death_leg_snap_c4_f40-46_x2.jpg`). Fixed in c5.
- **The remaining dead stops are contacts:** a foot landing at the end of a step, or the slam's fists stopping at the
  floor. The knee stops in one frame as the boot meets the floor. At the game camera these read as heavy stomps.
- **Spring reversals:** the bracers' hanging chains flipped for single frames when a fist turned fast (up to 56 deg).
  c5 smooths their keys. c6 also eases the left chain's first keys in: at f0 of a one-shot it started from the idle's
  hang and jumped 30-35 deg in one frame. Spring peak speed, c5 to c6: hit 2114 to 388 deg/s, roar 1763 to 448, throw
  1784 to 719, twinwhirl 1861 to 812, headbutt 1017 to 507 (the leap stays 1136: its chain swings with the slam).
- **Flipped triangles:** all are crease folds (elbow pits, groin, the neck when the head turns, the chest fold in the
  crouch), 0.2-0.6% of the body's triangles. The close-ups at those frames show no tear. The hands (second primitive)
  show x3.5 and about 410 flips in every clip from f0: that is the fist, the thumb tip folded onto the index.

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
  follows the skin weights of his back by height. The game's springs sway from this keyed pose. c5 also:
  - eases the death's left leg out of the stance lock over 0.25 s (`death_unsnap`; the snap above);
  - smooths the wrist chains' keys in the one-shots (`smooth_chains`).
  `poseeq.py` (every bone's pose, every frame) against c3: idle, walk and run are pose-equal. The one-shots differ in
  the six `spring_chain_*` bones; the death also differs in its left leg (f42-57); the roar equals c4's roar. Every
  page and gate made on c3/c4 holds for the bones that did not move.
- c6 (final), by c5ragnar3 and c5ragnar4:
  - c5's `cape_follow()` keys had been dropped. `Poser.snap` keys only the deform bones and what
    `helpers_drive.present()` names (`spring_chain_`, `spring_belt_`, not `spring_cape_`). For his bake the cape
    springs are keyed too; every pose starts from rest, so outside `cape_follow()` they key their rest pose.
  - The left wrist chain's first keys eased in from the clip's own first pose over 0.2 s (`smooth_chains`, chain ends).
    First-frame steps before / after, link 1: hit 35.2 / 0.6 deg, roar 29.4 / 1.6, twinwhirl 31.0 / 2.1, headbutt
    16.9 / 3.2, throw 29.7 / 1.5, leap 6.0 / 2.6; the death needed none.
  - `poseeq.py` c5 to c6: the leap and the death differ in `spring_cape_*`; hit, roar, twinwhirl, headbutt, throw and
    leap differ in `spring_chain_wl_*` at their starts; idle, walk and run are pose-equal. No body bone moved, so
    gateb (caps, wrist, lowest points, face, turns, feet) is identical to c5, and the body pages of c5 hold.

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

Bake c6 (c5ragnar4), each page opened at full size:
- The death, every frame at c45 (f0-156): the fall is even with no snap; the c4 left-leg snap at f42-43 is gone
  (`before_after/death_leg_snap_*`). The pelt stays over his back through the fall; the lying hold is still.
- The leap, every frame at the game camera (`sh_game`, f0-156): the crouch, slam and rise are even, both fists closed on
  the hafts. From behind (`c180`, `c135`, `sh_back`): the lower-back strip in Open faults.
- The hit f0-3 at full size: the left wrist chain no longer pops (`before_after/chain_pop_*`). The wrist-chain flips:
  twinwhirl f29 56.0 to 13.5 deg, roar f119 36.8 to 7.5, throw f123 32.9 to 8.5 (`before_after/wrist_flips_*`).
- The chain starts of the roar, throw, twinwhirl and headbutt, f0-6 every frame (`hl_front`): the chain hangs and swings
  in from the first frame, no pop.
- Shoulder close-ups of the leap (arms up and out, f34-62) and the twinwhirl (f28-51): armpits and deltoids clean.
- Hands at the game camera, every 2nd frame of the roar and the throw: both fists closed on the hafts in every frame.
- The run's feet every frame from the side: no pop at the plants.

What I saw (c3-c5):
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
  throw, twinwhirl, headbutt and roar from behind are covered (`ingame/v3b_back_*`). Fixed in bake c6 (`cape_follow`,
  see History; bake c5 had dropped its keys). Its pictures wait for the render window.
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
- Death f43: axe_l passes within 0.3 cm of the kilt (0.7 cm before the c5 leg fix). Not through it.
- Twinwhirl f41: shoulder_back.r is 31.4 deg against a cap of 30, for one frame.
- Walk and run touchdowns skim about 1 cm over 3-4 frames; the right foot's stance sits about 1.5 cm higher.
- Idle from straight in front: the blades are edge-on to the camera, so the axes read as short dark hafts. From the
  three-quarter and side they read as axes.
- Throw f63: the left axe covers about 12% of the face at the game view for a few frames.
- Run: the arms swing little (stiff).
- Headbutt: the impact pose holds about 0.75 s.
- The B items listed above.
- Death f42: a 1.5 deg kink in the right leg's turn (the stance lock lets go). Under the snap fix's threshold, and not
  visible.
- Dead stops at foot plants and at the slam's landing (motion gate table): heavy stomps by design.
- **The leap, from straight behind, f66-108: a strip of lower back above the belt** (`c6/leap_back_c6_*`,
  `c6/back_close/leap_*`). The pelt hangs on a chain of three cape springs from the chest (links 2-3 connected, 0.66 m
  in all). The smash bows spine and chest about 55 deg, so the straight line from link 1 to the hem's rest point on his
  hips grows from 0.71 to 0.88 m: the chain cannot reach, and the hem rides up about 23 cm (idle: 6 cm). Three ways
  were measured: more hip pitch is blocked (hip_forward is already 41-44 of its 45 deg cap there); sliding link 1 down
  leaves the hem 14 cm up; a shallower bow lifts the blades 6-14 cm off the floor for 2-4 cm less reach. Round c7
  re-weights the pelt's lower part partly onto his torso in the rig, so it stretches with his back.
  A thinner strip shows the same way in the twinwhirl coil (f28-36), close up from behind.

## Merge notes

- `ragnar_clips.glb.import` needs `animation/fps=60` and `"optimizer/enabled": false`. With Godot's default import
  (fps 30, optimizer on) his idle came out with the arms hanging straight and the axes hard to see. It is committed
  with both set (e2882095); keep them on the merge.
- `data/mob_models.json`: `ragnar.tripo.ground = {"walk": 0.724, "run": 2.411}`. `Enemy._loop_move` uses it to pick the
  walk or the run and the rate that keeps the feet from sliding.
- The axes in `assets/models/guardian_weapons/fifth/` belong to c5-props and are untracked here on purpose.
- `tools/probe/ragnar_pose_probe.*`: a headless probe that prints the drawn pose of his bones in game (used to find the
  import problem above).

# Bell Ringer: his own clips, round k2 (bake k16)

Fixes the six motion problems the independent review found in the k1 clips (bake k11, clipsB/). Same rig (b16),
same builder (`tools/character_fit/gmoves_c1.py` `bell_ringer_own`), same pipeline: 60 fps, smooth_clips, cap
easing, stance_lock, death_plant/pin, floor_pass. Installed as `assets/characters/guardians/bell_ringer/bell_ringer_clips.glb`;
events regenerated (`data/guardian_events/bell_ringer.json`).

## The six fixes (numbers read back from the k16 glb, 60 fps)

1. **Choir is a real ringing swing.** Pendulum: back (bell behind the hip, centre y +0.26) to ring forward-up
   (centre z 2.14 m at f56, 1.0 m in front) and back again, then a second ring at f88-96 (z 1.97) and a bow.
   Ring pose is forward and overhead (out 22), not out to the side, so it no longer reads like trap or knell.
2. **Trap has a strike beat and a live left arm.** Ring flung out level and wide at his side (ua 76-82, out 90,
   bell z 1.30 m at f48), then a fast drive down (bell 1.30 -> 0.30 m in 12 frames, f48-66) with the body
   dropping and the left hand slapping toward the floor (handL z 0.83 m), then the left hand lifts back up
   to 1.76 m (f96) while the bell drags. Left forearm to hood worst 12.2 cm (>= 8), right 32.4 cm.
3. **Slam reaches the floor with weight.** Lift (bell overhead, left hand thrust at the foe) -> drop
   bell low 2.04 m (f38) -> 0.025 m (f47) in 9 frames, rim on the floor, never under (FLOOR_TOTAL 0).
   Short impact hold f46-57 (rim 2.5-5.5 cm, one small rebound), lift from f58. Hips drop to 0.95 m.
4. **Slam lift vs knell differ at the key frame.** Slam f33: bell straight overhead in front of the face, left
   hand thrust forward. Knell f55: Y pose, bell high out at his right, left arm out the other way
   (silhouette page columns 4 and 9).
5. **Own endings.** Swing: sweep at chest height (ua 86-92), unwinds and rebounds out wide (s_drag), left arm
   thrown out for balance. Lash: la_recoil, the arm snaps back and the stance rises. Toll: after the ring the
   bell falls behind him as a pendulum (t_fall) before he settles; left arm thrown out wide at the ring.
6. **Heavy death.** Topple sped up (tip 6 -> 74 deg in 0.24 of the clip), knees land at f87 (legs ease over
   ~15 frames, was 1), hips 0.98 m (f86) -> 0.67 (f93) -> 0.535 (f100) -> 0.435 m (f110). Impact beat:
   the head rebounds 0.49 -> 0.69 -> 0.44 m (f100-111). The bell is dropped first, lands at f21 (z 0.005),
   bounces to 5.2 cm (f27) and rests on the floor (death-prop system).

Cheap fixes: roar left hand moved off the chest and slam fingertip off the knee (LIMB_TOTAL 26 -> 0).
Not fixed: run right heel slide 6.46 cm (as k1).

## Gates (k16)

| gate | result |
|---|---|
| bell clearance >= 8 cm | ok every frame; worst skull 0.199 m (swing f52), hood 0.267 m (swing f53) |
| elbow <= 130, roll rule | 0 failing frames |
| caps | 0 CAPWARN (BR_KEYDBG traced); smooth eased toll on 8 frames |
| prop / floor | 0 crossings in all 16 clips; FLOOR_TOTAL 0; slam bell to legs 4.3 cm (beside his right foot) |
| limb (0.45 m shoulder exclusion) | LIMB_TOTAL 0 (k11: 26) |
| slide | attacks 0; walk 1.7, climb 0.9, drop 0.7, death 1.2 cm; run 6.46 cm; spin 11 cm (pivot turn, metric edge as k1) |
| strut | rags max 7.9 cm; rope tails / death rope 0.60 m and robe fringe, same accepted categories as k1 (STRUT_FAILS 1622 vs 1487) |

Forearm to hood/skull worst (L / R): choir 11.9/24.0, trap 12.2/32.4, slam 17.7/11.1, toll 19.7/9.2,
swing 22.2/7.8 (right forearm is the bell arm, the bell gate is the rule there), lash 25.1/11.5,
knell 16.1/26.0, roar 22.4/36.7, death 25.9/40.1 cm.

## Pictures

- `silhouettes.jpg`: every attack's key frame at the game camera, yaw 0 (top row) and yaw 45 (bottom row), idle first.
- `sheets/`: every frame of every clip (game camera zoom 8 and yaw 90 side).
- `ingame/`: in-game takes on the k16 bake at yaw 0, +20, -20 (6 frames per clip segment); the bell reads in every attack at each yaw. In the yaw 0 take the choir ring goes above the top of the fixed crop (the bell rises to 2.1 m); the Blender pages show it.
- `strut/`: strut images. `gates/`: json and the text summary.

## Self-review

One fresh independent reviewer read the k14 sheets and the section 13 checklist. Real flags fixed in k15/k16:
choir vs trap vs knell too alike (trap ring now level and wide, choir forward and overhead); swing follow-through
like lash's lunge (swing now chest-height sweep and rebound); slam impact hold ~28 frames (now ~11); trap left arm
hanging and drive without accent (drive slaps down, arm lifts); toll and swing free arm static (thrown out);
death bounce subtle (stronger). Rejected with numbers: bell into the hood (bell gate >= 0.199 m skull /
0.267 m hood every frame, 0 head crossings); death bell "in the thigh" (0 crossings, 14.3 cm to the legs,
on the floor at z 0.004); pale stripe on the arm and lumpy hood (rig/shading from gate A, not motion).
Outside the brief, noted: roar vs drop and hit vs idle read close.

## Tests

`--retries 0`: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips,
clip_events, guardian_death_props, third_circle_guardians, third_circle_movesets, third_circle_mobs: all 12 ALL TESTS PASSED, 0 SCRIPT ERROR (on the installed k16 bake).

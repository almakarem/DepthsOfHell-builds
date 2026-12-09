# Aria clips B3: the wing-finger strut on the run fixed (bake B3 on tripo-rigs-aria)

The coordinator's check of B2: in the zoom 8 in-game run still, and at yaw 45/70/90 on the run angle sheet, a trailing wing finger drew a long, thin, straight dark line from behind her shoulder toward the floor. It read like a pole she was carrying. B3 changes only the run (`wings_run` in `tools/character_fit/gmoves_c1.py`, aria_own). The other 13 clips are key-identical to B2.

## What the strut was

**How her wings are built.** There are no finger bones. Each wing has two bones and two loose mesh pieces (`rig_a.own_appendages`):
- the bones: `wing.<s>` (root in her shoulder blade to the wing's wrist) and `wing_hand.<s>` (wrist down over the fingers' fan);
- the frame piece (~1,830 vertices): arm, thumb hook, four fingers and their claws;
- the membrane piece (~250 vertices).

Every vertex is shared between the two bones by its angle round the wrist. A second rule then fades the hand's share to 0 for everything below the arm's 0.7 mark. So each finger's **upper half rides the hand bone, while its lower half and claw ride the ARM bone** (strut/strut_B2_vs_B3_f28.png: red = hand share, blue = arm share).

**Cause.** B2 got its "half folded and trailing low" look by turning the hand against the arm, about 45 + 50 + 25 degrees (fan fold, sweep, bend). Each finger kinked at mid-length. Its lower half and claw stayed with the arm, and the stretched faces between drew a 1.3-1.4 m straight line hanging about 0.4 m below her hips.

**Fix (clip only, the run only).** The hand is no longer turned against the arm (rw_fan / rw_hs / rw_hb = 0). The wing turns as one piece, so no finger can kink. The new pose was searched with `proof/wsearch2.py`: wing-wing and wing-body penetration, the gap, the top height and the tips' place, plus the strut gate below. It is:
- swept back 12 degrees about the chest's up axis;
- pitched +55 degrees about its side axis, so the fingers trail straight back;
- rolled -9 degrees;
- tilted in 44 degrees about the chest's forward axis, so the wrist sits low over the shoulder;
- bounced ±3 degrees on the arm at twice the stride.

The wings now stream straight back behind her like a folded sail.

## The strut test (proof/strut_gate.py, every run frame)

**Setup:** the game camera's 38 degree pitch, orthographic, from yaw 0, ±45, ±70 and ±90, at 0.5 cm a pixel, both wings.

**Method:**
- **Fingers:** the frame piece below 1.70 m at rest. That is the four fingers from just under the wrist to the claw tips; the arm and the thumb hook lie above.
- **Membrane:** the membrane's triangles, leaving out any torn into slivers (an edge stretched past 1.5 times its rest length).
- **Free strut:** each connected run of finger pixels more than 2 cm off that membrane silhouette. Its length is measured along its own main axis.

**Gate:** no free strut longer than 0.25 m.

**Reference:** the bind pose, the wing as modelled, gives 0.16-0.22 m. That is the claw tips past the scalloped edge.

| angle | B2 max free finger | B3 max free finger | rest pose |
|---|---|---|---|
| yaw 0 (facing) | 1.30 m | 0.18 m | 0.16 m |
| yaw +45 | 1.32 m | 0.23 m | 0.22 m |
| yaw -45 | 1.34 m | 0.25 m | 0.19 m |
| yaw +70 | 1.39 m | 0.21 m | 0.20 m |
| yaw -70 | 1.40 m | 0.24 m | 0.20 m |
| yaw +90 | 1.40 m | 0.22 m | 0.19 m |
| yaw -90 | 1.39 m | 0.21 m | 0.19 m |
| frames over 0.25 m (all angles) | 287 of 287 | **0** | 0 |

**Lowest point of either wing vs her hips, per frame:**
- B2: 0.40-0.41 m below them;
- B3: **0.09-0.20 m above them in every frame.** No line from a wing reaches below her hips at any angle.

Files: proof/strut_B2.txt, strut_B3.txt, strut_rest_pose.txt, and per-frame JSON.

## What stayed (proof/run_arms_wings_B2.txt vs _B3.txt, proof/gspeed_run.txt)

| per frame | B2 | B3 |
|---|---|---|
| closest approach of the two wings (meas.py) | 0.04 m | 0.13-0.14 m (never touch) |
| wing top over the shoulder joint | 0.16-0.22 m | 0.15-0.18 m |
| wing tip (farthest vertex) over the hips | 0.06-0.24 m | 0.09-0.21 m |
| wing tip behind the hips | 1.12-1.22 m | 0.97-1.05 m |

**Unchanged from B2** (walk_feet and the arm keys are the same):
- the arm pump: elbows 72-88 degrees (mean 81), pump correlation +0.95;
- the 16 degree lean and the stride;
- the low cloak;
- ground speed 3.51 / 3.53 m/s;
- the tail.

## Gates (every 60 fps frame)

| gate | B3 |
|---|---|
| CAPWARN | **0** in all 14 clips (proof/bake_B3.txt) |
| limb gate (all 14 clips) | **0** failing pair-frames (proof/limb_b3.txt) |
| floor pass | **0** frames under in every clip (run: 2 foot raises, as B2) |
| strut gate (run) | **0** frames over 0.25 m |
| other 13 clips vs B2 (same.py, every key of all 790 channels) | **all IDENTICAL, difference 0** (proof/same_B2_vs_B3.txt). Mirror's 2.5e-07 B2 residue is gone too. |

## Tests (proof/tests.txt)

These ran on the B3 clips under handoff/godot.lock (game commit 6fcc610): the Godot import, then 13 suites.
- **Result:** every suite reported ALL TESTS PASSED, and **0 SCRIPT ERROR / Parse Error** in any log.
- **Suites:**
  - guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips;
  - clip_events, guardian_death_props, miniboss, spring_jumps, second_circle_guardians, second_circle_movesets.

## In game (ingame/)

**Setup:** floor 8, zoom 8, sound on, side-on (no --face), apart 12, then charm. It ran under the frozen-frame guard: run_job rc 0, the guard never fired.

**Files:**
- **aria_B3_ingame_floor8_zoom8.mp4 (13 s):** the run-in is about 1.6-3.1 s, and she crosses left to right.
- **ingame_run_B2_vs_B3_zoom8.jpg:** the B2 README's run still (x2) beside four B3 run frames at the same zoom. B2's pole from her shoulder to the floor is gone; the wings stream back level with her waist.
- **aria_B3_run_still_zoom8.png:** a full frame (f160).
- **aria_B3_ingame_end.png:** the end frame.

## Files
- **strut/strut_B2_vs_B3_f28.png:** the wing pieces at the game pitch (5 angles), B2 over B3.
- **angles/:**
  - run_angles_B2_vs_B3.jpg: every 4th frame, each angle, B2 over B3;
  - run_angles_B3.jpg: the B3 sheet alone.
- **ingame/:** see below.
- **proof/:**
  - strut_gate.py, strut_dump.py, strut_viz.py (the test);
  - wsearch2.py and wrender.py (the pose search and its renders);
  - same.py, limb_gate.py and meas.py, with their outputs;
  - the bake log lines and the gmoves_c1 diff.

## Still known
- The cause lives in the rig's weights: below the arm's 0.7 mark the fingers' lower halves are on the arm bone. Any clip that turns `wing_hand` far against `wing` will kink the fingers the same way. B3 only keeps the run off it, as asked.
- The real fix is in `rig_a.own_appendages`: apply the 0.7 fade only near the arm, not to the fan below it. That is a rig rebuild, and every clip would need re-gating.
- From the front the wings now read as a folded sail behind her shoulders, wrists just over them. B2 read as a mantle falling behind her.

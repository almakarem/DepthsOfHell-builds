# Bell Ringer: his own clips, round k3 (bake k20)

Fixes the k2 review (handoff/queue_bellringer_k3.md): the blocker, the 7 must-fix items and the 5 minor items.
The rig is the same (b16), and so is the builder (`tools/character_fit/gmoves_c1.py` `bell_ringer_own`, generated from the
scratch `gen/moves.txt`). The pipeline is also the same: 60 fps, smooth_clips, cap easing, stance_lock, death_plant/pin and floor_pass.
The bake is installed as `assets/characters/guardians/bell_ringer/bell_ringer_clips.glb`. The sound events were regenerated
(`data/guardian_events/bell_ringer.json`), and the `mob_models.json` tripo ground run speed was updated (2.43 -> 2.3 rig u/s, for the new run).

All numbers were read back from the k20 glb at 60 fps. The bell probe gives the bell bottom ("low"), the bell centre height, how far it is forward of and out from the hips,
and the measured elbow (the geometric angle minus his 23 deg rest bend).

## Blocker: the rest carry (idle, walk, run, hit)

- **Fix:** A new `carry()` sets the shoulder at ua -8 / out 36 deg and bends the elbow to 86 deg geometric (63 measured).
- **Bell height:** `hang_bell()` lets the bell hang plumb from the fist at belt height, slightly forward (0.54 m) and out (0.55 m) from the hips.
- **Gait sway:** the bell swings with the gait, +-9 deg in walk and +-14 deg in run.
- **Lowest bell bottom over every frame:**

  | clip | idle | walk | run | hit |
  |---|---|---|---|---|
  | bell bottom (m) | 0.750 | 0.731 | 0.681 | 0.682 |

  All are >= 0.6 m. The bell centre is at about 1.17-1.20 m with the hips at 1.08 m.
- **Evidence:** `sheets/sheet_idle_s*.jpg`, `sheet_walk_*`, `sheet_run_*`, `sheet_hit_*`.
- **Superseded rule:** the gate-A rule "forearm near vertical" is replaced by this brief. The bell gate's "forearm off vertical" column is information only.

## Must fix

2. **Trap drive goes to the floor.**
   - **Pose:** a deep fold with hips at 0.98 m and a 66 deg lean, turned 16 deg. The bell goes mouth-down onto the floor in front of him: rim 0.012 m at f73, centre 0.77 m in front.
   - **Hands:** the left fist is on the crown beside the right (`lh_bell`), so both hands are on the handle (f60-80).
   - **Arm reach:** the arm is solved with a reach-clamped two-bone (`bell_floor`).
   - **Drop crouch:** reads as a landing. Arms are spread (left hand out wide), the bell is out to his side (out 1.0 m, centre 0.83 m), knees deep and hips at 0.97 m (f45-97).
   - **Evidence:** `sheet_trap_s03/s04`, `sheet_drop_s02-s04`.
3. **Choir and toll.**
   - **Choir:** a tall overhead pendulum: bell centre 2.39 m at f56 (bottom 2.23 m), standing tall, chest open (lean -12, head back).
   - **Toll:** a side swing at shoulder height with a 22-28 deg body twist. The bell centre is 1.33-1.48 m and 1.2 m out to his side, held f35-55; the toll key is f45.
   - **Evidence:** `sheet_choir_s03`, `sheet_toll_s02/s03`.
4. **Lash, hit and roar.**
   - **Lash:** a whip at full arm's length at chest height. Bell centre 1.55 m, 1.33 m in front at f33; elbow straight (geometric 4 deg); left arm thrown back. It is foreshortened at yaw 0 because it points at the camera.
   - **Hit:** a jolt. The torso snaps back (lean -14..-19) and sideways (side 10..14, turn 18..24), the right foot steps back 0.16 m, and the bell jerks out (out 0.91 m, up to 1.32 m centre). He returns to the exact start pose (f27 = rest).
   - **Roar:** chest out, head thrown back (-24), both arms wide and up with the bell high (ua 104-118), and a shake.
   - **No open mouth:** there is no jaw bone on this rig, so the mouth cannot open.
   - **Evidence:** `sheet_lash_s02`, `sheet_hit_s01/s02`, `sheet_roar_s03/s04`.
5. **Slam.**
   - **Impact:** the bell is driven down in front of him toward the camera side (0.99 m in front, 0.43 m out). He crouches with a 60 deg lean while the head is lifted (nod -75) so the face stays toward the camera.
   - **Free hand:** the left hand is thrown out wide.
   - **Bounce:** a small bounce, rim 0.15 -> 0.07 -> 0.10 -> 0.07 m (f45-57).
   - **Rim height:** the minimum is 6-8 cm, not 0, because of the arm reach. The hips cannot go below about 0.95 m under the hip_forward 45 / knee 90 caps.
   - **Evidence:** `sheet_slam_s02/s03`.
6. **Spin.** The bell is at full arm's length (ua 92, out 82, elbow 4). Its lowest bottom in the whole clip is 1.43 m, so it never droops. Evidence: `sheet_spin_*`.
7. **Run.**
   - **Gait:** a heavy lumbering run with a 0.92 s cycle, duty 0.36 and a flight phase (the body is thrown up 7 cm while both feet are off the floor). It has a strong bob, a forward lean of 16 +- 3 deg, the bell carried up (bottom >= 0.68 m) and swinging +-14 deg.
   - **Stride:** 2.12 rig u per cycle (k2: 1.94); swing lift 0.14 U (k2: 0.08).
   - **Foot plant:** the planted stride is now one constant length. Only the swinging foot's reach and lift are scaled where a cap binds, and the swing lands at the planted speed (a Hermite curve). This brought the run slide from 6.5 cm (k2) to 2.75 cm.
   - **Evidence:** `sheet_run_s01-s03`.
8. **Death.** The bell falls to his FRONT-LEFT, clear of the body (rests at the death spot (1.0, -0.8)). Evidence: `sheet_death_s02-s05`.

## Minor

9. **Death head rebound:** smoothed. The bounce is re-keyed at 0.745/0.79/0.825/0.865, with no 2-frame hold (`sheet_death_s05`).
10. **Swing windup:**
    - **Change:** the bell is now out at his side and low (centre 0.97 m, 1.1 m out, 0.33 m behind; turn -10). In k2 it was raised behind the hood.
    - **3D clearance:** more than 1 m from the hood.
    - **Remaining problem:** at the game camera the bell still projects next to the hood outline, f20-37 (`sheet_swing_s01/s02`). It is visible, not hidden. See "Known".
11. **Choir bow:** shallow (lean 12, head -8), so the face stays visible, and it ends at the carry pose (`sheet_choir_s05`).
12. **Knell and toll windups:** the bell is lifted out to the side (out 46-50, hang 0.5-0.6). At the game camera part of the bell shows at his right side through the windup (`sheet_knell_s01/s02`, `sheet_toll_s01`).
13. **Climb:** the left arm reaches up (hand +0.66 m) and pulls down twice (`sheet_climb_*`).

## Gates (k20)

| gate | result |
|---|---|
| bell clearance >= 8 cm | ok every frame. Worst skull 0.185 m (swing f51), worst hood 0.243 m (trap f77) |
| elbow <= 130, roll rule | 0 failing frames. Max measured elbow 67 (run) |
| caps | 0 CAPWARN (BR_KEYDBG traced) |
| prop / floor | 0 crossings in all 16 clips. FLOOR_TOTAL 0 |
| limb (0.45 m shoulder exclusion) | LIMB_TOTAL 0 |
| slide | attacks 0 cm. Walk 1.7 cm, climb 0.9 cm, drop 2.0 cm, death 1.2 cm, run 2.75 cm (k2: 6.46). Spin 11 cm (pivot turn, metric edge, as k1/k2) |
| strut | rags max 8.5 cm. Rope tails, the death rope 0.65 m and the robe fringe are the same accepted categories as k1/k2 (STRUT_FAILS 1947 vs 1622) |

Bell bottom minimum per clip (m): choir 0.385, climb 0.523, death 0.004 (on the floor), drop 0.346, hit 0.682,
idle 0.750, knell 0.371, lash 0.386, roar 0.541, run 0.681, slam 0.061, spin 1.428, swing 0.540, toll 0.384,
trap 0.012 (drive), walk 0.731.

## Pictures

- **`silhouettes_k20.jpg` / `silhouettes_k20_flat.jpg`:** idle plus every attack's key frame, the longest-held frame (from `keyf.py`).
  - **Camera:** game pitch 38. Row 1 is at yaw 0, facing the camera. In row 2 the model is truly turned 45 deg, with the same ortho scale on every tile. The flat version is one dark colour on light.
  - **Key frames:** swing f60, toll f45, slam f70, lash f51, trap f72, knell f35, choir f50, spin f30 (its longest hold is 0 frames, so its hit frame is used), drop f71, roar f76.
  - **Hit:** shown at its jolt peak f12. Its longest hold is 3 frames, f21-24, which is the return to the start pose.
- **`sheets/`:** every frame of every clip, at the game camera zoom 8 and at the yaw 90 side.
  - Swing and hit sheets are from k20, toll from k19, and the rest from k18.
  - Those other clips are bit-identical: the same code, and only those clips changed between k18, k19 and k20.
- **`ingame/`:** in-game takes on the final k20 bake at yaw 0, +20 and -20, cropped 420x530 with no upward offset so the choir ring stays in frame.
- **`strut/`** holds the strut images. **`gates/`** holds the json files and the text summaries.

## In game (k20, the installed bake)

A scripted fight at the real game camera, at yaw 0, +20 and -20 (`ingame/yaw*_1-3.jpg`, `end_yaw*.png`). It runs roar, run, walk, swing, toll, slam, lash, trap, knell, choir and death.

Checked at yaw 0:

| check | frames | result | where |
|---|---|---|---|
| slam: face visible | windup f877-900, impact f922 | the face shows through the windup; the hood and face stay visible at the impact | `ingame/yaw0_2.jpg` row 2 |
| choir bow: face visible | f1785-1786 | visible at the end of the bow | `ingame/yaw0_3.jpg` row 4 |
| choir ring | | not cropped (TK_DY 0, crop height 530) | |
| death drop: bell visible | f1905-1977 | lands clear at his front-left and stays visible on the floor | `ingame/yaw0_3.jpg` last row |
| knell windup: bell visible | f1496-1543 | part of the bell shows at his right side | `ingame/yaw0_3.jpg` row 2 |
| toll windup: bell visible | f630-709 | visible out at his side the whole way | `ingame/yaw0_1.jpg` last row |

## Self-review

One fresh independent reviewer read the sheets and silhouette pages against the section 13 checklist (a-h). I checked each of its flags against the numbers:

| flag | verdict | what I did |
|---|---|---|
| bell against the face in the rest carry (side view) | not real | The gate gives skull >= 0.45 m in idle/walk/run. The overlap is a projection: the bell is 0.55 m forward and out. Nothing changed. |
| choir bell "beside the head, not overhead" | not real | The bell centre is 2.39 m and its bottom 2.23 m, above the crown (2.10 m). Skull >= 0.457 m. |
| lash bell at hip | not real | The bell centre is 1.55 m (chest), 1.33 m in front, at f33. It is foreshortened at yaw 0. |
| spin bell dips to the shins | not real | The lowest bell bottom in spin is 1.428 m. |
| hit key looks like idle | real | The jolt was made bigger (k20): bell out 0.61 -> 0.91 m, more torso snap. |
| toll key looks like other keys | real | The ring hold was lengthened (k19). The key is now a shoulder-height side swing, f45. |
| swing windup bell against the hood | partly real | k20 moves it out to the side and down. In 3D it is now > 1 m away, but it still projects next to the hood at the game camera. |
| slam head hidden | checked in game | See `ingame/`. |
| toll/lash/knell windups hide the bell | partly | Part of the bell shows at his side at the game camera (sheets). Lash f14-27 is a brief tuck. |
| run reads like a fast walk | judgement | The flight phase (7 cm) and bob are measured. See the run sheets. |
| hood dots / pale patches | not changed | These are texture/mesh features of the Tripo shell, the same in every bake since gate A. Render not altered (no-matte rule). |
| drop/death framing artifacts | not real | The sheet tile crop, not the clip. |

Passed: ropes and rags move; no faceted shading; the bell reads at every strike/hold; the free arm is never dead in a hit or hold; trap, drop, death and roar read as intended.

## Known

- Swing windup (minor 10): the bell still overlaps the hood outline at the game camera in projection (f20-37). It is out to his side and low in 3D, more than 1 m clear.
- Silhouette families at yaw 0:
  - Drop (landing, arms spread) and idle both carry the bell low at his right side.
  - Swing f60 and slam f70 are both forward crouches with the bell low in front. The slam has its rim on the floor and the left arm out; the swing has the bell at waist height.
- Slam rim min is 6-8 cm (the arm cannot reach lower within the hip and knee caps).
- No jaw bone, so the roar cannot open the mouth.

## Tests

`tests.sh` was run on the installed k20 bake with `--retries 0`. The Godot import finished with exit 0.

All 12 groups print ALL TESTS PASSED, with 0 SCRIPT ERROR:
- guardian_tripo
- joint_lock
- held_stow
- own_clips_only
- skinning
- mob_models
- guardian_clips
- clip_events
- guardian_death_props
- third_circle_guardians
- third_circle_movesets
- third_circle_mobs

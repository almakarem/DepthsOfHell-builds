# Ravus gate B round 2: the sabre held en garde (bake k6, code b321cab)

AMSA's still: his sabre arm hung dead straight at his side, the wrist bent, the blade pointing down and back past his knee. Round 1 (k2, 1b1dd24) missed it. Same rig (b11); this is a clips fix.

## The cause
- The sabre sat in a **hammer grip**: the blade ran ~95 degrees off the forearm's line. With the wrist kept straight, the solver could only raise the point at the foe by thrusting the whole arm out level: upper arm ~72 degrees forward, elbow only ~50, fist 0.65 m out at chest height, blade 34-38 degrees up.
- From the side that is a lunge. But from the game's high camera (38 degrees down), with him facing the camera, that arm points straight at the lens. It foreshortens into a line hanging down his side, and the blade (less steep than the camera) projects *downward* on screen, past his knee. See `closeups/cu_idle.jpg`, "before, game cam, facing it".
- In run the old upper arm also swung behind him (-21 degrees). In idle, walk and hit the left arm hung straight and 0.4 m out to his side.
- **arm_cost was not the cause.** Its penalty only applies past elbow 118 (and roll past -60), and the rest poses never came near it (elbow 46-56). It and every cap and clip rule are kept as they were.
- A possible confound: the coat's right front panel, seen edge-on from the game camera, shows as a thin pale strip from his hip to his knee (body mesh, pre-existing; `pale strip` in the notes below). Under the old pose it lined up with the foreshortened sabre.

## The fix (tools/character_fit/gmoves_c1.py, ravus_own)
1. **A sabreur's grip.** The handle is canted 65 degrees in the palm, turned about the palm's normal and keyed on handslot.r in every frame (RV_CANT; 0 gives the old grip). The blade now runs ~30 degrees off the forearm, and the fingers still wrap the red grip (hand close-ups checked). The death's let-go starts from the canted grip.
2. **garde().** His en garde is set as the arm's own angles in his facing (RV_GARDE):
   - upper arm 33 degrees forward and 8 out;
   - elbow bent 80;
   - wrist straight;
   - blade 45 degrees above level at the foe and 22 across his centre line.

   The fist lands in front of his right hip at his waist. It is used in idle (with a slow weave), walk, run, dash, hit and roar, so every attack starts and ends on it.
3. **The left arm** is relaxed a little forward of the hip with a soft elbow (RV_GL), no longer stiff out to the side.
4. **Never to the floor.** The roar gather and the wail hunch keep the point up (both used to point the blade at the floor). The nooses haul holds the sabre level out at his right instead of slashing it down.
5. data/guardian_events/ravus.json is rebuilt from the new clips. count lost its sabre whoosh (the salute no longer travels fast enough to trigger one); cuts, mist, nooses and roar each gained one.

## Blade angle, every 60 fps frame (proof/blade_per_frame_k6.json; before: proof/blade_per_frame_k2_before.json)
Measured from the sabre's tip vertex against the fist. Heading is relative to his facing (the foe); + means across to his left. "Trailing" means the tip is behind the fist along his facing.

| clip | frames | blade above level (deg) old -> new | tip above hand (m) new | heading vs facing (deg, + across to his left) new | frames below level / trailing, new | elbow (deg bend) old -> new | upper arm fwd: of his facing / of his turned chest (deg) new | fist above hips (m) new | wrist max new |
|---|---|---|---|---|---|---|---|---|---|
| idle | 181 | 34...38 -> **40...47** | 0.60...0.68 | 18...23 | 0 / 0 | 46...56 -> 76...78 | 28...31 / 23...26 | 0.47...0.52 | 4 |
| walk | 67 | 39...42 -> **35...42** | 0.53...0.62 | 19...21 | 0 / 0 | 37...41 -> 74...79 | 24...32 / 20...30 | 0.42...0.51 | 4 |
| run | 44 | 49...54 -> **31...40** | 0.48...0.59 | 18...20 | 0 / 0 | 42...87 -> 84...86 | 26...38 / 26...38 | 0.46...0.59 | 12 |
| dash | 31 | 2...4 -> **26...29** | 0.40...0.44 | 5...7 | 0 / 0 | 106...106 -> 73...73 | 37...46 / 30...38 | 0.47...0.53 | 23 |
| hit | 28 | 35...63 -> **42...54** | 0.62...0.74 | 5...20 | 0 / 0 | 28...53 -> 76...88 | 15...34 / 12...30 | 0.47...0.56 | 4 |
| roar | 133 | -32...82 -> **17...60** | 0.27...0.80 | -93...21 | 0 / 11 | 48...112 -> 33...106 | -21...50 / -38...43 | 0.44...0.88 | 19 |

Left (free) arm, rest clips: elbow bend and hand from the shoulder (m, chest frame)
| clip | elbow old -> new | hand forward old -> new | hand out to his left old -> new |
|---|---|---|---|
| idle | -7...-7 -> 22...33 | -0.08...-0.04 -> 0.18...0.23 | 0.40...0.41 -> 0.21...0.22 |
| walk | -7...-7 -> -8...29 | -0.14...0.10 -> 0.09...0.29 | 0.36...0.38 -> 0.18...0.23 |
| run | -9...16 -> -9...17 | -0.19...0.26 -> -0.18...0.25 | 0.28...0.39 -> 0.21...0.32 |
| hit | -7...-7 -> 11...28 | -0.07...0.24 -> 0.19...0.29 | 0.41...0.60 -> 0.22...0.47 |

Attack starts / ends and the death's start (blade above level, deg; heading)
| clip | first frame old -> new | last frame old -> new | whole clip min new |
|---|---|---|---|
| cuts | 36 -> 43 (head 20) | 32 -> 39 (head 19) | -31 |
| phase | 36 -> 43 (head 20) | 35 -> 42 (head 20) | 8 |
| wanted | 36 -> 43 (head 20) | 36 -> 43 (head 19) | 43 |
| nooses | 36 -> 43 (head 20) | 34 -> 41 (head 20) | 6 |
| mist | 36 -> 43 (head 20) | 37 -> 44 (head 21) | 12 |
| wail | 36 -> 43 (head 20) | 33 -> 40 (head 20) | 40 |
| gallows | 36 -> 43 (head 20) | 35 -> 43 (head 20) | -41 |
| count | 36 -> 43 (head 20) | 36 -> 43 (head 21) | 8 |
| death | 35 -> 42 (head 20) | -0 -> -0 (head -14) | -0 |

- **idle, walk, run, dash, hit: 0 frames below level, 0 trailing.**
- **roar:** never below level (17 at its lowest). The 11 "trailing" frames are the arms-flung-open cry: the blade raised 56-60 degrees, out to his right and slightly behind his shoulder line. It is up, not to the floor.
- **Attacks:** all start and end on the en garde (39-44 degrees). Below level only mid-strike:
  - the forehand cut of cuts (-31, the blow itself);
  - the swing into gallows' flat sweep (-41 at f61, tip 0.64 m off the floor).
  - nooses and wail no longer go below level (before: -34 and -36).
- **death:** the sabre leaves the hand early and lies flat on the floor (0 degrees).

## Gate B (every frame of all 15 clips)
| check | result |
|---|---|
| CAPWARN | 0 (proof/bake_k6_log.txt) |
| prop gate, 60 fps | 0 crossings in all 15 clips (proof/prop_gate_k6.txt / .json) |
| FLOOR_TOTAL | 0 |
| floor pass: body lifts | worst 2.6 cm, gallows (as in round 1) |
| floor pass: foot raises | 0 frames still under the floor |
| floor pass: dropped-prop clamps | 129, in the death (the sabre on the floor) |

**Arm motion audit** (proof/arm_motion_audit.txt) covers every frame of both arms:
- Turn jerk flags (> 3x the clip median and > 6 deg/frame): 59 now, 104 before.
  - idle, walk, dash, hit, roar, mist and phase: 0.
  - Left: the cuts strike (27, the same fast cut as before, 21) and a few in nooses, wail, wanted, count, gallows and run (2).
- Loop seams: 0.0 degrees.
- Max right elbow: 114 (mist, under the 118 rule and the 130 cap). Max wrist: 23 (dash).

**Gate B pages** (pages/gB_*.jpg) show every 4th-15th frame of each clip at game zoom 12 and 8, plus upper and lower body front, game, side and back. I checked the changed parts: the right arm everywhere, the left arm in the rest clips, roar gather, wail hunch and nooses haul.

## Close-ups (closeups/cu_<clip>.jpg)
Before (k2) on the left, after on the right. Each shows three views: the game camera at 45 degrees, the game camera with him facing it (AMSA's view), and his right side. They cover:
- idle, walk, run, dash, hit and roar (start, gather, open, end);
- the first and last frame of every attack;
- the start of the death.

ingame/ingame_idle_ba.jpg is the idle in Godot at zoom 6 facing the camera, before and after (the room lighting differs between the two runs).

## In game
- ingame/ravus_ingame_z8.mp4 (move_times.txt): floor 7, zoom 8, the gate B fight script (all his moves, walk/run/idle/dash between them, then death), frozen-frame guard on (not tripped), 0 SCRIPT ERROR in its log. ingame/rest_stills.jpg: his roar start, run, walk and idle from that take (cropped game camera): the sabre is up and forward in every one. ingame/stills_sheet.jpg: each move 0.6 s and 1.1 s in.

**Godot tests:** guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, guardian_clips, clip_events, guardian_death_props, second_circle_guardians, second_circle_movesets and vfx_ravus.
- Result: ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error (proof/godot_tests.txt).
- vfx_ravus passes: the wind-up light stays on the sabre's point frame by frame (0.000 m off) and the rope runs from the left hand.

## Accepted minor / notes
- From the game camera with him squarely facing it, a 45-degree blade still foreshortens, because the camera looks down at 38. It now shows as a short rise across his belt to his left. It no longer shows as a line down his leg, and the arm reads bent. A steeper blade would read better but is outside the 30-45 spec.
- The upper arm sits 28-31 degrees forward of his facing in idle (target 33; the IK settles it a little back). Against his turned chest it is 23-26.
- The dash wrist reaches 23 degrees (cap 35); the rest clips stay at 4-12.
- The pale strip of the coat's right front edge (hip to knee, game camera) is body mesh, not the sabre.
- The test log carries ~620 `Invalid metadata identifier: 'rv_bone_handslot.l'` errors from ravus_fx.gd:196 (package work in progress, uncommitted). They are not SCRIPT ERRORs, and the package's own run on the old clips had 31.

# Evelyn arm fix: combo R, plus plant / wings / roar R (branch arm-fix-evelyn)

Branch arm-fix-evelyn at 8fbf16e8: the fix is commit 544f50b5, plus the probe's Godot uid. Nothing is merged.
Before = ec8a6c43 (origin/tripo-rigs). After = the branch's assets/characters/guardians/evelyn/evelyn_clips.glb.

All images are before | after at the same frames. Each sheet has:
- two close-ups, one along the elbow's bend axis and one from the game camera's direction;
- the game camera (38 deg, z8) at az 0 and at az 45.

The GIFs show the game camera and a fixed close-up, at 30 fps ("half" speed) and 10 fps ("slow").

## What changed
- **Only the right arm**: upperarm, lowerarm, wrist, hand, handslot and forearm_tw, plus the helpers (elbow_h, upperarm_tw,
  pit, deltoid) re-driven by the rig rules. No other bone changed. Rests, clip lengths, events and hit times are all the same.
  12 clips are untouched (trackdiff.txt).
- **combo R f44-56, the cut**:
  - The 2-frame hand flip is gone (the sword turned 112 and 125 deg/frame at f49-50; now at most 47 deg/frame).
  - The elbow stays on its hinge; it was inverted for 44 frames.
  - The turn is spread out and eased:
    - Before, the sword (chest frame) turned 0 -> 169 deg in 2 frames (f48-50), reached 179 by f53, then came back to 65 by f60.
    - Now it turns 0 -> 65 deg one way: 55 deg of that in f49-56 (8 frames), 5-11 deg per frame, then 4 -> 1 deg per frame
      to f60.
  - The fist is off the visor at f50: fist to head went 0.29 -> 0.72 m at f50. The clip's minimum went 0.24 m (f52) ->
    0.55 m (f45, the authored f45 pose).
  - The cut's start (f48) and end (f60) poses are exact. The path between them is lifted 12.5 cm in the chest frame so the
    blade clears the skirt. The old path dragged it through skirt and legs (1543 faces) once the flip was removed. The blade
    now stays at least 3.4 cm from the skirt.
- **combo R hold, f26-41 (high guard; ramped in f18-26, out f41-44)**:
  - The sword moved by one constant amount: fist 7.3 cm, blade 26.6 deg, tip 30 cm.
  - The authored guard needs the shoulder 38 deg back, and the rig cap is 30. This is the smallest change that keeps the
    shoulder inside the caps without crossing the helmet deeper at any camera than the authored guard.
  - It still reads as the same high guard at the game camera (combo_hold_f*.jpg).
- **The grip**: the arm may turn the fist round the grip (a "regrip"); the slot is keyed back, so the sword's world pose stays
  exact. The rate is limited:
  - combo at most 12 deg/frame (f79-81, the bash-to-coil), at most 43 deg off the authored grip;
  - plant, wings and roar at most 2.5-4 deg/frame, at most 20-33 deg off.
  - Per frame: raw/grip_in_fist_per_frame.txt.
  - The hilt stays centred in the fist. The turn is about the slot's Y axis, and in this rig that is the handle's own centre
    line (within 0.6 mm). The handle moves in the fist by at most 0.15 mm (combo f77, 43 deg). prop_gate grip offset is
    0.039 m, as before. See raw/grip_centre.txt and the close-ups combo_bash_f075/f078.
- **plant / wings / roar R**: the same solver with the sword exact, which takes wrist totals of 124/127/108 down to 82.
- **leap R is NOT changed**. Its wind-up (f13-21) needs the shoulder back 32-40 (cap 30) or raise 139-142 with deviation
  26-27 for any arm that holds the authored sword. That makes it a sword change, not an arm-only fix.

## Gates, before -> after
| gate | before | after |
|---|---|---|
| arm_audit combo R | ELBOW[flip] 16f, CAP 49/44, WRIST 26f, SNAP 54 | PASS (flex 137, cap 52, inv 0, joint 23, total 83, flex 37, dev 22, snap 27) |
| arm_audit plant R | WRIST 76f (total 124, joint 43) | PASS (total 82, joint 23) |
| arm_audit roar R | CAP 26/13, WRIST 30f | PASS |
| arm_audit wings R | WRIST 26f (total 127, joint 47) | PASS |
| arm_audit, all other rows | - | identical (no new FAIL) |
| elbow (a), arm_b: abs(az)>90 at flex>60 or az jump >30 | 18/32 clip-arms failing; combo R flip 16f + INV 71f, roar R INV 33f | 14/32; combo, plant, roar, wings R ok |
| elbow (b), arm_audit: CAP >120 at flex>30 | combo R 179 (44f inverted), roar R 124 (13f) | combo 52, plant 35, roar 30, wings 41; 0 frames inverted |
| elbow_gate | FAIL (combo R flip 53/frame) | PASS |
| s22 world turn vs chest (upper arm, forearm, hand, prop line; 45/frame, 30 outside strike windows, spike) | combo R FAIL: hand 122, prop 102, forearm 94 at f49-50 (OVER 3, SPIKE 2: f49 f50 f51 f81) | combo R PASS (max upper 35 f81, fore 26, hand 38 f81, prop 33 f80, all in strike windows); plant, wings, roar R PASS; all 32 clip-arms PASS |
| flipscan (changed clips) | combo R 3 flagged: f49-50 HOLD (hand 122), f81 SNAP (hand 47) | 0 flagged in combo, plant, wings, roar (both arms) |
| wrist s19 (joint 30 / total 85 / flex 40 / dev 25) | combo 37/108/18/18, plant 43/124, wings 47/127, roar 31/108 | all <= 23/83/37/22 |
| hand turn vs forearm (15 / 30 in strikes / 45) | combo 54, 2 frames >45 | combo 27, 0 frames over the limit |
| sword turn per frame, combo | 125 | 47 (f81, authored bash-to-coil) |
| fist to head, combo (min) | 0.238 m (f52) | 0.551 m (f45) |
| CLEAR sword>head, combo | 0.036 m | 0.333 m |
| VISOR combo sword fl | 17 crossing frames | 13 (f50-53 gone; the rest are authored sword poses the arm does not move) |
| VISOR combo sword front | 3 frames, -0.050 | 1 frame (f45), -0.010 |
| VISOR combo sword game2d | 22 frames, -0.151 | 20 frames, -0.149 |
| prop_gate sword through skirt/legs/torso/head/forearm | 0 | 0 |
| prop_gate sword hides face (front) | 0.009 | 0.002 |
| plant / wings / roar visor, clear, prop | - | identical to before (sword exact) |
| trackdiff | - | OK: only R-arm channels in combo, plant, wings, roar; lengths equal |
| probe_cmp (Godot 4.7.2 in-game probe vs numpy FK) | - | PASS: combo 0.08 cm / 0.10 deg, plant, wings, roar, idle 0.00; rests equal, lengths 2.0/1.8/1.8/2.2 s |

Source-only fails in arms this fix does not touch: none in the s22 world-turn gate (all 32 clip-arms PASS before except combo R)
or in flipscan (changed clips).

Pre-existing and unchanged:
- leap R (CAP 11/0, WRIST 62f, def (a) INV 15f);
- L-arm (shield) INVs in def (a);
- the authored sword/shield visor crossings outside the edited frames;
- the wings shield>head 0.058 m.

## Notes for the reviewer
- combo f49-60: the fist travels 0.33 m instead of 2.14 m. The authored path swung the fist out and back through an inverted
  elbow and a 2-frame flip. The new path takes a short, lifted, eased path from the cut's start pose to its end pose. Judge it in
  combo_cut_game_half.gif.
- plant / wings / roar: the elbow sits 28-40 deg off the rest hinge (cap) at the wrist peaks, inside every gate. The wrist
  has to stay inside s19 while the sword is exact.
- Thin margins (all inside the gates): combo wrist flex 37 of 40, dev 22 of 25, total 83 of 85; combo hand turn 27 of 30 at
  f81 (in the strike window); sword to own forearm 3.5 cm at f35 (hold).

## Files
- combo_hold_f024/030/036/041.jpg: the hold.
- combo_cut_f048/050/052/056/060.jpg, combo_cut_strip.jpg (f46-53), combo_cut_{game,close}_{half,slow}.gif: the cut.
- combo_bash_f066/075/078/080/082.jpg, combo_lunge_f099.jpg: the bash, the bash-to-coil and the lunge.
- plant_f038/045/079.jpg, wings_f033/045.jpg, roar_f038/062.jpg: item 2.
- raw/: arm_audit, arm_b (def a), elbow_gate, s22 world turn, flipscan and Blender gates (visor, clear, prop_gate), before
  and after; trackdiff; the combo sword/fist per frame; the grip per frame; grip centre; probe_cmp.

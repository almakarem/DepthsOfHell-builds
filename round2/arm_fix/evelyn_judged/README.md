# Evelyn Judged arm fix, set 1: lunge, bound and sealslam R (branch arm-fix-evelyn_judged)

Handoff item 3 (arm_fix_20261223.md): re-key the inverted right elbows, with no exemptions. This first set covers lunge, bound
and sealslam. Verdict (the f58-70 whip) and twohand follow in set 2, in this same folder.

Before = tripo-rigs ec8a6c43. After = branch arm-fix-evelyn_judged 7999943e (`assets/characters/guardians/evelyn_judged/evelyn_judged_clips.glb`).
Every sheet uses the same frames and cameras before and after:
- `<clip>_strip.jpg`: 6 frames. The rows are BEFORE close-up, BEFORE game camera (38 deg, z8), AFTER close-up and AFTER game
  camera. The overlay shows the elbow bend side (cap), the wrist total and the hand turn per frame.
- `<clip>_clip.gif`: the same 4 views tiled 2x2, every rendered frame at 15 fps.
- `<clip>_allframes.jpg`: every rendered frame, 4 rows, for anyone who cannot play the gif.
- `bound_grip_zoom.jpg`: the sword hand at f48-68, cropped from the close-up camera. Rows: source, the first re-key (the one
  sent for review), and the shipped version (see "Review").

## What changed
- **Only the right arm**:
  - Channels changed: upperarm (with its roll), lowerarm (elbow), wrist / forearm_tw (forearm twist share), hand and handslot.
  - The helpers deltoid, pit, upperarm_tw and elbow_h are re-driven by the rig rules.
  - Bound also gets handslot.r translation keys on its existing channel (the hand slides along the hilt; see "Grip").
- **Unchanged**:
  - No other bone and no fingers changed.
  - Rests, clip lengths and event/hit times are the same.
  - The other 11 clips are byte-identical tracks (raw/trackdiff.txt).
- **The sword does not move**:
  - bound and sealslam: the sword's world pose is exact on every frame (0.00 cm, 0.00 deg).
  - lunge: the hilt and tip paths are exact. The blade rolls up to 1.3 deg about its own long axis, which cannot be seen at
    either camera.
  - Hit read, arcs and silhouettes are unchanged.
- **Elbows**: each one now bends on its natural side all the way through:
  - lunge: was inverted for 27-34 frames, now 0.
  - bound: was inverted for 34-38 frames, now 0.
  - sealslam: was inverted for 20-61 frames, now 0.
  - The upper arm rolls to carry the hand instead. Humeral twist stays within +-75 deg of rest.
- **Grip**:
  - The fist may turn on the grip (a "regrip") only where the clip allows it: bound f6-23 and f65-87; lunge f43-49, f57-69
    and f71-77.
  - The slot is keyed back so the sword stays put. Hand turn is at most 12 deg/frame (bound) and 19 deg/frame (lunge, inside
    its hit window).
  - In bound the hand pivots about the centre of the handle, not the slot point, so the handle stays in the fist through
    the reverse grip (see "Review").

## Gates, before -> after (R arm of the three clips)
| gate | lunge | bound | sealslam |
|---|---|---|---|
| arm_audit verdict | CAP 0/34 -> PASS | CAP 16/34, WRIST 25f -> PASS | CAP 0/20 -> PASS |
| inverted elbow (b) arm_audit: CAP>120 at flex>30 (frames) | 34 -> 0 | 34 -> 0 | 20 -> 0 |
| inverted elbow (a) arm_b: abs(az)>90 at flex>60, or az jump >30 | INV 27f -> PASS | INV 38f, wrist FAIL 25f -> PASS | INV 61f -> PASS |
| wrist s19 joint/total/flex/dev (limits 30/85/40/25) | 3/20/10/14 -> 22/74/37/23 | 30/108/10/15 -> 22/63/35/19 | 13/79/10/10 -> 13/32/17/10 |
| hand turn vs forearm, max deg/frame (15 out, 30 in strikes, 45 never) | 4 -> 19 (in window) | 14 -> 12 | 5 -> 6 |
| flipscan (world flip) flags | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| s22 world turn (upper arm, forearm, hand, prop vs chest; 45 / 30 out of window / spike) | PASS -> PASS (max 32, f39 in window) | PASS -> PASS (max 19) | PASS -> PASS (max 15) |
| elbow_gate (s18) | PASS -> PASS | PASS -> PASS | PASS -> PASS |
| visor / face (FL, FR, front, game, game 2D) | identical (fr gap +2 mm) | identical | identical |
| probe_cmp (Godot vs Blender bones) | PROBE_PENDING | PROBE_PENDING | PROBE_PENDING |

- arm_audit and arm_b: no other row changed in any clip (raw/arm_audit_*.txt, raw/arm_b_*.txt).
- The L shield rows (the approved shield-brace CAP exemption) are untouched.
- s22 world turn on every Evelyn Judged clip in the source finds two fails: verdict R f65 (forearm 69 deg/frame) and twohand
  R f104 (forearm 47 deg/frame). Both are in arms this fix re-keys (set 2). No untouched arm fails (raw/world_turn_*.txt).
- Pre-existing and unchanged: the authored sword/shield visor crossings in the FL/FR/front views and the shield game-2D
  crossings. The arm fix does not move either prop.

## Review
One independent reviewer saw only the sheets.
- lunge: ship. Sealslam: ship. Both read better at the game camera.
- bound, first re-key: ship with notes.
  - Finding: at f48-68 (close-up only) the reverse grip showed the leather handle lying over the back of the gauntlet.
  - Cause: the grip turn pivoted about the slot point, which slid the handle about 7 cm relative to the fist.
  - Fix: the turn now pivots about the handle's centre. The hand slides up to 6.8 cm along the hilt, the sword stays
    exact, and every gate still passes.
- bound, re-review: **ship**.
  - Close-up: the gauntlet now closes over the grip from f48 to f68, and f68 is the cleanest frame.
  - Game camera: same as before, nothing worse.
  - Note: the pommel now shows as a small pale knob past the fist at f48-64 in close-up, natural for this sword.
  - The re-reviewer asked about the hand turn around f72-80. Per frame it is 3-9 deg (smooth, no pop).

## Files
- lunge_{strip.jpg, clip.gif, allframes.jpg}: f34-64 (hit f40). Strip frames 38, 44, 48, 52, 56, 62.
- bound_{strip.jpg, clip.gif, allframes.jpg}, bound_grip_zoom.jpg: f20-80. Strip frames 24, 36, 48, 56, 64, 76.
- sealslam_{strip.jpg, clip.gif, allframes.jpg}: f46-106. Strip frames 50, 62, 74, 86, 94, 102.
- raw/: arm_audit, arm_b, flipscan, elbow_gate and world-turn output before and after; the visor comparison; trackdiff.
- The solver and gates are on the branch: tools/character_fit/armfix_evelyn_judged/. run.sh rebuilds the glb from
  ec8a6c43; wturn_ej.py is the s22 world gate; probe.tscn / probe_cmp.py are the Godot probe.

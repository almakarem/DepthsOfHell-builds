# Lucia arm fix (round 2): before / after

Branch `arm-fix-lucia` (from tripo-rigs ec8a6c43). Nothing is merged. **AMSA decides** both the clips and the mesh.

## Contents

- `sheets/`: before/after sheets.
  - BEFORE is the source clips with the original mesh. AFTER is the fixed clips with the fixed mesh. Both use the same frames and the same cameras.
  - The cameras are the game camera (38 deg pitch, z 8) and close-ups from the arm's side (`close`) and from behind (`closeb`).
- `video/`: `<clip>_game.mp4` and `<clip>_close.mp4`, BEFORE on the left and AFTER on the right. They are built from every 3rd frame and play at 20 fps, which is real time.
- `gates/`: the raw outputs of every gate, before and after.

Sheets by subject:

| What | Sheets |
|---|---|
| Inverted elbows, R arm | `starfall_R`, `eclipse_R`, `dive_R` |
| Inverted elbows, L arm | `L_starfall`, `L_kneel`, `L_standup`, `L_feathers`, `L_shard` |
| Wrist over-rotation fixed by a reverse grip | `kneel_R`, `standup_R`, `feathers_R` |
| Every frame of each reverse-grip turn | `twirl_*_a/_b` (the fist from 3 sides and the whole sword) and `twirl_*_game` (game camera) |
| Shard (elbow only) | `shard_R` |
| Wrist deviation | `lance_R`, `constellation_R`, `tilt_lance`, `tilt_constellation` |
| The tilt choice | `tilt_3way_lance_f048`, `tilt_3way_constellation_f018`: source, (a) shipped, and (b) the alternative, each at the game camera and in close-up |
| Mesh | `mesh_audit` (the mesh-audit tool's views), `mesh_ingame` (idle/walk/raised poses), `mesh_raised_arms` (the fixed clips, only the mesh differing), `mesh_twin_options` (what each backing layer does) |

## What changed

Only arm bones changed. Clip lengths, hit and event times, and the blades' arcs are kept, and no rest pose changed.

1. **Inverted elbows (both arms).**
   - The upper-arm roll and elbow swivel were re-keyed where the elbow bent the wrong way, with the hand's world pose kept. Affected: starfall R (100 frames), eclipse R (71), dive R (38, with its 58 deg/frame pop), kneel/standup/feathers R, run R, and the L arm in starfall, kneel, standup, feathers and shard.
   - Two-bone IK then puts the sword back where the source had it.
2. **Wrist total pronation on kneel, standup and feathers R (159 / 162 / 128; limit 85).**
   - The hand takes the sword in a reverse grip. The sword turns 180 deg in the hand in 16 frames: kneel f8-24, standup f33-49 back to the normal grip, feathers f26-42 into the reverse grip and f60-76 back out.
   - The blade line is kept, so at the game camera the sword's path is the source's.
   - Total pronation is now 72 / 73 / 75.
3. **Wrist deviation on lance R (55) and constellation R (61).**
   - The sideways bend moves into a palm-plane tilt of the grip, so the blade keeps its world line. Deviation is now 16 / 16.
   - The tilt eases in and out over 10-16 frames at no more than 6.7 deg/frame.
4. **Shard R (total pronation 93).** The elbow alone fixes it, with the hand and the sword exactly the source's (blade line 0.0 deg, roll 0.0 deg). Total pronation is now 83.
5. **The fist sits where the source holds the grip.**
   - In the reverse grips and the palm tilt, the hand slides along the hilt (translation keys on `handslot.r`) and the arm follows by IK. The sword stays exactly where it was.
   - Fist position on the grip: `gates/fist_on_grip_*.txt`, now 0.0 cm off the source's.
6. **One-frame world turns.**
   - Dive f44-46 (both arms): the source's flip is smoothed out. The sword no longer grazes her head: the least blade-to-head distance goes from 0.2 cm to 10.5 cm.
   - Constellation R f17/20: a jerk that the IK step had added is smoothed.
7. **Forearm twist (share 0.85) on all 16 clips.** It spreads the roll along the forearm skin (guardian_lessons 18), so JOINT stays at 24 or below. The hand's world pose is unchanged.
8. **Mesh.** Primitives are only added. Nodes, skins, inverse bind matrices, images and the body/hands primitives are byte-identical.
   - **(a) Armpit / inner-breastplate backing in the breastplate tone.**
     - An inward one-sided layer covers the plate where it is seen from inside.
     - An outward layer covers the dark mail of the armhole that a raised arm opens. It skips the brown straps, the belt edge and everything below 1.45 m.
   - **(b) The L forearm slivers inside the gauntlet are restored**: 8 raw faces, 255.6 cm², and the audit's L forearm loss drops from 688.5 to 432.9 cm².

## Gates (every frame, source -> after)

All 32 per-clip arm rows are in `gates/arm_gates_before_after.md`. Target rows:

| clip / arm | arm_b | elbow INV frames | pop | JOINT | TOTAL (<=85) | flex (<=40) | dev (<=25) |
|---|---|---|---|---|---|---|---|
| starfall R | FAIL -> PASS | 100 -> 0 | - | 10 -> 24 | 67 -> 83 | 14 -> 34 | 15 -> 21 |
| eclipse R | FAIL -> PASS | 71 -> 0 | - | 10 -> 24 | 67 -> 82 | 17 -> 26 | 28 -> 19 |
| dive R | FAIL -> PASS | 38 -> 0 | 58 deg/frame -> none | 23 -> 24 | 95 -> 82 | 15 -> 24 | 7 -> 19 |
| kneel R | FAIL -> PASS | 13 -> 0 | - | 84 -> 21 | 159 -> 72 | 7 -> 30 | 2 -> 24 |
| standup R | FAIL -> PASS | 13 -> 0 | - | 84 -> 21 | 162 -> 73 | 7 -> 30 | 2 -> 23 |
| feathers R | FAIL -> PASS | 7 -> 0 | - | 47 -> 22 | 128 -> 75 | 17 -> 24 | 4 -> 13 |
| shard R | FAIL -> PASS | 0 -> 0 | - | 16 -> 24 | 93 -> 83 | 8 -> 18 | 4 -> 9 |
| lance R | FAIL -> PASS | 0 -> 0 | - | 10 -> 19 | 67 -> 67 | 12 -> 22 | 55 -> 16 |
| constellation R | FAIL -> PASS | 0 -> 0 | - | 10 -> 19 | 67 -> 67 | 27 -> 27 | 61 -> 16 |
| run R | FAIL -> PASS | 2 -> 0 | - | 12 -> 20 | 78 -> 68 | 6 -> 6 | 2 -> 2 |
| starfall / kneel / standup / feathers / shard L | FAIL -> PASS | 64 / 21 / 26 / 29 / 5 -> 0 | - | 0 -> 17-24 | 5-15 -> 60-81 | 8 -> 8 | 18 -> 18-22 |

- **arm_b:** 15 of 32 clip-arms failed before, 0 after.
- **arm_a:** 32 of 32 PASS after.
- **elbow_gate:** PASS.
- **trackdiff:** PASS (arm channels only, same lengths).
- **World turn (the exact section-22 rule):**
  - What it covers: the upper arm, forearm, hand and blade line, each against the chest, every frame.
  - The limits: 45 deg/frame anywhere, 30 outside the strike windows (hit -0.2/+0.1 s, whoosh ±0.1 s), and a turn over 20 deg that comes back within 1-3 frames to within half of itself counts as a spike.
  - Before: 3 frames over 45 deg and 3 spikes, all at dive f44-46. After: 0 over 45, 0 over 30 outside the windows, 0 spikes.
  - Output: `gates/worldspace_*.txt`.
- **flipscan (handoff/tools/arm_audit/flipscan.py):** before, 1 FLIP (dive R f45). After, 0 flags on all 32 clip-arms.
- **Prop clear** (blade to head, 8 cm minimum): 0.2 cm before (dive), 10.5 cm after.
- **Visor / face** at FL, FR, front and the game camera, plus 2D:
  - Every row is the same as the source or better. Dive's front, game and 2D crossings are gone.
  - The one exception: starfall FL, a row the source already fails, goes from 3 frames to 4 at the clip start (f2-6), 2 cm shallower.
- **Prop gate:** 0 frames under the floor. The blade crossing body regions (information, `gates/prop_gate_before_after.txt`) was already common in the source. After the fix there are a few more frames against the left arm or hand: dive hand_l 3 -> 8 (f37-48), standup arm_l 4 -> 7, starfall arm_l 6 -> 8, kneel arm_l 2 -> 3. Other regions are the same or fewer.
- **Grip check:**
  - Hand vertices inside the handle: 69 in the source.
  - Up to 205 on the reverse-grip turn frames.
  - 115-116 in the lance/constellation tilt holds.
- **In-game probe** (Godot vs Blender): queued for the shared Godot lock. The result goes here when it runs.
- **Mesh audit:**
  - The L forearm loss drops from 688.5 to 432.9 cm².
  - Raw area removed drops from 7564.6 to 7309.0 cm².
  - The alignment to the raw model is 2.87 mm.
  - The inverse bind matrices are unchanged.

## Known residuals (for AMSA)

1. **Grip tilt in lance and constellation is a close-up-only trade-off for the wrist.**
   - In the holds the handle sits 23-37 deg (lance) and up to 41 deg (constellation) out of the fist's grip line, below the curled fingers.
   - Locking it in the fist line would leave the source's 55-61 deg sideways wrist bend, which fails the gate and can show at game distance.
   - The elbow swivel alone only reaches 46/54. The `tilt_3way_*` sheets show source, (a) shipped and (b) locked, at the game camera and in close-up.
2. **Reverse-grip turns.**
   - At the game camera they read as the blade turning over; the blade line is kept.
   - In close-up a rigid fist turns about the hilt and the handle passes through the closed fingers mid-turn. The fingers are not animated, since finger bones were out of scope.
   - The held reverse grip itself is clean (0 deg off the fist line).
   - The kneel/standup hands are mostly hidden behind the tasset in close-up.
3. **L forearm sliver.**
   - Fixing the L elbows with the hand held raised the L total pronation to 60-81 (passes 85).
   - On the highest frames (for example feathers f38), a thin sliver shows under the L bracer in close-up. It shows with the source mesh too, and it can't be seen at the game camera.
4. **Feathers L elbow**, f28-37: a small dark hollow at the game camera (independent reviewer).
5. **Mesh backing.**
   - In raised-arm close-ups the backing reads flat, with jagged edges, where the dark hole used to be.
   - In idle/walk close-ups the armhole's dark mail turns flat grey, with a few light flecks by the side-strap buckle.
   - At the game camera, idle/walk look the same as the source.
   - `mesh_twin_options` shows the alternative: the inward layer only. That gives no visible arms-down change, but it also leaves most of the raised-arm dark armpit.
   - The L forearm slivers are inside the gauntlet, so they barely show by design. 4 islands of 5 cm² or more stay removed (5 before).
6. **Dive f45-46:** the blade line differs from the source by up to 19 deg, which is where the source's one-frame flip was removed.
7. **Scope notes.**
   - The forearm twist was applied to all 16 clips (forearm_tw, wrist and hand only).
   - The arm helper bones (deltoid, pit, upperarm_tw, elbow_h) are keyed with the upper arm.
   - `handslot.r` rotation and translation are keyed in kneel, standup, feathers, lance and constellation.

## Reviews

**Self-review (section 13), all checks re-run on the final files:**

- every-frame gates
- before/after renders
- the world-turn rule
- the handle against the fist line
- the fist on the grip
- the recipe rebuild

**One independent reviewer flagged five points; what changed for each:**

| Reviewer finding | Response |
|---|---|
| (a) The backing poked through the breastplate sides and straps in arms-down close-ups | The outward layer now leaves out straps, belt and lower faces. Flat grey mail plus a few flecks remain in close-up (residual 5). |
| (b) The shard blade roll showed at the game camera | Shard is now fixed by the elbow, with the blade exact. |
| (c) The handle ran through the hand | The fist was slid back onto the source's grip position, and the sword kept exact. Mid-turn overlap remains (residual 2). |
| (d) Small gate shifts | Re-measured above. |
| (e) Scope | Noted above. |

## Rebuild

`tools/character_fit/lucia_armfix/build.sh` runs every step with its settings. Starting from the kept step-1 outputs, it rebuilds both shipped files byte for byte.

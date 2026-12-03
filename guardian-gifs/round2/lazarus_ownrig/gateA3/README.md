# Lazarus, gate A3 (rig p22, branch `tripo-rigs-lazarus`)

**Plain status.** This pass answers the A2 review (28 rejects, 25 minor faults).
- Some rejects are fixed in the rig.
- Some are answered by lowering a cap to what is clean at 3x.
- The props-at-the-skull rejects are answered with measured clearances and a proof page (the "skull hits" are the prop in front of the skull in that view, not through it), plus clip rules for the poses that really do come within 5 cm.
- **Not everything is clean.** "Still wrong" at the end lists what remains, plainly.

## How to read the pages

- Every page comes from `gate_a.py` on the final rig, 700 px tiles, back faces culled, JPG q90.
- Tile references are `page, column c (0 = rest), row r` in the views order printed on the page.
- On left-arm, left-hand and left-leg sheets the shield is hidden in the views it blocks (`side`, and `game` on the hand pages). The tile label then says `(shield hidden: it blocks this view)`. The shield stays in every other view, so prop contact is still visible, and it is measured by the probe.
- Elbow and knee caps are now shown at their **measured** angle (`at_measured`: the aim is found so that `helpers_drive.measure` gives the cap). Labels read `elbow 100 (measured)` and `knee 95 (measured)`.

## Joint caps (in the glb)

| Joint | A2 | A3 | Why |
|---|---|---|---|
| shoulder raise | 160 | 120 | the humerus head ran into the acromion |
| shoulder back | 50 | 35 | the head left the socket |
| arm in (across) | 60 | 30 | at 40–60 the knot came in front of the forearm |
| elbow (measured) | 145 | 100 | the right forearm went into the ribs; the axe came within 5 cm of the skull past it |
| knee (measured) | 125 | 95 | the tibia sank into the condyles |
| hip forward | 60 | 45 | belt void, side panels as boards |

Unchanged: hip back 35, hip out 40, wrist 60, forearm roll 130.

## Reject by reject (A2 finding index, what was done, which tile proves it)

### Grips and hands

**0, 1 — axe grip.** Fixed, with one exception. The fingers close round the haft: every phalanx centre is 0.7–1.7 cm off the haft's surface (`fit_grip`, re-solved on p22).
- Proof: `hands_r_3x` c1 r0 (front), c1 r3 (game), `18_hand_r` c0 r2/r3, `before_after_1_grips`.
- **The thumb is not over the index.** See "Still wrong" 1.

**2 — shield grip on the bar's end cap.** Fixed. `fit_grip` (HANDLE) now also slides the bar along itself so the fist sits on the leather wrap (moved 6.8 cm).
- Proof: `hands_l_3x` c1 r0/r1/r4 (front, back, from inside), `before_after_1_grips`.

**4 — phalanges float apart in a curl.** Fixed. Each finger bone's base now starts just inside its parent's round head (0.15 of the parent's radius past the pivot, not 0.6 radius plus a gap), so a curl rolls it round the head.
- Proof: `hands_r_3x` c12, c13 r0; `hands_l_3x` c12 r0.

**5 — left thumb bends backwards; empty fist.** Fixed. The thumb's hinge sign is now chosen so it closes toward the fingers on both hands, and both grips were refitted.
- Proof: `before_after_2_roll130_thumb` (left thumb curl and empty fist, top A2, bottom A3); `hands_l_3x` c11, c12.

**7, 8 — roll ±130.**
- *Partly fixed.* The wrist gap was widened (0.8 cm) so the carpal dome no longer sits inside the forearm ends.
- *Proof.* `hands_l_3x` c8, c9 r0/r1; `before_after_2` (left roll +130, back).
- *Not fixed.* On the right hand the forearm's wrap strands still cross the palm at roll ±130 (`hands_r_3x` c8 r0). The strands ride the forearm and pass through the modelled hand. See "Still wrong" 2.

### Shoulders

**12, 13 — left shoulder: head out of the socket, acromion and clavicle through it.**
- *Rig fix.* The shoulder joint is now at the centre of a sphere fitted to his own humerus head. It was 3 cm lateral, so the head orbited out of the socket. The elbow, knee and ankle were moved to their bone-end centres the same way.
- *Caps.* Lowered to what is clean at 3x: raise 120, out 120, across 30, back 35.
- *Proof.* `shoulder_l_3x` c3–c7, all rows; `before_after_3_shoulder` (same tiles: before at the old caps, after at the new ones).

**15 — right shoulder, raise 60: the axe blade at the shoulder.**
- *Measured.* The axe is 0.67 m from the skull. The prop-to-body overlap (triangle pairs, own hand and forearm left out) is 0.
- *Explanation.* The blade lies in front of the shoulder in the front view. Proof: `props_probe.txt` "r raise fwd 60"; `shoulder_r_3x` c1 r2 (side) shows the gap.

### Props at the skull (16–20)

The probe is rebuilt (`props_probe.txt`). For every pose it now prints:
- overlaps prop-to-body and axe-to-shield;
- the clearance from each prop to the posed skull (every head vertex);
- every measured joint angle of both arms.

The A2 probe never measured skull distance. Its right-arm rows printed only left keys.

| Finding | Pose | Clearance to the skull |
|---|---|---|
| 16 | r out 110 | axe 0.81 m |
| 17 | r up 140 | axe 0.37 m |
| 18 | r across 60 | axe 0.49 m (now beyond the across cap of 30) |
| 19 | l up 140 | shield 0.14 m (now beyond the raise cap of 120) |
| 20 | l out 160 | shield 0.20 m (beyond the cap) |

In those tiles the prop lies **in front of** the skull along that view's line, not through it.
- Proof: `props_head_clearance` c1–c5. Each flagged pose is shown from the flagged view and from **top**, front and both sides. The top row shows the gap.

**Clip rules: poses that really come within 5 cm.** Each rule was proved by the probe's hand-turn sweep and shown on `props_head_clearance`.

| Pose | Clearance before | Rule | Clearance with the rule | Proof |
|---|---|---|---|---|
| Right arm, upper arm forward 110, elbow bent 70 (measured raise 110, elbow 48) | axe 0.016 m | forearm roll between -60 and -120 | ≥ 0.38 m (-90: 0.39 m) | `props_head_clearance` c9 |
| Right elbow with the arm hanging, measured elbow 98 (the cap is 100) | axe 0.050 m | forearm roll -60 to -120 when the elbow passes 90 | ≥ 0.44 m | `props_head_clearance` c6 (no roll, 5 cm) and c7 (roll -90) |
| Left arm, upper arm forward 110, elbow bent 70 | shield 0.048 m | forearm roll -60 to -120 | 0.31 m at -90 | `props_head_clearance` c10 |
| Left elbow past measured 113 (beyond the cap) | shield into the upper arm / chest (53–87 overlaps) | elbow cap 100 | — | — |
| Both arms up-and-in | axe-shield 206 overlaps at half the gate pose; 586, with the shield 0.9 cm off the skull, at the full pose | never together | — | — |

**21 (minor), 46, 47.**
- Shield and skull at `elbows 140` / `both overhead`: the shield is 0.17 m off the skull at elbows 140, and 0.34 m at both overhead.
- Elbows 140 is beyond the new elbow cap.
- At elbows 140 the probe shows shield-to-body overlap (66), so it is out of range.

### Noose

**22 — knot in front of the forearm at across 60.**
- *Cap.* `arm_in` lowered to 30, which the reviewer passed. At 40 the knot still showed in front of the right forearm.
- *Proof.* `noose` c3, c4, c5 (r across 30 = cap, both across 30), with the props hidden on this page; `before_after_5_noose`.

### Rope springs

**8 (springs).**
- *Fixed.* `helpers_drive.rope` reset the rope chain to rest before returning, so every swing pose was drawn as rest. It now returns before the reset when the noose is pressed.
- *Proof.* `20/21/22_spring_rope_n_*`: the swings differ from rest by 6.8–10 grey levels on average (A2: 0.01); `before_after_7_springs`.

### Trunk and skirt

**25, 26 — chest bend 25, trunk twist ±25: void slits at the belt.**
- *Partly fixed.* The cloth between the belt and the ribs is graded hips → chest by height (z 1.30–1.46), so the apron no longer lifts off the belt in a black slit.
- *Proof.* `trunk_2x` c1, c3, c4.
- *Not fixed.* The under-skirt's darker inner faces still show under the belt at bend 25 and twist 25, and the apron's edge shards remain. See "Still wrong" 3.

**28, 29 — hip forward 60: void under the belt.**
- *Cap.* Hip forward lowered to 45.
- *Proof.* `hip_l_3x` and `hip_r_3x` c1 at 45.

**30, 31, 32 — side panels as rigid blades; under-skirt smeared.**
- *Partly fixed.* The panel swing cap went back from 45 to 35, and the hip forward cap is 45.
- *Not fixed.* The side panels are still rigid boards when the thigh goes far forward or back, and in the squat and kneel (`skirt_l_leg` c8, c9, rside/lside). See "Still wrong" 4.

### Legs

**33 — knee 125: tibia into the condyles.**
- *Rig fix.* The knee is now at the condyles' fitted centre.
- *Cap.* Knee lowered to 95 measured.
- *Proof.* `knee_ankle_l_3x` and `knee_ankle_r_3x` c3 (knee 95 measured), r2 side.

**35 — foot toes up / down: the foot melts, the heel pops, the tibia goes into the talus.**
- *Partly fixed.* The ankle is now at the talus dome (0.17, 0.065, 0.10).
- *Proof.* `knee_ankle_l_3x` c5–c8, r2. The tibia now sits on the talus.
- *Not fixed.* The leg-wrap strands still flick at the ankle. See "Still wrong" 5.

**39 — right elbow 120/145: forearm into the ribs.**
- *Cap.* Elbow lowered to 100 measured.
- *Proof.* `elbow_r_3x` c3 (100 measured), r3 (game).

### Probe

**48, 50 — probe broken.** Fixed as described under "Props at the skull". `props_probe.txt` is from the final rig.

### Before/after pages

**51 (before/after not like for like).** Redone. Every pair is the same page, tile and view, before (A2, p17) and after (A3). Where a cap changed, the label says so (`before_after_3`, `before_after_5`).

**Page rule (shield blocking).** Fixed as described under "How to read the pages". The left-hand pages also carry a view from his inner side (`hands_l_3x` r4).

## Minor findings

- **Done:**
  - 3: the hanging digit is the open finger on the fingers sheet; the grip now uses all four.
  - 6, 9: the empty fist and thumb overlap are improved by the new thumb hinge.
  - 11: views now show the left hand.
  - 14: tatters at across and back are shown at the new caps.
  - 49: the both up-and-in body count is in the clip rules above.
- **Open:** 10, 23, 24, 27, 34, 36, 37, 38, 40–45. The open ones are summarised in "Still wrong".

## Still wrong (plainly)

1. **Thumbs.**
   - They close round the haft beside the index and lie on its surface (0.4–1.8 cm off it).
   - They do not cross over the fingers onto the index.
   - The fit term that pulls the tip onto the index cannot reach it from the thumb's base.
2. **Right wrist at roll ±130.** The forearm's wrap strands cross the modelled palm. The forearm ends are still the Tripo 8-sided prisms, so they read as octagonal plates end-on.
3. **Trunk at bend 25 and twist ±25.** The under-skirt's dark inner faces show under the belt, and thin apron edge shards remain. There is no spine or trunk cap in `joint_caps` (`helpers_drive.measure` has no trunk angles). Clip rule: keep the spine plus chest bend at 15 or less and the twist at 15 or less until a trunk cap exists.
4. **Skirt side panels.** They read as rigid boards in the squat and kneel and at the hip limits. The cloth is cut into hinged panels, not draped.
5. **Leg wraps, shirt tatters and hair cards.** Thin strands still flick out at the knee, ankle and shoulder. The hair cards on the nape and the dark occiput crack are present at rest (the asset).
6. **Jaw.** The mandible's hinge shows a dark gap at turn ±45 (`skull_2x`).
7. **Distal humerus.** It is low-poly, with a seam band at the elbow (`elbow_l_3x`).
8. **Hip joint.** It cannot be judged directly: the apron covers it.

## Tests

Godot re-import was run, then `--only=guardian_tripo,joint_lock,held_stow,own_clips_only,skinning,mob_models,first_circle_guardians,guardian_clips,clip_events`: ALL TESTS PASSED.

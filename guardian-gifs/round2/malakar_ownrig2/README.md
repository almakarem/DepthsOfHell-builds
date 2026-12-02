# Malakar's own rig, proof 2 (after the coordinator's review of proof 1)

No clips are re-keyed and nothing is installed. The rig is built by `tools/character_fit/rig_a.py`.

## Changes since proof 1

1. **Shoulder**
   - Clavicle:
     - It is driven by `helpers_drive.clavicle`. Past 60° of raise it turns a third of the extra angle toward the arm, capped at 35°, and lifts the top of the deltoid and the trapezius.
     - The upper arm keeps the direction the clip gave it.
     - The old gmoves keyed clavicle is switched off for this rig, so the lift is not added twice.
   - Subdivision:
     - The shoulders, armpits, elbows, wrists and knees were cut in four before weighting; UVs are kept.
     - Vertices within 0.30 of his shoulder joint went from 318 to 1207. The whole mesh went from 8074 to 11574.
   - Armpit, pec and lat:
     - There is no hard split here now. The arm's mask is blurred over the skin round the shoulder (about 0.1 wide).
     - The blend lies on the trunk side, so the arm keeps all of its own skin and volume.
     - The jagged flap is gone.
2. **Kilt**
   - It is now hinged panels on the belt: `kilt_f`, `kilt_l`, `kilt_b` and `kilt_r`.
   - The cloth is cut where two panels meet.
   - Every piece riding on the kilt is bound 100% to its panel's bone: pouches, plates, studs, straps, ring, knife and hem tatters.
   - Each panel swings out by the least turn that keeps its width clear of the thigh and shin capsules (radius plus 0.03).
     - Front and back panels swing straight out.
     - Side panels swing whichever way the leg pushes them.
   - The skirt paint had reached down onto his boots. It was dropped there.
3. **Both sides are shown.** `range/` has `_l` and `_r` for every pose.
4. **Caps**
   - They are written into the rig: `JOINTS["malakar"]["caps"]` in rig_a.py, exported into the glb as the armature's `joint_caps`.
   - The clip builder refuses any key beyond them. `helpers_drive.check` raises `CapError`, both from `clips.Poser.snap` and from `gmoves._snap`.
   - Shoulder raise and hip swing are measured from straight down. Elbow, knee, wrist and roll are measured from their rest bend.

| Joint | Cap |
|---|---|
| Shoulder raise | 120 |
| Shoulder back | 30 |
| Elbow | 140 |
| Forearm roll | 80 |
| Wrist | 35 (the 30° test pose measures 34) |
| Hip forward | 60 |
| Hip back | 30 |
| Hip out | 35 |
| Knee | 110 |

5. **Fixed in passing:** the importer gave the upper arm and thigh stub lengths. The twist bones sat at the bone's own head, and a glb importer guesses a bone's length from its children. The clip tools' two-bone IK uses those lengths, so the old clips posed garbage on the new rig. The twist bones now sit on the limb's line at its far joint. The twist is the same, and the imported lengths now equal the joints.

## Files

- `range/<bone>_<side>__<pose>__<view>.jpg`: rest on the left and the pose on the right, 600 px each, in front, back and side views, for both sides.
  - Shoulder: forward 100 with the elbow bent, up 120 with the elbow bent, out 90, back 30.
  - Elbow: 0, 90, 140.
  - Roll: ±80.
  - Wrist: ±30.
  - Hip: forward 60, out 35.
  - Knee: 110 (thigh forward 45, shin folded 110 behind it).
- `combined/`: two clip keys from the current clip definitions (`gmoves_c1`), posed on the new rig, 700 px close-ups of the right shoulder in front, back and side views and from the game camera (ortho, pitch -38°, yaw 45°):
  - the shoulder-carry idle (`malakar_idle` at 0.0);
  - the chop's highest frame (`malakar_chop` at 0.29).
  - `angles.txt` gives each joint's angle against its cap.
- `kilt/panels_by_bone__*.jpg`: each vertex coloured by its kilt panel bone, front/back/side.
- `girth.txt`: girth in every pose, both sides. The worst change is -2%.

## Not clean yet, shown plainly

1. **Lat crease.** A curved crease runs down his side under the raised arm. See up 120 and forward 100 from the side, and much more at the chop's top frame from the side. The armpit has no flap, but the lat still folds.
2. **Kilt shard.** In the side views at hip forward 60 and knee 110, a long thin shard runs from the belt toward the foot. The panel itself lies over the thigh. The shard looks like a few cloth or tatter vertices still tied to the leg. Not traced yet.
3. **Side panel lifts like a wing in the knee-110 stride.** The shin folds back through the side and back panels' space, and the solver swings the panel up to clear it (front view of knee 110).
4. **His current clips break the caps,** so they must be re-keyed. That waits for your go. The worst values:

| Joint | Cap | Worst in current clips |
|---|---|---|
| Forearm roll | 80 | about 120 |
| Hip forward | 60 | up to 77 |
| Shoulder raise | 120 | 133 (chop) |
| Hip back | 30 | 34 |
| Idle right wrist | 35 | 42 |

   The left wrist reads 144 at the chop top, which looks like a measuring error for the left fist on the haft. Not checked yet.

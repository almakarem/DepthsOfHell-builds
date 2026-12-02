# Malakar's own rig, proof 3 (after review 2)

No clips are re-keyed and nothing is installed. The rig is built by `tools/character_fit/rig_a.py`.

## What changed

1. **Skin weights**
   - Bone heat on an even voxel proxy (smoothed 30 passes there, carried over by nearest surface point) now decides only the arm-versus-trunk share. The limb cores stay rigid.
   - The whole deltoid now belongs to the arm. Its back half had been weighted to the chest, which tore at only 45°.
   - His scars are closed into the skin mask.
   - Chain weights are off his finger skin.
2. **Edge report** (range tool, `EDGES=1`). Per skin edge it measures:
   - the per-face principal strain jump against the neighbouring face (the teeth gate, 0.25);
   - new folds over 50° outside the elbow, armpit and knee pits;
   - raw stretch, as information only.
   - The offending edges are lit in `edges/*.jpg`: red for a strain jump, yellow for a new fold.
3. **Correctives were measured and dropped**, because neither paid for itself:
   - shoulder at 120: teeth 436 → 360, but folds 42 → 66 and deltoid girth -3% → -12%;
   - elbow at 140: no measurable gain (teeth 129 → 124, folds 17 → 18).
4. **Eight bone influences per vertex**, exported as JOINTS_0 and JOINTS_1.
   - The helpers need up to six. Four were dropping blend weights.
   - **The game must read JOINTS_1.** Godot 4 imports it as eight bone weights. Please confirm in game.
5. **Hands**
   - Ajvar's hands are gloved claws, so I modelled bare hands instead: metaball palm, four fingers in three phalanges, and a thumb, in his own forearm skin texture.
   - Bones are named as Ajvar's (`finger_1`, `finger_2`, `thumb_1`), so HandGrip closes them.
   - The four fingers share `finger_1` and `finger_2`.
   - The hand slot sits in the closed fist's hollow (`rig_a.HAND["slot"]`). The grip angles are in `rig_a_grip.py`: 70 / 110 / 40.
6. **Legs**
   - The Tripo trousers above the boots were open boxes. They are removed and replaced by modelled thighs, knees and shins in his trouser leather, running into the boots.
   - The long beam was boot pieces weighted to the hips. Fixed: his legs are now exactly the modelled legs plus the boots.
   - The hem-to-shin spikes were Tripo faces joining the back hem to the trousers. Those faces are opened, and no weight crosses between kilt and leg.
7. **Kilt**
   - Each panel has a second hinge halfway down, so it drapes over the thigh.
   - Each hinge's swing is capped at 35°.
8. **Leg caps** (in the glb's `joint_caps`; the clip builder refuses keys beyond them):

| Joint | Cap |
|---|---|
| Hip forward | 40 |
| Hip back | 25 |
| Hip out | 30 |
| Knee | 70 |

   The shoulder caps stay: raise 120, back 30. The other arm caps are unchanged: elbow 140, roll 80, wrist 35.

## Files

- `range/`: rest on the left and the pose on the right, both sides, front, back and side, at full size.
- `edges/`: the same poses with offending edges lit, plus `edges_l.json` and `edges_r.json`.
- `girth_l.txt` and `girth_r.txt`.
- `hands/`:
  - `grip_<side>_*`: the haft cylinder (radius 0.034) in each closed fist.
  - `open_*`: the open hand.
  - `malakar_idle__0.0__hand_*` and `malakar_chop__0.29__hand_*`: both hands in the current idle and chop-top keys, front, back, side and game camera.
- `legs/`: stride extremes at the caps (contact and passing), front, back, side and game camera.
- `combined/`: right-shoulder close-ups of the idle and the chop top.

## Gates

**Girth** (worst, either side): deltoid -3%, mid upper arm 0%, forearm -9% (roll ±80 and the wrist poses), thigh 0%. **Passes.**

**Edge numbers** (teeth gate 0.25, folds over 50°, raw stretch for information):

| pose (l) | teeth (strain jump>0.25) | worst jump | new folds>50 | worst raw stretch | edges >2.5 |
|---|---|---|---|---|---|
| arm_fwd100e | 410 | 3.69 | 58 | 3.35 | 14 |
| arm_up120e | 448 | 3.69 | 48 | 3.76 | 30 |
| arm_out90 | 212 | 3.69 | 9 | 2.93 | 4 |
| arm_back30 | 28 | 3.69 | 22 | 1.57 | 0 |
| elbow0 | 14 | 3.69 | 8 | 1.42 | 0 |
| elbow90 | 83 | 3.69 | 20 | 2.22 | 0 |
| elbow140 | 129 | 3.69 | 20 | 2.69 | 1 |
| roll+80 | 111 | 3.69 | 18 | 2.20 | 0 |
| roll-80 | 113 | 3.69 | 26 | 2.13 | 0 |
| wrist+30 | 206 | 11.89 | 44 | 2.85 | 9 |
| wrist-30 | 224 | 9.49 | 45 | 2.93 | 16 |
| hip_fwd40 | 176 | 8.20 | 21 | 40.94 | 47 |
| hip_out30 | 57 | 4.94 | 3 | 22.39 | 15 |
| knee70 | 254 | 5.29 | 36 | 29.25 | 25 |
| walk_contact | 216 | 7.07 | 34 | 58.91 | 62 |
| walk_pass | 280 | 6.32 | 42 | 34.22 | 43 |
| pose (r) | teeth (strain jump>0.25) | worst jump | new folds>50 | worst raw stretch | edges >2.5 |
|---|---|---|---|---|---|
| arm_fwd100e | 396 | 1.52 | 52 | 3.35 | 14 |
| arm_up120e | 436 | 1.88 | 42 | 3.76 | 30 |
| arm_out90 | 200 | 1.38 | 3 | 2.92 | 4 |
| arm_back30 | 24 | 0.50 | 16 | 1.57 | 0 |
| elbow0 | 13 | 0.50 | 5 | 1.43 | 0 |
| elbow90 | 81 | 0.98 | 17 | 2.22 | 0 |
| elbow140 | 129 | 1.48 | 17 | 2.69 | 1 |
| roll+80 | 109 | 1.02 | 25 | 2.13 | 0 |
| roll-80 | 109 | 0.96 | 15 | 2.20 | 0 |
| wrist+30 | 201 | 1.26 | 44 | 2.79 | 9 |
| wrist-30 | 229 | 2.65 | 41 | 3.62 | 10 |
| hip_fwd40 | 166 | 18.30 | 24 | 36.56 | 24 |
| hip_out30 | 53 | 10.84 | 4 | 19.78 | 9 |
| knee70 | 282 | 14.20 | 40 | 28.06 | 8 |
| walk_contact | 200 | 26.46 | 43 | 52.57 | 31 |
| walk_pass | 335 | 16.43 | 46 | 32.53 | 14 |

### Notes on the numbers

- The teeth gate does not pass anywhere: hundreds of faces jump by more than 0.25 in every raised-arm pose.
- They sit at the posterior armpit, the lat and the elbow point. Look at `edges/upperarm_*__arm_up120e__*__edges.jpg`.
- On this mesh's irregular triangles a 0.25 strain jump between neighbours is crossed even where the surface reads smooth at full size. The pictures are the judge.
- The constant left-side worst jump of 3.69 comes from one spot near the left hand. It is the same at rest-like poses.
- In the leg poses, the raw stretch maxima (20–59) come from the kilt's tan cloth hem. It passes the skin colour test, and its tatters part from their neighbours on the cut seams. That is not skin.

## Not clean yet, shown plainly

1. **Closed hands read as blocks.** In the current idle and chop keys, the closed hand looks like a block with short fingers.
   - The four fingers share one bone chain, so they close as one slab.
   - In the idle, the haft lies beside the fist instead of through it.
   - The isolated grip test (`hands/grip_*`) does seat the haft. The mismatch is between the slot and the axe's own mount, and I have not resolved it.
   - Next steps: separate finger bones per finger (finger_1/finger_2 per finger needs HandGrip to accept more bones), and re-seat the axe mount.
2. **The chop top is beyond the caps,** as you flagged: right shoulder raise 130, right wrist 50, left wrist 86. That is a re-key matter (arms crossing in front of the face).
3. **One thin dark shard line at the back of the knee** in side views: about 7 edges between a back hem tatter and the new calf. I have not traced it to the end.
4. **The teeth gate** does not pass on the raised arm: see the numbers above.

# Lazarus, gate A2 (rig p17, branch `tripo-rigs-lazarus`)

**Plain status.** This pass closes most of the p11 hand-off list. The hands are new, the shield is mounted the right way round, the skirt follows the leg, the noose lies on his collar and the bone ends are rounded. It is **not a clean pass**: the items under "Still wrong" are known and listed plainly.

Every page was rendered by `gate_a.py` with back faces culled, at 700 px tiles. The close-up pages come from the new `PAGE=` mode (see "gate_a.py"). Every "clean" below was looked at in the 3x (or 2x) crop beside rest.

## What changed

### 1. Hands (`rig_a.bone_hand`, FEAT `bone_hand`)

His Tripo hands were removed below the forearm bones, all 824 vertices a side. They are replaced by a modelled skeleton hand, each piece a closed lathe of bone (shaft, flared base, round head) and each wholly on one bone:
- a domed proximal row of carpals, 15 pebbles, round the wrist's pivot;
- 4 distal carpals;
- 4 metacarpals on the hand bone;
- 3 phalanges per finger;
- the thumb as metacarpal plus 2 phalanges (`thumb_1..3`).

Each piece takes its colour from a bright texel of his own hand. There is a 2.8 mm joint gap at every knuckle.

The wrist was also reworked:
- **Moved joint.** `J["wrist"]` now sits at the centre of his forearm bones' real end, 5 cm in front of where the x-ray put it. The hand used to turn behind his bones.
- **Pivot.** The hand pivots 3.4 cm inside the carpal dome (`wrist_len` 0.034), so a bend rolls the dome under the forearm and keeps the gap.
- **Forearm ends.** The last 3.5 cm of each forearm bone is subdivided and its flat end domed.
- **Thumb hinge.** The thumb's hinge runs along the haft (its roll is `cross(bone, knuckle line)`).

The grips were refitted on the new hand (`fit_grip.py`, both sides, written to `data/grips.json` and `mob_models.json`):

| Finger | Axe (right) | Shield bar (left) |
|---|---|---|
| index | 36/84/30 | 36/84/36 |
| middle | 42/90/42 | 42/90/42 |
| ring | 36/84/48 | 36/84/48 |
| pinky | 24/66/42 | 24/60/48 |
| thumb | -6/0/24 | 6/0/0 |

- Every phalanx sits 0.008 to 0.017 off the haft's surface.
- None of the old 138/6/120 outliers remain.
- The thumb fit no longer allows backward bends at joints 2 and 3. A "tip over the index" term was tried (`THUMB_OVER`, see "Still wrong").

### 2. Shield (`tools/weapon_models/shield_grip.py`)

- **Mount.** The Tripo shield's plain face (planks, bands, rivets) is +Y. Its inner face (two side handles, strap plates) is -Y. The old block grip, and the p11 bar, sat on the plain face, so the board hung inside his fist and showed its inner face to the world. The script now rebuilds the shield from the Tripo original (`git show 5c5d2f9:assets/models/guardian_weapons/lazarus_shield.glb`) and puts the round iron bar on the inner face. Held in the fist, the plain face looks out (`before_after_3`). The slot was refitted: pos [0.0217, -0.0002, -0.1479].
- **Leather wrap.** The bar's middle (±0.125) is wound in a leather strip: a spiral, each turn lapping the last. Its texture is a leather patch painted into an empty square of the shield's atlas, found by rasterising the UVs. The patch is painted into the colour map, rough and non-metal in the ORM, and flat in the normal map.

### 3. Skirt (`split_kilt`, `kilt_panels`; FEAT kilt `split_wrapped`, `cap` 45)

- **The cause.** His under-skirt is one loose piece wrapped from his left front, round the back, to his right front. It rode the back panel whole, so the side panels were 43 and 55 vertex scraps.
- **The fix.** It is now cut where the panels part, like the apron, and each part rides its own panel. The side panels are now 94 and 113 vertices, hem at the knee (they reached z 1.05 before).
- **Cap.** The panel swing cap was raised from 35 to 45.

### 4. Noose (`rope_chain` → `noose_press`; `helpers_drive.rope`)

- **Press.** The loop (the rope pieces through the knot, 295 vertices), the knot and the tail are laid back onto his collar and ribs, 1.2 cm off what is behind them. The move is smoothed along the rope (up to 4.2 cm, median 3.2 cm) and nothing behind the neck moves.
- **Helper.** `helpers_drive.rope` no longer swings the knot and tail out in front of a crossing arm when the rig carries `rope_pressed`. That swing was what threaded the arm through the loop.
- **Result.** A crossing arm goes over the rope (`noose.jpg`: both arms across 30 and 60, and both together).

### 5. Shirt (`shirt_sleeves`)

The shirt's sleeve caps were blended from trunk to arm. The shirt is now cut where the arm's share passes 0.5: the sleeve caps ride the upper arm whole and the shirt body rides the trunk. A high raise no longer pulls grey spikes off the shoulder (`before_after_6`).

### 6. Cut bone ends (`cut_pieces`)

Each cap is now a rounded dome:
- 3 rings on a quarter circle, lifted 0.55 of the rim radius;
- each ring keeps its rim vertex's own texel, so there is no plug of one colour;
- smooth shaded.

### 7. gate_a.py

- **`GATE_VIEWS`** (default `front,back,side,game`). It also takes `lside`, `rside`, `top` and `below`.
- **Per-pose options** `(label, fn, {"focus", "props", "grip"})`, and focus forms `at:x,y,z`, `mid:<bone>` and `head:<bone>`.
- **`PAGE=`** renders only the close-up pages: `hands`, `shoulder`, `skull`, `trunk`, `skirt`, `knee`, `noose`, `elbow`, `hip`.

## Pages

**Full sheets**
- `00`…`28`, `90/91` (wrist), `95–98` (every cap in the glb; `CAPS_PAGE=1`), `99_zz_combined`.

**3x close-ups**

| Page | Poses | Views |
|---|---|---|
| `hands_l_3x`, `hands_r_3x` | grip on its prop; flex 35/60; extend 35/60; side ±30; roll ±130; open; empty fist; each finger's curl | front, back, side, game, the inner side |
| `shoulder_l/r_3x` | raise 60/110/160; out 110/160; across 60; back 50 | front, back, side, game |
| `elbow_l/r_3x` | 60/90/120/145 | |
| `hip_l/r_3x` | fwd 60, back 35, out 40 | |
| `knee_ankle_l/r_3x` | knee 60/100/125; ankle rest, toes up 25, toes down 35, roll ±15 | |

**2x close-ups**
- `skull_2x`: nod ±25, turn ±45, tilt ±15.
- `trunk_2x`: bend 25, back 15, twist ±25, side ±15.

**Other pages**
- `skirt_l_leg`, `skirt_r_leg`:
  - poses: fwd 30/45/60, back 25/35, out 25/40, squat, kneel;
  - views: front, back, from his right, from his left, game;
  - props hidden.
- `noose`: each arm across 30 and 60, and both across 60; front, his left, his right, game.
- `before_after_1..6` (top row p11, bottom row p17): hands, wrist side bend, shield mount, skirt, noose, shirt at the shoulder.
- `props_probe.txt`: prop-to-body and axe-to-shield overlap counts (triangle pairs) through sweeps, with the measured joint angles.

## Caps (unchanged numbers), re-proved at 3x on p17

| Cap | Page | Result at 3x |
|---|---|---|
| shoulder raise 160, out 160 | shoulder 3x | clean |
| back 50 | shoulder 3x | clean |
| arm in (across) 60 | shoulder 3x, noose | clean |
| elbow 145 | elbow 3x | clean; measured 127 at the gate pose, see "Still wrong" 6 |
| forearm roll 130 | hands 3x | clean |
| wrist 60 flex/extend | hands 3x | clean |
| hip fwd 60, back 35, out 40 | hip 3x, skirt | clean |
| knee 125 | knee 3x | clean |

Notes on the results:
- **Shoulder.** The humerus head turns in its socket. The sleeve cap rides the arm. Thin tatter strands remain; see "Still wrong" 3.
- **Elbow 145.** The forearm folds against the humerus with no tearing (rigid pieces).
- **Roll and wrist.** The carpal dome stays under the forearm and the gap stays a joint gap.
- **Hips.** The hips are under the apron; the skirt is clean as described in section 3.
- **Knee 125.** The kneecap rides the femur and the back of the knee shows the joint gap.

No cap was lowered.

## Clip rules (props), from `props_probe.txt`

Angles are `helpers_drive.measure` numbers. Overlap is the count of triangle pairs.

**Clear at every tested step, up to the caps**

| Movement | Tested range |
|---|---|
| Right (axe) arm | elbow to 145; across 0–60; up-and-in alone |
| Left arm, straight | raise forward / out to 160; back 0–50; across 0–60 |
| Left arm, hanging, elbow folded | elbow (gate pose) 90–145 |
| Left leg | hip out 0–40; hip fwd 0–60; knee 0–125 |

The shield no longer meets his chest, skull or knee in any of these.

**Rules for the left (shield) arm**

| Raise | Elbow allowed | Measured |
|---|---|---|
| ≤ 75 | to the cap | elbow 125 at raise 60 and 75: 0 |
| 76–90 | ≤ 62 | raise 90 / elbow 62: 0; elbow 77: 198 overlaps (shield into chest) |
| > 90 | straight arm only (elbow ≤ 10) | raise 102 / elbow 72: 286; 120/60: 758; 147/27: 395; 154/17: 131 (shield through the skull) |

**Rule for both arms**

- Never bring both arms up-and-in together: axe and shield meet even where each arm alone is clear (50% of the gate pose: 1197 overlaps).

## Still wrong (plainly)

1. **Thumbs.**
   - The thumbs close round the haft and the bar beside the index and lie on the haft's surface (0.009–0.028 off it).
   - They do not cross over the fingers to the index's middle bone.
   - From the back and from above, the axe hand's thumb reads as laid along the haft's side rather than wrapped over the fist.
   - The `THUMB_OVER` term could not pull the tip onto the index: it cannot reach it from where it starts.
   - A true wrapped thumb needs the thumb's base moved toward the palm's middle and a longer first bone.
2. **Forearm bones.**
   - His Tripo forearm bones are 8-sided prisms.
   - End-on (elbow 90 with the hand rolled, seen past the hand) they read as octagonal plates.
   - Their distal ends are now rounded and domed, but the shafts are unchanged.
3. **Thin tatter strands of the shirt** still flick out as single thin lines at the shoulder at raise 60–110 (game view) and on the leg wraps. They are small rag pieces, not stretched skin.
4. **Skirt.**
   - The panels now part as slits, so at hip back 25–35 and out 40 the thigh shows through the slit at the side.
   - That is a torn apron parting, not cloth through the leg. No large stretched sheet remains.
   - At out 40 the side panel reaches its 45 swing cap, and the upper thigh shows under its edge.
5. **Wrist gap.**
   - At rest and in every bend the gap between the forearm end and the carpal dome is about 0.5–1.5 cm (3.4 cm pivot depth).
   - It is a joint gap and it no longer opens on one side, but it is wider at the ulna's edge than at the radius.
6. **Elbow cap.** The gate's "elbow 145" pose measures 127 (`helpers_drive.measure`). The 145 written in the glb has not been seen at 145 measured.
7. **Hip joint.** It cannot be judged directly: the apron covers it. The hip pages show the cloth.

## Tests

The rig was rebuilt (`rig_a.py ... lazarus`) and the Godot re-import was run. `--only=guardian_tripo,joint_lock,held_stow,own_clips_only,skinning,mob_models,first_circle_guardians,guardian_clips,clip_events`: ALL TESTS PASSED.

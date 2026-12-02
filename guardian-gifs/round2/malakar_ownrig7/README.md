# Malakar round 7, part 1: shoulder skeleton (for review before the clips)

**Hierarchy.** It is now chest > shoulder (collarbone) > upper arm. Before, the upper arm hung from the
chest, so the joint never moved.

**Joint.** The joint moved from (0.42, 0.15, 1.99) to (0.43, 0.15, 2.05), into the deltoid's ball: about
one deltoid radius under the top of the shoulder (2.15-2.17) and inside its outer surface (0.50). It is
centred front to back (the deltoid spans y -0.01 to 0.305).

**Shoulder rhythm (helpers_drive.clavicle).**
- **Absolute.** The same arm always gives the same collarbone.
- **Lift.** The collarbone lifts from 45 degrees of arm raise, one degree per 3 of arm, at most 28.
- **Forward and back.** It swings forward with a reach ahead (up to 15) and back with an arm drawn behind
  (up to 10).
- **Hands stay on target.** The clip tools set the collarbone before every arm solve, so the hands still
  land where the clip wants them.
- **Values.** I tried the first suggestion (from 30 degrees, 1 in 2.5, up to 38). At 120 degrees it shrugged
  the shoulders into one long slope from the neck, which AMSA's target does not show, so I eased it to the
  values above.

**Weights.**
- **Shoulder top.** It now rides the collarbone, blending into the chest toward the neck. Most of it sits
  under the leather collar.
- **Deltoid cap.** It belongs to the arm. Its top half, over the joint, is on the deltoid helper, which
  turns half as much as the arm, so the cap stays a ball over the joint.
- **Pec.** It stays on the chest with zero arm weight.

## Pictures

- `skeleton/`: the collarbone, the joint and the upper arm drawn over the mesh. Rest and a flex (arms out,
  forearms up), front and three-quarter, before beside now.
- `shoulder/r7_arms_up_front_vs_target.png`: AMSA's target pose (arms out and up, elbows bent), on round 6,
  on now, and AMSA's target.
- `shoulder/r7_front_closeup_vs_target.png`, `shoulder/r7_from_above_vs_target.png`: the raised-axe
  close-up and the view from above. Round 6 (AMSA's IMPROVED), now, and AMSA's TARGET at the same size.
- `shoulder/r7_up120_vs_target.png`: arms at 120 with elbows bent, a higher pose than the target's.
- `shoulder/poses/`: arms out 90, up 120 bent, up 160 and the flex, at 700 px from front, both
  three-quarters, back, top and game camera.
- `range/`: the range test (raise 150 and 160, knee 92 and 112 with the kilt hidden).
- The caps are still to be re-proved on this skeleton, and the clips re-baked.

## v2, after the coordinator's review (no bat wing, deltoid cap, collar)

1. **Armpit (no more bat wing).**
   - **Cause:** the weighting, not the mesh. The arm's heat share ran down the lat almost to the waist.
   - **Fix:** under the arm, from the shoulder joint down to the elbow's height, arm or torso is now
     decided by which the vertex is nearer, each measured against its own thickness. The blend is a
     narrow band on that line (PIT_BAND 0.12): the underside of the arm is wholly the arm's, and the lat
     and side ribs are wholly the trunk's.
2. **Deltoid cap.** The whole cap mass, from the armpit's height up to the top, is 85% on the deltoid
   helper, which turns half as much as the arm. It now stands as a round cap at the outer corner.
3. **Collar.** The collar's outer flaps follow the collarbones by 70%.
4. **Matched comparisons.**
   - `r7_front_closeup_vs_target.png` and `r7_from_above_vs_target.png` use the same pose and the same
     camera as proof 5 (centred where the joint was then), cropped to AMSA's band.
   - `r7_arms_up_front_vs_target.png` uses the target's pose.
   - `poses_v2/` holds out 90, up 120 bent, up 160 and flex at 700 px from front, both three-quarters,
     back, top and game camera.

**Still visible:** from the front, with the arm raised, a rounded lobe of the pit's torso skin hangs
below the arm, where the target shows a tight crease. An armpit helper (child of the chest, driven by
the raise) would tuck it up; it is not built yet.

## v3, after the coordinator's second review

1. **Pit ring.** On the arm's inner and under side, flesh outside the arm's own round and less than 15 cm
   out along the arm from the joint now belongs to the body (the lat and the pectoral edge). The arm
   starts past that ring, with a 4 cm blend.
   - The arm's own inner skin is kept wholly the arm's even after the smoothing passes (676 vertices a
     build). Before, smoothing crept spine and chest weight back up the inside of the arm, up to half.
   - The armpit helper bone is not built yet.
2. **Deltoid cap reduced.** 55% of it rides the deltoid helper, and only above the armpit's height (it
   was 85%, down to the armpit).
3. **Collar ends.** They now ride the collarbones wholly, fading to 70% toward the middle.

**Still open, my honest read:**
- Front close-up: under the raised arm, a large rounded underside still meets the pec. It is smaller
  than v2, but not the target's tight crease.
- Not looked at in v3: the dark wedge at the inner elbow, and thinning at the elbows at up160.

`poses_v3/`: out 90, up 120 bent, up 160 and flex at 700 px from front, both three-quarters, back, top
and game camera.

## v4: arm and torso split by which way the skin faces

The v3 lobe was the lat flare: in the A-pose the arm lies against the lat, so the distance tests gave the
lat's outer surface to the arm.

- **The split.** Under the shoulder, each vertex now goes to the arm or the torso by its smoothed normal:
  against the radial from the arm's axis, and against the radial from the spine. Arm skin faces away from
  the arm; the lat and side ribs face the arm or out from the spine.
  - The split is blurred over 4 edges along the valley, so the faces across the pit stretch together.
  - Clear of the valley it stays pure through the later smoothing, both ways.
  - The v3 distance ring is gone.
- `v4_classes_rest_*.png`: rest pose, coloured by bone. Red is the upper arm, green the deltoid helper,
  blue the collarbone, grey the trunk. The lat flare is wholly trunk; the arm is a clean tube.
- **Girth against rest** (left upper arm, mean radius about the bone, 0 to 80% toward the elbow):
  - out 90: +3, +11, -12, -16, -3, +2, +1 %
  - up 160: 0, -8, -24, -22, -6, +5, -6 %. The narrowing at 20 to 30% is the inner side, where the lat
    runs up into the pit.
- No arm/trunk edge has a weight jump over 0.5 (it was 91 edges).
- The dark mark at the inner elbow is in the texture. AMSA's target shows it too.

`poses_v4/`: out 90, flex, up 120 bent and up 160, from front, both three-quarters, back, top and the
game camera.

## v5: pit helper, an in-between bone across the valley

- **Pit helper bone.** `pit.<side>` sits at the joint, in the arm's frame, as a child of the collarbone.
  - It takes half the arm's swing and none of its twist.
  - It tucks up and in by up to 2.5 cm as the arm rises, from 40 to 150 degrees of swing, smoothstepped.
  - The tuck is keyed as a location in the clips.
- **Valley weights.** Across the valley the weights run trunk > pit > arm: of a trunk/arm blend (1-a, a),
  the pit helper takes 2a(1-a), half from each side.
  - The helper is limited to the valley: up to 13 cm medial of the joint and within 1.6 arm radii.
  - In v5a it reached the scapula, which made the spike on his back.
- **Classes.** The facing split is unchanged, except that at the back of the pit it starts 2 cm under the
  joint instead of 6. That removes the asymmetric fold on his left posterior pit.
- **Cap.** 70% of the deltoid cap's top rides the deltoid helper (55% in v3/v4).
- **Girth** of the left upper arm against rest, mean radius about the bone of the arm-weighted skin, at 0 to
  80% toward the elbow (`v5_girth.txt`):
  - out 90: -11, +5, +11, 0, +1, 0, +1 %
  - up 120 bent: +3, +8, +17, 0, +2, +2, -11 %
  - up 160: -2, +16, +8, -5, 0, +3, -6 %
  - The over-10 values are where the rest radius is smallest, under the deltoid at 10 to 20%, and they now
    run thicker, not thinner. The -11% at 80% in up 120 bent is the elbow bend.
- **Folds.** The worst remaining folds under the collar at out 90 are about 60 degrees, symmetric, at the
  back edge of the deltoid.

## v6: smoothing pass

- **Band borders smoothed.** 6 Laplacian passes over the pit band plus two rings, and over the back of
  the shoulder (within 20 cm of the joint, behind it). This covers the deltoid's back edge over the
  teres and lat. Classes further out are untouched.
- **The pec carries no arm weight.** In front, the arm and helper weight fades to nothing from 11 to 17 cm
  medial of the joint, given back to the chest. The smoothing had spread 5 to 9% arm weight onto the
  lower outer edge of the pec, which folded it at up 160.
- **Pit helper reach.** It goes 17 cm medial of the joint (13 in v5).
- **Folds,** the largest increase over rest of the angle between neighbouring faces under the collar:
  - out 90: the back deltoid folds of v5 (55 to 66 degrees) are gone.
  - up 160: the largest is 59 degrees, at the lat's lower edge by the pit (z 1.76), on a crease that is
    already 96 degrees at rest. The pec edge fold is gone; it was 139 degrees.
- **Still there:**
  - From above, a faint crease low on the front of his left deltoid cap.
  - The leather points at the collar ends, which I didn't touch.
- `v6_roar_front.png`, `v6_roar_game.png`: the roar clip at 45%, front and game camera.
- `v6_girth.txt`: out 90, up 120 bent and up 160.

## Installed (tripo-rigs 74051e5): v6 body and the round 7 clips

`final/`:
- `malakar_round7_review.mp4`: 60 fps, game camera beside front, on a lit floor.
  - It opens with a slow shoulder showcase: out 90, up 120 bent, overhead and the roar, the front camera
    orbiting 50 degrees.
  - Then all 15 clips at game speed.
  - Workbench render with studio light; the shadows are faint.
- `clip_caps.txt`: every clip's key and in-between frames against the caps. 0 frames over, all 15.
- **Clip lengths and hits** (a one-shot blow lands at 0.42 of the clip):
  - chop 2.40 s, hit 1.01 s
  - sweep 1.60 s, hit 0.67 s (new; not yet wired into the attacks)
  - execute 2.60 s, hit 1.09 s
  - lash 1.50 s, hit 0.63 s
  - shackle 1.80 s, hit 0.76 s
  - chains 1.60 s, hit 0.67 s
  - roar 2.40 s
  - block 0.60 s
  - hit 0.45 s
  - death 2.30 s
  - loops: idle 5.0, walk 1.6, march 1.5, charge 0.65, brace 1.0 s
- `<clip>/`: each clip's most extreme frame as close-ups. `death/`: every third frame of the death, game
  camera and side.
- `angles.txt`: the extreme frames' angles, and the death's lowest point per frame. The death is on the
  floor; frames 3, 9 and 27 dip 1.6 to 2.8 cm under it.
- `range_l/`, `range_r/`: each joint at its cap. Girth rings against rest:
  - deltoid ring: -1% at out 90, -10% fwd 90, -15/-17/-15% at up 120/150/160
  - mid upper arm: within 9%
  - knee 115, hip forward 40, hip out 30: 0%
  - forearm roll 80: -16 to -19% at mid forearm, unchanged since round 6. This is still open.
- `ingame/`: idle, chop, roar, sweep and death held in the game (guardian_look).

## 7b: after the coordinator's frame-by-frame review (tripo-rigs 01a9508)

`final7b/`:
- **Chop.** Two-handed all through. From the wind-up to the heave both fists are on the haft right
  above his head, the left below the right, the axe head hanging behind his back and the chest opening.
  - The blow is a deep bow from the hips (new `hip_pitch` in `stand`), the knees giving, both hands on
    the haft with the blade in the floor ahead.
  - The hold and the heave keep both hands on.
  - `grips/`: both hands at each extreme key.
- **Arm across the chest.** This is a new cap, `arm_in`: degrees the upper arm swings across his chest
  in front, near level.
  - Proved at 0, 20, 35 and 45 from front, three-quarter and game camera (`across/`). At 50 a flap
    opens on the back of the cap, so the cap is 45.
  - The arm hanging forward-down and inward is clean to 60 (`across/arm_down_inward_sheet.png`).
  - The deltoid helper follows less of the arm's turn as it reaches across.
  - Sweep, block and brace are redone inside the cap:
    - sweep: the torso turns to the weapon's side, and the haft points ahead of him at the blow with
      both fists low at his belly.
    - block and brace: the right fist low at his middle, the left up the haft on his own left side.
  - The second hand now closes on the haft where the haft really lies (the lead wrist's cap had kept
    it off line, so fists missed the wood).
- **Death.**
  - The axe leaves his hand between kneeling and the catch and lies flat on the floor to his right
    (the hand slot is keyed off his hand). It never passes through him.
  - The hands go to the floor by his shoulders, and he lands on bent arms with the forearms beside his
    head.
  - Extra floor-safe in-betweens: the lowest point per frame (every third frame, `angles.txt`) is
    -0.2 to +1.4 cm.
- **Collarbones keyed.** The shoulder rhythm was computed but never keyed into the clips; the
  collarbones and the hand slots are keyed now.
- **Video.** `malakar_round7b_review.mp4`: 60 fps, Eevee, key light from the front-left plus fill and
  rim, floor shadows, the front camera wide enough to keep the axe in frame. Shoulder showcase first,
  then all 15 clips.
- **Caps and tests.**
  - `clip_caps.txt`: 0 frames over the caps in all 15 clips.
  - The guardian Godot suites all pass.
  - `ingame/`: the chop, block and death in the game.
- Clip lengths and hit times are unchanged (chop 2.40 s, hit 1.01 s; sweep 1.60 s, hit 0.67 s;
  execute 2.60 s, hit 1.09 s).

## 7c (tripo-rigs 037ec4c)

`final7c/`: `malakar_round7c_review.mp4`, close-ups for both shoulders (`closeups_r/`, `closeups_l/`), both
hands (`grips/`), the overhead (`overhead/`), the death every third frame with the floor log (`death/`), and
in-game shots (`ingame/`).

- **Sweep:** rebuilt one-handed as in the example. The right arm carries the axe level at chest-to-waist
  height and the hips and chest turn through it (-58 to +56 degrees). The left fist swings back as the
  counterweight. He settles with the axe up. The blade stays at waist height and the left hand is off the
  haft.
- **Chop:**
  - The hands meet low in front of his chest and rise together, elbows down, forward of his face.
  - The overhead is opened: hands 0.2 U further forward, elbows wider and forward, the haft up-back.
    The armpit shards in the front views are gone.
  - At the overhead the left fist is now 0.5 to 0.8 cm off the haft's line and 0 degrees off its axis
    (it was up to 15 cm off at the strike).
- **Fingers:**
  - The old curl (72/95/55) drove the middle joints into the wood (2 cm from the axis against a 3 cm
    haft) and the tips out the far side.
  - The new curl (50/42/34) keeps every joint round the haft at 3.4 to 6.4 cm from its axis.
  - Both fists are pulled onto the haft's real line in every two-handed hold.
- **Death:**
  - The catch tips his whole body, thighs too, forward about the knees, so the hips stay inside their
    cap. The hands reach the floor.
  - The axe is pinned to the floor at keys every 1/100 of the clip after he lets go.
  - Still open: frames 27 to 30 (1.1 to 1.25 s) sink 1 to 4 cm; the in-between of kneeling to lying
    lifts his legs.
- **Still open:** the collar end points, the crease on the left cap, and a dark crease line at the
  right armpit in the overhead.

## 7d: AMSA's notes on the 7c video (tripo-rigs 35acbcb)

`final7d/malakar_round7d_review.mp4`: for the attack clips the left panel is a closer three-quarter camera.

- **Axe flipped in his hands** (`data/mob_models.json` rot 0/180/0, about the haft). The cutting edge now
  leads every strike with the hands in their natural grip. Edge directions measured at the hit:
  - chop: down (z -0.88)
  - execute: down (z -0.88)
  - march: down (z -0.90)
  - sweep: toward his left, the way the swing travels, and down (x +0.68, z -0.66)
- **Chop, 2.40 s, hit at 1.01 s:**
  - A longer wind-up with a held beat at the top.
  - The strike in 0.1 s, with no easing in the middle.
  - The head lands on his centre line ahead of him and bites the floor: 7 cm above it at the hit,
    2 cm into it on the jolt.
  - Hips drop, chest and head overshoot and bounce back, then a 0.26 s hold sunk low, then a tug that
    fails a little before the wrench.
- **Execute, 2.60 s, hit at 1.09 s:** the same impact, bigger: a longer jolt and hold, two tugs.
- **March, 1.80 s loop, hit at 0.90 s:** two hands throughout.
  - Step one hauls the axe up over his right shoulder, the torso twisted back.
  - Step two stamps, and the chop comes high right to low left in front of him (hips, chest, arms, then
    the head), with a short sunk hold, then he drags it back up.
- **Charge, 0.65 s loop:** both hands on the haft, axe low across his body, shoulders down, big bouncing
  steps.
- **Sweep, 1.90 s, hit at 0.80 s:** two-handed.
  - The axe is drawn back behind his right side at chest height (`sweep_windup/`), the body wound far
    round, with a held beat.
  - Then flat across his front at waist height, edge leading.
  - The axe's weight carries him round onto a catch step; the shoulders over-rotate and come back.
- **Walk, 1.60 s loop:**
  - The body sinks on each heel strike and rises through mid-stance, and shifts over the planted foot.
  - The pelvis turns with the stride and the chest turns against it; the spine rocks; the head follows
    late.
  - The free arm swings with a lag, and the axe settles on the shoulder a beat after each footfall.
  - The two steps differ slightly (lift). Stride length is the same on both sides, so the planted feet
    don't slide.
- **Death, 2.80 s:**
  - First the axe: the grip opens, it tips, falls and lands with one small bounce while he stands
    swaying (0.17 to 0.70 s).
  - Then one eased fall, keyed every 1/100: knees buckle, kneel, hang, tip forward, the hands catch,
    elbows fold, chest then head down, head settling last.
  - `death/angles.txt`: the lowest point per frame is -0.9 to +0.7 cm (the chain links at worst); no cap
    exceeded.
- **Fixes along the way:**
  - The floor lift now runs with the helper bones in place; before, the keys sank up to 9 cm once the
    collarbones moved.
  - Dense keys play straight between, not curved.
  - The chain links keep their own width clear of the floor.
  - Arm-across is measured in the chest frame, so a twisted torso carries the arm with it.
- **Collar:** the outer flaps take the weights of the skin under them and ride the shoulder in every
  raise.
- **Checks:** `clip_caps.txt` shows all 15 clips at 0 frames over the caps. Godot: all Malakar suites
  pass; 4 unrelated tests fail (portal/network and a Gluttony stack).
- **Still open:**
  - The overhead armpit's dark crease line.
  - The left fingertips seen end-on.
  - The crease on the left cap.
  - The black back close-up camera.
  - In the sweep wind-up the left fist sits 1.8 cm off the haft and 30 degrees off its axis.

## 7e: the coordinator's curve review of 7d (tripo-rigs 03eee80)

`final7e/malakar_round7e_review.mp4`: the attacks and the death are shown in the close three-quarter camera.
`curves/`: hips position (cm) and hips/chest rotation per frame at 30 fps for the walk, sweep and death, read
back from malakar_clips.glb.

- **Walk (1.60 s loop):**
  - The height is one smooth curve, 119 to 126.5 cm. The feet are placed by the leg solver and the body is
    raised by one constant, measured once; there is no per-key floor snap.
  - Pelvis yaw up to ±9.7°, chest counter-turning up to ±16°, shoulders rolling.
  - The free elbow bends 0 to 20° and trails the shoulder; the axe arm rocks after each footfall.
  - Stride fixed at 0.48 U on both sides (no foot slide). The swing lift is eased where a hip would pass
    its cap.
  - One direction change at the heel strike's low point.
- **Sweep (2.00 s, hit 0.84 s):**
  - Wind-up: the right foot slides back, the weight shifts onto it, the torso turns 72° right, the hands
    come up by the right ribs and the axe goes up and back behind his right side. A held beat that keeps
    breathing.
  - Swing: the left foot steps in, then the hips unwind with the hands still back, then the arms come out
    at length in front of him with the edge leading.
  - Follow-through: round to his left, a catch step with the back foot, an overshoot and a rock back.
  - arm_in at the extremes (chest frame): wind-up L0/R0, hips unwinding L32/R0, hit L0/R15,
    follow-through L0/R40. All within 45. The close-ups of both shoulders are in `sweep_closeups/`.
  - At the hit the left fist sits on the haft's line, 0.8 cm off it, but 77° off its axis.
- **Death (3.10 s):**
  - The axe goes first (0.16 to 0.71 s).
  - The knees give way in one eased sink: hips 119 to 90 cm over 0.5 s, through a half-kneel pose that
    keeps the knees off the floor, with no hop.
  - On the knees: sway and sag, never frozen.
  - The forward tip pivots about the knees (hips 90 to 46 cm and 75 cm forward in one curve). The lying
    poses are placed on the knees' spot (no slide back) at one fixed height (no tremble).
  - The flagged single-frame drops of 2 to 6 cm in the death curve are inside the continuous fall, never a
    change of direction.
  - Floor: -2.2 to +0.7 cm (`death/angles.txt`).
- **Checks:** all 15 clips at 0 frames over the caps. Godot: all Malakar suites pass; 4 unrelated
  failures.

## 7f: the smoothing pass (tripo-rigs 5fd6a5b)

`final7f/malakar_round7f_review.mp4`, the gate tables `smoothness_before.txt` / `smoothness_after.txt` (read back from
the exported glb at 60 fps), and the curves at 60 fps in `curves/`.

- **A reusable step, `tools/character_fit/smooth_clips.py`.** The clip builder runs every clip through it.
  - Cubic eased curves through every key, baked at 60 fps.
  - Overlap delays: spine 0.05 s, chest 0.085, head 0.12, kilt 0.2, chains 0.24. The free arm in one-handed
    clips gets a further 0.045 to 0.12 s, shoulder to hand.
  - The delays fade to zero inside each strike window, so the blow stays fast.
  - A slow drift on the chest, head and spine (0.8 to 1.4 degrees, whole cycles in loops).
  - Loops wrap.
  - Legs keep their own timing.
  - In the death only the head and cloth lag, because the dropped axe is pinned off the hand.
- **Caps after smoothing.** A frame the curve carries past a cap falls back to the plain blend of its two
  keys: 4 to 6 frames each in chop, march, shackle and execute. All 15 clips are at 0 frames over the caps.
- **Steps.** A foot that changes place between two stances on the floor is lifted in an arc (up to 6 cm,
  less where a hip cap would be passed) and set down: one foot at a time, the one travelling further.
- **Gate, before and after.**
  - Holds of 3 or more frames: idle 44 to 19, chop 13 to 2, execute 16 to 3, shackle 15 to 0, lash 10 to 1,
    chains 10 to 2, death 8 to 2.
  - Stop-and-resume frames: 0 everywhere.
  - Worst jerk outside the strike windows is about the same.
- **Not yet met:**
  - Planted-foot slide is still 4 to 88 cm in the one-shot clips, mostly on the foot that does not step and
    in the death's kneel. The cause is in the clips' poses: the stance changes from key to key.
  - Worst jerk outside the strike: march 28.6 deg/frame² (left upper arm, frame 17, the hands regripping
    during the haul).
- `ingame/`: the game camera with each clip held; the hero stands in front of him in these.

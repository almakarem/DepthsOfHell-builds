# MB2 robed man (tripo-mobs), base rig + clips, round 2

Serves: cultist (dagger R + open book L), druid (staff R), candle_bearer (taper pole R), confessor (cross rod R),
drowned_monk (censer not built yet, see below). Game size 1.8 m (scale 0.766). Branch `tripo-mobs-mb2`.

## Rig
- rig_a `mob_mb2`: CC0 cuff hands (the Tripo hands and forearms were separate islands about 1.2 cm off the sleeves),
  bell sleeves riding the arm (bell_sleeve + body_part + sleeve_drape), the robe on the legs in kilt "legs" mode,
  remeshed robe and sleeves (L 0.035), robe springs off.
- Caps: shoulder_raise 130, shoulder_back 30, elbow 130, forearm_roll 80, wrist 35, hip_forward 30, hip_back 25,
  hip_out 30, knee 60, shin_back 40, head_turn 30.
- Triangles: 18,000 (budget 8-20k). This round was 45.9k: the remeshed robe plus 13k in the CC0 hands.
  - The robe remesh is now off. The body is collapse-decimated by tools/mob_tripo/decimate_rig.py. The 5
    corrective shape keys are carried over through a Surface Deform, and the bone rests are unchanged (0.000 move).
  - Decimating the remeshed robe smeared its texture at the UV seams; the Tripo robe decimates cleanly.
- See-through, backfaces from 6 views at rest (closeups/seethru.jpg): game 3/4 0.10 %, worst view 0.35 %
  (right side). The limit is 1 %.
- The body glb no longer carries the stock Rig_Medium actions. With them, Godot gave the model its own
  AnimationPlayer, and every own/ track ("Skeleton3D:<bone>") failed to resolve in the tests.

## Gate A (gateA/)
- Every bone swept through its range, plus the combined, gait and weapon pages, and report.json.
- Clean at the game camera within the caps.
- At the back of the armpit (-0.28, 0.12, 1.46) report.json shows a stretch ratio of x8 to x27 even in idle. Those
  edges are tiny at rest; it is not visible in any view.
- The squat and the "both up and in" poses go past the caps and are never keyed.
- Mesh audit (closeups/audit.json): the raw model has 0% see-through. The forearm and hand removed on each arm
  (about 950 + 710 cm2) is the Tripo forearm/hand island, replaced by the CC0 cuff hand. Sleeve to hand has no gap.

## Gate B (gateB/), every 60 fps frame
| clip | frames | past cap | roll rule fails | forearm roll max L/R | wrist max L/R | hand snaps >15/frame | planted-foot slide cm/frame L/R |
|---|---|---|---|---|---|---|---|
| cast_long | 145 | 0 | 0 | 16.6 / 17.8 | 18.8 / 15.0 | 0 | 0.0 / 0.0 |
| cast_raise | 85 | 0 | 0 | 79.5 / 76.7 | 21.8 / 9.0 | 0 | 0.0 / 0.0 |
| cast_shoot | 67 | 0 | 0 | 12.8 / 18.4 | 32.3 / 3.8 | 2 (15.x deg, f25-26 L) | 0.0 / 0.0 |
| chop | 61 | 0 | 0 | 21.7 / 79.8 | 7.6 / 11.9 | 0 | 0.0 / 0.0 |
| death | 145 | 0 | 0 | 80.1 / 63.2 | 10.3 / 27.3 | 0 | 0.0 / 0.0 |
| hit | 31 | 0 | 0 | 9.2 / 17.8 | 30.7 / 8.9 | 0 | 0.0 / 0.0 |
| idle | 193 | 0 | 0 | 9.8 / 18.0 | 8.1 / 2.2 | 0 | 0.0 / 0.0 |
| run | 49 | 0 | 0 | 14.9 / 19.4 | 7.4 / 6.3 | 0 | 3.6 / 0.0 (in place: ground speed) |
| stab | 55 | 0 | 0 | 20.0 / 17.8 | 7.6 / 12.1 | 0 | 0.0 / 0.0 |
| walk | 79 | 0 | 0 | 13.0 / 18.0 | 9.5 / 4.1 | 0 | 1.3 / 0.0 (in place: ground speed) |

- Roll rule: elbow over 110 needs roll within +-60. The highest elbow flex in any clip is 98, so the rule never
  triggers. No roll flips.
- Wrist: never over 33 (gate 40).
- Prop gate, per variant on the clips that variant plays (prop_gate_*.json): 0 face crossings, 0 frames under the
  floor.
  - cultist: idle, walk, run, hit, death, cast_shoot, cast_raise, stab.
  - druid: + cast_raise, cast_long.
  - candle_bearer: + cast_raise, chop.
  - confessor: + cast_long, chop.
- Death: the feet stay planted on the stance until the body tips (pitch_forward over the toes). He lies face down,
  and the pole/staff lies along the floor.
- Clips in mb2_clips.glb: Idle, Walk, Run, Hit, Death, CastShoot, CastRaise, CastLong, Chop, Stab.

## Self-review and the independent reviewer
- Fixed after the manager's review lessons:
  - Hit is now a recoil: chest back, head whipped, the book clutched in and the prop hand drawn in, then a short
    recovery.
  - cast_long gathers at the chest, then pushes both fists forward at the target (it was arms out to the sides).
  - The death's last pose drifts (a slow settle) instead of holding.
- Fixed:
  - cast_shoot read weakly against idle: the book is now thrust high at arm's length, the body leans in and the
    prop arm swings.
  - Before review, the prop gate drove these fixes:
    - Pole butt through the robe: the poles are shorter below the grip and the poses keep the butt out past the hip.
    - Book through the forearm: smaller book, further out over the fingers.
    - Sandal soles 2.2 cm under the floor at rest: each frame is lifted onto the floor.
    - Death book and pole under the floor.
- Checked and not changed:
  - Reviewer flagged staff butt or head possibly in the robe or hood (chop and stab side views, death).
  - The geometric prop gate shows 0 crossings for every variant on the clips it plays.
  - stab with the pole is not a served combination: only the cultist stabs, with the dagger.
  - The side-view overlaps are depth in projection.
- Accepted minors:
  - Raised bell sleeves show a dark interior at the cuff mouth (cast_raise, chop wind-up). It is small at z8; there
    is no gap to the hand.
  - Armpit texture streaks and inner-sleeve backface lines in extreme crops only.
  - Run reads close to a fast walk.
  - The death tips fairly stiff.
  - cast_shoot has 2 hand-snap frames at 15.x deg/frame.

## Not done / for the manager
- Drowned Monk censer on a chain is not built. It needs chain segment bones like Olivier's balance. The drowned_monk
  variant holds nothing and its 2H chop plays Chop.
- Done: tripo-mobs merged in; tripo sub-entries for the 5 mobs are in data/mob_models.json. Tests
  (guardian_tripo, mob_models, own_clips_only, third_circle_mobs): ALL TESTS PASSED, 0 SCRIPT ERROR.
- Not done:
  - The Godot bone/prop probe (lessons 20). tools/probe/guardian_probe.gd is Guardian-only and needs a mob
    variant.
  - The in-game takes (ingame/ is empty).
  - The clips do not change any bone's rest (same rig, rests untouched by the decimate), so the retarget risk of
    lessons 20 does not apply. The numbers above are still Blender-side only.

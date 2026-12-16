# MB6 round: Rend re-key + floor sink (worker mob_mb6_r)

Branch `tripo-mobs-mb6-rend` (DepthsOfHell), from `tripo-mobs-mb6` 7796f765. Commit ac98e16c: clips rebuilt,
`assets/characters/mobs/mb6/mb6_clips.glb` (60 fps; its `.import` tracked at `animation/fps=60`).
Code: `tools/character_fit/gmoves_mb6.py` (Rend keys, `floor_pass`).

## 1. Rend re-key (Oathbreaker)
Before: in the chop and its recovery (f30-63) his right forearm went through his own hips (88 forearm faces at f45 on the
bare body), so the Oathbreaker's `cuff_r` crossed the skirt and legs (119 faces at f45) and his arm crossed the tabard
(231 faces at f39).

The fix:
- **The chop lands further out and further ahead.** The fist moved from (-0.06, -0.62, -0.30) to (-0.18, -0.80, -0.25) in
  chest-frame units, with the elbow pole out to his side.
- **A new recovery key at 0.78** (`re_out`) carries the sword back up outside his right hip before the ready stance.

At f38-48 the forearm sits about 6-10 cm further out and about 11-14 cm further forward than before. 5 cm out was tried
first. It cleared the bare body, but not the tabard and cuff: the skirt springs swing the tabard into the wrist at f39-44.
The raise, the strike timing (HIT 0.42) and the joint caps are unchanged.

| check (Rend) | before | after |
|---|---|---|
| right forearm/hand faces in hips/skirt/legs, bare body (worst frame) | 88 @f45 (94 @f48), 34 frames | 0, 0 frames |
| prop gate, Oathbreaker: cuff_r through skirt_legs | 119 @f45 | 0 |
| prop gate, Oathbreaker: broken sword through anything | 0 | 0 |
| vgate, tabard crossing his skin | 231 @f39 (arm) | 9 @f18 (chest; see below) |

The tabard-to-chest crossing (9 faces, f13-24, the back-leaning raise) was already there in the shipped clip, under the
arm crossing that was the worst frame. It was not touched in this round.

`rend_strip_f36-50.jpg`: before and after, f36-50 every 2 frames, from the front, front-right and game camera, on the
Oathbreaker variant body. Workbench render; the after rows also show the floor lift.

## 2. Floor sink
**Cause.** The `stand()` calls plant the body from the soles (`lift_to_floor`). After that, the one-shot clips' stance
lock (`own_pipeline.lock_stance` -> `stance_lock.lock_feet`) re-plants each foot by its ankle at the rig's ankle height.
Their roll also differs from the stand's, so the soles end up 3-5 cm in the floor. The loops (Idle, Walk, Run) are not
locked and were never affected. This is a whole-body height offset, so it is fixed by height alone: no knees and no feet
were changed.

**Fix.** `floor_pass` is applied as the pipeline's `final` hook for MB6 only. Each frame of every one-shot is lifted onto
the floor, as `stand()` does: the hips height moves and nothing else does.
- The two feet sink by different amounts. When one foot leaves the floor, the lift a frame needs jumps by 1-2.5 cm. To
  stop that popping the body, the lift is the least rate-limited curve that is never under any frame's need: 3 mm a frame
  (Death 8 mm).
- The cost: in HookThrow a planted foot rides up to 2.6 cm over the floor for a few frames around a step. Rend gets up to
  1.5 cm, the others under 1 cm.
- Death is lifted only while he is still on his feet (hips over 0.85 m). In its stagger (about f34-44) the feet ride up
  to 2.3 cm over the floor for about 7 frames, where the need drops to 0 between two sinking spans.

Measured on the bare body (`sink_table.md`, `sink.py`):

| clip | lowest point before (cm, frame) | after | lowest sole before | after | frames under -1 cm before | after | hips lift (cm) |
|---|---|---|---|---|---|---|---|
| Hit | -3.3 @f7 | 0.4 @f9 | -3.3 @f7 | 0.4 @f9 | 31/31 | 0/31 | 3.1..3.7 |
| HitT | -3.3 @f7 | 0.4 @f9 | -3.3 @f7 | 0.4 @f9 | 31/31 | 0/31 | 3.1..3.7 |
| Shoot | -3.6 @f66 | 0.4 @f14 | -3.6 @f66 | 0.4 @f14 | 79/79 | 0/79 | 3.0..4.0 |
| Volley | -3.8 @f34 | 0.4 @f32 | -3.8 @f34 | 0.4 @f32 | 109/109 | 0/109 | 2.7..4.2 |
| HookThrow | -4.9 @f46 | 0.4 @f11 | -4.9 @f46 | 0.4 @f11 | 97/97 | 0/97 | 2.8..5.3 |
| Lash | -3.5 @f17 | 0.4 @f17 | -3.5 @f17 | 0.4 @f17 | 67/67 | 0/67 | 3.1..3.9 |
| Rend | -4.3 @f34 | 0.4 @f63 | -4.3 @f34 | 0.4 @f63 | 73/73 | 0/73 | 2.7..5.1 |
| Death | -4.7 @f48 | -4.7 @f73 | -4.7 @f48 | -2.2 @f75 | 46/109 | 6/109 | 0.0..5.1 |
| Idle | 0.4 @f172 | 0.4 @f172 | 0.4 @f172 | 0.4 @f172 | 0/181 | 0/181 | 0.0..0.0 |
| Walk | 0.1 @f40 | 0.1 @f40 | 0.1 @f40 | 0.1 @f40 | 0/67 | 0/67 | 0.0..0.0 |
| Run | -0.0 @f1 | -0.0 @f1 | -0.0 @f1 | -0.0 @f1 | 0/44 | 0/44 | 0.0..0.0 |

(Rend's hips lift also includes the re-keyed recovery pose, not only the floor pass.)

Death after: the -4.7 cm at f71-76 is a left finger, and -2.2 cm a toe, as he lands on his front (6 frames, 0.1 s). This
was already there (-4.3 cm at f72) and is left alone, because lifting the body for it would float him in the lying pose.

## Gates (every frame, 60 fps, all MB6 clips)
- **Gate B, after:**
  - caps: 0 frames over, in every clip;
  - elbow_gate PASS, wrist_gate PASS (0 frame-hands);
  - foot slide 0.00 cm in every one-shot; Walk 0.77/0.76 cm and Run 4.39/2.58 cm (Run unchanged, a known accepted
    minor);
  - ground speed unchanged (walk 1.045, run 4.125/3.97);
  - springs move.
- **Clip lengths** are unchanged (Rend 73 frames, 1.2 s).
- **vgate, after** (pieces against his skin):
  - Huntsman (hood, quiver): 0 crossings in every clip.
  - Tormentor (key ring, belt chains): 0 crossings in every clip.
  - Oathbreaker (tabard): 0 crossings except Rend's old 9 chest faces at f13-24.
  - Stretch is as before.
- **Prop gate, after**, on the variant bodies: 0 crossings in every clip of all three mobs. Before, the only crossing was
  Rend's cuff_r (119). Frames under the floor (FLOOR_TOTAL):
  - Huntsman 298 -> 38;
  - Tormentor 294 -> 59;
  - Oathbreaker 181 -> 36.
  - What is left is Death's landing frames, and the props lying on the floor in Death, which the game's DroppedProps
    and FloorLimit already handle.
- **face_occlusion** (shields excluded, every frame, front/front-left/front-right/game):
  - Tormentor: PASS.
  - Oathbreaker: PASS. Rend's worst is 3.6% (front-right f27).
  - Huntsman: FAIL, unchanged by this round and identical before and after. Volley front is 23.2% at f27 (the crossbow
    raised to the eye, as keyed in the Shoot/Volley round) and Death front-right is 17.5% at f10. Not in this round's
    scope; flagged for the manager.

## Godot (one glock hold)
Everything ran in one glock hold as WORKER mob_mb6_r (`rtakes.sh`).
- **Import:** 0 SCRIPT ERROR or Parse Error, 0 `p_blend_shapes` errors.
- **Probe** (`tools/mob_tripo/mb6/probe.tscn`): 70 PROBE lines each on `mb6_tripo.glb` and `mb6_oath_tripo.glb`. Godot
  against the Blender prediction (`probe_blender.py`): every clip is within 0.0066 rig units and 0.52 deg of slot axis
  (Rend 0.0039 / 0.26 deg). The Godot ankles sit about 3 cm higher than before, as the floor pass intends.
- **Tests** `--only=guardian_tripo,mob_models,own_clips_only,variety,second_circle_mobs,third_circle_mobs`:
  - ALL TESTS PASSED;
  - 0 SCRIPT ERROR or Parse Error;
  - 0 "couldn't resolve track".
- **The mb6_clips `.import`** stays at `animation/fps=60`, unchanged by the import.
- **Take:** `--scenario=guardian_look --mobs=oathbreaker x3 --turns=0,45,-45 --zoom=8 --pose=attack --frac=0.4/0.5/0.6`.
  This is Mob look New under the game's own light (no `--light`).
  - At 0.4 he lands the chop.
  - At 0.5 and 0.6 he holds the chop low and out at his right front. The blade and the cuffed forearm read clear of his
    legs and tabard at z8.

## Files
- `rend_strip_f36-50.jpg`: the before/after strip.
- `sink_table.md`: per-clip sink, before and after.
- `ingame/`:
  - `rend_z8_0.4.png`, `rend_z8_0.5.png`, `rend_z8_0.6.png`: three Oathbreakers in Rend at frac 0.4/0.5/0.6, at z8,
    turned 0/45/-45, Mob look New, under the game light (no `--light`);
  - `crop2x_*.jpg`: 2x crops of each.

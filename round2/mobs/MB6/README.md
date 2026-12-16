# MB6 lean wanderer (worker mob_mb6)

One Tripo body (MB6, game height 1.8 m) for three mobs: **Damned Huntsman** (crossbow), **Tormentor** (meat hook on a
spring chain R, iron gaff L), **Oathbreaker** (broken sword R). Branch `tripo-mobs-mb6` (DepthsOfHell).

- Body `assets/characters/mobs/mb6/mb6_tripo.glb`: rig b5, 19,498 triangles (rig_a FEAT `tri_budget` 19500, a collapse
  over the finished mesh; raw Tripo 16k + cc0 hands + re-meshed regions were 40k). No stock clips in the glb.
- Clips `mb6_clips.glb` (k14): Idle Walk Run Hit Death Shoot Volley (Huntsman/Oathbreaker locomotion),
  IdleT WalkT RunT HitT HookThrow Lash (Tormentor: the hook hangs clear of his leg), Rend. Death is shared.
- data/mob_models.json `tripo` entries for huntsman, tormentor, oathbreaker (aliases, ground walk 1.045 / run 4.05
  model u/s, "attacks": arrow->own/Shoot, volley->own/Volley, hook->own/HookThrow, lash->own/Lash, rend->own/Rend).

## What was checked (numbers)
- Gate A (every bone through its range, 3 prop variants): body clean; shoulder_raise capped 120 (the vest armhole
  crinkles in the back view past that). Sheets: gateA/.
- Mesh audit (handoff/tools/mesh_audit): arm coverage 100 % (test 140 deg raise and the highest clip raise, Rend f7
  119.5 deg); removed raw area = replaced hands + wrist cuffs only; no see-through in the z8 renders.
- Clips k14: joint caps 0 frames over in every clip; elbow_gate PASS; wrist_gate PASS (0 frame-hands);
  prop gate 0 crossings in every clip of all three variants; foot drift Walk 0.77 cm, idle/attacks/hit 0.
- Ground speed: walk 1.045 / 1.046, run 4.125 / 3.97 (l/r) model u/s.
- Gate B sheets (every 3rd-5th frame, idle every 12th; front / side / game): gateB/. Close-ups of extreme frames:
  closeups/ (ref_raw.jpg = the raw model).

## Review (one independent reviewer, fixed checklist) and fixes
1. Head sank into the hood in deep forward bends (Rend, Lash, Death) -> head held up toward the target. Fixed.
2. Gaff through the thighs while buckling in Death, across the face in the recoil and HitT -> held out from him. Fixed
   (prop gate 0 crossings).
3. Death too slow (2.2 s, still stretches) -> 1.8 s, slow settle on the floor instead of a frozen hold. Fixed.
4. Pale skin band at the wrists between glove and bracer: the raw model's own bare wrist; accepted minor.
5. HookThrow and Lash windups alike for ~0.2 s: they end differently (throw/haul vs downward whip); accepted.
Also (manager lessons): Hit is a recoil (chest back, head whips, arms in); no hold over 0.3 s in one-shots.

## Accepted minors
- Boot edge 2-4 cm (game) into the floor in wide attack stances (foot roll); 3.6 cm heel at the start of the death crouch.
- Run touchdown frames: the planted foot slips ~2 cm (game) at contact start/end.
- Crossbow tip ~8 cm (game) under the floor for a few frames as the body lands in Death.
- Hook chain: prop gate hangs it straight down through the floor on the dead body; the game's FloorLimit lays it.
- Vest armhole slightly jagged when an arm goes forward/across (close-up only, as in the raw).

## In game (Mob look New) and probe
- ingame/: idle z12/z8 (front, back, turned 40), attacks held at 0.25/0.45/0.6 (front and turned 60), hit, death
  z8/z12, volley_h (left: Volley, lobbed; right: Shoot, level). Huntsman, Tormentor, Oathbreaker left to right.
- Bone/prop probe (lessons 20, tools/mob_tripo/mb6/probe.tscn vs probe_blender.py; 5 samples per clip, hips/head/
  hands/hand slots/feet/toes): max slot axis error 0.1-1.3 deg in every clip but Walk/WalkT/Run (2.1-4.2 deg, the
  empty/gaff left hand mid-stride; 0.7-1.9 cm game); positions under 1 cm game elsewhere. Handslot travel is not
  dropped by own_clips anywhere it matters (weapons stay gripped in the death too).
- Tests --only=guardian_tripo,mob_models,own_clips_only,second_circle_mobs,variety,two_handed: all pass but
  "bone_bow (new)" (the hero's bow draw, not a mob test). "couldn't resolve track": 0. No emissive in any glb.
- variety and mob_models tests now set Mob look Classic (they check the classic looks of huntsman and tormentor).

## Shoot re-key (manager review, round 2; branch commit 5bc22ed5, clips k16)
- An aimed shot: the stock at the right shoulder, his cheek down by it, the bow held along the mob's facing (the bolt's
  flight) with its prod level; the left hand under the fore-stock. Body turn reduced so the left arm stays in its cap.
- **Bow axis vs facing at the release frame (f33 of 79): 6.1 deg** (aim hold f24-45: 5.1-8.5 deg; prod tilt under 2 deg).
- Gates on k16: caps 0 over, elbow_gate PASS, wrist_gate PASS, prop gate 0 crossings in every clip of all three
  variants, probe Shoot max 0.2 cm / 0.2 deg (other clips unchanged).
- In game: ingame/shoot3_z8.jpg and shoot3_z12.jpg: three huntsmen held at the release, turned 0 (facing the camera:
  the bow foreshortened toward it), +45 and -45. gateB/mob_mb6_Shoot.jpg and closeups/shoot_hands.jpg re-rendered.

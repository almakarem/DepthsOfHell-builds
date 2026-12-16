# X5 Executor of Sentences (tripo-mobs-x5, worker mob_x5, 2026-12-16)

Raw: `tripo-models/mobs/X5_executor.glb` (faces +X). Serves the **executor** (data/mobs.json, scale 1.3). He stands
2.0 m in game: the entry's scale is 0.591, because the body is 2.602 rig units tall and the game multiplies the entry's
scale by mobs.json's 1.3.

Branch `tripo-mobs-x5` has these files:
- `tools/character_fit/rig_a.py`: JOINTS/FEAT `mob_x5`.
- `tools/character_fit/fit_guardians.py`: CFG `mob_x5`.
- `tools/character_fit/gmoves_x5.py`: the clips.
- `tools/mob_tripo/x5_props.py`: the axe.
- `tools/mob_tripo/entries/x5.json`.
- The `data/mob_models.json` executor "tripo" sub-entry.

## Body
| Item | Value |
|---|---|
| Rig | Rig_Medium (rig_a pipeline) |
| Triangles | 19,500, incl. 3,600 in the hands (Malakar hands, cc0) |
| Stock animations | stripped |
| Emissive | none (no emissiveFactor, no KHR_materials_emissive_strength; checked on the body and the axe) |

Weights:
- Heat weights, then rule passes.
- The head and hood are rigid to the head.
- The apron is a `legs`-mode kilt (spring_skirt chains, front and back panels) with mb_backs. Backs are given only to
  apron cloth the game camera sees.

Late passes (X5):
- `late_whole`: the soles and the hips strap become whole pieces.
- `late_floor`.
- `late_bracer`: each bracer island goes to its forearm.
- `late_trunk`: flank skin within 0.335 of the middle, z 1.30-1.66, loses the elbow/upperarm heat bleed. Before this,
  raising both arms pulled a leather shard off his left flank.
- `late_smooth`: armpit/flank seeds.

Mesh audit (`audit/`, raw vs rigged): aligned at 10 mm mean. The removed area is the hands (replaced) plus inner layers
at the back of the shoulders and hood. Arm coverage is 100 % in every clip. No see-through from the game camera.

## Prop
`assets/models/mob_weapons/x5_greataxe.glb`: 316 triangles, metallic 0.5. It sits on handslot.r: the haft along the
slot's +Y, the crescent edge along +X. The right fist grips high on the haft and the left lower (GAP 0.40, 0.46 in the
chop and sweep). The elbows follow §18.

## Clips (60 fps)
| Clip | Length (s) | Blow (s) | Notes |
|---|---|---|---|
| Idle | 3.6 | | |
| Walk | 1.4 | | 0.531 m/s ground speed |
| Run | 0.84 | | 1.777 m/s ground speed |
| Hit | 0.6 | | Recoil: chest thrown back, head whipped back, fists pulled in with the haft upright against him |
| Death | 2.7 | | See below |
| Behead | 3.2 | 1.344 (0.42) | windup 1.45, so it plays at 0.93. The axe heaved up and back over his RIGHT shoulder (chest turned right, head turned back to the front, both fists high on his right, the axe head above his head), down over his right side onto his centre line, a 0.35 s impact hold, then recovery |
| Sweep | 2.8 | 1.176 (0.42) | windup 1.3, so it plays at 0.90. Wound back right, a flat waist-high swing across his front, carried out past his LEFT hip at waist height (hips and chest turned 73 deg after it; the blade stays at least 1.3 rig units, 1.0 m in game, from his legs), brought up, back to ready |

Death:
- He reels back, buckles, pitches forward over planted feet and lies face down.
- His right arm is flung out, and the axe lies flat on the floor beside him, still in his fist.
- The axe does not drop from the hand. The mob path (`MobModels.own_clips`) keeps no position tracks except hips and
  root, so a slot keyed off the hand never leaves it in game (Godot probe: 2.7 m off).

## Gates (final bake e1, coordinator round; see gateB/gates_final.txt)
Every clip, every frame:
- 0 past cap, 0 §18 roll fails, 0 roll flips, 0 §19 wrist > 40.
- Prop gate: 0 crossings and 0 frames under the floor, every clip.
- Hand snaps > 15 deg/frame only inside the blows (Behead 1, Sweep 3) and Death 1 (frame 2).
- Foot slide 0 in the one-shots. Walk and Run show the treadmill plant speed (1.2 / 4.0-4.5 cm/f), which matches the
  ground speeds.

Gate A (`gateA/`):
- The legs are clean.
- The armpit/shoulder creases reach 9-13x max edge stretch at fwd 90-110 and up 140, at the shoulder skin. That is
  close-up only; the clips stay inside the caps.

Godot:
- §20 probe vs Blender: within 6 mm / 0.6 deg on every clip.
- Tests `guardian_tripo,mob_models,own_clips_only,second_circle_mobs`: ALL TESTS PASSED, 0 "couldn't resolve track",
  0 SCRIPT ERROR.
- In-game takes (`ingame/`): Mob look New, idle at zoom 12/8, attack at 0.3/0.42, turned, from behind.

## Review
Self-review, then one independent reviewer. Fixed after review:
- Hit now reads as a recoil.
- In Death the axe lies out beside him instead of under his face.
- The Behead bite has drift instead of a 48-frame hold.

Accepted minors:
- In the Behead windup the haft passes close to the hood (0 crossings).
- Sweep's follow-through carries the blade low over his shins (0 crossings).
- A small dark hem/strap curl behind the right calf.
- Gate A shoulder creases at extreme raises.

## Coordinator round (2026-12-16)
1. Behead windup: up and back over his right shoulder; his face is clear in front, front-left (fleft), front-right
   (fright) and game views (closeups/cl_hands.jpg f45/f60, gateB/overview_Behead.jpg in the four views).
2. Sweep follow-through: out past his left hip at waist height (cl_hands f100, overview_Sweep.jpg).
3. Behead impact hold cut to 0.35 s (1.344-1.69 s), then up out of the bite; blow time unchanged (1.344 s of 3.2).
4. Death axe: left in his fist. DroppedProps only acts on a slot the clip has moved off the hand (LET_GO 0.1-0.25
   slot units), and the mob path strips every slot position track (MobModels.own_clips); a rotation-only slot cannot
   take the axe to the floor. Using it would need own_clips to keep handslot position tracks, which this round
   must not change. The axe lies flat on the floor beside him, in his outflung right fist.

## Round 3 (coordinator, 2026-12-16)
Branch merged with origin/tripo-mobs at 689c4f69 before the final bake (k1).
1. **Hit f11.** The recoil keeps the axe low and out at his right side, so the haft runs flat past his right hip.
   The haft and butt stay clear of the hood from every camera: the butt is 0.25-0.75 m off the head's screen box.
   See closeups/cl_head.jpg, the Hit row of cl_hands.jpg, and gateB/overview_Hit.jpg.
2. **Behead f45/f60.** The haft stands steeper behind his right shoulder, and both fists sit lower on his right.
   The butt is 0.34-0.47 m off the mask's screen box in every view, and 0.51 m off it in 3D
   (gateB/butt_and_grip_check.txt). The left fist stays on the haft (5-10 mm).
3. **Sweep.** The follow-through stops at waist-to-chest height ahead of his left hip, without the extra 45-degree
   wind round. The recovery comes back at chest height, above the belt and below the chin, round to his right.
   It never crosses below the belt, and never passes in front of his face (0% face cover from the front, 1.2% from fleft).
4. **New Idle carry.** The face_occlusion check failed the old carry: its haft and blade covered 27-29% of the hood
   from the front. The axe is now held low across his belly, with the axe head out past his right hip at chest height.
   Every clip starts and ends in this carry. Run (port) and Death (recoil) use the same low hold, and in Death the
   axe lies beside his head on the floor.

### Face occlusion (tools/character_fit/face_occlusion.py)
Each held prop is cast over the head's screen box (the head bone's skinned vertices) from the front, fleft, fright
and game cameras, as clip_frames.py does. A sample counts as covered only when the ray hits a prop before the body.
A frame fails when the props cover more than 15% of the box. X5 was checked on every 2nd frame; MB4 and MB2 on every
3rd. The table gives the worst % and frame for each clip and view. MB4 and MB2 are reported only, not fixed.
The MB4 knight's shield counts as a prop, and drowned_monk holds no props.

| mob / variant | clip | front | fleft | fright | game | |
|---|---|---|---|---|---|---|
| X5 executor (final bake) | Behead | 0.0% f0 | 4.3% f54 | 13.3% f20 | 0.5% f54 | ok |
| X5 executor (final bake) | Death | 13.6% f122 | 1.2% f98 | 12.7% f130 | 3.2% f84 | ok |
| X5 executor (final bake) | Hit | 0.0% f0 | 0.0% f0 | 13.6% f16 | 0.0% f0 | ok |
| X5 executor (final bake) | Idle | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| X5 executor (final bake) | Run | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| X5 executor (final bake) | Sweep | 0.0% f0 | 1.2% f48 | 0.0% f0 | 0.0% f0 | ok |
| X5 executor (final bake) | Walk | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| MB4 knight (sword+shield) | Bash | 85.9% f24 | 57.1% f12 | 37.4% f30 | 11.2% f12 | FAIL |
| MB4 knight (sword+shield) | Death | 0.0% f0 | 2.9% f117 | 0.0% f0 | 1.6% f90 | ok |
| MB4 knight (sword+shield) | Hit | 66.4% f9 | 77.4% f9 | 18.6% f9 | 4.6% f9 | FAIL |
| MB4 knight (sword+shield) | Idle | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| MB4 knight (sword+shield) | Run | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| MB4 knight (sword+shield) | Slash | 0.0% f0 | 0.0% f0 | 4.8% f27 | 0.0% f0 | ok |
| MB4 knight (sword+shield) | Walk | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| MB4 soldier (spear+tower) | Death | 40.4% f12 | 37.3% f12 | 7.4% f108 | 2.8% f96 | FAIL |
| MB4 soldier (spear+tower) | Hit | 49.8% f15 | 35.4% f24 | 14.4% f6 | 0.0% f0 | FAIL |
| MB4 soldier (spear+tower) | Idle | 39.2% f30 | 35.6% f24 | 4.1% f54 | 0.0% f0 | FAIL |
| MB4 soldier (spear+tower) | Run | 37.5% f3 | 33.8% f36 | 16.2% f15 | 0.1% f0 | FAIL |
| MB4 soldier (spear+tower) | Shove | 57.2% f30 | 33.9% f3 | 56.5% f33 | 3.2% f39 | FAIL |
| MB4 soldier (spear+tower) | Thrust | 45.7% f21 | 42.5% f27 | 34.3% f12 | 1.0% f27 | FAIL |
| MB4 soldier (spear+tower) | Walk | 36.3% f12 | 33.0% f69 | 4.3% f24 | 0.0% f0 | FAIL |
| MB2 base | CastLong | 8.3% f27 | 0.0% f0 | 10.5% f0 | 0.0% f0 | ok |
| MB2 base | CastRaise | 0.0% f0 | 12.7% f69 | 10.9% f75 | 10.7% f57 | ok |
| MB2 base | CastShoot | 18.7% f39 | 0.0% f0 | 10.8% f24 | 0.0% f0 | FAIL |
| MB2 base | Chop | 23.2% f54 | 2.5% f15 | 10.5% f0 | 0.0% f0 | FAIL |
| MB2 base | Death | 22.6% f123 | 8.6% f120 | 16.4% f84 | 0.0% f0 | FAIL |
| MB2 base | Hit | 6.1% f12 | 0.6% f12 | 11.2% f27 | 0.0% f0 | ok |
| MB2 base | Idle | 0.0% f0 | 0.0% f0 | 11.8% f12 | 0.0% f0 | ok |
| MB2 base | Run | 0.0% f0 | 0.0% f0 | 13.2% f33 | 0.0% f0 | ok |
| MB2 base | Stab | 20.4% f45 | 0.0% f0 | 24.9% f6 | 0.0% f0 | FAIL |
| MB2 base | Walk | 0.0% f0 | 0.0% f0 | 10.4% f12 | 0.0% f0 | ok |
| MB2 cultist | CastLong | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| MB2 cultist | CastRaise | 0.0% f0 | 12.7% f69 | 6.4% f69 | 10.7% f57 | ok |
| MB2 cultist | CastShoot | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| MB2 cultist | Chop | 0.0% f0 | 0.4% f12 | 0.0% f0 | 0.0% f0 | ok |
| MB2 cultist | Death | 0.0% f0 | 8.6% f120 | 0.9% f120 | 0.0% f0 | ok |
| MB2 cultist | Hit | 0.7% f12 | 0.6% f12 | 0.0% f0 | 0.0% f0 | ok |
| MB2 cultist | Idle | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| MB2 cultist | Run | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| MB2 cultist | Stab | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| MB2 cultist | Walk | 0.0% f0 | 0.0% f0 | 0.0% f0 | 0.0% f0 | ok |
| MB2 druid | CastLong | 9.0% f114 | 0.0% f0 | 15.0% f138 | 0.0% f0 | ok |
| MB2 druid | CastRaise | 0.0% f0 | 0.0% f0 | 15.2% f78 | 0.0% f0 | FAIL |
| MB2 druid | CastShoot | 4.0% f51 | 0.0% f0 | 17.0% f24 | 0.0% f0 | FAIL |
| MB2 druid | Chop | 7.6% f54 | 3.4% f18 | 14.8% f60 | 0.0% f0 | ok |
| MB2 druid | Death | 13.4% f114 | 0.0% f0 | 19.3% f84 | 0.0% f0 | FAIL |
| MB2 druid | Hit | 3.5% f12 | 0.0% f0 | 15.2% f3 | 0.0% f0 | FAIL |
| MB2 druid | Idle | 0.0% f0 | 0.0% f0 | 15.3% f153 | 0.0% f0 | FAIL |
| MB2 druid | Run | 0.0% f0 | 0.0% f0 | 18.2% f36 | 0.0% f0 | FAIL |
| MB2 druid | Stab | 14.0% f48 | 0.0% f0 | 17.8% f3 | 0.0% f0 | FAIL |
| MB2 druid | Walk | 0.0% f0 | 0.0% f0 | 15.2% f66 | 0.0% f0 | FAIL |
| MB2 candle_bearer | CastLong | 8.3% f27 | 0.0% f0 | 10.5% f0 | 0.0% f0 | ok |
| MB2 candle_bearer | CastRaise | 0.0% f0 | 0.0% f0 | 10.9% f75 | 0.0% f0 | ok |
| MB2 candle_bearer | CastShoot | 18.7% f39 | 0.0% f0 | 10.8% f24 | 0.0% f0 | FAIL |
| MB2 candle_bearer | Chop | 23.2% f54 | 2.5% f15 | 10.5% f0 | 0.0% f0 | FAIL |
| MB2 candle_bearer | Death | 22.6% f123 | 0.0% f0 | 16.4% f84 | 0.0% f0 | FAIL |
| MB2 candle_bearer | Hit | 5.4% f12 | 0.0% f0 | 11.2% f27 | 0.0% f0 | ok |
| MB2 candle_bearer | Idle | 0.0% f0 | 0.0% f0 | 11.8% f12 | 0.0% f0 | ok |
| MB2 candle_bearer | Run | 0.0% f0 | 0.0% f0 | 13.2% f33 | 0.0% f0 | ok |
| MB2 candle_bearer | Stab | 20.4% f45 | 0.0% f0 | 24.9% f6 | 0.0% f0 | FAIL |
| MB2 candle_bearer | Walk | 0.0% f0 | 0.0% f0 | 10.4% f12 | 0.0% f0 | ok |
| MB2 confessor | CastLong | 6.4% f27 | 0.0% f0 | 11.2% f6 | 0.0% f0 | ok |
| MB2 confessor | CastRaise | 0.0% f0 | 0.0% f0 | 11.7% f3 | 0.0% f0 | ok |
| MB2 confessor | CastShoot | 0.0% f0 | 0.0% f0 | 11.4% f66 | 0.0% f0 | ok |
| MB2 confessor | Chop | 0.5% f54 | 2.0% f15 | 10.9% f0 | 0.0% f0 | ok |
| MB2 confessor | Death | 4.5% f117 | 0.0% f0 | 11.4% f0 | 0.0% f0 | ok |
| MB2 confessor | Hit | 4.6% f12 | 0.0% f0 | 11.9% f30 | 0.0% f0 | ok |
| MB2 confessor | Idle | 0.0% f0 | 0.0% f0 | 11.8% f33 | 0.0% f0 | ok |
| MB2 confessor | Run | 0.0% f0 | 0.0% f0 | 10.3% f6 | 0.0% f0 | ok |
| MB2 confessor | Stab | 5.2% f48 | 0.0% f0 | 11.5% f54 | 0.0% f0 | ok |
| MB2 confessor | Walk | 0.0% f0 | 0.0% f0 | 11.7% f27 | 0.0% f0 | ok |

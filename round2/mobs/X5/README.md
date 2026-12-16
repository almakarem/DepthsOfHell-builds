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

# MB4 face round: held props off the face (knight + soldier)

Worker mob_mb4. Game repo branch `tripo-mobs-mb4-face` (from tripo-mobs c5f7111e), commit 687621be (clips) + f220f468 (clip .import files at animation/fps=60, from tripo-mobs 17b89812). Not merged.

Check: `tools/character_fit/face_occlusion.py` (X5). It casts each held prop over the head bone's screen box from the
front, front-left, front-right and game cameras, at every 2nd frame. A frame fails if more than 15% of the box is covered.
Following the coordinator's ruling, shields are left out: the tower shield and the round shield are not counted, but
the spear and sword are.

## Before (shipped clips, shields left out)
| mob | clip | front | fleft | fright | game | |
|---|---|---|---|---|---|---|
| knight | Bash | 0.0% | 0.0% | 0.2% f12 | 5.7% f18 | ok |
| knight | Death | 0.0% | 1.9% f124 | 0.0% | 1.6% f90 | ok |
| knight | **Hit** | 0.0% | 0.0% | **18.6% f12** (f6-16 fail) | 0.0% | **FAIL** |
| knight | Idle / Run / Walk | 0.0% | 0.0% | 0.0% | 0.0% | ok |
| knight | Slash | 0.0% | 0.0% | 13.6% f26 | 0.0% | ok |
| soldier | Death | 0.0% | 8.7% f120 | 0.0% | 2.8% f96 | ok |
| soldier | Hit | 0.0% | 0.0% | 14.4% f6 | 0.0% | ok |
| soldier | Idle / Run / Walk | 0.0% | 0.0% | 0.0% | 0.0% | ok |
| soldier | Shove | 0.0% | 0.0% | 0.0% | 3.8% f38 | ok |
| soldier | **Thrust** | 0.0% | 0.0% | **16.7% f12** (f8-12 fail) | 1.2% f28 | **FAIL** |

X5's earlier numbers counted the shields (soldier Idle 39%, Shove 57%, Thrust 46%; knight Bash 86%, Hit 77%). With the shields
left out, the soldier's Idle and Shove spear is already 0%. Only the two clips above still failed, both from the front-right.

## After
| mob | clip | front | fleft | fright | game | |
|---|---|---|---|---|---|---|
| knight | **Hit** | 0.0% | 0.0% | **0.0%** | 0.0% | ok |
| soldier | **Thrust** | 0.0% | 0.0% | **0.0%** | 1.2% f14 | ok |
| (all other clips) | | unchanged, as above | | | | ok |

Result: knight PASS and soldier PASS, with 0 failing frame-views. The raw JSON is in tables/occ_{before,after}_{knight,soldier}.json.

## What changed (tools/character_fit/gmoves_c1.py, gideon_own, mob_mb4 only)
- **Soldier Thrust.** From his upright guard, the spear used to swing straight forward into the coil. Seen from the
  front-right, the rising shaft crossed his helm on the way in.
  - Now the spear first stands out at his right, still close to upright, with the fist carried out past his hip. This is a new beat at 0.11 and 0.88 (`MB4_SPW`).
  - Then it comes down into a lower coil that sits further out: cs [-0.40,-0.02,-0.18] -> [-0.5,-0.04,-0.2] and cd [-0.12,-0.9,0.42] -> [-0.24,-0.92,0.28]. The shaft now runs beside the helm, not across it.
  - The butt stays outside his right thigh. The first tries at a low coil swung the butt through the thigh (prop gate 30-275 crossing faces), and the outer beat fixes that.
  - The coil board is a little higher (cb z -0.14 -> -0.10). Its bottom edge used to brush his leg at f43-45; this was already in the shipped clip.
  - The shield-wall stab is unchanged: the tower stays in front of him, and the spear is driven level past its right edge.
- **Knight Hit.** In Gideon's hit pose the blade stood straight up in front of the right shoulder while the head was thrown back. The blade now
  keeps leaning out to his right, as it does in his guard (`MB4_HITOUT`).
  - Gideon's hit board also flipped the round shield's hand solve: hand snaps of up to 40 deg/frame and two forearm-roll flips at f1-8 and f18-24, already in the shipped clip.
  - The board now stays in its guard place and moves with the chest's recoil (`MB4_HITBOARD`).
- The soldier's Hit is left as shipped (14.4%, under the limit). Leaning his long spear out swung its butt through his thigh.
- Only knight Hit and soldier Thrust were re-baked. Every other clip in both clips glbs plays exactly as shipped (0.00 deg and
  0 mm on every bone and frame; checked against the shipped files). Clip lengths are unchanged (Thrust 1.1 s, Hit 0.5 s, 60 fps).
- Each change has its own env switch (`MB4_SPT`, `MB4_SPW=off`, `MB4_HITOUT=off`, `MB4_HITBOARD=off`) that brings back the old pose.
- Baking needs the gate entries (entries/mb4.json `gate_mob_models`) in data/mob_models.json, as before. They are only wired locally and not committed.

## Gates on the changed clips (every 60 fps frame)
| clip | caps over | elbow-roll fail / flips | wrist >40 | hand snaps >15 | prop crossings | spear vs board | floor | foot slide |
|---|---|---|---|---|---|---|---|---|
| knight Hit | 0 | 0 / 0 (was 0 / 2) | 0 | 0 (was 15) | 0 | - | 0 | 0 |
| soldier Thrust | 0 | 0 / 0 | 0 | 0 (was 1) | 0 (was 3 frames, tower vs leg) | 0 crossings, least 0.25 | 0 | 0 |

- Prop-to-head clearance: sword 0.62, spear 0.55 (rig units, about 47 / 43 cm in game).
- All the gate B lines are in tables/gateb_*.txt, and spear vs board for every soldier clip is in tables/spear_board_soldier.txt.
- Not touched this round, already in the shipped clips by gate_b_mob's count: knight Bash has 2 roll flips and 16 hand snaps on the shield hand, and knight Slash has 8 hand snaps.

## Godot (4.7.2), one glock hold
Branch at f220f468, with the clip .import files at animation/fps=60. One hold, run by hold.sh: import, probe, tests, then 4 takes. Every step ended rc 0, with **0 SCRIPT ERROR / Parse Error** and **0 "couldn't resolve track"** in every log.
- Import: clean.
- **Tests** `--only=guardian_tripo,mob_models,own_clips_only,second_circle_mobs,first_circle`: **ALL TESTS PASSED** (298 ok, 0 FAIL).
- **Probe** (tools/probe/mob_probe.tscn, the mob built as Enemy builds it, every 2nd frame; hips, head, hands and both slots plus their +0.5 m axis points, compared with tools/probe/mob_probe_blender.py). Full numbers are in tables/probe_game_vs_blender.txt.
  - Clip lengths match the bake in every clip (Thrust 1.100 s, Hit 0.500 s, 60 fps).
  - Pose error is at most 0.79 cm (soldier Thrust) and 0.11 cm (knight Hit), and under 0.7 cm in every other clip.
  - The one exception is Death's hand slots (111 cm from f20). There the bake lets go of the props, and the game drops them through DroppedProps, since own clips keep no slot translation. Leaving the slots out, Death is at most 0.38 cm. This is the shipped Death, unchanged this round.
- **Takes**: guardian_look, floor 3, zoom 8, `--solo`, Mob look New, game light only (no `--light`). From the left: soldier, soldier turned 45, knight, knight turned 45. Each pose is held at 20 / 35 / 50 % of Thrust (soldiers) and Hit (knights), plus idle: Thrust f13/f23/f33 and Hit f6/f10/f15, which covers the frames that used to fail (Thrust f8-12, Hit f6-16). Every take has a full frame and a 2x crop, clear of the minimap. In each one the haft and the blade stay beside the helms.

## Images
- closeups/soldier_thrust_{before,after}.jpg: Thrust f4, 8, 12, 16 and 24 from the front, front-left, front-right and game cameras, head-framed.
- closeups/knight_hit_{before,after}.jpg: Hit f6, 12 and 16 from the same four cameras.
- ingame/: zoom 8, guardian_look shot mode, floor 3, Mob look New, game light only (no `--light`). Shown left to right: soldier, soldier
  turned 45, knight, knight turned 45, held at 20/35/50% of Thrust (soldiers) and Hit (knights), plus idle. Each has a full frame and a 2x crop of the
  mobs, clear of the minimap.

# MB1 skeleton (tripo-mobs-mb1): Damned Minion, Damned Warrior, Damned Rogue, Ossuary Swarm

One Tripo body, own rig (rig_a.py `mob_mb1`), one clip set, four mobs. Game size 1.8 m (scale 0.7816 before each mob's own scale).

- Body: rigid skeleton weighting, each loose bone piece on one bone (skull/jaw head, ribs chest, scapulae shoulder,
  humerus upperarm, ...), the gaps between ribs and limb bones left open; floating bits deleted (129 cm² incl. the
  8.5 cm² bit by the left hand); loincloth given a back and 8 kilt panels; chains and rags on spring chains.
  Decimated 36,375 -> 18,000 triangles (mob budget 8-20k), weights kept.
- Props built in Blender (tools/mob_tripo/props_mb1.py): rusted short blade (minion), axe + round shield strapped on the
  left forearm (warrior), two daggers (rogue). Swarm: no weapon, rattle = Slash.
- Clips (mb1_clips.glb, 60 fps): Idle, Walk, Run, Hit, Death, Slash, Chop, JumpChop, Lunge, Cut.

## Folders
- gateA/ every bone through its range (bar, caps, shoulder, gait, weapon pages), warrior props.
- gateB/ each clip, 8 frames, rows front / side / game camera; idle+walk+run+hit+death+chop+jumpchop with the warrior's
  props, slash with the minion's, lunge+cut+idle with the rogue's.
- closeups/ extreme frames: arms (chop/jumpchop windups, hit, death, lunge, cut, run, walk), legs (slash, run touchdown, death).
- ingame/ Godot takes, Mob look New, zoom 12 and 8.

## Gate B numbers (tools/mob_tripo/gate_b_mb1.py, final clips)
| clip | caps over | roll @flex>110 | max roll step | wrist max flex/radial/roll/snap | foot slide |
|---|---|---|---|---|---|
| idle | 0 | 0 | 0 | 1/18/4/0 | 0.00 cm/f |
| walk | 0 | 0 | 0 | 1/14/4/0 | dev 0.05 cm/f at 0.85 m/s |
| run | 0 | 0 | 0 | 1/18/4/0 | dev 4.38 cm/f at 3.61 m/s (right touchdown, 2 frames) |
| hit | 0 | 0 | 2 | 2/19/8/5 | 0.00 |
| death | 0 | 0 | 9 | 18/21/14/5 | 0.00 (until the hips land) |
| slash | 0 | 0 | 23 | 22/21/9/2 | 0.00 |
| chop | 0 | 0 | 15 | 16/25/9/3 | 0.00 |
| jumpchop | 0 | 0 | 19 | 28/18/11/5 | 0.06 |
| lunge | 0 | 0 | 2 | 1/21/4/6 | 0.00 |
| cut | 0 | 0 | 30 | 16/25/10/3 | 0.00 |

Prop gate (per mob, its clips): 0 crossings for warrior, minion and rogue; no prop under the floor. Body dips under
the floor 0.9-2.3 cm (rig units, about 1-1.8 cm in game) on a toe for a few frames in chop, slash, lunge, cut, jumpchop
crouch, death kneel. Springs move in every clip (83-166 deg).
Mesh audit (handoff/tools/mesh_audit): arm coverage 100 %, nothing removed above the wrists; removed clusters are the
debris bits.

## Review
Self-review §13 a-g and one independent reviewer (fixed checklist, sheets only). Reviewer flags and what was done:
- Shield: the board sat on the inside of the forearm, the fist drawn over its plain back -> turned half round about
  the forearm (face and boss out, fist hidden behind it); prop gate 0 crossings after.
- Hit: axe arm flung out -> tucked to the chest (chest back, head whips, arms in).
- Jumpchop reads close to chop at game zoom (crouch, small rise, deeper finish) -> accepted minor; the game moves the
  body through the dash.
- Lunge: low dagger runs along the thigh in side view (36-59) -> accepted minor (prop gate finds no crossing).
- All else PASS (shoulders, knees/hem, no shells or missing forearms, elbow roll, wrists, feet, gaps open).

## Accepted minors
- Run right-foot touchdown skids ~2 frames (4.4 cm/f dev); left clean.
- Toe dips of 1-2 cm in one-shots (above).
- Jumpchop is a short hop.

## Game (tripo-mobs-mb1 merged with origin/tripo-mobs)
- data/mob_models.json: "tripo" sub-entries for skel_minion, skel_warrior, skel_rogue, ossuary_swarm (look_setting
  mob_look, own/ clips, per-mob held and attacks; jump_chop and lunge keep their clip through the dash).
- Body glb: armature named Rig_Medium and no clips inside (RigClips gives it its player; own/ tracks resolve).
  No emissive materials in any MB1 glb.
- Tests `--only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs`: ALL TESTS PASSED, 0 SCRIPT ERROR,
  0 "couldn't resolve track". (tests/run_tests.gd: the unlisted-mob check now uses cultist.)
- ingame/: guardian_look takes of minion, warrior, rogue, swarm (left to right), zoom 12, zoom 8, zoom 8 mid-attack,
  zoom 8 from behind; 0 script errors and 0 unresolved tracks in each launch.

# Round 2 (round2/)
Branch tripo-mobs-mb1. Clips c19 (assets/characters/mobs/mb1/mb1_clips.glb, 60 fps, .import tracked at fps=60).

## What changed
- JumpChop is a real leap: crouch, feet 0.44 m off the floor at the peak (rig units; ~0.50 m on the x1.12 warrior),
  axe hand 0.22 m over the crown, then the downswing as he lands (keys 0.48 -> 0.58, the feet plant at f63 with no
  slide). gateB/jumpchop_leap_fixed_camera.jpg (fixed camera), gateB/jumpchop_heights.txt (every frame).
- Worn variants (MAPPING.md), built in Blender as rigid pieces on one bone each (tools/mob_tripo/variants_mb1.py):
  Warrior kettle helm (head) and one iron pauldron of three lames (upperarm.l); Rogue rag hood with a scarf over the
  jaw (head). Painted only (rust on pitted iron, sackcloth, rust-red weave); nothing emissive.
  Wired in data/mob_models.json and tools/mob_tripo/entries/mb1.json "held".
- Cut (rogue) is now an upright crossed X before the chest, daggers out to the sides; Lunge stays low and long.
- tests/run_tests.gd: the unlisted-mob check uses a stub id "__test_unlisted__" made inside the test.

## Gates (c19)
- Gate B: caps 0 on every clip; elbow roll at flex>110 = 0; roll step max 29.9 (cut), 20.9 (jumpchop); wrists within
  26 deg; slide 0 in every one-shot; walk 0.05 cm/f; run 4.38 cm/f (old touchdown skid). gateB/gateb_c19.json.
- Prop gate: 0 crossings in each mob's own clips (the warrior's props cross only in the rogue's Cut, which he never
  plays). Toe dips 1-2.6 cm (jumpchop crouch f21-25).
- Worn gate (every frame, every clip, tools/mob_tripo/worn_gate.py): rogue hood 0 crossings (least gap 0.5 cm);
  warrior helm and pauldron 0 crossings in his clips (one frame of the pauldron in the rogue's Cut only). Axe vs helm
  least gap 8.6 cm. gateB/worn_*.txt.
- In-game probe vs Blender: clip lengths equal (game = Blender for all 10), slot positions within 0.005 ru, slot
  axes within 0.4 deg.

## Review (one independent reviewer, sheets + takes, fixed checklist)
- Hood read as a tall glossy cap, scarf not visible -> lower crown, deeper folds, sackcloth paint, rust-red scarf.
  The hood still sits as a rounded cowl over the big cranium (accepted).
- Helm clean steel / bowler -> pointed kettle crown, drooping brim, rust paint.
- Pauldron leather-brown funnel -> iron/rust paint, less flare.
- Lunge vs Cut alike at z8 -> Cut re-posed (above).
- JumpChop blow fast -> downswing spread to 0.48-0.58; the hand still drops most in ~5 frames (a snap; accepted).
- Minors accepted: hood brow notch (close-up), toe dips, run skid, roll steps <=30/frame.

## ingame/
1920x1080, Mob look New, game camera, guardian_look floor 7. z8_idle / z12_idle / z8_back: minion, warrior, rogue,
swarm. z8_attacks: minion Slash, warrior Chop, JumpChop peak, JumpChop blow, rogue Lunge, Cut (each at its blow
frame); z8_attacks_2x_crops.jpg and z8_idle_2x_crops.jpg are 2x crops. z5_variants: warrior and rogue close.
Tests --only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs: see the line below.
Result: ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error, 0 "couldn't resolve track" (import, probe, tests and all takes in one Godot hold).

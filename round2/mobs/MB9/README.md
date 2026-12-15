# MB9 rat (Larder Rat): rig + gate A + gate B

Branch `tripo-mobs-mb9` (DoH). The body is `assets/characters/mobs/mb9/mb9_tripo.glb` and the clips are `mb9_clips.glb`. The entry is in `tools/mob_tripo/entries/mb9.json`, and is also wired as the larder_rat "tripo" sub-entry in data/mob_models.json.
Tools: `tools/character_fit/rig_mb9.py`, `clips_mb9.py`, `gate_mb9.py`, `sheets_mb9.py`, and `mb9/probe_mb9.gd` with `probe_mb9_bl.py` and `probe_cmp.py`.

## The model
- **Tripo made a Janus rat.** The rump carried a second face: ear flaps, two eye beads, whisker strands, and yellow teeth and lips at the tail root. It also had a third pair of legs with the toes pointing backwards, so the model had six legs. The mesh prep removes all of it. The rat now has four legs, as in the concept art.
  - Removed: 14 debris islands (more than 1.5 cm from the body), 2 rump eyes, 6 rump teeth/lip islands, 2 rump legs, and the rump ears (552 faces, found by a thin-flap test). 6 holes were closed.
  - The ear roots were relaxed flat. The rump texture was repainted to the flank fur colour with the fur grain kept. This removed the painted brows, eye slits, the yellow mouth and the pink ear patches (closeups/rump_before_after.jpg).
- Triangles: 5,783 (the raw model had 7,186), so it passes the third-circle test of 6,000 or fewer. The manager's note gives a mob budget of 8-20k, so this is well inside it.
- Fur cards are double-sided. Whiskers and claws are bound whole.
- Mesh audit (handoff/tools/mesh_audit/audit.py, arm part n/a for a quadruped): raw-to-shipped alignment 7.85 mm, 193 cm² removed (the Janus parts). See gateA/mesh_audit.json.

## The rig
- It keeps the classic larder_rat Rig_Medium bone names, so QuadGait's fleg.l/fleg.r are present. It adds scapula, fleg_fore, fleg_paw, fleg_toes, skull, jaw and spring_tail_1..6.
- Built in game metres: 0.75 m from nose to tail tip, 0.27 m tall. It faces -Y, with the ground at z=0.
- Gate A covers 181 poses on 29 sheets. Edges over stretch 2.2: **0**.
  - Worst stretch: 1.99 (toes.l back 30), 1.89 (fleg.l fwd 55), 1.88 (upperleg fwd 50).

## Gate B
Clips are at 60 fps with one key per frame. Loops close on their first frame.

| clip | length | caps over | planted paw slide (max cm/frame) | lowest mesh | notes |
|---|---|---|---|---|---|
| Idle (sniff) | 3.0 s loop | 0 | 0.00 | +0.84 cm | nose twitch at 8 Hz in two bursts, a rise onto the forelegs, head scans |
| Walk | 0.4 s loop | 0 | 0.05 | +0.84 cm | 0.3 m/s, lateral sequence |
| Run (scurry) | 0.2 s loop | 0 | 0.00 | +0.85 cm | 4.6 m/s half-bound with flight |
| Bite (nibble) | 0.8 s | 0 | 0.05 | +0.84 cm | snout 23.0 / 22.8 deg down at the bites (0.40 s and 0.56 s), jaw 24 -> 0 |
| Lunge | 1.0 s | 0 | 0.14 | +0.84 cm | 10 cm reach, fore paws land 9.5 cm ahead, snout 21.5 deg at 0.52 s |
| Hit | 0.5 s | 0 | 0.34 | +0.84 cm | body back 2.2 cm, head whips up and away, tail flick |
| Death | 1.8 s | 0 | 0.18 | -0.4 cm (1 frame, the down hind paw's heel) | sinks with paws planted, rolls 84 deg onto its right side, up-side legs lift first, then a slow settle (no frozen hold) |

- Elbow, wrist and prop gates are N/A (no arms, no props).
- The tail springs move in every clip (max 8.8 to 13.9 deg from rest).
- The tail tip and the middle of the tail never go below 6.6 cm.
- Death's whole-body roll is measured apart from the hips' own roll cap.
- In-game probe (lesson 20): see "Godot" below.

## Self-review (lesson 13) and the independent reviewer
The reviewer saw gate A, gate B and the numbers. It raised these flags:
1. **A leftover second face on the rump** (pink ear knobs, a pale ridge, a yellow band): fixed by the rump repaint (above). The game camera from back-right now shows plain fur.
2. **The Lunge had no forward reach and looked like the Bite.** The sheets were framed on each frame's own mesh centre, which hid the travel. The sheets are now framed on a fixed point. The lunge also got a 10 cm reach (it was 7 cm) and a bigger windup, and the bite a wider jaw and a stronger snap. key_silhouettes.jpg shows them side by side.
3. Pale sawtooth fur-card triangles along the back: accepted minor (a speckled outline at the game camera).
4. Gate A extremes folding the shin or forearm into the body at the caps' ends: accepted minor (no clip goes there). The Run's left-hind clamp spike the reviewer noted was a stance reaching too far forward. It was fixed (hind and fore stance centred, clamps now 4.5 deg or less, 2 frames).
5. A pale crescent inside the open jaw: accepted minor (close-up only; a dark mouth pocket is fitted).
6. Death -0.4 cm for one frame: accepted minor.

The manager's review lessons were also checked: Hit is a recoil, not an attack pose, and Death never freezes (a slow settle to the end).

## Accepted minors
- Fur-card triangles read pale at close range.
- A faint ridge of geometry down the rump: the old nose, now fur coloured.
- A colour step on the tail where Tripo's texture changes.
- A pale inner lip with the jaw at 25.
- Gate A cap extremes fold the shin and forearm.

## Godot
## Godot
- Tests (`--only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs`): ALL TESTS PASSED. These include "a larder_rat spawns, attacks (nibble) and hurts" and "Larder Rat eats the loot". The log has 0 "couldn't resolve track" warnings. The shipped body glb has 0 animations; the stock clips were stripped.
- Bone probe (guardian_lessons 20, `tools/character_fit/mb9/probe_mb9.gd` vs `probe_mb9_bl.py`): 0 of 45 rest poses differ.

  | Clip | Max cm | Max deg |
  |---|---|---|
  | Bite | 0.00 | — |
  | Death | 0.08 | 0.26 |
  | Hit | 0.27 | 1.6 (tail tip) |
  | Idle | 0.04 | — |
  | Lunge | 0.16 | 0.52 |
  | Run | 0.00 | — |
  | Walk | 0.13 | — |

## In game (`ingame/`)
- Shot with `main.gd` guardian_look and Mob look New: `--mobs=larder_rat x3 --turns=0,70,-110 --floor=12 --seed=52`.
  - Zoom 12: Idle.
  - Zoom 8: Idle, Run, Bite, Lunge, Hit and Death (`--pose=hold`).
  - `all_crop2x.jpg` and `lunge_z8_crop4x.jpg` are close crops.
- The new Tripo body shows (the classic grey box-rat is gone), on the ground and facing the right way.
- At the game camera the rat is small (0.75 m, entry scale 1.4286) and reads pale under floor 12's cold light. The colour texture is the raw Tripo atlas plus the rump repaint; it is not washed out.

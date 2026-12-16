# MB9 rat (Larder Rat): rig + gate A + gate B

Branch `tripo-mobs-mb9` (DoH). The body is `assets/characters/mobs/mb9/mb9_tripo.glb` and the clips are `mb9_clips.glb`. The entry is in `tools/mob_tripo/entries/mb9.json`, and is also wired as the larder_rat "tripo" sub-entry in data/mob_models.json.
Tools: `tools/character_fit/rig_mb9.py`, `clips_mb9.py`, `gate_mb9.py`, `sheets_mb9.py`, and `mb9/probe_mb9.gd` with `probe_mb9_bl.py` and `probe_cmp.py`.

## Review r2 fixes (branch commit 89a81e7e)
1. **Size: 1.3 m long.** The entry scale is 2.4762 (= 1.3 / 0.75 / 0.7). With mobs.json's 0.7, the rat is 1.3 m nose to tail tip in game.
   - The `"ground"` speeds are in the model's own units, and enemy.gd `_loop_move` multiplies them by `model.scale`, so they follow the new size with no edit. In game: walk 0.52 m/s, run 7.97 m/s. The chase at 6.875 m/s plays the run at rate 0.86, and the feet stay planted.
   - The nibble range stays 2.1 m.
   - Tests pass, including third_circle_mobs and mob_models' scale check ("drawn at its mobs.json scale times its entry's").
2. **Rump: the leftover marks are painted out.** This is a texture and shading fix only: no remodel, and the same 5,783 triangles. `closeups/rump_before_after.jpg`:
   - Before (top), r1 (middle), r2 (right), in studio light and texture only.
   - Each mark had its own cause:

     | Mark | Cause | Fix |
     |---|---|---|
     | Eye slits, ear-stub pink, yellow spot at the tail root | Faces whose UVs are hole fans or one-row atlas smears; the repaint skipped them or drew only a 1-pixel line | Those faces take one texel of plain repainted fur; every painted UV shape is padded 9 px; the grain is clamped to ±7 levels |
     | Two dark triangles | Two loose slivers by the old eye, their normals facing sideways | Loose bits on the rump take the body's normal |
     | Pale streak | The old nose ridge, in both the vertex normals and the normal map | The rump's shading normals are smoothed (custom normals); the normal map is flattened under the rump |

   - The rest of the body is unchanged (checked from the front, side and game camera).
3. **Pale/lavender look.** Checked on a cold floor (12) and a warm floor (4). It read pale lavender on both, because the rooms' cool fill lights its grey-brown fur. The entry now has `"tint": "#c4c4c4"`:
   - CharacterModel.tint multiplies the texture by 0.77: shaded, no emission.
   - The rat now reads as a dark grey rat on both floors (`ingame/`).
- The body glb has no emissiveFactor and no KHR_materials_emissive_strength. The embedded jpg carries only JFIF, with no Exif or ICC segment. Godot loads the texture, so the body is not white.
- Lunge stays unwired.

## The model
- **Tripo made a Janus rat.** The rump carried a second face: ear flaps, two eye beads, whisker strands, and yellow teeth and lips at the tail root. It also had a third pair of legs with the toes pointing backwards, so the model had six legs. The mesh prep removes all of it. The rat now has four legs, as in the concept art.
  - Removed: 14 debris islands (more than 1.5 cm from the body), 2 rump eyes, 6 rump teeth/lip islands, 2 rump legs, and the rump ears (552 faces, found by a thin-flap test). 6 holes were closed.
  - The ear roots were relaxed flat. The rump texture was repainted to the flank fur colour with the fur grain kept. This removed the painted brows, eye slits, the yellow mouth and the pink ear patches (closeups/rump_before_after.jpg).
- Triangles: 5,783 (the raw model had 7,186), so it passes the third-circle test of 6,000 or fewer. The manager's note gives a mob budget of 8-20k, so this is well inside it.
- Fur cards are double-sided. Whiskers and claws are bound whole.
- Mesh audit (handoff/tools/mesh_audit/audit.py, arm part n/a for a quadruped): raw-to-shipped alignment 7.85 mm, 193 cm² removed (the Janus parts). See gateA/mesh_audit.json.

## The rig
- It keeps the classic larder_rat Rig_Medium bone names, so QuadGait's fleg.l/fleg.r are present. It adds scapula, fleg_fore, fleg_paw, fleg_toes, skull, jaw and spring_tail_1..6.
- Built in game metres: 0.75 m from nose to tail tip, 0.27 m tall. The entry scale of 2.4762 draws it 1.3 m long in game. It faces -Y, with the ground at z=0.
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
- A faint ridge of geometry down the rump: the old nose, now fur coloured. Since r2 it is shaded smooth.
- A colour step on the tail where Tripo's texture changes.
- A pale inner lip with the jaw at 25.
- Gate A cap extremes fold the shin and forearm.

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

## In game (`ingame/`), r2
- Shot with `main.gd` guardian_look and Mob look New: `--mobs=larder_rat x3 --turns=0,70,-110 --gap=1.8 --seed=52`, with the rat at its new size (1.3 m).
  - `cold_*`: floor 12.
  - `warm_*`: floor 4, Hall of the Fallen.
  - Zoom 8: Idle, Run, Bite, Lunge, Hit and Death (`--pose=hold`, Bite `--pose=attack`). Zoom 12: Idle (cold).
  - `cold_all_crop.jpg` and `warm_all_crop.jpg` hold the six clips. These were shot just before the tint was added.
- The tint at the new size: `cold_idle_z8_tint.jpg` and `warm_idle_z8_tint.jpg`. `tint_before_after.jpg` shows Idle without and with it, cold on top and warm below.
  - A full tinted re-shoot did not get a Godot slot, because the queue was held by priority workers.
  - The tint only multiplies the albedo; poses and size are the same.
- Godot run on the r2 body (scale 2.4762, before the tint): tests ALL TESTS PASSED, with 0 "couldn't resolve track".
  - These include third_circle_mobs, the mob_models scale check, "a larder_rat spawns, attacks (nibble) and hurts" and "Larder Rat eats the loot".
  - Probe: 0 of 45 rests differ; the per-clip numbers are the same as in the table above.
  - The tint was then loaded in game for the tinted stills.
- The r1 takes (0.75 m, no tint) are in `ingame/r1/`.

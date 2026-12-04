# Malakar: his 16 approved clips under the prop gate at 60 fps (no clip changed)

Earlier runs of `prop_gate.py` sampled the clips at Blender's default 24 fps, so they saw only every 2.5th frame. These are the first runs at 60 fps, on the committed clips (`malakar_clips.glb`, last changed da448a1).

The gate counts the axe faces that cross each body region, frame by frame. `prop_gate_60fps.json` has the per-frame numbers.

## Read with care

Some of these regions were set up for Lilith and fit Malakar badly:
- **`axe x hand_l`:** in two-handed holds (brace, charge, run, sweep, march) this is his left hand ON the haft. That is a grip, not a fault.
- **`axe x own_forearm`:** in the shoulder carries this is mostly the right fist closed round the haft.
- **`forearm x hair_lock`:** Malakar has no hair lock. That region is 53 stray vertices, so ignore it.

## Crossing frames per clip (axe through torso / kilt and legs / head)

| clip | torso | kilt and legs | head |
|---|---|---|---|
| block | 4, 5, 27, 29–31 | 4–7, 23–31 | - |
| brace | - | 15 frames, 0–23 | - |
| chains | 83 frames, 8–91 | - | - |
| charge | - | 0, 2, 38, 39 | - |
| chop | 7–11, 125–132 | 83 frames, 7–133 | - |
| death | - | - | - (clean) |
| execute | 9–13 … 144–146 | 93 frames, 8–146 | - |
| hit | 2, 7, 11, 15 | - | - |
| idle | - | - | - (own forearm only, 230–250, 42 faces) |
| lash | 27 frames, 11–37 | - | - |
| march | - | 34 frames, 0, 54–108 | 50 |
| roar | - | - | - (own forearm only) |
| run | - | 22 frames, 0, 17–43 | - |
| shackle | 93 frames, 13–108 | - | - |
| sweep | 54 frames, 3–103 | 54 frames, 47–104 | - |
| walk | 58 frames, 0–96 | - | - |

## What the 3x crops show

**`crossings_kilt_belt_3x`** (chop 10, execute 146, block 31, sweep 102, brace 2, run 40, march 72): the low ready guard. The haft stands upright in front of him in both fists.
- In chop, execute, block and sweep, front view, its lower end runs down behind the belt and buckle and does not come out under them. That is the haft's butt inside his belly or the kilt top.
- In brace and run, the butt passes the left kilt panel. In the lside view it sits on the panel's face.
- In march 72, the hanging axe passes behind the kilt edge.

**`crossings_shoulder_head_3x`** (walk 54, chains 27, shackle 91, lash 34, hit 11, march 50): the shoulder carry.
- The haft lies across his right trapezius. In the side views it passes under the hood's collar edge.
- So the torso count here is the haft pressed into the top of the shoulder and the collar leather.
- March 50 (overhead, two-handed): the forearms are over the hood. The gate counts 312 axe faces in the head at that one frame. In the 3x crop the head of the axe is out of frame, so I cannot tell from it whether it is in the hood.

**`worst_frames_front_side_game.jpg`:** every clip's worst frame per region, at normal framing.

AMSA approved these clips. Nothing has been changed, and nothing will be changed without your say.

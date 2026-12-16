# Talitha (T): review package

- Branch: `tripo-chars-talitha`. Rig b21, clips c12, shipped to `assets/characters/npc/talitha/`:
  - `talitha.glb`: the body, no animations;
  - `talitha_clips.glb`: clips named `talitha_<name>`.
- own_scale is 0.5319, so she stands 1.25 m tall in game.
- All clips run at 60 fps and are eased.

## Clips
| clip | kind | ground speed |
|---|---|---|
| talitha_idle | loop | 0 |
| talitha_walk | loop | 0.873 rig u/s = **0.464 m/s** |
| talitha_run | loop | 2.777 rig u/s = **1.477 m/s** |
| talitha_sneak | loop (crouched creep) | 0.411 rig u/s = **0.219 m/s** |
| talitha_scared | loop (quick breaths, hands to chest, trembling) | 0 |
| talitha_cower | loop (crouched, hands over the back of her head) | 0 |
| talitha_draw | loop (drawing strokes in the air at shoulder height) | 0 |
| talitha_cry | loop (face in her hands, sobbing) | 0 |
| talitha_idle_a / _b / _c | fidgets (ribbon / shoulder swing / wrings hands) | 0 |
| talitha_talk_a, talitha_talk_b, talitha_plead, talitha_offer | one-shots | 0 |
| talitha_repel, talitha_hit | one-shots | 0 |
| talitha_faint (= talitha_death) | one-shot, collapses to the floor | 0 |
| talitha_getup | one-shot, from lying to standing | 0 |
| talitha_pickup | one-shot: kneels, picks something up, rises | 0 |
| talitha_kneel | one-shot, ends kneeling | 0 |
| talitha_look, talitha_hug | one-shots | 0 |
| talitha_turn | one-shot, 180 degrees in four quarter steps | 0 (slide 0.7 cm total) |

## What is here
- `gateA/`: gate A on rig b21, every bone through its range. Each page shows the front, back, side and game-camera views.
- `gateB/`: one sheet per clip, 6 frames spread across the clip, in front, side, back and game views.
- `closeups/`:
  - `<Clip>.jpg`: each clip's extreme arm and shoulder frames. Views:
    - gface (game pitch, facing her);
    - gfl and gfr (game pitch, turned 45 degrees each way);
    - side.
  - `knees.jpg`: the kneel, crouch and get-up knees.
  - `audit/`: the mesh audit (handoff/tools/mesh_audit) on b21 and the shipped clips.
  - `review_flag_*` / `review_fix_*`: the independent reviewer's main flag (b20) and its fix (b21).
- `ingame/`: Godot roster takes.
  - Command: `--scenario=roster --mobs=npc:talitha --own-scale=0.5319 --npc-anim=talitha_<clip> --zoom=12|8`.
  - Takes: idle, walk and talk_a at zoom 12 and 8; sneak at 12; cower at 12 and 8; getup, pickup, hug, draw and faint at 8.
  - Each take has a full frame, a 2x crop around her, and a cropped mp4.
  - The room is random per run.

## Checks
- **Gate B on c12, every clip:**
  - past caps 0;
  - forearm-roll fails 0, flips 0, hand snaps 0;
  - wrist side ≤ 24.8, flex ≤ 26, roll ≤ 15.
- **Feet:**
  - Walk slide spread 0.017 / 0.008, Run 0.028 / 0.08.
  - Kneel, Pickup and Getup slide ≤ 0.14 cm per frame.
- **Godot:**
  - The import is clean.
  - SCRIPT ERROR / Parse Error / "couldn't resolve track" = 0 over the import and all 20 take logs.
  - The bone probe (tools/mob_tripo/npc_probe.gd plus npc_probe_blend.py) finds the Godot and Blender rests equal. Every clip sampled at 7 times: worst 1.5 cm / 2.4 degrees (run, between keys); all other clips under 0.5 cm / 1.9 degrees.
- **Independent review:**
  - Flagged: shoulder "horns" when she bent forward. Cause: hips weight on her shoulder tops. Fixed in b21; gate A spine/chest bend stretch went from 29-35 to 2-5.
  - Flagged: hug read as hands on her belly. Fixed: arms wider and higher.
  - Flagged: draw was too low and too small. Fixed: shoulder height, wider strokes.

## Known minors
- The dress hem dips 3-4 cm into the floor while she kneels (Kneel, Pickup).
- During the Getup push the hem goes up to 10 cm under the floor; the floor hides it.
- At the end of Faint the dress flare is the lowest point, so her legs rest about 7 cm above the floor in game.
- In Hit and Idle_A the sleeve pokes through the shawl edge for a few frames. It is barely visible at the game camera.
- Sneak: 3 mm toe jitter at landing.

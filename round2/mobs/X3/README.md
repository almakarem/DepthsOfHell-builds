# X3 Watcher of the Law: own body and own rig (tripo-mobs, worker mob_x3, 2026-12-16)

Raw: `tripo-models/mobs/X3_watcher.glb`, facing +X. It is turned to face -Y, scaled to 1.2 m in game metres, and its
chain tips sit on z 0. The game floats it 0.5 m and bobs it (`enemy.gd`, `float: true`).

Branch `tripo-mobs-x3`. Tools:
- `tools/character_fit/rig_x3.py` (rig and weights)
- `x3_common.py` (poser, measures, renders)
- `gate_x3.py` (gate A)
- `clips_x3.py` (clips, with a baked chain sim)
- `sheets_x3.py` (gate B)
- `audit_x3.py` (mesh audit)
- `tools/mob_tripo/shrink_images.py` (maps from 4k to 2k plain JFIF jpg; body 12.5 MB to 2.0 MB)

Wiring: `tools/mob_tripo/entries/x3.json` plus the watcher `tripo` sub-entry in `data/mob_models.json`
(look_setting `mob_look`).

## Rig (55 bones, non-humanoid)

| Bone | Drives |
|---|---|
| root | ground anchor |
| hips | float centre: the only translating bone (lift, sway) |
| chest | the iron cage, the medallion and the top ring, all rigid |
| head | the fleshy ball, which follows the cage with a look of 5 degrees at most |
| eye | the eyeball dome; looks about yaw ±22, pitch ±18 |
| lid_u / lid_l | upper and lower lids; blink, narrow, widen and squeeze shut (caps 48 / 32) |
| chain_a..g_N | 7 chains with 48 links, one rigid bone per link, chained from the cage's lower ring |

Notes:
- The armature is named `Rig_Medium`, so `CharacterModel.setup` gives it an AnimationPlayer like any Tripo mob.
  No game-code change is needed for the rig (one guard in watcher.gd: see In game).
- The chains are `chain_*`, not `spring_*`, so the game adds no springs. All chain lag, overshoot, gravity and floor
  contact is baked from a verlet sim: 4 substeps, collision with the cage sphere, a carry of 0.65 and bend limits.
- The lids are weighted from the measured rim profile by azimuth, with a falloff by angle from the rims. The ball band
  round the eye is subdivided once, so a shut lid is skin and not a stretched slab. Each lash tuft rides its lid
  rigidly.
- Material: albedo only. No emissiveFactor and no KHR_materials_emissive_strength (checked in the glb JSON). Metal
  mean is 0.06.
- 17397 triangles. 0 raw faces lost (`audit/report.json`).

## Clips (`own/`, 60 fps)

| Clip | Length | What it does | Mapped from |
|---|---|---|---|
| Idle | 4.0 s loop | eye looks about, one blink, cage sways, chains trail | Idle, Idle_Combat |
| Drift | 2.0 s loop | leans into travel, chains stream back in the wind | Walking_A/B, Running_A (ground walk 2.6) |
| Edict | 2.0 s | gather (squash, eye narrows), then the cage lifts with the eye wide | Spellcast_Raise |
| Stare | 1.55 s | eye locks and narrows, rocks back, then pushes forward at f45 | Spellcast_Shoot |
| Hit | 0.85 s | recoil: cage jolts back and away, eye squeezes shut, then reopens | Hit_A/B, Block_Hit |
| Death | 3.0 s | flinch shut, sag, fall from float height, land, two bounces, slow roll, eye closes | Death_A/B |

Death starts 0.5 m up because `_die()` drops the model to y 0.

## Gate A (`gateA/`)
Each bone goes through its range. Eye look ±22/±18 is clean. Lids run blink to shut, narrow and widen. Every chain
goes out, in, sideways 70 degrees and curls ±32. The cage and ball turn against each other.

The only cage hits are in test combos that no clip uses: ball pitch 9 with the cage counter-turned. The clips hold the
ball to a 5-degree look that follows the cage.

## Gate B (`gateB/report.json`, every frame)

| Clip | Cage hit frames | Chain hit frames | Frozen windows | Loop seam | Chains move |
|---|---|---|---|---|---|
| Idle | 0 | 0 | 0 | 0.17° | 9.7° |
| Drift | 0 | 0 | 0 | 1.05° | 37.8° |
| Edict | 0 | 0 | 0 | - | 254° |
| Stare | 0 | 0 | 0 | - | 270° |
| Hit | 0 | 0 | 0 | - | 278° |
| Death | 0 | 1 (f84, 4 mm) | 0 | - | 266° |

Death on the floor: the cage's lowest point is 2.6 mm above the floor. The chain wire's lowest point is 4 mm below
it, inside the link's half thickness.

Speed spikes appear only at intended snaps: the Idle blink, the Edict widen, the Stare release (f45), the Hit jolt
(f1-2) and the Death flinch.

## Mesh audit (`audit/`)
- Raw against rigged: 14466 raw faces, 0 with no rigged surface within 6 mm.
- See-through at zoom 8: 0 % back faces, no green inside the silhouette, at rest and on each clip's key frame.
- The audit sheets were rendered before the lid-seal fix. The lid change is shown in `gateA/gateA_lids.jpg` and
  `closeups/`.

## Review
Self-review, then one independent reviewer subagent (checklist and sheets only). Its verdict: no critical flags; it
passes the bar at the game camera. Its flags and what I did:
1. Full shut left a slit of iris. **Fixed**: lid caps went from 43/27 to 48/32, and the Hit, blink and Death keys go
   deeper (47/31). The shut now seals from the front (`gateA/gateA_lids.jpg` and `closeups/`).
2. A small pink notch at the outer lid corner when shut, seen from the side. **Accepted minor**: it shows only in an
   eye close-up.
3. A pale, faceted skin slab above a shut eye, seen from straight above (g0). **Accepted minor**: it shows only in a
   top close-up. The game camera sees the front.
4. A chain link in a bar during the Death landing. **Accepted minor**: now 4 mm on 1 frame (it was 2.3 cm before the
   collision sphere was widened).
5. The Death bounce is small. Accepted: a heavy cage.

## In game (`ingame/`)
The first Godot holds found three faults. All are fixed:
- The clips were stamped at 24 fps, because the Blender scene was left at 24 fps while the keys were per 60 fps
  frame. They played 2.5x slow (Idle 10 s). `clips_x3.py` now sets the scene to 60 fps, and gate B was rerun with the
  same numbers. The mob_models test checks that Idle is 4 s and Hit is under 1 s.
- The classic `Watcher` class held its own pale eyeball up over the model (`_build_eye`, 2.75 m up). That sat over
  the X3 cage as a second eye.
  **Game-code change (one guard):** `scripts/enemies/watcher.gd` `_ready()` builds that eye only when the body is not
  the Tripo one (`custom_look.tripo`). The classic look keeps it. Test: "the X3 Watcher is its own eye".

- At the 38-degree game camera, the eye showed low on the ball, and the caged sphere did not read as an eye. The
  base pose tipped the front down (+8, the eye +5). It now tips it **up**: hips -12, the eye -6
  (`closeups/base_pitch_game_camera.jpg`). Gate B was rerun: table above.

Takes: five watchers held in Idle, Edict, Stare, Hit and Death, at zoom 12 and 8, Mob look New. The shot mode turns
off physics, so they sit on the floor and not at float height.

In-game takes, Mob look New, key light 0.4: `ingame/watcher_z8.jpg`, `watcher_z12.jpg` and `watcher_z8_crop2x.jpg`.
Left to right: Idle, Edict (eye wide), Stare, Hit (eye squeezed shut), Death (half-lidded, rolled).

`x3_clips.glb.import` is tracked with `animation/fps=60`. Godot's default of 30 would resample the 60 fps keys.

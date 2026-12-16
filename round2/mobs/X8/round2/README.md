# X8 Mired Soul: round 2 (the coordinator's review of round 1)

Branch `tripo-mobs-x8`, commit bcd1f130. The round-1 material is one folder up and unchanged.

## 1. Death: red patches in the heap, fixed at the source
I found every visible back face per frame with a raycast from the game camera (`insp/bf.py`), grouped by body part. In round 1, almost all of the red was three things:
- **Hair cards.** They are one-sided, some of them face the scalp, and the 0.3 mm back sat on the wrong side.
- **The Tripo head shell.** It turns inside out under the jaw, and this showed when the head tipped back in Hit and in the Death recoil.
- **The skirt's outer face.** The crumpled heap folds the mud over itself, and the underside of the fold showed.
- **The puddle plug.** It was one-sided, which caused the red ring at f94.

The fixes, in `rig_x8.py`:
- **Hair, head, mud splats and the skirt's outer face** now use `x8_ds`. This is the body material, double-sided (glTF `doubleSided`, so cull is disabled in Godot), with albedo only. Their back sides are drawn with their own paint.
- **The hair's 0.3 mm solidify back** was dropped, because the cards are double-sided now.
- **The skirt's dark back (`x8_inner`) and the puddle plug** are double-sided too.

Body: 17,981 triangles (was 18,803). Three materials, none of them emissive, and no animations in the body glb.

The gate's red now marks only single-sided materials (`x8_common.setup_render`). A double-sided material's back is drawn in game, so it is not see-through.

In the clips, Hit and the Death recoil move part of the head turn into the neck (Hit: neck Z12, head Z7; recoil: neck Z7, head Z4). Death's recoil arms open slightly instead of pinching the armpit.

**Results (Death has 0 red at the game camera):**
- `gateB/death_every3.jpg`: every third frame, f1-f169. Red pixels counted on all 57 renders: 0.
- `gateB/attacks.jpg`: Death column, game and front views: 0 red pixels.
- **Raycast over every second Death frame:**
  - At most 1 face is visible, of at most 1 cm², on 5 of 85 frames.
  - That face is an armpit crease. It sits 1-9 mm over the skin behind it, so the ray then lands on front-facing skin, not on the background.
- **The rest of gate B:**
  - Hit: 6 red px at the game camera, the same armpit crease.
  - Grasp: 3 px.
  - Claw: 1 px.
  - The worst frame in any view is 0.06 %.

## 2. Grasp: its 0.42 pose now reads apart from Idle and Drift
At 0.84 s, which is 0.42 of the clip, Grasp is a lunge to seize:
- Both arms are flung out (raise 60 forward + 32 to the side) and down, with elbows 8 and hands open.
- The chest is pitched hard over (hips 24, spine 16, chest 14) and the head is thrust at the target.
- The whole mud surges 16 cm toward the target: the puddle and the column ride the root's forward keys.
- At 1.04 s the arms close on the prey (elbows 44-48, wrists curl), then drag back.

The gather (0.36 s) and the overhead haul (0.66 s) are unchanged.

`gateB/silhouettes_idle_drift_grasp_claw_blender.jpg` shows Idle, Drift, Grasp at 0.42 and Claw at 0.42, side by side at the game camera. The in-game version is `ingame/`.

**Caps:**
- 0 fails.
- Grasp maximum shoulder raise 99, elbow 59, wrist 30 / 0 / 6.
- 0 spikes and 0 snaps.

**Foot drift:** the gate measures 24.5 cm in Grasp, because the puddle itself surges 16 cm forward on purpose. The feet ride with the puddle, so about 16 cm of the 24.5 cm is that surge. The rest is the lowest links swinging in the lunge, as in round 1 (9 cm).

## Gate B (r8)

| clip | frames | cap fails | spikes / snaps | sludge link max deg | sludge foot drift cm | hand-trunk cm |
|---|---|---|---|---|---|---|
| Idle | 181 loop | 0 | 0 / 0 | 59.8 | 0.89 | 24.3 |
| Drift | 97 loop | 0 | 0 / 0 | 41.9 | 1.8 | 43.8 |
| Grasp | 121 | 0 | 0 / 0 | 117.6 | 24.5 (puddle surges 16 cm) | 17.2 |
| Claw | 73 | 0 | 0 / 0 | 95.5 | 6.2 | 23.7 |
| Hit | 37 | 0 | 0 / 0 | 59.7 | 1.7 | 28.8 |
| Death | 169 | 0 | 0 / 0 | 166.6 | (sinks) | 7.4 |
| Rise | 97 | 0 | 0 / 0 | 179.8 | (rises) | 27.6 |

The sheets are in `gateB/` (clip_*, attacks, death_every3, death_side, gateb.json) and `closeups/`.

## Godot (one glock hold: import, probe, tests, in-game takes)
- **Import:** clean.
- **Bone probe, Godot vs Blender:** worst 0.99 cm over 7 clips.
- **Tests:** guardian_tripo, mob_models, own_clips_only, third_circle_mobs. ALL TESTS PASSED.
- **Errors:** SCRIPT ERROR / Parse Error / "couldn't resolve track": 0.
- **`ingame/ingame_z8.jpg` and `ingame_z12.jpg`:**
  - Final build, Mob look New, floor 7 (guardian_look with `--rise --solo`).
  - Six Mired Souls hold, left to right, Idle, Walking_C (Drift), Spellcast_Raise (Grasp), Unarmed_Melee_Attack_Punch_A (Claw), Hit_A and Death_B, all at 0.42.
  - The minimap is clear.
- **`ingame/ingame_z8_crop2x.jpg`:** the same take at zoom 8, cropped and scaled 2x.
  - In game, Grasp at 0.42 reads as the pitched-over lunge, apart from Idle and Drift.
  - The Death heap shows no holes.

## Sink check (coordinator, after the round-2 pass): Blender only
Branch commit `8d574b68`. Sheets: `sink/sink_Death_game_every3.jpg` (f85-f169) and `sink/sink_Rise_game_every3.jpg` (f1-f61). They are rendered at the game camera (ortho, game pitch, about game zoom) with an opaque floor at z 0. Every frame's numbers are in `sink/sink.json`.

**First run, on the round-2 build.** The checks gave:
- **(a)** passed.
- **(b)** failed. Below the floor, the arms reached up to 52 cm outside the puddle's opening (60 cm at the start of Rise), and the flared column reached up to 20 cm outside.
- **(c)** passed.

The fix:
- `x8_common.column_solve`: once the body sinks, the sludge chain feet gather in toward the axis (to 10 % of their radius over 0.5 m of drop). The heap bulge is switched off while it is drawn down.
- `clips_x8.py`: the Death sink (from 1.5 s) and the Rise start are upright, with both hands reaching up over the bowed head and elbows bent in, the right hand higher. Before, one arm was flung out and the body leaned.
- Hit and the rest of the clips are unchanged.

**Results on the fixed build:**
- **(a) Column height above the floor:**
  - Death: the highest column vertex is 0.42 m, at f85 before the sink, while the body still stands in its puddle. It drops below the puddle top (z 0.107) at f95 and below the floor from f98 on.
  - Rise: the column is below the floor until f38 and comes back above it from f39.
- **(b) Below-floor footprint:**
  - Rise: 0 vertices outside the opening, on every frame.
  - Death: below-floor vertices outside the opening's radius occur on 76 frames (f94-f169). The worst is 5.5 cm (column, f109-f111), and up to 89 vertices on a frame (arms and column, about 5 cm).
  - All of them are inside the puddle's outer rim (rim radius 0.46-0.56 m, opening 0.33-0.46 m), so they sit under the puddle itself, never under bare floor next to it. 0 vertices are outside the rim, on all frames of both clips.
- **(c) Game camera:**
  - No stretched column shows above the floor on any frame.
  - Death: the column shows above the puddle only on f85-f92, which is the normal skirt of a still-standing body. The body is fully under the floor from f125.
  - Rise: the column shows only from f42, once the body has risen.
  - Red pixels on the sink sheets: Death 0. Rise has 1 pixel, at f31.

**Gate B on the new clips (`gateB/`, `closeups/`):**
- 0 cap fails, 0 spikes and 0 snaps in every clip.
- Hand to head, which was 0.1 cm with the arms over the head before the head was bowed:
  - Death: 1.6 cm.
  - Rise: 1.4 cm.
- Death red at the game camera: 7 px over all renders, worst frame 0.004 %.

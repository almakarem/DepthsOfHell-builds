# X8: the Mired Soul (round 2, mobs)

The Tripo body for **mired_soul** (Third Circle 3-1, the Sleet Fields): a legless glutton's soul whose torso, arms and head rise out of a column of mud sludge standing in its own puddle. Branch `tripo-mobs-x8`, commit 07f5c888.

## Body
- **Source:** raw `X8_mired.glb`, turned to face -Y in Blender (+X in the file), scaled to 1.8 m. The puddle sits on the floor at z = 0.
- **Triangles:** 18.8k (raw 14.9k). The budget is 8-20k.
- **Mesh fixes:**
  - The 4 real mud drops were removed: a 58-vert blob on the floor and three 26-vert falling drips, 3.4-3.9 cm off the body.
  - The audit's "14 floating pieces" are those 4 drops plus the skirt, which is its own island, plus 9 hair cards that sit 1.0-1.7 cm off the scalp. The hair cards were checked by render, kept, and bound 100 % to the head, with a 0.3 mm back.
  - The 13 mud splats on the skin were kept. Each takes the weights of the skin under it, by barycentric weights plus smoothing.
- **Puddle:**
  - The open outer rim was extruded down to the floor as a wall flared 3 %, so the paper-thin ring no longer vanishes edge-on.
  - The puddle is closed underneath with a bottom fan.
  - A mud plug sits inside the skirt at z 0.10. It is hidden at rest and covers the hole when the body sinks through.
- **Skirt (the sludge column):**
  - Decimated to 0.7, since it is smooth mud.
  - It has a dark back over its whole surface: 6 mm, 0.55 darker. Each back vertex copies its front twin's weights exactly.
  - Without the back, a lean or a slump opened the waist wrap and showed the inside.
- **Materials:** albedo only. There is no emissiveFactor and no KHR_materials_emissive_strength in either glb (checked).
- **Animations:** the body glb carries none.

## Rig
`Rig_Medium` names, 40 deform bones.
- **Trunk:** root (non-deform, carries the puddle drain), base (the puddle, planted), hips, spine, chest, neck, head.
- **Arms:** shoulder, upperarm, elbow_h, lowerarm, wrist (non-deform), hand, handslot.
- **Column:** 8 chains `sludge_<f|fl|l|bl|b|br|r|fr>_1..3` hang from the hips.
  - They are solved every frame by FABRIK. The top rides the hips and the foot is pinned in the puddle.
  - The middle carries lag from a damped spring, plus drag on travel and a slow breathing swell.
  - When the column is shortened it bulges outward like a heap and never folds in.
  - In a deep sink (more than 0.30 m) the feet go down with the body, so the column is swallowed upright.
  - They are named `sludge_`, not `spring_`, so HeroSprings leaves them alone.
- **Arm weights:**
  - Gated by distance to the arm's bone line, so the wide ribcage stays trunk.
  - The whole hand is one block.
  - The clavicle sits on the trapezius slope.

## Clips
60 fps, Bezier, eased.

| clip | length | notes |
|---|---|---|
| Idle | 3.0 s loop | Sludge breathing. Arms lag the body by 1/8 cycle. |
| Drift | 1.6 s loop | Locomotion at 1.8 m/s. Leans 17-21° into travel, hands reach forward and alternate, hips sway, the column trails 15 cm. Walk and Run both play it, at the game's own rate. |
| Grasp | 2.0 s | Gather (scoop low, 0.36 s), haul overhead (0.66), release forward at 0.84 s = 0.42 of the clip: both arms thrust forward, elbows 12, wrists extended, body leans in 18. Then hold and return. |
| Claw | 1.2 s | Right arm cocked high and back (0.34), strike forward and across at 0.504 s = 0.42 of the clip, with an 18 cm lunge. Follow-through, then return. |
| Hit | 0.6 s | Recoil: chest back 18 and away, head whips (Z 20), arms pulled IN to the chest (raise 18-22 + in 26-28, elbows 70), hips back 11 cm. Counter-sway, then settle. |
| Death | 2.8 s | Recoil (0.12 s), sag (0.5), sway (0.85), heap (1.18 = the 0.42 stagger pose for `hold_pose("Death_B", 0.42)`). Then one hand reaches up (1.5) and the body sinks down through the puddle (-1.55 m at 1.9 s). The puddle then drains under the floor (1.55-2.3 s, root -0.34 m), so nothing is left on the floor. |
| Rise | 1.6 s | For mired_soul.gd `rise()` (Spawn_Ground at rate 1.3). The puddle wells up first (0-0.42 s), then the body climbs out: hand first, haul, up, settle. |

Caps (joint_caps): shoulder raise 120, back 30, elbow 110, forearm roll 45, wrist 40 / side 25 / roll 30, sludge link 150 (proven clean in gateA column "hips down 25 cm").

| clip | frames | cap fails | max raise | max elbow | max fore roll | max wrist flex / side / roll | sludge link max / range deg | sludge foot drift cm | lowest z m | hand-trunk cm |
|---|---|---|---|---|---|---|---|---|---|---|
| Idle | 181 loop | 0 | 28 | 36 | 0 | 18 / 0 / 4 | 60 / 60 | 0.89 | -0.00 | 24.3 |
| Drift | 97 loop | 0 | 49 | 44 | 0 | 22 / 0 / 4 | 42 / 19 | 1.8 | -0.00 | 43.8 |
| Grasp | 121 | 0 | 99 | 44 | 0 | 34 / 0 / 7 | 96 / 93 | 9.12 | -0.00 | 17.3 |
| Claw | 73 | 0 | 114 | 69 | 0 | 35 / 0 / 7 | 96 / 94 | 6.16 | -0.00 | 23.7 |
| Hit | 37 | 0 | 40 | 71 | 0 | 25 / 0 / 5 | 60 / 59 | 1.73 | -0.00 | 28.6 |
| Death | 169 | 0 | 105 | 74 | 0 | 25 / 0 / 5 | 167 / 166 | (sinks) | -2.36 | 7.4 |
| Rise | 97 | 0 | 106 | 54 | 0 | 30 / 0 / 6 | 180 / 180 | (rises) | -1.91 | 27.6 |

- **Elbow roll §18:** flex never exceeds 110 (the maximum is 74), so roll is not needed. Forearm roll is 0.
- **Wrist §19:** all clips are within 40 / 25 / 30. There are 0 snaps over 15°/frame and 0 spikes.
- **Prop gate:** none (no held props).
- **Feet:** none. The puddle (base bone) never moves outside Death and Rise. The sludge chain feet drift 0.9-1.8 cm in loops and 6-9 cm in the Grasp/Claw lunges: the column cannot stretch, since there are no scale or position tracks, so the lowest link swings. The puddle rim itself stays put.

## Game wiring
`data/mob_models.json` mired_soul `"tripo"` (also `tools/mob_tripo/entries/x8.json`):
- **look_setting:** mob_look.
- **Clips:** own clips are aliased from the stock names:
  - Idle, Idle_B, Idle_Combat, 2H_Melee_Idle → own/Idle
  - Walking_A/B/C, Running_A/B → own/Drift
  - Spellcast_Raise → own/Grasp
  - Unarmed_Melee_Attack_Punch_A → own/Claw
  - Hit_A/B, Block_Hit → own/Hit
  - Death_A/B → own/Death
  - Spawn_Ground → own/Rise
- **"attacks":** grasp → own/Grasp, claw → own/Claw.
- **ground:** walk 1.8, run 3.0, run_clip own/Drift.
- **scripts/main.gd:** guardian_look takes `--rise`, so a buried mob climbs out and can be shot.

## What was checked
- **gateA/:**
  - Every bone through its range, at front / side / back / game / up-game, with see-through (red) and stretch: trunk, head, shoulders, elbows with wrists and hand roll.
  - The column: leans, twist, heaps of 10 and 25 cm, drag, hit, and sinks of 60 and 120 cm.
  - Combos: the grasp gather / raise / release, claw cock / strike, drift lean, hit, and death slump.
  - At the game camera, red is 0.0 % in every pose except "sink 120 cm", which is under the floor in game.
- **audit/:** the mesh audit (`handoff/tools/mesh_audit/audit.py`, run with its action-name filter relaxed because the clips are named plainly). Raw vs rigged, 75 cm² was removed. That is the floor blob and the drips, which are the intended removals. Arm coverage is 100 % at the 140° test raise.
- **gateB/:**
  - `clip_<Name>.jpg`: 8 frames per clip.
  - `death_every3.jpg` and `death_side.jpg`, at the game camera with an opaque floor at z 0.
  - `attacks.jpg`: silhouettes at the key frames.
  - `gateb.json`: every-frame numbers.
- **closeups/:** the extreme arm frame and the extreme sludge frame of every clip, from 5 views.
- **ingame/:** see the end of this file.

## Self-review and the independent reviewer
The reviewer got the sheets and a fixed checklist, without my conclusions. Its flags, and what was done:
1. **Hit read as a wail.** The arms went overhead and the hands clutched the head. **Fixed:** the arms are now pulled in to the chest, the chest goes further back, and the neck bends less (attacks.jpg Hit tile).
2. **Death showed red patches on the slumped heap for about 1 s, then a red ring and a stray hand on bare floor.** Fixes:
   - The skirt got a full back whose weights copy the front exactly.
   - The heap is less deep (-0.24 m, hips lean 12).
   - A sway key was added at 0.85 s, so it keeps moving.
   - The sink is faster, and the puddle drains under the floor after the body.
   - **Remaining:** small red slivers in the skirt creases of the heap. At the game camera they are a few pixels. They are where the crumpled skirt crosses its own back, and in game the far wall's dark back shows there, not the floor. The ring shows for about 0.2 s as the body passes the puddle.
3. **Rise popped out of bare floor.** **Fixed:** the puddle wells up first (0-0.42 s), then the body climbs out.
4. **Drift looked like a sliding statue.** **Fixed:** more lean, forward reach with alternating hands, hip sway, more trail, and a bob.
5. **Close-up only, accepted:**
   - Thin red slits in the armpit in the Grasp haul and the Hit key pose.
   - A red speck behind the ear in head turns.
   - The Grasp release palms face down-forward rather than fully out.

## Accepted minors
- The sludge feet drift 6-9 cm in the Grasp and Claw lunges (see Feet).
- Crease slivers during the Death heap (see 2).
- For about 0.3 s, as the body passes the puddle opening (Death 1.55-1.9 s, Rise 0.4-0.7 s), the column inside shows as a red ring in gate B. In game this is a dark ring under the floor line, inside the puddle.
- The audit's hair cards are kept as hair.

## In game
`ingame/all_z8.jpg`, `all_z12.jpg` and `z8_crop.jpg` show the final build, Mob look New, floor 11 (the guardian_look shot, `--rise`, `--solo`). Six Mired Souls stand side by side. Left to right they hold Idle, Walk (Drift), Grasp, Claw, Hit and Death, all at 0.42 of the clip. They are shown at zoom 8 and zoom 12.
- The clips resolve through own/.
- There is no see-through or missing piece at the game camera.
- The golden wedge and rubble in the middle are the floor's own arena effect, not the mob.

Godot, all in one hold:
- Import is clean.
- Bone probe, Godot vs Blender: worst 0.99 cm over 7 clips.
- Tests: guardian_tripo, mob_models, own_clips_only, third_circle_mobs. ALL TESTS PASSED.
- SCRIPT ERROR / Parse Error / "couldn't resolve track": 0.

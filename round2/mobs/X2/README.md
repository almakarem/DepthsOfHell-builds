# X2: Reliquary Mimic (`reliquary_mimic`), worker mob_x2, 2026-12-16

Game branch: `tripo-mobs-x2` (DoH), commit 09ad41af. The mimic has its own Tripo body on its own rig. It holds no props.

## Body and rig (tools/character_fit/rig_x2.py)
- Tripo raw X2_mimic.glb: 14,521 tris, which became 14,370 after the back gable panel in the lid gap was removed. The textures were shrunk from 4096 to 2048 jpg (1.8 MB). There is one material and no emissive.
- It is built 1.0 m tall. mobs.json scale 0.9 x entry scale 1.1111 = 1.0 in game.
- Bones (20):
  - root
  - hips (the box)
  - lid: the jaw. The raw's floating lid was set down on the box's back edge and hinged there; it is shut at -28.8 deg and gapes to +24.
  - tongue_1..5: the hidden back half is bent down the throat. The tongue lags down the chain and is drawn in by scale whenever the lid nears shut.
  - thigh/shin/foot for fl, fr, bl and br: IK-planted claw legs.

## Gate A: rig sweeps (gateA/)
- Sheets: lid (shut / half / gape / side), tongue (curl, droop, root, yaw, roll, drawn in, lolling), legs (crouch, lift, swing, stride, splay, body pitch / roll / yaw, leap), combos, and zoom 8/12.
- Mesh audit (audit/, tools/character_fit/audit_x2.py):
  - Raw surface lost: **0 faces**.
  - Removed on purpose: the back panel (106 faces).
  - Moved on purpose: the lid reseated with the mouth flesh refitted (6,243 faces), and the tongue's back half bent into the throat (397 faces).
  - See-through at zoom 8: no green holes. The red is back faces inside the mouth (the tongue underside and mouth floor). The material is double-sided, so in the game these render as textured flesh.
- Caps:
  - lid open -28.8..24, side +-5
  - tongue pitch -25..30, yaw +-22, roll +-15, root -35..12, shrink 0.42..1.05
  - hips pitch +-25, roll -92..25 (only Death goes past 25), yaw +-30
  - knee bend 0..120, thigh swing 0..60, foot pitch -40..50

## Gate B: clips at 60 fps (gateB/, closeups/; tools/character_fit/clips_x2.py, sheets_x2.py)
Every frame is measured.

| clip | s | ground m/s | foot slide max cm/frame | under floor | caps broken | frozen 0.3 s | loop seam (step / clip's max step) |
|---|---|---|---|---|---|---|---|
| Idle (shut, lid twitch + chatter) | 4.0 loop | 0 | 0.00 | none | 0 | 0 | 0.41 |
| Walk (claw patter) | 0.8 loop | 0.7 | 0.05 | none | 0 | 0 | 1.0 |
| Run (bounding hops, chomp on landing) | 1.0 loop | 3.9 | 0.16 | none | 0 | 0 | 1.0 |
| Pounce (gather, flight 1.18-1.88 s, slam shut) | 2.8 | - | 0.91 (back claws, takeoff push frame) | f73 foot -0.51 cm (takeoff) | 0 | 0 | - |
| Snap (bite at 0.42) | 1.0 | - | 0.27 | none | 0 | 0 | - |
| Hit (knocked back, front claws lift) | 0.6 | - | 0.29 | none | 0 | 0 | - |
| Death (topples onto its left side, lies slack) | 2.6 | - | 0.25 | none (body min -0.04 cm) | 0 | 0 | - |
| Wake (Jump_Land: bursts out of the disguise) | 1.0 | - | 0.27 | none | 0 | 0 | - |

- Lid against the rim: 0 in every clip. The tongue is never outside the walls while the lid is near shut (0 vertices in every clip).
- Elbow/forearm roll, wrist and the prop gate do not apply: there are no arms and no props.

## Godot (one hold, plus a second hold for stills only: the first stills were shot on the wrong floor)
- Headless import: no Parse or Compile Errors. "couldn't resolve track": 0.
- Tests `--only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs`: **ALL TESTS PASSED** (godot_tests.txt), including "a reliquary_mimic spawns, attacks (snap) and hurts" and "a Reliquary Mimic stands as a reliquary".
- In-game bone probe (tools/probe/mob_probe, the game's own load path) against Blender: probe_ingame_vs_blender.txt.
  - Clip lengths match, with a one-frame lead-in: the glTF export puts frame 1 at 1/60 s. Mob_probe_blender compares frame f+1 against Godot's f, so in the fast Run the gap reads up to 7 cm.
  - The time-matched probe (tools/character_fit/probe_x2.gd + probe_x2_check.py, lid and tongue included) is within **0.78 cm** at worst.
- In-game stills (ingame/, floor 3-4 The Confessionals, Mob look New, no `--light`):
  - Idle / Pounce gather / Snap / Hit rows at zoom 12 and 8.
  - Walk and Run, Pounce takeoff / flight / landing, Death x2, the back, and the disguise.
  - A new `--spring` flag for the guardian_look shot mode throws off the disguise.

## Review
- Self-review and one independent reviewer, who saw the sheets only.
- Flags and what was done:
  1. Death ended upright, like Wake. **Fixed**: it now topples over its left claws onto its side, rocks once and lies there with the right legs curled and twitching. The reviewer re-checked and passes it.
  2. and 3. The Pounce flight was small on the sheets and looked like Snap. **Withdrawn** by the reviewer: in the game enemy.gd lifts the whole model up to 3 m (a sine over 0.5 s) on top of the clip's own 0.45 m hips lift.
  4. Run hops look small: accepted. At 3.9 m/s and 15 cm legs a contact is a one-frame tap, and the legs swing up to about 88 deg a frame on that tap.
  5. Back faces inside the mouth: accepted. The material is double-sided, so they render textured.
  6. A possible mouth-corner slit: close-up only, not visible at zoom 8.
  7. The lid peeks open in Walk and Idle: intended (a hungry mimic). The disguise is a separate prop.
  8. The shut lid's top is pale at the front camera: that is the texture.
- Accepted minors:
  - Pounce takeoff: back-claw slide of 0.9 cm/frame for one frame, and a foot -0.5 cm.
  - After the Death topple the tongue lies mostly inside the mouth.
  - The one-frame lead-in on every clip.

## For the manager
- The reliquary disguise prop (ThirdLook "reliquary", ingame/disguise_z8) is noticeably larger and brighter than the 1.0 m mimic body. When it springs, the mimic shrinks. Possible fixes:
  - raise the tripo entry `scale` (about 1.4 would match the prop's footprint);
  - scale the prop down;
  - accept it, since debris and dust cover the swap.
- Optional: mobs.json `leap_height` for the pounce (the default is 3 m).

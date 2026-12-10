# Lucia, the Fallen Star: own clips, gate B (bake k8)

Rig: gate A b15 (tripo-rigs-lucia 7588916). The b16 rig fix was not built; see "b16" below.
Clips: `assets/characters/guardians/lucia/lucia_clips.glb`, from `tools/character_fit/gmoves_c1.py` (`lucia_own`, `MAKERS["lucia"]`). They are 60 fps and use the `lucia_` prefix with own_clips_only, the same setup as Aria and Ravus.

## Clips (frames at 60 fps)
| clip | frames | game use |
|---|---|---|
| idle | 181 (loop) | Idle |
| walk | 67 (loop) | Walking; ground walk 0.85 |
| run | 44 (loop) | run by ground speed; ground run 2.24 |
| hit | 28 | Hit_A/B |
| roar | 133 | Taunt |
| death | 145 | Death (topples; the sword falls first: drop/sword) |
| lance | 97 | star_lance |
| starfall | 133 | starfall |
| shard | 121 | halo |
| dive | 121 | lucia_dive (a leap: wind-up, air, landing stroke) |
| feathers | 109 | lucia_feathers |
| constellation | 133 | lucia_constellation |
| supernova | 145 | enraged |
| eclipse | 157 | enraged |
| kneel | 61 | fade(): hold_pose("lucia_kneel", 1.0) |
| standup | 61 | _rise(): play_once("lucia_standup") |

There is no dash clip: Lucia's code plays no dash, so the dive's flight stands in for it on the weapon page.

## Rules, every frame (tables/clearance_rules.txt, tables/lugate.json)
- **Blade to skull and halo:** at least 8 cm on every frame of every clip. The worst is 0.226 m, at the roar's halo, f30. Godot test: 0.246 m (supernova).
  - Earlier bakes had eclipse at 0.2 cm, roar at 3.6 cm and dive at 7.1 cm. The fix was to replace the solver holds with sword-arm angle presets chosen from a grid (`armgrid.py`). The grid records each pose's blade elevation and heading and its clearance to her skull and halo.
- **Sword ready in idle and locomotion:** upper arm 15 forward, elbow 76 at the joint (asked 90), carried out 50, forearm roll 30, point 20 toward the foe. The blade stands 72-83 up, and its tip is at least 1.26 m off the floor.
- **Elbow and roll:** the highest elbow is 85, so the roll rule (elbow over 110, roll within ±60) has 0 frames to check. Wrist: at most 29 (cap 35). CAPWARN: 0.
- **Legs:** knees at most 58 (cap 60). Hip forward at most 35 (cap 35).
- **Wings:** wing_hand fold at most 17 and curl 0. They tilt down by up to 20 when the trunk leans past 10. Every clip carries them 14 up, 8 forward and spread 12, for the strut gate.
- **No overhead both-arms-in pose:** the raised attacks lift only the sword arm (HIGH/WIDE presets); the left hand stays forward and low.
- **Planted feet (tables/slide.json):** one-shots slide at most 0.3 cm, death 3.3 cm. Walk and run show 2-9 cm by this metric, which counts the heel roll. That is the same as Aria's shipped run (5-8 cm).
- **Hit frames:** the blade's speed peak sits 2 frames before the 0.42 hit on the lance (38 vs 40), the dive (48 vs 50) and the shard; 9 frames before on the eclipse, where the blade arrives down at the hit. The clip events are at the hit frames (`data/guardian_events/lucia.json`).

## Strut (tables/strut.txt, strut_lucia.py, every 2nd frame, 7 yaws)
- Hair: 0 fails.
- Robe: 24 fails (0.25-0.28 m, roar and constellation at yaw +70).
- Wings: 321 fails, 0.25-0.42 m. The lowest torn primaries hang free of the wing when the attacks beat the wings (dive, feathers and constellation are the worst).
- Loco: idle 0, run 2 (0.267), walk 11 (0.335).
- **Not met.** Even the rest pose measures 0.24 with this gate.

## Limb gate (limb_gate.py, bake k5)
Shallow contacts only: the inner left upper arm against her ribs, and the wing roots against her back, at most 5 cm and 22 vertices. The sword was not checked against the body by a separate prop gate.

## Weapon angles (weapon_angles/)
Pages at zoom 8, game pitch, yaws 0, ±20, ±45, ±90, plus an up_side close-up. They cover idle, walk, run, dive (stands in for dash), hit and roar. These are Blender renders at the game camera, not in-game takes.
- The blade reads clearly at +20, ±45 and ±90.
- At yaw 0 it shows only as a short, foreshortened stub at her right side.
- At -20 it is mostly hidden against her pale pauldron and wing.

## Armpit (armpit/)
Close-ups from the side (up_side, plus front, game and back) of the raised-arm extremes of every attack. The steel under the pauldron reads grey, as armour, not black.

## b16 (b16/)
With the right hip back 25, the thin dark strip in the gate sheet is the right wing's lowest primary, not the robe edge.
- It hangs over the robe, which has swung back with the leg. It vanishes when the wings are masked (lp_b15_r25.png, lp_b15_l25.png).
- The robe's hem already rides the leg (leg share 0.95). Lowering it lets the heel poke through the back hem.
- The rig was not rebuilt.
- Still open: in the run's pure side view (yaw 90), the robe's side slit opens into a dark hollow.

## Godot (--retries 0, 0 SCRIPT ERROR or parse errors)
All pass: guardian_tripo, joint_lock, held_stow, own_clips_only (with new Lucia checks: all clips present, sword on a bone, blade clearance), skinning, mob_models, guardian_clips, clip_events, guardian_death_props and second_circle_guardians (kneels and holds in lucia_kneel, gets up in lucia_standup), second_circle_movesets, vfx and cast_fx. Game commit e8d7d78 on tripo-rigs-lucia.

## Files
- `sheets/`: every 60 fps frame of every clip, game camera and side (game pitch, yaw 90).
- `lucia_clipsB_game_side.mp4`: every clip at 30 fps, game camera and side.
- `weapon_angles/`, `armpit/`, `tables/`, `b16/`.

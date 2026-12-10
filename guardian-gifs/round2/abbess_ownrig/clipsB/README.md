# The Abbess: own clips, gate B (bake k1r) — NOT clean, open flags below

Rig: gate A rig b12 (tripo-rigs-abbess edac88b). Clips: `assets/characters/guardians/abbess/abbess_clips.glb`, made by `tools/character_fit/gmoves_c1.py` (`abbess_own`, `MAKERS["abbess"]`). They run at 60 fps, use the `abbess_` prefix and are set to own_clips_only. Game commit: 761dd82 on tripo-rigs-abbess.

## Clips (frames at 60 fps)
| clip | frames | game use |
|---|---|---|
| idle | 192 (loop) | Idle |
| walk | 78 (loop) | Walking_B; ground walk 0.62 |
| run | 48 (loop) | run by ground speed; ground run 1.9 |
| hit | 28 | Hit_A/B (a recoil: she leans back, head snaps back, bell flung out) |
| roar | 133 | Taunt |
| death | 145 | Death_A |
| hook | 91 | abbess_hook (shackle) |
| bell | 109 | convent_bell (the big ring swing) |
| bellall | 121 | abbess_bellall (enraged) |
| splash | 79 | abbess_splash (released at 0.7) |
| baptism | 115 | abbess_baptism (graves) |
| sink | 97 | abbess_sink (burrow; under the floor on purpose after 0.44) |
| rise | 97 | emerge (under the floor on purpose until 0.3) |
| vespers | 193 | abbess_vespers (hold_seek 0.42, anim_rate 0.45, held 4 s) |
| flood | 121 | abbess_flood (enraged, skyfall) |

## What changed in this round (k1n to k1r)
- **Sink and rise pops fixed.** The floor pass lifted the frames between the hit and the start of the "under" window back onto the floor. That caused a 43 cm one-frame jump (sink f43) and a 28 cm jump (rise f29). Sink now starts down at 0.44, and rise is back on the floor by 0.3. The largest one-frame step is now 8.6 cm (sink) and 10 cm (rise), as part of a smooth 1 m descent or ascent.
- **Rise windup.** It matched the roar's windup (IoU 0.911). She now comes up crozier first, holding it high and upright at her right, with the bell at her breast. The key check flags 0 pairs; the closest pair is 0.875.
- **Vespers no longer freezes.** The game held her on the last frame for about 2 s. The soft rings now continue to the last frame, and `data/mobs.json` sets abbess_vespers `"anim_rate": 0.45`, so the rest of the clip (0.58 of 3.2 s) fills the 4 s hold.
- **Crook over her face at the game camera.** In-game, at +20 (and in the run at 0), the upright crook sat over her face. The crozier upper arm now sits a little wider (o 0.18 to 0.3; run 0.42), and the shaft is slid 0.32 m up through her fist (`carry_up`, also used in the hit). The crook now rides above her veil. Turning the forearm out instead tilted the shaft across her face (rejected).
- **Splash** flings the crozier out wide, so it no longer crosses her face at +20.
- **Flood hit** thrusts the bell up before her as the crozier lands, instead of the sink's low, wide arms.
- **Hook draw** raises the bell before her as a ward.

## Numbers (tables/)
- **Prop clearance per frame, every frame of every clip** (`abgate_every_frame.txt`: gate_a CLEAR_BOX, CLEAR_DENSE and CLEAR_ARMW against skull, veil and wimple):
  - Crozier: at least 0.114 m (hook f20).
  - Bell: at least 0.174 m (rise f24).
  - 0 frames under 8 cm.
  - The Godot test measures the same thing on the game's own props: 0.120 m (hook at 0.38 s).
- **Prop through the habit or body** (`prop_gate.txt`): none in any clip. 0 frames under the floor, except sink and rise under the floor on purpose.
- **Caps:**
  - Hip forward at most 35. shin_back at most 39 (run), 30 in walk.
  - The only frames past a cap are elbow.r 71 in the hook draw (25 frames). This is an allowed attack bend; the crook clears her head by 0.114 m there.
  - Bell elbow.l reaches 82 in the rise and 78 in vespers (bell held at her breast). Bell clearance is at least 0.174 m.
- **Pops** (`pops.txt`, largest one-frame step): one-shots have hand steps of at most 0.21 m, all at strike frames (bell f42, hook f36, flood f48). Feet and hips: at most 0.044 m outside sink and rise.
- **Key poses** (`keys.json`, body silhouette IoU at the game camera, yaw 0 and 45): 0 pairs above 0.9. The closest is sink windup vs rise held, 0.875.
- **Strut, slide and limb gates on k1r** were still running at hand-off; the numbers below are from k1m. Strut: 0 fails. Slide: one-shots 0, death 4-6 cm, run 3-5.6 cm and walk 3 cm (heel roll). Limb: shallow sleeve contacts that are already there at rest. The ready pose change touches walk, run and idle, so re-read the k1r numbers in the scratch `k1r.gates.txt`.

## Pages
- `silhouettes/sil_held.jpg`, `sil_windup.jpg`, `sil_hit.jpg`: idle, the hit recoil, then every attack at its longest-held frame, its windup, and its game hit frame (HIT_FRAC 0.42; splash 0.7).
  - Rows: game-camera silhouette, flat dark yaw 0, flat dark yaw 45 (the model really turned), textured yaw 0, yaw 45 and side.
- `extremes/`: every attack at its held and hit frames, plus idle and hit. Views: game camera (z8), up_front, up_game, up_side and lo_side.
- `sheets/`: every 60 fps frame of every clip, at the game camera (z8), game pitch yaw 45 and her side.
- `ingame/`: Godot stills on the final bake, lit, at the game camera at zoom 8. She fills about a third of the frame height.
  - Each image has three Abbesses: left turned 0, middle +20, right -20.
  - They show every attack at its hit frame (splash at 0.7), plus idle, walk and run at 0.3 and the hit at 0.28.
  - `ingame_*.jpg` are the crops; `<clip>.jpg` are the full frames.
- Dev-only: `scripts/main.gd --turns=0,20,-20` (guardian_look) turns each shown Guardian that many degrees from facing the camera. It is shared and dev-only, the same as Lucia's 5353a66.

## Godot (--retries 0, 0 SCRIPT ERROR or parse errors)
All 14 groups pass:
- guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips
- clip_events, guardian_death_props
- second_circle_guardians, second_circle_movesets
- third_circle_mobs, third_circle_guardians, third_circle_movesets

own_clips_only includes the Abbess block:
- All 15 clips are present.
- The crozier and bell hang on bones.
- The crozier and bell stay at least 8 cm from her head, veil and wimple (nearest 0.120 m).

## Self-review (section 13) and one independent reviewer: OPEN flags
The reviewer saw only the sheets and the checklist. I verified each flag myself:
1. **Death: the dropped crozier rests at an angle** (real; `sheets/sheet_death_s02`-`s04`). From about f24 to f95 the crook is on the floor, but the shaft rises at about 15° to shin height, propped on nothing.
   - The prop gate finds no crossing into her body or legs (body clearance at least 0.135 m). The shaft passes close behind her legs in the side view.
   - It should lie flat. **Not fixed.**
2. **Hit-frame families** (real; `sil_hit.jpg`). At the hit, sink, rise, vespers and flood all show the crozier upright at her right with the bell low or forward.
   - The held and windup poses pass the numeric check (IoU at most 0.875). Even so, sink held, rise held and vespers held read alike in flat silhouette at yaw 0.
   - The hook draw and the bell backswing read close to idle at yaw 0; they are distinct at yaw 45 and from the side. **Not fixed.**
3. **Face at the game camera** (partly real; `ingame/`). After the k1q fix, the crook rides above her veil. But the thin shaft still crosses her face in idle and walk at yaw 0 or +20 from some screen positions, and in the run at -20 the crook sits near her face.
   - In the baptism she bows, so her face is hidden by design. In the hook at the hit, the bell is behind her hip at +20. **Partly fixed.**
4. **Long holds** (partly real). Baptism f48-71, roar f48-71 and bellall f48-71 barely move frame to frame at this scale. These are held strike poses under 0.4 s at game speed.
   - Vespers moves only slowly: gentle bell rings at anim_rate 0.45. No breath or weight-shift layer was added. **Not fixed.**
5. **Free bell arm low** at the sink, rise and flood hits (weak, not dead).
6. **Pinholes in the flat silhouettes:** specks in the veil and sleeves. These come from thresholding the textured render's highlights, not from mesh holes; the lo_side and up_side views are clean.
7. **Rise f0-11:** the crozier shows before her hand comes above the floor. This is under the floor by design, and the game hides her there.

Reviewer passes: (b) holes, (c) the veil moves in the hit and death, (d) no faceted shading, (e) the crozier and bell read in-game (the hook at -20 shows the crook edge-on), (i) the crozier is upright and the bell carried at rest, nothing trails.

## Next round
- Death: lay the crozier flat.
- Make the sink, rise, vespers and flood hit poses distinct.
- Add a breath or re-grip layer to the vespers hold.
- Re-check the face at yaw 0 and ±20 in game.

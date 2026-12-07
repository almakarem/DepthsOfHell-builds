# Evelyn Duskheart (evelyn): gate B, her own clips

Code is on tripo-rigs-evelyn (not merged), commit bb91d3e. The rig is b19 (gate A, passed), unchanged. The clips are made by `gmoves_c1.evelyn_own` (the maker `evelyn`; the old retargeted set stays reachable as `evelyn_template`), at 60 fps, with smooth_clips, the cap easing, the stance lock and the floor pass. They are installed as `assets/characters/guardians/evelyn/evelyn_clips.glb` (bake k4).

## Contents
- `pages/gB_<clip>_pNN.jpg`: one row per frame. Each row has the game camera at zoom 12 and zoom 8 (the game's pixels x2.5), plus medium close-ups of the upper and lower body from the front, the game camera, her right side and the back.
  - The death is shown at every 60 fps frame (13 pages).
  - idle, roar, combo, riposte, leap, plant, bash and wings: every 8th frame.
  - walk, run, rush, block, brace and parry: every 6th frame.
  - hit: every 4th frame.
- `evelyn_clipsB_review.mp4`: all 16 clips in turn at 30 fps (28.7 s), the game camera and the front side by side, captioned "Evelyn clipsB (rig b19, bake k4)". Re-rendered 2026-12-07 in the voice/VFX round: the first cut stopped after the hit clip (13 s, 5 clips) and carried a wrong caption.
- `ingame/evelyn_ingame_take_zoom8_sound.mp4`: guardian_fight in the open floor of a room (`--open=4`), zoom 8, full volume, 60 fps.
  - The order: combo, rush, parry, leap, oath, bash, then the enraged wings and crusade, a hit, and the death at 37.22 s.
  - `ingame/moves.txt` lists the move times.
- `ingame/abilities_stills.jpg`: each move 0.6 s and 1.1 s after it starts. `ingame/death_stills.jpg`: 24 stills from 37.0 s to 40.5 s.
- `proof/`:
  - the prop gate at 60 fps (`prop_gate_k4.json` and `.txt`);
  - the bake log lines (floor pass, death plant);
  - the Godot test log (`godot_tests_gt3.txt`).

## Her moveset and the game's timing
| Clip | Length | What it is | Blow (fraction of the clip) |
|---|---|---|---|
| idle | 3.0 s loop | sword up at her right, board across her front | |
| walk | 1.1 s loop | | |
| run | 0.72 s loop | the chase run | |
| rush | 0.6 s loop | her charge (the dash clip, rate 1.3): low behind the board, the point at the foe | |
| roar | 2.2 s | sword raised, swung down level at the foe, a cry | |
| hit | 0.45 s | | |
| block / brace | 0.6 s / 1.0 s loop | | |
| parry | 1.0 s loop | the guard held while the parry lasts | |
| combo | 2.0 s | a cut from high on her right down across her, the board driven out, a lunge | 0.42, 0.62, 0.8 (mobs.json combo_fracs) |
| riposte | 0.9 s | off the parry guard: a coil and the thrust | 0.3 |
| leap | 1.8 s | crouch, spring (the game lifts her 3 m), sword raised in the air, down with the blade driven before her. Her crusade replays it three times. | 0.42 |
| plant (oath) | 1.8 s | sword raised high, driven point first into the floor as she drops low | 0.42 |
| bash | 0.9 s | board drawn in, then driven out | 0.42 |
| wings (enraged) | 1.8 s | bowed in over sword and board, then arms thrown out and up | 0.42 |
| death | 2.4 s | see item 6 | |

## Gates
- **Caps:** CAPWARN 0 over the whole bake.
  - Her caps: shoulder raise 140, elbow 130, knee 90, hip forward 45, head turn 30, arm across 0.
  - The clip rules from gate A are kept: never both arms up and in, no elbow past 130, no knee past 90 with the thigh straight, head turn at most 30.
- **Prop gate at 60 fps** (sword through body, shield through body, sword through shield): 0 crossings in all 16 clips.
  - The gate's "shield through own_forearm" count is not counted (as for the earlier Guardians). The board's grip strap sits on her gauntlet.
- **Floor check:** FLOOR_TOTAL 0 (tolerance 5 mm).
- **Events:** data/guardian_events/evelyn.json was regenerated from this bake (82 moments).
  - combo blows at 0.83, 1.23 and 1.60 s; riposte 0.27 s; leap 0.75 s; plant, bash and wings at their 0.42.
  - The death drops drop/sword at 0.32 s and drop/shield at 0.58 s; the knees land at 1.25 s and the body at 1.80 s.
- **Tests:** the Godot import plus the 15 groups (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss, spring_jumps, vfx, cast_fx, first_guardian). **485 ok, ALL TESTS PASSED.**
  - An earlier run with Blender renders going at the same time failed the vfx group's two "inferno vents" checks, a timing check on another boss's effect. The vfx group passed alone, and the full clean rerun passed.

## Items
1. **Shield mount: CHANGED from gate A.** In mob_models the shield mount was rot [0,180,0] at pos 0. It is now rot [0,0,0] at pos [0,0,-0.1] (scale 0.6766 kept).
   - With the old mount a board facing the foe needed her arm crossed past her midline, and her arm-across cap is 0.
   - Now the painted front faces forward with her forearm across the back of the board, and the board stands 0.1 in front of her fist.
2. **Sword and shield holds: FIXED (solved, not guessed).**
   - With a straight wrist her forearm lies along the grip, and the blade stands across the forearm. So each hold is solved as a whole: for the blade's line (or the board's facing), the turn about it is searched for the one that keeps every arm joint inside her caps, nearest the turn asked for.
   - The fist is drawn in when the arm cannot reach.
3. **The blade swinging through her between keys: FIXED.** Every key was clean, but the blend between some keys turned the arm the long way. Fixes:
   - combo: two in-between keys on the downward cut (the blade comes down across her front, outside her body).
   - combo: the backhand was replaced by the board driven out (the second blow, at 0.62), with the sword held low and out.
   - leap: the crouch cocks the sword up by her shoulder instead of swinging it back past her legs.
   - plant: the sword is raised high, then driven down before her, like the leap's landing.
   - wings: sword and board apart in the bow.
   - roar: the board placed clear of her sword hand.
   - leap: the board raised and out in the air and on landing (it went into her skirt with her knees tucked).
4. **Feet and floor.**
   - Her front foot sank in the deep lunges (combo, riposte, leap landing), and the floor pass lifted her off her back foot by up to 5.7 cm. The lunges are now shallower (the front leg's caps held). FIXED for combo and riposte.
   - **Accepted minor:** the leap landing still has a 4.4 cm lift on 14 frames at 0.43-0.56 of the clip. It is the moment she lands from the game's 3 m lift, and it is not visible at zoom 12.
5. **Cloak.** cloak.l and cloak.r are driven by helpers_drive and keyed on every frame of every clip.
   - FIXED: the hem went under the floor with a leg planted far forward (combo, leap, bash). The floor pass now eases that hinge toward its rest instead of lifting her off her feet.
6. **Death.**
   - Sequence: the sword slips from her fist (out by 0.13 of the clip), the shield slides off her arm (by 0.24), her knees go (0.5), and she falls forward onto her face (hips down at 1.8 s).
   - Her feet hold their place from the cut until the hips land; the worst slip is 0.4 cm a frame.
   - The props lie flat: the sword on its flattest side by her right hip, the shield on its back, front up, by her left. guardian_death_props checks they lie flat and stay (sword tilt 0, shield tilt 1 degree, both on the floor). She has no rise, so they never return to the hand.
   - FIXED: face down, the cloak stood up off her back like a sail, and her arms out to the sides drew it up. The cloak now eases onto her legs as she tips (after every drive in the floor pass), and she lies with her arms down along her sides.
   - Once down she never rises (the death "settle").
   - **Accepted minor:** the head rises about 6 cm over 0.4 s after the hips land, as the neck eases into the lie. It is not visible at the game camera.
7. **The run plays:** mob_models has `"ground": {"walk": 1.15, "run": 3.64}` (measured from the clips' planted toes), so the chase uses evelyn_run.
8. **Each ability reads at the game camera** (pages zoom 12 and the take): the wind-up, the blow at the game's hit frame, and the recovery. In the take, the hero is drawn over her as she falls toward him. That is the take's staging (the hero stands at her reach), not the clip.
9. **Not in the take:** the riposte. It needs a blow on her held parry, and the take's hero does not strike. Its clip is on `pages/gB_riposte_p01.jpg` and in the review video. first_circle_guardians checks that she parries and ripostes (`{"parry", "riposte", "crusade": 3}`).
10. **NOT FIXED (a later round):** her voice and foley. She has no recorded efforts or shouts. guardian_sounds keeps grunt, roar, breath and cast silent, and uses the heavy kit's stand-ins for her steps, whooshes, cloak, falls and the dropped sword and shield. The voice request is `audio_req/evelyn_voice.json` on claude/project-thread-mccams. No audio was generated.

## Tests added for her
- guardian_death_props: evelyn is added. The sword and shield lie beside her, flat, and stay.
- miniboss:
  - Evelyn in her own clips: every move she winds up plays an `evelyn_` clip.
  - She enrages and learns wings and crusade.
  - She dies in evelyn_death.

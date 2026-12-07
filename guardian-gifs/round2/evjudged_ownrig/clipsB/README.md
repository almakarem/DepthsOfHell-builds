# Evelyn, the Judged (evelyn_judged): gate B, her own clips

Code is on tripo-rigs-evjudged (not merged), commit 6eddea9. It brings in Evelyn's gate B code (tripo-rigs-evelyn bb91d3e, merge df86483) with both Guardians' entries kept. The rig is b25 (gate A4, passed), unchanged.

The clips are made by `gmoves_c1.evelyn_own(prefix="evelyn_judged")` (MAKERS `evelyn_judged`) at 60 fps, with smooth_clips, the cap easing, the stance lock, the death plant and pin, and the floor pass. cloak.l, cloak.r and the spring_chain_w* bones are driven by helpers_drive and keyed on every frame of every clip (clip rule 7). Installed as `assets/characters/guardians/evelyn_judged/evelyn_judged_clips.glb` (bake k2, 17 clips).

## Contents
- `pages/gB_<clip>_pNN.jpg`: one row per frame. Each row has:
  - the game camera at zoom 12 and zoom 8 (the game's pixels x2.5);
  - medium close-ups of the upper and lower body from the front, the game camera, her right side and the back.
  - The death is shown at every 60 fps frame (13 pages, bake k2).
  - The other clips: every 8th frame (idle, roar, lunge, verdict, sealslam, scales, bound, twohand, listen), every 6th (walk, run, rush, block, brace, crownbash), every 4th (hit).
  - These come from bake k1. k2 differs from k1 only in the death (the foot fix in item 6), so they are the same frames.
- `evelyn_judged_clipsB_review.mp4`: all 17 clips in turn at 30 fps (36.5 s), the game camera and the front side by side, captioned "Evelyn judged clipsB (rig b25, bake k2)".
- `ingame/`: the in-game take, its stills and the move times (see "In-game take").
- `proof/`:
  - the prop gate at 60 fps (`prop_gate_k2.json`, `.txt`);
  - the bake log lines (stance, death plant, floor pass);
  - the death curve per frame (`death_curve_k2.txt`: hips, head, ankles and toes, foot slide);
  - the Godot test log (`godot_tests_gt1.txt`).

## Her moveset and the game's timing
The game's blow lands at 0.42 of the clip (HIT_FRAC).

| Clip | Length | Ability | What it is | Blow |
|---|---|---|---|---|
| idle | 3.0 s loop | | sword up at her right, the board across her front | |
| walk / run | 1.1 s / 0.72 s loop | | ground speed walk 1.16, run 3.27 m/s (mob_models "ground") | |
| rush | 0.6 s loop | lunge's dash (`dash_anim`) | low behind the board, the point at the foe | |
| roar | 2.2 s | | sword raised, beaten down level, a cry | |
| hit / block / brace | 0.45 s / 0.6 s / 1.0 s loop | | | |
| lunge | 1.6 s | evelyn_judged_lunge | a coil behind the board, then a long thrust | 0.42 |
| verdict | 2.6 s | verdict | the sword out to her side and raised overhead, then a cleave down before her with a step | 0.42 |
| sealslam | 2.0 s | evelyn_judged_sealslam | the board raised, then slammed rim-down to the floor at her left side on a dropped lunge | 0.42 |
| scales | 2.4 s | evelyn_judged_scales | arms out level like a balance, then tipped down to her sword side | 0.42 |
| bound | 1.8 s | evelyn_judged_bound | the blade drawn back low on her right, then lashed across | 0.42 |
| crownbash | 1.1 s | evelyn_judged_crownbash | the board lifted, then smashed forward and down | 0.42 |
| twohand (enraged) | 2.2 s | evelyn_judged_twohand | sword sweep, the board backhand, then the overhead cleave | 0.42, 0.62, 0.8 (combo_fracs) |
| listen (enraged) | 3.6 s | evelyn_judged_sentence | head turned and tilted, listening; the sword upright at her right side. The game holds it from 0.42 (`hold_seek`) | |
| death | 2.4 s | | see item 6 | |

## Gates (bake k2)
- **Caps:** CAPWARN 0 over the whole bake (shoulder raise 140, elbow 130, knee 90, hip forward 45, head turn 30, arm across 0). Rule 8 (both arms past 90 together) is never used.
- **Prop gate at 60 fps:** 0 crossings in all 17 clips. Checks: sword through body, shield through body, sword through shield.
  - The gate's "shield through own_forearm" count is not counted, as for the earlier Guardians: the board's grip strap sits on her gauntlet.
- **Floor:** FLOOR_TOTAL 0 (tolerance 5 mm).
- **Events:** data/guardian_events/evelyn_judged.json was regenerated from this bake (106 moments, 17 clips). The death drops drop/sword at 0.32 s and drop/shield at 0.58 s; knees down at 1.23 s.
- **Tests:** the Godot import plus the 15 groups (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss, spring_jumps, vfx, cast_fx, first_guardian). **501 ok, 0 failed, ALL TESTS PASSED** (gt1, with no Blender running).
  - New checks for her:
    - guardian_death_props: sword tilt 0, shield tilt 0, both on the floor;
    - miniboss: her own clip for every move, her enrage learns twohand and sentence, and she dies in evelyn_judged_death.

## Items
1. **Her own moves: FIXED.** The old evelyn_judged clips were Evelyn's retargeted set. All 8 of her abilities now have their own clip. Evelyn's parry, combo, riposte, leap, plant, bash and wings are not baked for her.
2. **The big board: FIXED.** Her shield is a round board about 0.9 m across, twice Evelyn's, and it made most of the first crossings. Changes:
   - the guard holds it further out and forward;
   - roar, brace and rush were remade for her;
   - recovery keys were added where the board swung through her legs or arm.
3. **The blade through her head or body between keys: FIXED.** Intermediate keys were added:
   - verdict: the sword goes out to her side, then up, never across her face;
   - twohand: out to her right before the sweep, and a level pass before the cleave.
4. **Caps: FIXED.** verdict first broke the shoulder (143) and elbow (133) caps. The raise is now lower and out to the side.
5. **Feet and floor: FIXED.**
   - With her leg at its cap, the floor pass used to lift her off her feet by 3-4 cm. It now turns the foot flat about the ankle first (EVJ_FOOTPITCH).
   - Body lifts are now at most 1.0 cm (verdict, twohand) and 0.8 cm (lunge).
6. **Death: FIXED.**
   - Sequence: the sword leaves her hand (0.32 s), then the board slides off her arm (0.58 s). Her knees reach the floor at 1.23 s and she falls forward onto her face, hips down at 1.83 s (f110).
   - Her feet are planted from frame 31 until the hips land. The worst foot slide before then is 0.7 cm a frame.
   - k1 had a one-frame 16 cm flick of the left foot at frame 32, where the plant's leg solve picked a far-off roll onto the ball. Fixed in k2:
     - the roll is kept near the last frame's (EVJ_PHW);
     - a cap ease is spread over the neighbouring frames (EVJ_DPSMOOTH).
   - The props lie flat by her: the sword on its side by her right, the board on its back by her left.
   - The cloak lies along her back and legs. She has no rise.
7. **sealslam:** her arm is too short to bring the big board down before her without it going into her legs. The board is therefore slammed rim-down at her left side. Accepted as her version of the move.

## Accepted minor
- Body lifts of up to 1.0 cm on some lunge, verdict and twohand frames. Not visible at zoom 12 or 8.
- In the death, the head rises about 6 cm over 0.5 s after the hips land, as the neck eases into the lie (as for Evelyn).
- listen keeps the sword upright at her side. With the point lowered to the floor, it crossed the board and her arm.
- twohand is not a two-handed grip (the board is on her left arm). It is a sword sweep, a board backhand and the overhead cleave, with the blows at the game's combo fractions.
- The rush is a loop clip. In game the dash plays it once, as for Evelyn.

## NOT FIXED
- Nothing known at the game camera.

## In-game take
- `ingame/evelyn_judged_ingame_take_zoom8_sound.mp4` (36.6 s, 60 fps, with sound): guardian_fight on the open floor of a room (`--open=4`), zoom 8, full volume, `--clear=1 --hide_hero=1`.
- Order: lunge 7.92 s, verdict 10.15 s, sealslam 13.08 s, scales 15.43 s, bound 18.15 s, crownbash 20.30 s, twohand 21.93 s, sentence 24.08 s, a hit 27.42 s, the cut (hero hidden from here) 29.03 s, the death 31.23 s. `ingame/moves.txt` lists the times.
- `ingame/abilities_stills.jpg`: each move 0.6 s and 1.1 s after it starts. `ingame/death_stills.jpg`: 24 stills from 31.03 s to 34.48 s.
- In the take the sword and the board drop, lie flat by her, and she falls face down with the cloak over her back and legs.
- The pale gold ring and light at 31.6-32.1 s are the shared Guardian death flash (the same effect as in Evelyn's take). This gate does not change it.

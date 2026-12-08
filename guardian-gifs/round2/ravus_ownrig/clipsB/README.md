# Ravus, the Vengeful Specter (ravus): gate B, his own clips

Code is on tripo-rigs-ravus (not merged), commit 1b1dd24. The rig is b11 (gate A, passed), unchanged.

The clips are made by `gmoves_c1.ravus_own()` (MAKERS `ravus`) at 60 fps, with smooth_clips, the cap easing, the stance lock, the death plant and pin, and the floor pass. Standard helpers only: no spring rope, no coat hinges (gate A rule 7). The noose rope stays on his chest. Installed as `assets/characters/guardians/ravus/ravus_clips.glb` (bake k2, 15 clips).

## Contents
- `pages/gB_<clip>_pNN.jpg`: one row per frame. Each row has:
  - the game camera at zoom 12 and zoom 8 (the game's pixels x2.5);
  - medium close-ups of the upper and lower body from the front, the game camera, his right side and the back.
  - The death: every 3rd frame (5 pages). Hit: every 3rd. Run, dash, cuts, mist, count: every 4th. Walk, phase, wanted, nooses, gallows: every 6th. Roar, wail: every 8th. Idle: every 12th.
- `ravus_clipsB_review.mp4`: all 15 clips in turn at 30 fps (loops twice), the game camera and the front side by side, captioned "Ravus gate B clips (rig b11, bake k2)".
- `ingame/`: the in-game take at zoom 8 with sound, its stills sheet and the move times (see "In-game take").
- `proof/`:
  - the prop gate at 60 fps (`prop_gate_k2.json`, `.txt`);
  - the bake log lines (stance, death plant, floor pass);
  - the death curve per frame (`death_curve_k2.txt`: hips, head, ankles and toes, foot slide);
  - the Godot test log lines (`godot_tests.txt`).

## His moveset and the game's timing
A light, fast one-hand sabre: fencing cuts and lunges with a real weight shift, right foot leading (en garde). The game's blow lands at 0.42 of the clip (Enemy.HIT_FRAC); at 60 fps the frame is given.

| Clip | Length | Ability (data/mobs.json) | What it is | Blow |
|---|---|---|---|---|
| idle | 3.0 s loop | | en garde, sabre low and forward, breathing | |
| walk / run | 1.1 s / 0.72 s loop | | ground speed walk 1.07, run 3.15 m/s at scale 1 (mob_models "ground") | |
| dash | 0.5 s loop | phase_dash's travel (ravus.gd loops it while he phases) | low lunge-run, the point leading | |
| roar | 2.2 s | | sabre raised, opened out, levelled at the foe | |
| hit | 0.45 s | | recoil | |
| cuts | 1.6 s | ravus_cuts (combo 3) | three fencing cuts with a step: forehand, backhand, a lunging cut | 0.67 s f40, 0.96 s f58, 1.25 s f75 (combo_fracs .42/.6/.78) |
| phase | 2.0 s | phase_dash | gathers low, then launches into the dash pose at the hit | 0.84 s f50 |
| wanted | 1.5 s | ravus_wanted | left hand thrown out (the poster), sabre held back | 0.63 s f38 |
| nooses | 2.2 s | ravus_nooses | left hand reaches up and hauls down (the nooses fall) | 0.92 s f55 |
| mist | 1.2 s | ravus_mist | rises, then a coiled step into the ash | 0.50 s f30 |
| wail | 2.2 s | wail (anim ravus_wail) | hunches, then throws his head back and his arms out | 0.92 s f55 |
| gallows (enraged) | 2.6 s | ravus_gallows | a wide wind-up, a sweep, then the sabre hoisted overhead | 1.09 s f66 |
| count (enraged) | 1.6 s | ravus_count | a salute, then the phase launch (the game follows it with 3 phase dashes) | 0.67 s f40 |
| death | 2.4 s | | see item 5 | |

## Gates (bake k2)
- **Caps:** CAPWARN 0 over the whole bake (shoulder raise 140, back 30, in 30, across 0, elbow 130, roll 80, wrist 35; hip forward 45, back 25, out 30, knee 90; head turn 30).
- **Clip rules (gate A README) kept:** 1 sabre elbow never past 130 (arm_cost penalises it near 118 with the roll past -60); 2 roll -80 only passing at his side; 3 left elbow at most 130; 4 never both arms up and in; 5 no squat past the hip cap (the coat's back hem); 6 no raise past 140; 7 standard helpers only.
- **Prop gate at 60 fps:** 0 crossings in all 15 clips (sabre through body, hat, coat).
- **Floor:** FLOOR_TOTAL 0 (tolerance 5 mm). The held blade never touches the floor.
- **Events:** data/guardian_events/ravus.json regenerated from this bake (15 clips). Hit moments match the game's timings above. The death drops the sabre at 0.38 s.
- **Tests:** the Godot import plus 14 groups (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss, spring_jumps, second_circle_guardians, second_circle_movesets): **ALL TESTS PASSED in each, 0 SCRIPT ERROR, 0 Parse Error.**
  - New checks for him: guardian_death_props (sabre on the floor); miniboss: his own clip for every move, no hover on the own body, his enrage learns ravus_gallows and ravus_count, and he dies in ravus_death.

## Items
1. **His own moves: FIXED.** Every ability has its own clip; phase_dash's travel has its own dash loop (ravus.gd loops `ravus_dash` if the body has it, else the old clip).
2. **Left arm past the shoulder caps between keys: FIXED.** The first evaluation found shoulder_back.l up to 37 (run, lunges) and shoulder_raise.l 150-155 (nooses, gallows) and the sabre elbow at 140-163 between keys. Left hands moved forward, raises lowered, in-between keys (tw) re-solve the hold so the arm never blends the long way. CAPWARN 0.
3. **Hover on the own body: FIXED (visual only).** mobs.json keeps "float": true; MiniBoss now sets float_base and float_bob to 0 when an own-clip body is installed, so his boots stand on the floor and the feet plants mean something. Gameplay values unchanged.
4. **No move reads like idle at zoom 8: FIXED.** Each attack has a clear silhouette change (lunge, arm thrown out, overhead hoist, head thrown back).
5. **Death: FIXED.** He lets go of the sabre first (it falls flat at his right, 0.38 s), sags, then topples forward about his planted toes and lies face down on his hat brim. The first version (knees then fall) opened the coat's back hem into dark shards behind the shins at zoom 8; the topple keeps the coat closed. Foot slide before the hips land: at most 1.5 cm/frame (f104); feet planted from f31, hips down at f115.

## Accepted minor
- The body lifts up to 2.6 cm in some attack frames (floor pass keeping the soles on the floor at a deep lunge). Not visible at zoom 8.
- At f108-f112 of the death the lying legs settle: the ankles rise about 15 cm and come down by f116 as the legs reach the lying pose. Reads as the legs flopping; close-up only.
- After landing the chin lifts slightly onto the hat brim (f116-f124), a small settle.
- Gallows hoist (f96-f126): small dark back-face slivers at the left sleeve's elbow in the front close-up only; not visible at zoom 8.
- Steps use Isaac's booted step and the sabre uses gd_whoosh_sword until his own foley exists (see the voice request).

## NOT FIXED
- None known at the game camera.

## In-game take
`ingame/ravus_ingame_z8.mp4`: 35.4 s with sound (mean -22 dB), 1280x720 at 60 fps, zoom 8, floor 7, the open floor (`--scenario=guardian_fight --mob=ravus --floor=7 --open=4 --face=long --apart=8 --zoom=8 --clear=1 --hide_hero=1 --full_volume --moves=ravus_count,ravus_cuts,phase_dash,ravus_wanted,ravus_nooses,ravus_mist,wail,ravus_gallows,hit --after=3`), run under the frozen-frame guard (no freeze), 0 SCRIPT ERROR. Move times in `ingame/move_times.txt`: roar 0.0 s, count 7.3 s (then its dash), cuts 12.2 s, phase 14.5 s, wanted 17.2 s, nooses 19.0 s, mist 23.0 s, wail 24.6 s, gallows 27.1 s, hit 29.4 s, death 32.0 s. `stills_sheet.jpg`: 16 stills at the blows and through the death.

Seen at zoom 8: every move reads as its own silhouette (the count's salute and lunge, the cut with its flash, the wanted throw, the nooses haul, the wail's arms out, the gallows hoist). His ghost alpha (mobs.json alpha 0.55, the game's look) makes him translucent once the fight starts; the death still reads: the sabre falls, he topples forward and lies face down. The hero stays visible in this scenario (--hide_hero only hides him after the death cut). An earlier take on the same floor (moves in ability order) ended with the death behind a wall; it was replaced by this one.

## Voice
The request is audio_req/ravus_voice.json on claude/project-thread-mccams (199e3f3): 9 shouts (one per ability plus enrage, 3 takes each), 14 efforts (grunt, hurt, roar, breath, death, last_breath), the foley gaps and the after_import notes. Until it exists his grunt, roar, breath and cast moments stay silent (data/guardian_sounds.json guardians.ravus).

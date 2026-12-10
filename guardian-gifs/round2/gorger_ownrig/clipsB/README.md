# Gorger (own rig, gate A b8) - gate B clips, k1

Bake t17, installed as `assets/characters/guardians/gorger/gorger_clips.glb` on DoH_rigs_gorger branch tripo-rigs-gorger.
Clips are built by `tools/character_fit/gmoves_c1.py gorger` (the `gorger_own` moves), eased at 60 fps.

## Step 0: meat grip
The ham-hock grip is back to rot [0,0,0] (commit d0512c0). `meat_revert_z8.jpg` compares b8 with k1, and `ingame/meat_m0*.jpg` are the in-game z8 stills.
The Godot `own_clips_only` check now covers the meat as well, every frame of every clip:
- 8 cm or more from his face, skull and crown, his belly and the pot;
- meat-arm elbow at 120 or less.

## Clips (60 fps frames)
| clip | frames | use |
|---|---|---|
| idle | 216 (loop) | idle |
| walk | 96 (loop) | walk |
| charge | 48 (loop) | dash_anim (rush) |
| brace | 72 (loop) | Idle_Combat / rush wind-up |
| hit | 37 | hit |
| roar | 145 | enrage roar |
| chop | 133 | gorger_chop |
| club | 121 | gorger_club (cone) |
| belly | 145 | belly slam (circle) |
| devour | 205 | devour / gorger_inhale (hold_seek 0.42) |
| retch | 121 | retch |
| forks | 133 | forks nova |
| feast | 301 | feast (hold_seek 0.3) |
| rats | 145 | summon rats |
| death | 145 | death (cleaver and meat dropped) |

## Gates, every frame (tables/)
- **Clearance** (`gg.txt`), worst across all clips (rule: 8 cm or more):
  - cleaver to head: 0.346 m (roar);
  - meat to head: 0.113 m (feast bite, by design);
  - meat to belly: 0.346 m (walk);
  - meat to pot: 0.272 m (belly).
- **Arm rules:**
  - both arms past 110 together: 0 frames;
  - roll-above-110 rule: 0 breaches;
  - elbows measured 58 or less (cleaver), 86 or less (meat);
  - highest raise 118 (chop).
- **Godot meat check:** meat to head 0.190, belly 0.359, pot 0.315; meat-arm elbow 85.6 at most.
- **Foot slide** (`slide.txt`):
  - charge 4.1 cm (on a treadmill);
  - walk 2.0 cm;
  - brace 2.0 cm (the pawing foot);
  - death 0.4 cm;
  - all others 0.
- **Limb gate** (`limb.txt`): LIMB_TOTAL 0.
- **Strut** (`strut.txt`): STRUT_FAILS 0. Worst crown 0.143 m (death f136), robe 0.084 m (walk), bib 0.076 m (club); the limit is 0.25 m.
- **Events** (`events.txt`, `data/guardian_events/gorger.json`): every clip has its moments. The death drops the cleaver and the meat. Sounds use the existing foley only (`data/guardian_sounds.json` gorger: kit "heavy", cleaver drop on steel, meat on a hand slap).

## Pictures
- `sheets/`: every frame of every clip at the game camera (z8) and the side (game pitch, yaw 90).
- `silhouettes.jpg`: (f) the key frame of every attack at the game camera, with idle for reference.
- `ingame/`: Godot in-game captures:
  - A = chop/club/belly at 0.42;
  - B = idle/brace/charge at 0.3;
  - C = devour/retch/feast at 0.42;
  - each at model yaw 0, +20 and -20 (t0/t20/tm20). The cleaver reads in all of them.

## Godot tests (--retries 0)
ALL TESTS PASSED, 0 SCRIPT ERROR (557 ok), including:
- guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips, clip_events;
- guardian_death_props and the third_circle guardians/movesets/mobs.

`tables/godot_tests_gorger.txt` holds the Gorger lines.

## Self-review (one independent reviewer, sheets and checklist only) and what was done
1. **(f) Silhouettes:**
   - Forks burst and rats windup read like the roar. **Fixed:** the roar is now both fists drawn up and flexed at his sides, chest out, with no raised cleaver.
   - Chop, club and belly were close. Their hit frames now differ:
     - chop: cleaver low, diagonal, in front;
     - club: flat sweep across to his left;
     - belly: arms flung back and out, belly thrust.
   - Their windups still share a raised right arm, as a heavy cleaver fighter would.
2. **Last-frame "pops"** on club, retch, feast and forks:
   - **Checked:** these were fast eases, not single-frame pops (about 7-12 degrees per frame).
   - Every one-shot ending on rest now reaches it by 0.93 and holds, so the lagged trunk settles instead of arriving on the last frame.
   - An angle script also reported 1-2 frame forearm spins mid-clip (chop f21, club f19, rats f40). The rendered every-frame pages of those frames show no spin, so this was a measuring artefact of that script, not the clip.
3. **Blade edge-on or hidden** in the brace, devour seize and raised windups:
   - The chop strike roll was turned to -80, so the flat of the blade faces the camera.
   - The brace and devour blades now read on the silhouette page and in the in-game shots.
   - In the raised windups the blade can still pass behind his head for a few frames.
4. **Meat on the pot: false.** The meat stays 0.27 m or more from the pot in 3D; the two only overlap on screen.
5. **Feast keeps the meat at his face:** by design (it is the bite), 0.113 m clear.
6. **Forks windup slow, then a quick burst:** the game plays it at about 1.7x, so the burst is short. Known.
7. **Death floor contact unclear in pictures:** the floor pass keeps every frame on or above the floor, and the plant check passes. Known, in the shared pipeline: the floor pass makes 25 body lifts (worst 14 cm) while he falls.
8. **Cleaver near the crown: false** (0.35 m or more).

## Known
- Walk and charge have a weak `step_l` at t=0 (a quirk of the event tool).
- Charge slides 4.1 cm on the treadmill.
- `scripts/main.gd` gains a dev-only `--turn` flag (guardian_look scenario) for the yaw shots.

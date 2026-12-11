# Gorger (own rig) - gate B clips, k3

This answers `handoff/queue_gorger_k3.md`, a targeted round on top of k2 (tripo-rigs-gorger f16718c, bake k2k).

- **Bake:** k3g, installed as `assets/characters/guardians/gorger/gorger_clips.glb` on DoH_rigs_gorger, branch tripo-rigs-gorger, commit 53ef109.
- **Build:** `tools/character_fit/gmoves_c1.py gorger` (the `gorger_own` moves), 60 fps, smooth_clips and stance_lock, his own clips only. 0 CAPWARN, 0 GGWARN.
- **Untouched:** idle, walk, charge, feast, brace's pose, forks timing, the HIT_FRAC 0.42 change. Death changed only for item 8. Their gate lines match k2.

## What the game really plays (item 3)

From `scripts/enemies/enemy.gd`:

- `_begin_attack` plays the clip at rate `L * 0.42 / windup`. For the shapes teleport, summon, nova, circles and spin it uses `L * 0.7 / windup`.
- `_strike` sets the rate to 1.4. The rest of the clip plays to its end, then a 0.3 s blend back to the loop. Nothing cuts it.
- The inhale (`gorger_inhale`, supernova) is held by `FirstGuardian._hold`: it loops devour at 1.0 from 0.42 for 1.8 s (clip f86-f194).

**Finding: forks (nova) and rats (summon) strike at 0.7 of the clip in game, not 0.42.** That is forks f92 and rats f101. k2's README says both land at 0.42; the code says otherwise. Forks timing was not to be touched, so this is reported, not changed. The rats bait-stoop (f60 on) is therefore shown during the last 0.4 s of the windup.

> **Resolved (package step 0, 2026-12-11):** forks and rats are re-keyed so their burst lands AT 0.7 (f92, f101) in bake k4a; see `../pkg/step0/`. The 0.42 frames for these two in this README (hit flat, silhouettes, in-game Q stills) are their k3 0.42 frames, not their game strike.

The full table is in `gametime.md`. In short:

| attack | clip | windup rate | strike at | after the strike, in game | k2 still stretch | that stretch in game |
|---|---|---|---|---|---|---|
| chop | 2.2 s | 0.97x | 0.42 (f55) | 0.91 s at 1.4x | f56-104 | 0.58 s |
| club | 2.0 s | 0.99x | 0.42 (f50) | 0.83 s | f50-104 | 0.66 s |
| belly | 2.4 s | 1.01x | 0.42 (f60) | 0.99 s | f60-112 | 0.63 s |
| devour | 3.4 s | 1.43x | 0.42 (f86) | 1.41 s | f84-167 | 1.00 s |
| inhale (devour held) | 3.4 s | 1.78x | 0.42 (f86) | 1.8 s at 1.0 | f84-167 | 1.39 s |
| retch | 2.0 s | 0.93x | 0.42 (f50) | 0.83 s | f49-95 | 0.57 s |
| forks | 2.2 s | 1.71x | **0.70 (f92)** | 0.47 s | f56-110 | 0.58 s |
| rats | 2.4 s | 1.68x | **0.70 (f101)** | 0.51 s | f60-110 | 0.53 s |

Every k2 stretch was over 0.4 s in game, so all of them got life.

### Holds, k2 vs k3 (`hold.txt`, `drift.txt`)

A "hold" is the longest stretch after the hit in which head, chest and both fists all stay inside a 10 cm box. It is converted to game seconds with the rates above.

| clip | k2 longest hold | k2 in game | k3 longest hold | k3 in game |
|---|---|---|---|---|
| chop | f56-95 | 0.48 s | f56-73 | 0.21 s |
| club | f60-85 | 0.31 s | f88-94 | 0.08 s |
| belly | f61-97 | 0.44 s | f113-119 | 0.08 s |
| devour | f92-165 | 0.88 s (inhale 1.23 s) | f86-106 | 0.25 s (inhale 0.35 s) |
| retch | f50-82 | 0.40 s | f50-63 | 0.17 s |
| forks | f100-109 | 0.12 s | f99-109 | 0.13 s |
| rats | f60-103 | 0.44 s | f65-73 | 0.09 s |
| roar | f60-110 | 0.85 s | f62-80 | 0.32 s |

With a tighter 5 cm box, no clip holds longer than 0.17 s in game. `drift.txt` lists how far each point travels through the stretches the self-review called near-still. The fists travel 0.8-2.1 m, but the trunk of rats (chest 2 cm range) and roar (3 cm) moves little.

## The brief, item by item

| # | item | what changed | evidence |
|---|---|---|---|
| 1 | club vs devour at 0.42 | **Club** is now a backhand. At f50 the meat is at full arm's length out to his left side, nearly level (meat fist 1.5 m out). The trunk is twisted. The cleaver is held back low by his right hip, blade level (elev 2, flat 0.68-0.71). **Devour** at f86: both arms reach forward and wide, low, to grab (upper arms 74 deg, out 40). He leans in (lean 26) with the head thrust forward. The cleaver stays up in the fist, flat 0.72-0.96. | `ingame/ingame_P.jpg`, `silhouettes*.jpg`, `key/gB_club_p01.jpg`, `key/gB_devour_p01.jpg` |
| 2 | retch f50 vs rats f60 | **Retch:** hunched over his gut (lean 30, chest 14). Both forearms bend in to the belly (elbows 80), props held at its flanks, head thrust forward and down. He heaves at 0.49 / 0.55 / 0.61 / 0.68. **Rats:** the bait stoop is kept (lean 34). The meat is thrust forward and low, and the cleaver is held UP over and behind his shoulder (upper arm 104, elev 4 at f60). | `ingame/ingame_Q.jpg`, `silhouettes*.jpg`, `key/gB_retch_p01.jpg`, `key/gB_rats_p01.jpg` |
| 3 | long still holds | The game-time numbers are above. Each stretch now has breathing heaves (wheeze), shoulder rolls, re-grips (the fingers ease and close), weight rocks and a recover toward idle from about 0.76. | `hold.txt`, `drift.txt`, `gametime.md`, `sheets/` |
| 4 | free arm dead | Chop f56-104: meat elbow 68-79 deg, meat fist 0.88-1.18 of the way from hips to chest (k2: elbow 1-11, hanging). Devour f42-80: elbow 42-62, fist 0.91-1.17 (k2: 7-27, at the knee). | `hold.txt`, `sheets/sheet_chop_s02.jpg`, `sheets/sheet_devour_s01-02` |
| 5 | hit reads as a raise | Head and shoulders snap back (lean -16) and to one side (side -20). The trunk twists away (turn -36) and the face turns away from the blow. The cleaver arm is flung back and DOWN behind him (upper arm -24, out 20). He takes a 16 cm step back. The meat arm is thrown out. | `ingame/ingame_R.jpg` (hit), `key/gB_hit_p01.jpg` f8/f15, `sheets/sheet_hit_s01.jpg` |
| 6 | chop windup f24-52 flat | The forearm is rolled so the flat faces the foe through the windup. Minimum flat over f24-52: **0.63 at yaw 0, 0.58 at +20, 0.63 at -20**. The +20 dip is 0.58-0.59 over f39-42 only (the turn from lift to drop). Roll and wrist sweeps trade it against -20 (see Known items). | `chop_windup_flat.txt`, `key/gB_chop_p01.jpg` f36/f48 |
| 7 | roar cleaver | The fist is drawn up beside the shoulder with the elbow bent 95. The blade stands up beside his head: elev 41-58 over f56-112, flat 0.75-0.98, 0.40 m clear of the skull at its closest. The bellow now rocks the trunk side to side with pumping fists. | `ingame/ingame_S.jpg` (roar), `key/gB_roar_p01.jpg` f80 |
| 8 | death slump | The sag and back-sway keys are pulled in (sag 0.2, back 0.25/0.31, tip from 0.38), and the death cut is 0.345 (was 0.5). Measured on every point: motion is under 1.5 m/s only over f29-f42, about **0.22 s**, before the topple (k2: about 0.7 s). | `sheets/sheet_death_s01.jpg`, `key/gB_death_p01.jpg` |
| 9 | belly blade point-down | The blade is tilted back behind him, above level: elev 30-44 over f62-112. k2 was -26, point down. It is not fully level because a level blade here is edge-on to the camera (flat 0.0-0.1 in the sweep). At 30-44 the hit flat is 0.56 / 0.73 / 0.38. | `ingame/ingame_S.jpg` (belly), `key/gB_belly_p01.jpg` |

### Cleaver flat at each attack's game hit (1 = full flat, 0 = edge-on)
| clip | hit frame | elev | yaw 0 | yaw +20 | yaw -20 |
|---|---|---|---|---|---|
| chop | f55 | 8 | 0.43 | 0.44 | 0.44 |
| club | f50 | 2 | 0.70 | 0.71 | 0.68 |
| belly | f60 | 41 | 0.56 | 0.73 | 0.38 |
| devour | f86 | 66 | 0.88 | 0.72 | 0.96 |
| retch | f50 | 77 | 0.87 | 0.78 | 0.88 |
| forks | f55 | 34 | 0.78 | 0.73 | 0.73 |
| rats | f60 | 4 | 0.50 | 0.50 | 0.51 |

## Gates (bake k3g, every 60 fps frame, all 15 clips)
- **Clearance:** `low 0` in every clip (nothing under 8 cm vs skull, crown or belly). The tightest values are feast meat-head 0.115 (unchanged), retch meat-head 0.139, forks meat-head 0.155, club cleaver-belly 0.224 and meat-head 0.221. `gg.txt`.
- **Elbow caps, roll rule, both-arms-over-110:** both110 0, roll_rule 0 in every clip. `gg.txt`.
- **Limb gate:** LIMB_TOTAL 0. `limb.txt`.
- **Strut gate:** STRUT_FAILS 0. `strut.txt`.
- **Slide:** 0 in every attack. These are unchanged from k2: walk 3.0, charge 4.1 and brace 3.1 cm over a stride. Death is 1.7 / 3.0 cm over f0-37 (k2 0.4 / 0.0), from the tighter sag keys. Every value is under the 2 cm/frame rule. `slide.txt`.
- **Events:** `events.txt`. Each attack keeps its hit event, plus steps, whooshes and grunts. Death has 2 drops and a floor.
- **Hit flat and window:** `hitflat.txt`. **Holds:** `hold.txt`.
- **Tests:** the 12 groups with `--retries 0`: see `tests.txt`.

## Pages
- `silhouettes.jpg` and `silhouettes_dark.jpg` (textured and flat dark) show idle, then each attack AT its game hit (0.42) and at its longest-held frame, at yaw 0 and 45: club, devour, retch, rats, chop, belly, forks, hit, roar.
- `ingame/`: Godot stills, game camera, zoom 10, two Gorgers per still. P = club + devour, Q = retch + rats, R = chop + hit, all at 0.42, yaw 0 / +20 / -20. S = roar + belly at 0.55, yaw 0 / -20. Each cell is cropped to one Gorger; the neighbour's arm can poke into the edge.
- `key/`: chosen frames at yaw 0 / +20 / -20 and side (in side views his front is image LEFT).
- `sheets/`: every frame of every clip.

## Self-review (section 13)
One fresh reviewer got the sheets, silhouettes, in-game stills and the checklist only. Its flags, and what I did:

| flag | verdict | action |
|---|---|---|
| Near-still stretches (roar, belly, devour, rats) | Measured. No 5 cm hold lasts more than 0.17 s in game. The fists travel 0.8-2.1 m in each stretch. Rats' and roar's trunks move little (2-3 cm). | Roar got a trunk rock with the bellow. Rats f60-101 is windup in game (0.4 s at 1.68x). Kept. |
| Roar cleaver out at arm's length, edge-on | Real. | Fixed: the fist is drawn to the shoulder, elbow 95, blade up beside the head, flat 0.75-0.98. |
| Rats meat only at hip height | Partly real. | The meat arm is raised further forward (upper arm 40 to 55 deg). |
| Chop windup edge-on at the game camera f24-41 | Measured flat 0.63-0.76 at yaw 0. The blade sits over the crown, so it reads small. +20 dips to 0.58. | Reported. Two roll and two wrist sweeps did not lift +20 without dropping -20 below 0.6. |
| Death falls as a stiff plank, slumped stand about 0.45 s | Measured slow phase f29-42, about 0.22 s. The fall itself is k2's and not in this brief. | Reported. |
| Retch cleaver held up and out | The fist is at the flank, the blade upright (a weapon held up, not tipped down). It still differs from rats at the game camera. | Kept. |
| Belly blade upright behind the head | Elev 30-44, 0.73 m clear of the head. Not level, by trade-off (see item 9). | Kept. |
| Hit cleaver hidden behind the body f5-17 | This is the brief's "flung back and down behind him". | Kept. |
| Chop f56-83 cleaver near the floor | This is the strike follow-through (the blade buried low), not a rest. | Kept. |

## Known items
- Chop windup flat at yaw +20 is 0.58-0.59 over f39-42 (brief: >= 0.6). Yaw 0 and -20 are >= 0.63.
- Chop hit flat is 0.43-0.44 (k2 0.44-0.50).
- Belly blade is 30-44 deg above level, not fully level. Its recovery frames go edge-on for a moment (min flat 0.01).
- Forks and rats strike at 0.7 in game (see above). The forks timing is untouched, as the brief asked.
- There is no jaw bone, so devour's open mouth reads from head pitch and lean only.
- Death slide is 3.0 cm over f0-37 (k2 0.0).

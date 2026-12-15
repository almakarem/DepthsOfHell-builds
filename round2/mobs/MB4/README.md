# MB4 armoured knight (Oathless Knight + Soldier of the Law)

Worker mob_mb4. Game repo branch `tripo-mobs-mb4` (not merged). Game size 1.85 m, scale 0.7875 (rig 2.349 tall).

## What ships
- `assets/characters/mobs/mb4/mb4_tripo.glb`: full-plate body on the Rig_Medium-based Gideon rig, 16,953 tris (raw Tripo 18.3k; the rigged body was 49.9k with the new hands, now decimated: rest and weights unchanged, max node TRS diff 1e-5). No animations in the body file (like MB8), so the game attaches its own player and the own clips resolve.
- `mb4_clips.glb` (knight: Idle 3.2 s, Walk 1.2 s, Run 0.77 s, Slash 1.2 s, Bash 1.0 s, Hit 0.5 s, Death 2.4 s).
- `mb4_spear_clips.glb` (soldier: Idle, Walk, Run, Thrust 1.1 s, Shove 1.2 s, Hit, Death).
- Props (Blender-built, simple): `assets/models/guardian_weapons/mob_mb4_{sword,shield,spear,tower}.glb`.
- Entry: `tools/mob_tripo/entries/mb4.json` (knight "tripo" entry; `variants.soldier`; `attacks` per attack id; `gate_mob_models`).

## Checks (final: body b7 = b6 mesh, knight bake k16, soldier bake k18s)
- Mesh audit (handoff/tools/mesh_audit): arms above-wrist loss 0 cm² both sides, no island losses, forearm/upperarm coverage 100 % (test140 and the worst clip pose), contact zones 0. The b4 forearm loss (508 cm², hand floating off an open mail sleeve) was fixed with `cuff_from_wrist` (see audit/before_/after_ jpgs).
- See-through at the game camera (pitch 38, 6 azimuths, idle/slash/bash/walk/hit frames, body double-sided): 0.83 % of the silhouette sees backfaces; worst single view 1.79 % (slash f12 side: plate-rim insides).
- Triangle budget: 16,953 (8-20k).
- Gate A on the shipped body (gateA/): every bone through its range, plus the caps pages (95-98), weapon page and gait page. Past caps shown only where the caps forbid them (head turn 45 > 30, shoulder raise 140 > 120, knee 94 > 90); clips never reach them.
- Gate B (gateB/): every frame of every clip.
- No held pose frozen > 0.3 s in any one-shot (frozen.txt: none). Hit is a recoil (head back, arms and shield drawn in), not a T-pose.
- Death: Evelyn's death (let go, sag, knees, face down, plant). Feet planted from f31, toes drift 13.4/13.6 cm (game) until the hips land, no one-frame foot spikes (4 mended per death bake).
- Ground speed: walk 0.79 m/s, run 2.2 m/s (entry `ground`).
- Godot 4.7.2: import 0 script errors; own clips resolve in game (0 unresolved tracks); rest of the clips files = the body's (max 0.04 deg).

| clip | caps over | elbow-roll bad / flips | wrist bad | wrist max L flex/dev/roll/snap | wrist max R flex/dev/roll/snap | prop crossings | floor | foot slide L/R (cm game) |
|---|---|---|---|---|---|---|---|---|
| knight bash | 0 | 0 / 0 | 0 | 13/24/24/11 | 9/24/8/4 | 0 | 0 | 0.0 / 0.0 |
| knight death | 0 | 0 / 0 | 0 | 14/11/11/1 | 15/23/2/2 | 0 | 0 | 0.4 / 0.3 |
| knight hit | 0 | 0 / 0 | 0 | 6/11/15/5 | 30/24/5/5 | 0 | 0 | 0.0 / 0.0 |
| knight idle | 0 | 0 / 0 | 0 | 5/11/10/0 | 8/24/3/0 | 0 | 0 | 0.0 / 0.0 |
| knight run | 0 | 0 / 0 | 0 | 6/10/13/0 | 9/8/5/0 | 0 | 0 | 2.9 / 6.8 |
| knight slash | 0 | 0 / 0 | 0 | 12/19/11/6 | 17/24/28/8 | 0 | 0 | 0.0 / 0.0 |
| knight walk | 0 | 0 / 0 | 0 | 5/12/10/0 | 7/24/3/0 | 0 | 0 | 0.7 / 2.0 |
| soldier death | 0 | 0 / 0 | 0 | 14/7/3/1 | 15/22/2/2 | 0 | 0 | 0.4 / 0.3 |
| soldier hit | 0 | 0 / 0 | 0 | 5/1/2/0 | 30/24/5/6 | 0 | 0 | 0.0 / 0.0 |
| soldier idle | 0 | 0 / 0 | 0 | 5/1/2/0 | 9/24/3/0 | 0 | 0 | 0.0 / 0.0 |
| soldier run | 0 | 0 / 0 | 0 | 6/2/4/0 | 8/7/5/0 | 0 | 0 | 2.9 / 6.8 |
| soldier shove | 0 | 0 / 0 | 0 | 11/13/11/2 | 8/21/11/2 | 0 | 0 | 0.0 / 0.0 |
| soldier thrust | 0 | 0 / 0 | 0 | 5/2/8/1 | 29/24/18/12 | 0 | 0 | 0.0 / 0.0 |
| soldier walk | 0 | 0 / 0 | 0 | 5/1/2/0 | 8/24/3/0 | 0 | 0 | 0.7 / 2.0 |

Wrist columns: max degrees of flex / radial-ulnar / roll / per-frame snap over the clip (§19; limits flex 38, dev 24, roll 28, snap 12). Caps: frames past the rig's joint caps. Elbow-roll: frames with elbow > 110 and forearm roll > 60, and roll flips > 30 per frame. Slide in cm at game scale while the foot is planted.

## Independent review: flags and what was done
| flag | done |
|---|---|
| Shove: spear haft across the face/helm | fixed: through the shove the spear stays upright at his right side (guard arm, then set upright in the chest frame); closeups/shove_spear_upright.jpg vs before_shove_spear_across_helm.jpg |
| Slash f12: gauntlet against the helmet | fixed: wind-up guard re-solved higher and out (closeups/sword_arm.jpg f12) |
| Death foot pop f33-37 | fixed: cap-ease spread over neighbours + a one-frame leg-spike mend (knees_death_plant.jpg) |
| Dropped shield standing on its rim / face down | fixed: laid flat by its thinnest axis, face up |
| Soldier hit barely readable behind the tower shield | accepted: the board covers the torso by design; the hit flash carries it |
| Run foot slide | accepted minor: 6.8 cm (game) on the right foot, Gideon's base run |
| Death stand pause f36-72 | accepted: Evelyn's death timing (slow drift, never frozen) |
| Thrust aim slightly diagonal | accepted minor |
| Shoulder smear at the out-120 cap | accepted: cap page only, clips never reach it |
| Knee notches | source asset |
| Spearhead small, spear butt near the foot in idle | minor |
| Tower shield covers the face | intended |

## Accepted minors
Run foot slide 6.8 cm; thrust slightly diagonal; spearhead small; knee notches from the source; tower shield hides the soldier's hit.

## For the manager to wire (not committed to data/)
- data/mob_models.json: `knight.tripo` = entries/mb4.json without `variants`/`gate_*`; `soldier.tripo` = the same with `variants.soldier` merged over it (clips mb4_spear_clips.glb, its anims, its attacks, held spear + tower).
- Gate tools: entries/mb4.json `gate_mob_models` (mob_mb4, mob_mb4_spear).
- Soldier recolour variant later (same body).

## Godot (4.7.2, branch merged with tripo-mobs 3d622049, local knight/soldier "tripo" wiring)
- Probe (tools/mob_tripo/mb4_probe.gd) vs the Blender bake, every clip every 0.1 s, 12 bones: rest diff 0.04 deg; pose error at most 0.5 cm / 1.4 deg (Run toes 1.1 cm / 4.2 deg at the loop seam). The game plays the clips as baked.
- In-game takes (ingame/, guardian_look shot mode, Mob look New, zoom 12 and 8): 0 "couldn't resolve track" warnings in all 12 runs.
- Tests `--only=guardian_tripo,mob_models,own_clips_only,variety,second_circle_floors,second_circle_mobs`: 0 script errors, 0 unresolved tracks, 6 FAIL, all old-look pins the wiring has to update:
  - variety: "Oathless Knight: the 2.0 ...glb" requires a kaykit2 path (now mb4_tripo.glb).
  - mob_models: soldier "spawns wearing its own model" / "drawn at its scale" / "falls back to its stand-in" check the pre-Tripo soldier entry; "a soldier stands KayKit-tall" wants > 1.9 m, the brief's size is 1.85 m (measured 1.8).
  - "every Guardian's Tripo body exists (swill_hound)": MB8 assets not imported in this worktree (the import run crashed on exit), not MB4.

## Review 2 (soldier thrust): fixed
- Spear vs tower shield: new gate `tools/character_fit/spear_board_gate.py` tests the haft (its long axis, 400 samples) against the board's box, grown by the haft radius, on every frame of every soldier clip: 0 crossings in all 7 clips (gateB/soldier_spear_board.txt). Least clearance in the thrust is 0.13 rig units (10 cm game), at the guard (f0). In the old thrust the haft was also 0.6 m or more from the board: the "bend" at f18 is where the side and lside tiles meet, and in lside the board hides the middle of a haft that runs behind it.
- Re-keyed as a shield-wall stab: the tower stays before him through the whole thrust (only a little angled, 0.15-0.2 off square), and the spear is driven out past its right edge, level, straight ahead. Before: closeups/before_thrust_board_out_left.jpg. After: closeups/spear_arms.jpg, gateB/soldier_thrust.jpg, and closeups/thrust_shieldwall_top.jpg (straight down: the haft beside the board, never across it).
- Soldier gate B re-run (bake k22s): caps 0, elbow-roll 0, wrist bad 0 (thrust wrist R 36/24/18/11 flex/dev/roll/snap; the 36 is flex, limit 38), prop crossings 0, floor 0, no frozen holds; thrust feet planted, slide 0.
- Godot: probe on the new clips 0.02 cm / 0.02 deg (Thrust); in-game takes ingame/soldier_Thrust_shieldwall_*.jpg, 0 unresolved tracks.
- Tests: the soldier height bound is now 1.7-2.8 m (approved). 5 old-look FAILs remain for the merge: the knight's 2.0 path, three pre-Tripo soldier checks, and the height line, which now fails only on its gloom ratio (gloom 1.6 m < 0.8 x soldier 1.8 m). swill_hound passes now that MB8 is imported.
- Emissive: none in any MB4 glb (no emissiveFactor, no emissive texture, no KHR_materials_emissive_strength).

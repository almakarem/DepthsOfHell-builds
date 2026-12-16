# MB5 brute: Fallen Reaver body (tripo-mobs, worker mob_mb5, 2026-12-16)

Raw: `tripo-models/MB5_front_Muscular_man_wearing_ragged_clothing_and_boots_Tripo_P2_Game_Ready_af64c006.glb` (faces +X).
Serves the Fallen Reaver only (mapping change: Glutton, Executor and Flagellant get their own bodies in batch 2).
Branch `tripo-mobs-mb5`:
- `tools/character_fit/rig_a.py` (FEAT/JOINTS `mob_mb5`)
- `tools/character_fit/gmoves_mb5.py` (clips)
- `tools/character_fit/gate_b_mob.py`, `clip_frames.py`
- `tools/mob_tripo/mb5_props.py` (the axe)
- `tools/mob_tripo/entries/mb5.json`, `data/mob_models.json` "reaver"
- `tools/probe/mob_probe_mb5.gd/.tscn` (Godot bone/prop probe, PROBE_ID=reaver)

## Body (b18)
- 19,000 triangles (manager budget 8-20k): two-pass collapse, the CC0 hands 13.2k -> 3.6k, the rest 20.7k -> 15.4k.
  Vertices left unweighted by the collapse are refilled from the nearest old vertex (0 unweighted after export).
- No stock Rig_Medium clips in the body glb ("couldn't resolve track" 0).
- Bare shoulders: chest anchor, deltoid caps and armpit helpers; `trunk_no_arm` keeps the belly off the arms (it had
  lifted 12 cm off the belt with the arms overhead) but spares the arm's own vertices (that had left skin spikes under
  the raised arms: `closeups/armpit_spikes_before_b12.jpg` vs `armpit_spikes_fixed_b18.jpg`).
- Bracer: the CC0 wrist stub cut to 5 cm inside the bracer (it showed as a pale strip); contact_cut off (it holed the
  bracer back).
- Kilt: four 3-link spring chains (front and back, each side), its own weighting; dead face down the chains lie along
  the thighs (`closeups/death_kilt_prone.jpg`).
- Caps (gate A proven): shoulder raise 140, back 30, elbow 125, forearm roll 80, wrist 35, hip forward 45, back 25,
  out 30, knee 100, arm across 30, arm in 30, head turn 30.

## Clips (c23, 60 fps) and gate B
| Clip | Len s | past cap | roll | flips | wrist>40 (max L/R) | snaps>15 | slide L/R cm/f | prop gate |
|---|---|---|---|---|---|---|---|---|
| Idle | 3.2 | 0 | 0 | 0 | 0 (1.0/25.3) | 0 | 0/0 | 0 |
| Walk | 1.3 | 0 | 0 | 0 | 0 (1.4/25.6) | 0 | 1.2/1.2 (in-place cycle) | 0 |
| Run | 0.8 | 0 | 0 | 0 | 0 (3.1/31.0) | 0 | 4.1/0 (in-place cycle) | 0 |
| Hit | 0.5 | 0 | 0 | 0 | 0 (7.8/35.3) | 0 | 0/0 | 0 |
| Death | 2.4 | 0 | 0 | 0 | 0 (34.1/31.8) | 2 | 0/0 | 0 |
| Cleave (blow 1.0) | 2.4 | 0 | 0 | 0 | 0 (11.3/34.6) | 0 | 0/0 | 0 |
| Sweep (blow 0.9) | 2.15 | 0 | 0 | 0 | 0 (11.8/26.5) | 10 (at the blow) | 0/0 | 0 |
| Brace | 1.0 | 0 | 0 | 0 | 0 (2.5/25.3) | 0 | 0/0 | 0 |
| Rush | 1.6 | 0 | 0 | 0 | 0 (5.7/10.7) | 0 | 5.8/5.8 (in-place charge) | 0 |

Prop gate: 0 crossings (axe x body, head, kilt, legs, other arm/hand) and 0 frames under the floor in every clip
(`gateB/prop_gate.json`). No frozen hold in any one-shot. Ground speeds: walk 0.657, run 2.144, rush 2.358 m/s.
Key fixes: per-frame left-hand regrip onto the haft (the eased curves let the fist drift through the wood); the haft
1.0 m with the butt 12 cm past the left fist (it went through the kilt); cleave bite and sweep follow-through held off
the belly; the death's axe kept above the floor and the kilt laid along the thighs.

## Godot (final pass: body b18, clips c23; branch merged with origin/tripo-mobs d8a5b79a)
- Import: no SCRIPT ERROR / Parse Error, 0 "couldn't resolve track". No emissive material in any glb.
- Probe (Godot vs Blender pred23, bones + the held axe, every 6th frame of every clip; `ingame/probe_c23.txt`):
  worst 4 mm (Rush, hand.l) and 0.4 deg (Cleave, handslot.r). Every clip within 4 mm / 0.4 deg.
- Tests `--only=guardian_tripo,mob_models,own_clips_only,variety`: ALL TESTS PASSED, 285 ok, 0 FAIL
  (`ingame/tests_c23.txt`). The variety test runs under Mob look Classic from its top (tripo-mobs' MB6 change); the
  branch's own duplicate of that was dropped in the merge. 0 SCRIPT ERROR, 0 Parse Error, 0 "couldn't resolve track".
- In-game takes (guardian_look, Mob look New, c23; `ingame/c23/`, `reaver_crops_3x.jpg` = the reaver cropped 3x):
  - `idle_z12`, `idle_z8`, `idle_turn60_z8`: the c23 ready pose puts the axe head up beside his right shoulder with
    the haft across his belly. At z8 the pale blade now reads as an axe against the floor (the c22 takes showed only a
    stick); at z12 it is small but visible as a blade by the shoulder. Turned 60 deg the haft and head read clearly.
  - `cleave_death_pair_z8` (+ `_crop_3x`): left, Cleave at its blow (0.417): bent over, axe chopped down to the floor
    in front. Right, Death at 0.417: staggering back, the axe slipping to one hand. (`cleave_peak_z8` and
    `death_mid_z8` from the first launch are kept but are blocked by a chest / another mob in the random room.)
  - `sweep_peak_z8`: the flat blow, axe low and across in front at hip height; differs from the Cleave's downward chop.
  - `rush_z8`: bent hard forward, haft levelled. `hit_z8`: head thrown back, chest back, arms in.
  - `death_end_z8`: face down, axe on the floor beside him, nothing under the floor.

## Review
One independent reviewer (sheets + checklist). Flags and fixes:
- Skin spikes under the raised arms/elbows (gate A): fixed (trunk_no_arm spared the arm's own vertices). Re-check clean.
- Hit mostly a head tilt from the game camera: trunk thrown back further, arms in. Re-check: fixed.
- Rush read like the Run: bent hard into it, haft levelled like a ram. Re-check: fixed.
- Death axe "vanishing": it lies on the floor out to his right, past the tile edge (`closeups/death_end_axe.jpg`).
Accepted minors: Sweep windup seen from the game camera draws the axe back behind him, which reads higher than it is
(front view is flat; it differs from the Cleave in its flat blow and follow-through); a faint close-up-only triangle
under the left bracer in one gate A pose; ragged kilt strips part over the thigh at hip forward 45 (the cloth's own
gaps); boot-top open tears are in the raw model.

## Manager wiring
- Sweep (own/Sweep) is not in mobs.json: aliased from 2H_Melee_Attack_Slice/Spin; a third reaver attack could use it.
- The rush: entry maps Idle_Combat -> own/Brace (the windup) and Running_A -> own/Rush (the dash). With the new
  "attacks" key, `"attacks": {"rush": {"anim": "own/Rush", "keep": true}}` would also work.
- Entry scale 0.777 accounts for mobs.json scale 1.15 (2.35 units -> 2.1 m in game).

## Skin round (2026-12-16): "his bare skin reads washed out, almost white-pink" (`skin/`)
Cause: the review takes' key light, not the body. Every c23 take was shot with guardian_look `--light=1.5`. That adds a
white OmniLight (energy 1.5, range 9, shadows) riding on each mob, 3.2 m up and 2.2 m toward the camera. On his large
area of bare, mid-tan skin it blows out to near white: his chest measures RGB 248/243/246 with it and 122/66/135 without.
- Albedo: the shipped `mob_mb5_Color` equals the raw Tripo colour map pixel for pixel (mean 111.6/88.2/72.2 in both; skin
  mean 146/112/93, a mid tan). The skin_rule (`bright_warm`) only selects skin vertices; it recolours nothing.
  No double sRGB. The Godot import params are the same as MB4's.
- Runtime materials (`skin/mat_dump.txt`, new `tools/probe/mat_dump.tscn`, built by Enemy.create under Mob look New):
  the Reaver, the MB4 knight/soldier and the Gorger all have StandardMaterial3D with albedo colour white x the
  texture, roughness 0.80, metallic 0, specular 0.5, normal map on, no emission, no rim, no overlay/next pass, no
  look tint.
- `skin/before_after_z8_crop2x.jpg` (+ `_full`): Reaver, hero, MB4 knight and Gorger in one launch at z8. BEFORE uses
  `--light=1.5`: the Reaver, the knight's steel and the Gorger all wash out together. AFTER uses the game's own
  light only: his skin reads tanned, in line with the Gorger's and the hero's.
- Fix: no body or material change (darkening it would make him too dark in the game). Shoot review takes without
  `--light`, or with it at 0.5 or less. The in-game look was never self-lit.
- Other skin-heavy bodies (their branches' glbs vs raw): X4 Glutton, X5 Executor and MB10 Imp all ship the raw
  albedo unchanged (X4 mean 121/102/90, X5 69/55/47, MB10 125/86/80, identical to raw), with the same material
  (rough 0.8, metal 0, no emission). None is affected at the source. X4's in-game takes look pale the same way
  (its albedo is the lightest, skin p90 ~189); X5 shows a key-light pool on the floor; MB10 looks normal
  (`skin/other_bodies_takes.jpg`).

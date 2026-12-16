# MB5 brute: Fallen Reaver body (tripo-mobs, worker mob_mb5, 2026-12-16)

Raw: `tripo-models/MB5_front_Muscular_man_wearing_ragged_clothing_and_boots_Tripo_P2_Game_Ready_af64c006.glb` (faces +X).
Serves the Fallen Reaver only (mapping change: Glutton, Executor and Flagellant get their own bodies in batch 2).
Branch `tripo-mobs-mb5`:
- `tools/character_fit/rig_a.py` (FEAT/JOINTS `mob_mb5`)
- `tools/character_fit/gmoves_mb5.py` (clips)
- `tools/character_fit/gate_b_mob.py`, `clip_frames.py`
- `tools/mob_tripo/mb5_props.py` (the axe)
- `tools/mob_tripo/entries/mb5.json`, `data/mob_models.json` "reaver"
- `tools/probe/mob_probe.gd` (Godot bone/prop probe)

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

## Godot
- Probe (Godot vs Blender, bones + the held axe, clips c22): every clip within 4 mm and 0.5 deg (`ingame/probe_c22.txt`).
  "couldn't resolve track": 0. No SCRIPT ERROR / Parse Error. No emissive material in any glb.
- Tests (`--only=guardian_tripo,mob_models,own_clips_only,variety`, c22): 283 ok, 1 FAIL: the variety test checks the
  reaver's classic KayKit 2.0 look but Mob look New gives him the Tripo body. Fixed on the branch (that check runs
  under Mob look Classic); the re-run is still pending (Godot queue).
- In-game takes (guardian_look, Mob look New, c22 clips): `ingame/take1..7` (take4 hung and was killed).
  take1-2 idle: held toward the camera the axe hardly read -> ready pose changed (c23: head up and out past his right
  shoulder). The c23 clips are committed; their in-game takes and probe are still pending.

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

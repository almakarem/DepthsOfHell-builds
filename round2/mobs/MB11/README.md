# MB11 harpy (Storm Harpy) — rig + gate A + gate B

Branch `tripo-mobs-mb11` (DoH). Body `assets/characters/mobs/mb11/mb11_tripo.glb`, clips `mb11_clips.glb`,
entry `tools/mob_tripo/entries/mb11.json` (also added under `harpy` in data/mob_models.json).

## Mesh
- Raw 18,758 tris -> shipped 19,854 tris (budget 8-20k): only small rings cut at the elbows and knees.
- Open shells (torso, head, thighs, shanks) solidified on the heat proxy only (fit_heat `heat_solidify`), so every bone gets heat.
- Limb pieces weighted only by their own bones (`mb_islands`): arms, thighs, shanks/feet. The loose left foot and the small tufts take the weights of the limb they sit on.
- Forearm feather fringe rides the forearm (it used to be pulled into rods by the upper arm when the elbow bent).
- Skirt on its own bones (`mb_skirt`): hips at the belt, easing into 4 spring chains (spring_skirt_fl/fr/bl/br_1..3, placed on the cloth). Each thigh takes a share of 0.35 at most, growing toward the hem, so the bird legs carry the cloth and never push through it. The skirt has a back (`mb_backs`, 425 faces). The springs sway in game (HeroSprings), and the clips leave them at rest.
- Armhole openings capped with fan plugs (`cap_holes`).
- Audit (handoff mesh_audit, raw vs rigged): 416 cm² of raw surface is not within 6 mm of the shipped one. That is slivers at the wing leading-edge tips and the forearm feathers, 1-2 % of each arm island (see audit/raw_missing_yellow.jpg). Nothing is missing at game zoom.

## Gate A (gateA/, numbers in gateA_numbers.txt)
Caps set from the sweeps: shoulder_raise 90, shoulder_back 30, elbow 110, forearm_roll 45, wrist 35, hip_forward 70,
hip_back 25, hip_out 25, knee 65, head_turn 30. Within caps, worst edge stretch by bone:

| Bone | Worst edge stretch | Where |
|---|---|---|
| upperarm.l | 20.4 at fwd 90 | armhole rim |
| upperarm.r | 14.8 | |
| lowerarm | 6.6 at elbow 90 | |
| forearm roll ±45 | 6.6 | |
| legs | ≤5 at hip; knee 60: 4.5 | |
| skirt springs | ≤2.3 | |
| wings | 1.0 | |
| wing_hand fold | 3.5 | |

The knee 100 sweep (x15, a shard at the hock) and elbow 140 (x10, the feathers crumple) are past the caps, and no clip reaches them (gate B: 0 frames over any cap).

## Gate B (gateB/, numbers in gateb_numbers.txt), 60 fps

| Clip | Frames | Caps over | Roll §18 bad | Wrist max | Foot slide |
|---|---|---|---|---|---|
| Idle (perched, wings half folded, breathing, bird head turns) | 193 | 0 | 0 | 22.4 | 0.1 cm/s |
| Hover (aloft, beating) | 73 | 0 | 0 | 22.4 | aloft |
| Walk | 61 | 0 | 0 | 22.4 | ground 0.80 u/s, slide p95 22 cm/s (touch-down/lift-off frames) |
| Fly (pitched forward, beats with the outer fan lagging) | 49 | 0 | 0 | 22.4 | aloft |
| Dive (beat up, cock, stoop with talons forward) | 61 | 0 | 0 | 22.4 | aloft clip |
| Plunge (the stoop held through the drop) | 25 | 0 | 0 | 22.4 | aloft clip |
| Land | 43 | 0 | 0 | 22.4 | 0.5 |
| Rake (claws drawn up, then raked down, blow at 0.46 s) | 67 | 0 | 0 | 35.1 (cap 35) | 4.5 p95 |
| Hit (recoil: chest back, head whips, claws in) | 34 | 0 | 0 | 22.4 | 2-3 |
| Death (clutch, tips forward over planted talons, wings collapse to the floor) | 133 | 0 | 0 | 24.4 | planted until the hips land (frame 75) |

- Prop gate: no props, so 0.
- Lowest point is ≥ 0 in every clip.
- Clips leave every bone rest unchanged (56 nodes compared, max 0.04°), so the game retarget is identity (§20).
- Wings are keyed in every clip, so the entry sets `"flap": null`.

## Independent review: flags and fixes
- Dive stoop stayed upright with the wings wrapped round her. Fixed: the cock throws the wings up and back, and the stoop pitches about 60° forward earlier.
- Death stagger was too long and still. Fixed: shorter clutch, she tips from about 0.45 s, and the clip is now 2.2 s.
- Knee 100 and elbow 140 sweeps are past the caps and never keyed (verified by gate B).
- Accepted minors:
  - Armhole interior and the pale plug are visible in close side views with an arm raised forward (not at game zoom).
  - Edge-on primaries look spiky for a frame in Hit and Land.
  - The death wings lie spread rather than crumpled.
  - The skirt interior can be seen from the feet end in the lying death.
  - Wing-tip slivers are missing.
  - A pale hallux shows edge-on behind the foot in side views.

## Manager notes
- harpy.gd plays Idle both aloft and on the ground. The entry maps Idle to own/Hover (wings beating, legs hanging), so on the ground for her 1.5 s she hovers just above the floor. own/Idle (perched) is in the clips file if harpy.gd ever plays a ground idle.
- Running_B and Jump_Start map to own/Fly.
- The shipped body has no stock Rig_Medium clips (FEAT `strip_actions`): 0 animations in the glb, and 0 "couldn't resolve track" lines in the test log.
- Subdivision is set per FEAT (`subdiv_extra`, env MB11_SUBDIV) to keep her under 20k tris.
- tests/run_tests.gd `_test_mob_models`: the Blender harpy checks (its own model, scale, "Flap" beats then lies still) now run under Mob look Classic. Under New she wears MB11 with `"flap": null`, which by design has no Flap node. Without this change those 4 checks fail (commit 7ea412ac).

## In game (ingame/)
Main shot mode with Mob look New:
- look_idle_z12/z8 and look_attack_z12/z8 (guardian_look, --mobs=harpy --solo)
- fight_dive_z12 and fight_rake_z8 (second_circle --mob=harpy --floor=6). Both are 8-frame sheets of the 24-frame takes, plus a crop of the dive's opening.

She wears MB11 at 1.75 m with no tint. The idle hovers with her wings up. The dive cocks her wings up, stoops, and lands her on the target. The rake reads as a short downward claw at the player's side, but at z8 she is mostly behind the player model (game spacing, not the clip).
- Not self-lit: mb11_tripo.glb has one material (mob_mb11) with no emissiveFactor, no emissiveTexture and no KHR_materials_emissive_strength (no extensionsUsed). mb11_clips.glb has no materials.
- Tests (`--only=guardian_tripo,mob_models,own_clips_only,second_circle_mobs`, branch at 7ea412ac): ALL TESTS PASSED, with 0 "couldn't resolve track" lines and 0 SCRIPT ERROR.

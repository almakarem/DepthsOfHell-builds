# X7 Hollow Cherub (hollow_cherub) -- tripo-mobs worker mob_x7, 2026-12-16

Branch `tripo-mobs-x7` (DoH_rigs). Body `assets/characters/mobs/x7/x7_tripo.glb` (19.1k tris, one material, no emissive,
no stock anims), clips `x7_clips.glb` (60 fps; tracked `.import` at animation/fps=60), entry
`tools/mob_tripo/entries/x7.json`, sub-entry `hollow_cherub.tripo` in data/mob_models.json (scale 0.5106 x mobs.json
0.75 = 0.90 m; `"flap": null`; own clips beat the wings).

## Build
- `tools/mob_tripo/x7_prep.py`: the wings cut free at the root (iso-surface cut through the shoulder drape/feathers,
  flood per side, caps sunk inside the torso, back hole capped). Two watertight wing islands -> wing.l/.r + wing_hand.l/.r.
- `rig_a` JOINTS/FEAT `mob_x7` + `rig_x7.py` (own weight steps): heels back on the legs (bone heat gave them to the
  hips: 20-30x in a stride), loincloth bits off the hands, shoulder drape/armpit smoothed over space, hand/cloth
  bridges cut (late_cut), loose pieces rigid, the cut rims closed (review), tri budget 19000.

## Gate A (gateA/, b18 = shipped minus the rim fill)
Caps set from the sweep: shoulder_raise 90, shoulder_back 30, elbow 120, forearm_roll 45, wrist 35, hip_forward 45,
hip_back 25, hip_out 25, knee 100, head_turn 30, arm_across 0. Wings: rigid islands, 1.0-1.5 at every wing pose.
Inside caps the worst is the shoulder drape: fwd 60 4.8x / fwd 90 5.9x (a fold of the shawl; at the game view it
reads as cloth). Past caps (fwd 110, up 140) it slabs: never keyed.

## Gate B (gateB/, gateb.json; every frame, 60 fps)
| clip | frames | over caps | roll §18 | wrist max (cap 35) | lowest z | skin max / edges>2.2 | longest still |
|---|---|---|---|---|---|---|---|
| Hover (loop) | 73 | none | 0 | 6.5 | +1.2 cm | 2.24 / 1 | 0 s |
| Fly (loop) | 49 | none | 0 | 6.5 | +5.6 cm | 3.43 / 9 | 0 s |
| Triple | 121 | none | 0 | 19.5 | +2.8 cm | 7.37 / 170 | 0 s |
| Light | 91 | none | 0 | 13.6 | +2.9 cm | 6.92 / 31 | 0 s |
| Hit | 37 | none | 0 | 6.5 | +5.0 cm | 4.26 / 13 | 0 s |
| Death | 145 | none | 0 | 7.3 | +0.3 cm | 4.65 / 45 | 0 s |
Foot slide: n/a (he floats; no foot is ever on the floor alive). Prop gate: n/a (no props). Triple/Light release at
0.42 (enemy.gd HIT_FRAC; Triple 2.0 s, Light 1.5 s). Death starts 0.5 m up (the game puts the dead model at y 0) and falls.

## Self-review + independent review
Reviewer flags (sheets only) and what was done:
1. Triple did not thrust forward (hands stayed at the chest, then spread sideways) -> fixed: release at shoulder
   height, raise ~70, hands ~0.5 rig units in front, palms out, fan kept forward (closeups/arms_final.jpg).
2. Holes at the flank where the hands rested on the cloth -> the cut rims are closed (fill_cuts). Left: seen from his
   LEFT SIDE close up, the drape's sleeve shows its dark inside when the arm moves out of it (accepted minor; not at
   the game camera).
3. Shards at the fingertips -> tiny pieces dropped; a few specks remain at close range (accepted minor).
4. Drape slabs past the cap -> not keyed (caps).
5. The far wing reads as a thin spike from the game camera -> accepted (camera angle on a wing seen edge-on).
6. Death: wing over the head -> wings laid back, head turned less.
7. Loincloth back flap curls into a tube (side view only) -> accepted.

## Audit (audit/audit.json)
Raw 16.8k -> 19.0k tris (cut caps), alignment 0.36 mm. Removed surface 439 cm2 (1 %): the wing roots/back hole (92),
the hand/cloth contact (47), the hollow eye sockets' interiors (42, painted black anyway).

## Godot (one glock hold; headless pre-import clean)
- Probe (tools/probe/mob_probe.gd vs mob_probe_blender.py, hips/hands/head/wings/toes every 5th frame): worst bone miss
  0.24 cm (rig units), clip lengths equal (Hover 1.2, Fly 0.8, Triple 2.0, Light 1.5, Hit 0.6, Death 2.4 s) -> ingame/probe_vs_blender.txt.
- Tests `--only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs`: ALL TESTS PASSED (299 ok, 0 fail); SCRIPT
  ERROR / Parse Error / couldn't resolve track: 0 (tests, probe, shots, import).
- In-game takes (guardian_look, Mob look New, no --light, `--float=-1` = the bottom of his bob; death at `--float=-3.33`
  = y 0): ingame/*.jpg, ingame/z8_crops.jpg (hover, back, fly, triple 0.3/0.42/0.52, light 0.3/0.42/0.52, hit, death).

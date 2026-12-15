# MB3 (drowned nun): Penitent Sister + her summon (round 2 of review fixes)

Game repo branch `tripo-mobs-mb3`. Body `assets/characters/mobs/mb3/mb3_tripo.glb` (Rig_Medium own rig, 17.35k triangles,
roughness 0.95, NO stock clips in the glb: tools/mob_tripo/strip_anims.py), clips `mb3_clips.glb`, entry
`tools/mob_tripo/entries/mb3.json` (scale 0.7234 = 1.7 m), "tripo" sub-entries in data/mob_models.json for `penitent_sister`,
`penitent_sister_summon` (and `madeleine`, see madeleine/).

## Fixed this round (reviewer flags from round 1)
1. Wrist stub: the 6 cm tube that runs each hand's wrist up into the sleeve is now the sleeve's dark lining (was skin), and the
   clips' wrists are capped at 22 (was 30). What shows between cuff and hand when the wrist bends reads as the sleeve (gateA/90-91,
   closeups/hands*.jpg).
2. Rise: she leans 14 at most (was 30) with her face up out of the veil: readable at the game camera in every frame
   (closeups/rise_head.jpg).
3. Run_Charge: each clawed hand thrown out and up ahead of her face in turn, lean 24 (was a small alternation that read as Idle_Ready).
   Walk: fuller arm swing.
4. Legs through the habit's back when a leg swings back: the hem now follows the shins more (shin share 0.50 -> 0.85). Reduced, not
   gone: a short slit above the hem in strict side views at full stride (accepted minor, not seen at the game camera).
5. Stock Rig_Medium animations stripped from the body glb (the 720 "couldn't resolve track" warnings).

## Gate A (gateA/)
Every bone through its range, caps pages (95-98), shoulder z, robe, gait, combined. Caps: shoulder raise 130, back 30, elbow 130,
forearm roll 80, wrist 35 (clips 22), hip fwd 30 / back 25 / out 30, knee 60, head turn 30, shin back 40.

## Gate B (gateB/: 8 frames per clip, front/side/game; gateb.json every 60 fps frame)
| clip | frames | joints past caps | roll rule fails | wrist max flex/side/roll | hand snaps | feet |
|---|---|---|---|---|---|---|
| Idle | 217 | 0 | 0 | 2/8/1 | 0 | still |
| Idle_Ready | 97 | 0 | 0 | 31/17/3 | 0 | still |
| Walk | 85 | 0 | 0 | 11/11/5 | 0 | ground 0.553 u/s, spread 0.26 |
| Run | 49 | 0 | 0 | 23/7/5 | 0 | ground 1.568 (stance mean), spread 1.69 (landing stall, minor) |
| Run_Charge | 43 | 0 | 0 | 37/18/7 | 0 | ground 1.464, spread 1.53 (same) |
| Hit | 31 | 0 | 0 | 26/21/3 | 0 | 0 cm |
| Claw | 55 | 0 | 0 | 34/28/8 | 0 | 0 cm |
| Rise | 97 | 0 | 0 | 26/21/6 | 0 | 0 cm |
| Death | 145 | 0 | 0 | 39/30/11 | 0 | 0 cm (planted until she lands) |
No held props: prop gate n/a.

## Mesh audit (closeups/mesh_audit_sheet.jpg, mesh_audit.json)
z8_facing / z8_FR magenta = background enclosed between a bent arm and her body (left arm by the waist; right forearm raised beside
the veil), not holes; clip_fore_in = x-ray down into the sleeve (expected).

## Independent review (round 2) and what was done
- Wrists PASS, Rise head PASS, Hit PASS, Claw distinct PASS, feet 0 cm.
- Legs through the habit's back: fixed as far as above (4).
- Run_Charge same as Idle_Ready: fixed (3).
- Audit magenta strips: enclosed background pockets (see above), not holes.
- Claw f14 side black at the elbow: looking into the wide torn sleeve's mouth from the side (raw design); not at the game camera.

## Accepted minors
Run landing stall from the shared gait code; slit above the hem at full back stride (strict side view); Death falls fairly stiff
from the knees (feet planted, no frozen hold); sleeve faceting at the elbow in Hit front close-ups; cuff pinch at forearm roll +-80
(caps page only); hem shard under the foot at hip fwd 30 (cap page only); tiny dark tatter holes in the habit's back (raw design);
veil-tip tab in Claw close-ups.

## In game (ingame/)
guardian_look shots, Mob look New, zoom 12 and 8: idle, Claw/Run_Charge held, Hit/Death held, Rise held, back view.

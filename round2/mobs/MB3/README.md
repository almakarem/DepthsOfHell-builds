# MB3 (drowned nun): Penitent Sister + her summon

Game repo branch `tripo-mobs-mb3`. Body `assets/characters/mobs/mb3/mb3_tripo.glb` (Rig_Medium own rig, 17.4k triangles,
roughness 0.95, metallic 0), clips `mb3_clips.glb`, entry `tools/mob_tripo/entries/mb3.json` (scale 0.7234 = 1.7 m),
"tripo" sub-entries in data/mob_models.json for `penitent_sister` and `penitent_sister_summon`.

## What was built on the mesh (tools/mob_tripo/mb3_prep.py)
- She had no legs: shins built from each bare foot's open top ring up under the habit to the hip (one skin texel), on her own leg bones.
- Hands floated 1.3-1.7 cm inside the cuffs: each hand's wrist ring runs 6 cm up into the sleeve (skin tube, capped); the hand is rigid on the hand bone, the stub rides the forearm.
- Veil was one-sided: solidified 1 cm (a back), weighted head/chest by height (veil_ride).
- Whole mesh collapsed to 0.6 before rigging (budget 8-20k); habit remeshed at 4.5 cm; joints cut only at shoulders, armpits, elbows.

## Gate A (gateA/)
Every bone through its range, caps pages (95-98), shoulder z pages, robe pages, gait page, combined page. Caps: shoulder raise 130,
back 30, elbow 130, forearm roll 80, wrist 35, hip fwd 30 / back 25 / out 30, knee 60, head turn 30, shin back 40.
Known single interior stretched edges: under the veil at the right armpit, at the veil edge by the neck (head tilt). Not visible.

## Gate B (gateB/: 8 frames per clip, front/side/game; gateb.json every 60 fps frame)
| clip | frames | past caps | roll rule fails | wrist max flex/side/roll | hand snaps >15/f | feet |
|---|---|---|---|---|---|---|
| Idle | 217 | 0 | 0 | 2/8/1 | 0 | still |
| Idle_Ready | 97 | 0 | 0 | 37/25/6 | 0 | still |
| Walk | 85 | 0 | 0 | 2/4/0 | 0 | ground 0.553 u/s, spread 0.26-0.31 |
| Run | 49 | 0 | 0 | 24/7/5 | 0 | ground 1.917 u/s (stance), see minors |
| Run_Charge | 43 | 0 | 0 | 44/23/8 | 0 | ground 2.64 u/s (stance), see minors |
| Hit | 31 | 0 | 0 | 28/30/5 | 0 | 0 cm |
| Claw | 55 | 0 | 0 | 40/37/10 | 0 | 0 cm |
| Rise | 97 | 0 | 0 | 28/30/10 | 0 | 0 cm |
| Death | 145 | 0 | 0 | 47/39/13 | 0 | 0 cm (planted until she lands) |
No props: prop gate n/a. Wrist flex over 40 only in Death/Run_Charge (no prop in the hand; claw-hand look).
Ground speeds in the entry (model units/s at rate 1): walk 0.553, run 1.917.

## Mesh audit (closeups/mesh_audit_sheet.jpg, mesh_audit.json)
z8_facing magenta = the closed pocket of background between her bent left arm and her waist (not a hole); clip_fore_in =
x-ray cut through the sleeve (expected); clip_elbow = a sliver between cuff and wrist looking straight down the raised
forearm (close-up only).

## Independent review (one reviewer, sheets only) and fixes
1. Wrist stub showed as a pale knob when the wrist bent: stub now rides the forearm (eased into the hand over its first ring).
2. Heel spike at knee 60 (gate A x11.7): no thigh share under the knee, no shin share under the ankle: now x2.5.
3. Run/Run_Charge planted-foot velocity spread: the shared walk_feet swing lands the foot with zero speed (a 3-4 frame stall,
   about 5 cm at game scale) and the heel lift slows the ball at toe-off. Tried a matched-speed (Hermite) swing: small gain; accepted minor.
4. Hem shard below the hem at hip fwd 30 (the cap): accepted minor.
5. Rise read headless under the veil: head raised in the first half. Hit was wide (manager lesson): now a real recoil, chest back,
   head whipped, arms pulled in. Death settles slowly after landing (no frozen hold). Run_Charge arms now reach in turn; Walk arms swing.
Manager lessons applied: 17.4k triangles; `attacks` key (charge keeps own/Run_Charge through the dash, claw own/Claw).

## Accepted minors
Run stance stall at landing (shared gait code); tiny dark tatter holes in the habit's back (raw design, 1 cm); veil-top facets in
nod/up back views (close-up only); hem shard at the hip cap; cuff-to-wrist sliver seen down a raised forearm (close-up only).

## In game (ingame/)
guardian_look shots at zoom 12 and 8 (idle, Claw/Run_Charge held, Hit/Death held, back view).

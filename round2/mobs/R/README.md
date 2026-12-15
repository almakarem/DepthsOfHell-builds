# R Ruth (story NPC): status at hand-off (moved to another thread, 2026-12-16)

Game repo branch `tripo-chars-ruth` (same commits as `tripo-mobs-r`), head 1a5593b7.
Shipped: `assets/characters/npc/ruth/ruth.glb` (body b7, 47k tris, stock animations stripped) and `ruth_clips.glb`
(clips k6: ruth_idle, ruth_walk, ruth_run, ruth_idle_a, ruth_idle_b, ruth_talk_a, ruth_talk_b, ruth_hold).
NOT READY: no Godot import, in-game take or bone probe yet (the Godot queue never reached this worker).

## Done
- Mesh prep (tools/mob_tripo/r_prep.py): eye backfaces turned over; the cloak and the skirt lined (solidify-style
  inner shell, paint sampled from the cloth, darker). See-through at rest, every view: <= 0.03 % (was 16 % front).
- Rig (tools/character_fit/rig_r.py on rig_a): braid = spring_hair_braid_1..4 (HeroSprings kind "hair"); the cloak on
  its own hinges cloak.l/r + spring_cape_<s>_1..3; the skirt in kilt "legs" mode; forearm wraps on the forearm alone;
  sleeves off the trunk; linings copy their cloth's weights; the cloak over the upper arms rides them (up to 0.6).
- Gate A (gateA/, b6 full + b7 arm sheets): arms clean of spikes; braid clean; skirt/cloak follow the legs.
- Gate B (gateB/, gateb_k6.json): 0 past caps, 0 roll-rule fails, 0 hand snaps in every clip; wrist max side 20.4,
  flex 30.2; idle/talk/hold feet 0 slide; walk 0.69 m/s ground speed, spread 0.009/0.068 m/s; run 1.93 m/s, spread
  0.64/0.70 m/s (about 1.1 cm/frame).

## Independent review flags (one reviewer, sheets only)
Fixed: sleeve out through the cloak in the run (arms now swing forward), Idle_A now reaches the braid, Talk_A free arm
alive and a varied second half, wider walk arm swing, Hold sways and breathes, sleeve through the cloak at a forward arm
(cloak ride).
Open:
1. Cloak back shows saw-toothed light/dark patches in walk/run and in hip/spine poses (closeups/cloak_back_run0_sawtooth).
   Ruled out: weight jumps, UV-seam copies, custom normals, normal map, shadows, alpha, winding, the lining. Check it in
   Godot first; it may be Blender-only.
2. Black chips on the bodice, sleeves and cuffs come from rig_a's joint subdivision (closeups/bodice_chips_*):
   build b8 without it is clean at rest; rig_r now defaults to "subdiv_set": {} but that build is not gated or shipped.
3. Run foot slide about 1.1 cm/frame (duty/lean changes did not help).
4. Sleeve hem breaks into shards at elbow >= 90 deg (Talk_B/Idle_A reach about 95); armpit opens at raise >= 90 (clips <= 45).
5. Chest bend/twist 25 shows the sleeve through the cloak's shoulders (clips stay under about 10).
6. Hold has no ribbon prop; sweeping (epilogue) needs a broom prop, not made.

## Wiring for the manager
Npc.keeper loads the own model when look.id has a glb: pass `"id": "ruth"` and `"own_scale": 0.7234` (1.7 m) in the
story figures' look (memory_stage._figure does not pass "id" today). GuardianClips.add_to aliases Idle -> ruth_idle,
Walking_* -> ruth_walk; Running_A/B map to "walk" in STANDS_IN, so add an alias to ruth_run if she should run.
ruth_idle_a/_b become fidgets. Talk and hold play by name ("anim" steps); "hold" is not in LOOPED (add it to loop it).
main.gd roster shot: `--scenario=roster --mobs=npc:ruth --own-scale=0.7234 [--npc-anim=ruth_talk_a]`.

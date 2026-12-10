# inquisitor: gate A round 2, rig b11 (after the reviewer failed b9)

Worktree commit 9b11cb9 on tripo-rigs-inquisitor (after 7dade20, 0f567fd). Not merged. Sheets: cols/ (b11 gate, all columns), weapon/*_b11, strut/*_b11, godot_b11/ (Godot pit_shots, leg caps), ingame/inquisitor_ingame_z8_b11.jpg. b9 files stay for comparison. Status: NOT READY, see "Still open".

## Reviewer items
1. Brand vs hat (HIGH). The gate's head set already held the hat; his clearance minimum is now 8 cm (gate_a CLEAR_MIN), and the weapon page has all four run poses. Brand rot [20,0,-25]: the head leans out and forward of the brim. Measured head+hat clearance: >= 35 cm on the weapon page (idle, walk, run), >= 24 cm on the gait page (was 4.7 cm in run). **Gate B clip rule: the brand never enters the brim cylinder (8 cm off head and hat every frame).**
2. Shackle chain (HIGH). inquisitor_shackle.glb now has its own chain: spring_shackle_s_1..4, links rigid per bone, the cuff on the last (rig_shackle.py); hero_springs kind "shackle" (stiffness 0.08, gravity 1.2, the rosary's owner spheres and carry; Isaac unchanged). The gate hangs it from the fist: it hangs straight down in every sheet pose (rest, raise 140, roll -80, gait). OPEN: in Godot the chain still points along the prop's rest (pit_shots runs springs off by design; the in-game still with the old template idle shows the cuff above the hat). Not yet proven that the springs act in game; a headless probe did not move Isaac's rosary either, so the probe is no evidence either way.
3. Dead spring sheets (HIGH). helpers_drive.chain re-hung the chain every pose and wiped the sweep: his chain swings now go on after the hang. SPRING_DEAD_CHECK (ported from Bell Ringer 4c41a48): 3 chain sheets, 0 dead. The template robe springs carried only near-zero weights: those go to the hips (robe_springs_off), so they have no sheet. Strut: the belt chain swinging reaches 0.19 m (under 0.25).
4. Sawtooth (MEDIUM). Blender only: the gate renderer recomputes normals from the posed mesh; Godot skins the rest normals, and its renders of hip fwd 35 / back 25 / knee 60 (godot_b11/*lofront*, *loback*) show smooth cloth. Wider left/right blend (mid_blend 0.25) did not change the Blender zigzag.
5. Cuff holes (MEDIUM). The open sleeve tops just above both cuffs (rig-made; the raw mesh has none) are closed (cap_box) in one plain cassock texel. OPEN: a small pale skin wedge on each cuff's outer front (the hand's stub through the cuff), both renderers.
6. Right elbow fin (MEDIUM). sleeve_cuff on both sides (597 vertices on the right forearm twist).
7. Look: mob_models notes describe the black priest with the wide-brim hat.

## Self-review (one independent reviewer, checklist only)
- (a) FLAG: shackle within 8 cm of head+hat only in extreme left-arm range poses (fwd 120-160, elbow 130-140, raise 140: 0.6-6.4 cm), where the straight-down gate hang falls past the brim. All idle/walk/run/gait poses clear (brand >= 24 cm, shackle >= 18 cm). Gate B rule: no shackle-hand pose above the shoulder.
- (b) FLAG minor: the cuff skin wedge (open); a notch in the right cuff at up 110 bent; dark slit at back 25 lo_side; jagged run hems behind the trailing leg.
- (c) PASS.
- (d) FLAG: Blender sawtooth (see 4); a hard dark blot on the cassock back at the right hip in Godot (godot_b11/02, 04, 06): not investigated.
- (e) FLAG: at g_fr20 the brand head sits over his chest; in the in-game still neither prop reads (old template idle).
- (h) FLAG in Godot / game, PASS in the sheets (item 2).
- Strut: chain, robe, brim 0 over 25 cm; the shackle row shows its hanging reach (0.39-0.56 m with the arm out): it hangs from the fist, so the 25 cm strut rule does not fit it.

## Tests (b10 and b11, --retries 0, 0 SCRIPT ERROR / Parse Error): ALL TESTS PASSED
guardian_tripo, joint_lock, held_stow, skinning, mob_models, guardian_death_props, spring_jumps; third_circle_floors, _mobs, _guardians, _rain, _movesets, _way.

## Still open (for the next round)
1. Prove the shackle's springs hang it in game (in-game still after his springs settle, or a test like held_stow's rosary check), else bake a hang.
2. The pale skin wedge on both cuffs (the CC0 hand stub through the cuff).
3. The dark blot on the cassock back in Godot.
4. The brand at g_fr20 over his chest.

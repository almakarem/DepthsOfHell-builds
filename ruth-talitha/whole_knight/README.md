# Whole Knight (mob_wk): decimate + rig + gate A (no clips yet)

Branch tripo-chars-wk (DoH_mob_wk). Build chain: tools/mob_tripo/decimate_raw.py (spec wk_decimate_spec.json) -> tripo-models/characters/WK_dec30k.glb -> rig_a.py mob_wk -> gideon_mesh_fix/sleeve.py (inner mail sleeves). Current build b18s.

## decimate/
Raw 40,841 -> 30,000 tris. Protected (lost 0): face/helm, hands, cloak boundary rings, tabard sun emblem, small islands, hip-plate islands. All 204 islands kept. Planar dissolve barely helps on the noisy Tripo surface (only 70 tris). cmp_game.jpg = raw vs decimated at the game camera (4 yaws, tex + clay); cmp_close.jpg = close-ups. Textured renders match. The clay renders show small normal differences on the helm in close-up only.
Rigged: 65,281 tris (body 54,081 after rig_a's joint subdivision + CC0 hands 8,000 + sleeves 3,200). The undecimated build was 88.6k. A post-rig body decimate was tried and rejected: at 34-41k it ate the torn hem tatters and drew 5-8 cm spikes off plate edges.

## audit/ (handoff/tools/mesh_audit, no clips: test poses only)
- Align 4.62 mm; raw surface removed 4,532 cm2 (mostly the CC0 hand swap).
- Coverage at the 140 deg test pose: 100% on both arms.
- Old forearm shell skinned: 0.
- Open-tube see-through at test poses: fixed by sleeve.py.
- Hip plates: each island binds as one piece (upperleg 0.74-0.87 + hips).
- Left forearm chains (arm_cmp.jpg): the wraps are kept on forearm_tw. The lowest wrist wrap and the gauntlet cuff went with the hand swap.
- KNOWN: upper arm about 115 cm2 per side not matched (island at x +-0.43, z 1.48; unexplained, above the 50 cm2 audit line); R noncc0_past_wrist 82.5 cm2 (cuff bits on the hand); the CC0 hands are pale bare hands, not gauntlets.

## gateA/ (b18s, every deforming bone, sword in the right fist; report.json)
Worst stretch per bone (x, bad edges):
- cape springs <= 2.9; spine 7.3; chest 4.8
- head turn 45: 11.9/330 (past the 30 cap)
- upperarm.l across 30: 7.1; upperarm.r up 110 bent: 5.7
- lowerarm.r elbow 140: 6.2; fingers 6.4
- upperleg.l back 25: 11.8; lowerleg.l knee 100: 13.2 (a cloak-top vertex at his left shoulder-back)
- right leg <= 3.6; combined both overhead 7.6
- spring_dead none

Caps set (JOINTS mob_wk): shoulder_raise 100 (out 110 opens the armpit shell, review crop), shoulder_back 30, elbow 130, forearm_roll 80, wrist 35, hip_forward 45, hip_back 25, hip_out 30, knee 90, arm_across 0 (not proved), arm_in 30, head_turn 30.

Fixed during the gate:
- cloak sheet lifted by the left arm (x150-340): cloak_no_arm
- finger weights on the cloak strips
- ring/pinky curled flat at 4.4k hand tris (now 8k)
- foot verts dropped to neutral_bone by the hand decimate (x160 spikes)
- hip plates straddling two bones
- laces floating off the cloak's back seam (cloak_riders)

Independent reviewer findings (one subagent, checklist only):
- Armpit cavity at upperarm.l out 110: now capped at 100.
- Leg/boot showing through the cloak and a pale flake at cape swing back 30 (review_crop_cape_r1_back.jpg): open. These are spring extremes; the game springs collide with the legs.
- Two seam laces still on the hips (z 1.12) and two low laces on the legs: open, close-up only.
- Head turn 45 collar crumple: past the cap.
- Vambrace ends read as open cut rims at elbow 90-140 (sleeve fills behind): open, close-up.
- Sword guard 8.4 cm from the helm at elbow 140: never keyed (cap 130).
- Right-hand grip: fingers rest on top of the grip in the hand side/extend poses: open.
- Pale CC0 hands read as bare skin: open (Gideon needed gauntlet_v4).

No clips yet: they wait for the weapon decision (flail_options/).

# Gate B: the Gilt Knight (gilt_knight), bake k13

Clips: assets/characters/guardians/gilt_knight/gilt_knight_clips.glb (11 clips, 60 fps, prefix gilt_knight_).
idle 3.2 s loop, walk 1.3 loop, run 0.8 loop, charge 0.63 loop, block 1.2, hit 0.5, roar 2.2, combo 2.6 (blows at 0.42/0.62/0.82), bash 1.2, leaf 2.0, death 2.4.
Made by tools/character_fit/gmoves_c1.py gilt_knight_own (generated from gideon_own plus the knight's own clip defs).

## Sheets
- pk_*: each clip from the game pitch at yaw 0/45/-45/90, plus the silhouette (s8). These are the game-camera judge.
- up_*: upper body and shoulders at key frames. hands_*: right (mace) and left (shield) hand close-ups.
- lo_*: legs and the armour skirt. d3_*: the death every 3rd frame (z8 = game camera at its zoom).
- sil_*: every move's silhouette at wind-up, hit and hold. sil_proof.jpg: the coordinator's one-page proof, every attack at its hit time (0.42; combo blows 2 and 3 at 0.62/0.82) from the game camera, silhouette and textured.

## Coordinator rules
1. Shield top at or below his collarbone in idle, walk and run: the board rides lower (guard) and, in every attack but the block and bash, further out and lower again (atk_shield). Face cover at yaw -45..45 over 15%: 0 frames in idle, walk, run, charge, hit, roar, combo, leaf. Block 19 frames and bash 1 frame (allowed).
2. Overhead arm past 110: only the combo, 16 frames over 2 blows (peak 119). Leaf peak 105, roar 101. The in-game take shows the mail under the arm at the peaks under the game's light (see "In-game").
3. Silhouette proof: sil_proof.jpg.

## Numbers (k13)
- Caps: 0 frames past cap on all 11 clips.
- Mace vs head: nearest 0.082 m (combo); the shield may ride by the helm (nearest 0.009 m, leaf), never through it.
- Prop through body: mace 0 faces in every clip except the run (52 faces through the shield's edge at f22). The shield touches its own forearm's vambrace (45-89 faces, the strap side) and the skirt panels (8-411 faces, the run worst).
- Floor: 0 frames under in every clip but the death: the kneel sinks a knee 4.6 cm for f51-58. Dropped mace and shield rest at 0.004 m (Godot: 0.050 = the floor top). The mace lies out at his right and behind, clear of where he falls; the shield lies flat.
- Foot slide: 0 in every attack. walk 1.5/1.7 cm, run 4.9/7.8, charge 6.8/16.9, death 0.4/0.7.
- Pops (per frame): death feet 6.0/6.9 cm, hips 7.4 cm; charge feet 14/17 cm at f36; combo mace hand 0.70 m at f93 and leaf 0.71 m at f12 (the whip round his back, see faults).
- Curves: no step over 24 deg except combo 55 (f92), leaf 63 (f11), death foot 43 (f65).
- Loop seams: 0.0 deg (idle, walk, run, charge).
- Keys: 0 pairs over 0.9 similarity, top 0.789.

## Reviewer (one, sheets + checklist only, saw k11) and what was done
1. Death: the mace under his legs. FIXED k12/k13: its floor spot moved out to his right and behind (-1.0, +0.12); the body gate had it 4 cm clear already.
2. Run: the mace head in his hip. NOT CHANGED: the prop gate has it 10 cm off the body all loop (a depth read in the picture).
3. Combo blow 1 hangs low. PARTLY: the hit pose now lands out ahead of his shin; it still reads low.
4. Combo blows 2 and 3 the same. NOT FIXED: the chop's keys were changed but the prop clearance swings it out to his side the same way; a remaining fault.
5-6. The shield arm parks in blows; the leaf hit looks like a combo blow. NOT CHANGED.
7. Charge shield covers his lower face. NOT CHANGED: the charge is the melt-down's shield rush (the block on the move).
8-9. Charge haft near the helm back; leaf wind-up hidden behind his back. NOT CHANGED (head gate: 0.44 m / 0.148 m clear).
10. Shield above the collarbone in the run/walk. Measured: its top is under his collarbone at the chest frame; the rim's corner reaches his jaw from yaw 0. Face cover 0 frames.
11. Death kneel frozen 40 frames. NOT CHANGED.
12-14. Loose fingers in hit/bash, elbow gap, pale cloth at the crotch: close-up only, not changed.
15. Idle and walk upper bodies close: the walk has the mace bob and arm swing; not changed.

## Fixes found on the way
- The dropped shield floated 0.2 m: the floor frame built for it was a mirror (left-handed), so the slot flipped. Fixed in the knight's copy only (gen REP).
- The walk's mace arm switched IK branch in one frame (61 deg): arm smoothing over +-4 frames (loops after the passes, attacks before the prop clearance).

## In-game
guardian_fight, floor 12, seed 52, zoom 8, every move and the death. See the handoff for the frames.
- take_combo.jpg (f467-647, every 6th frame): the three blows land with their hit VFX at t 8.9, 9.3, 9.7 s.
- take_bash_leaf_melt_hit.jpg: the bash, leaf, melt-down (block, charge) and the hit flinch.
- take_death.jpg: he drops the mace and shield, kneels, falls forward and lies still. From f1227 the shield lies by the pillar at his left and is hidden by the wall in this camera; the game's own test has it flat on the floor (lowest 0.050 = floor top).
- Under the game light the mail under his raised arm (combo) does not read as a dark web at zoom 8: at the peaks the arm faces away from this camera.
- Godot: gimport 0 script errors; own_clips_only, guardian_clips, joint_lock, guardian_death_props, clip_events, mob_models, guardian_tripo, held_stow, skinning, fourth_circle (all 6), guardian_sounds, sound: ALL TESTS PASSED, 811 ok, 0 script errors. (Earlier runs, k9 and k12, failed the fourth_circle coop relay checks: the shared net test folder used by parallel workers. They passed on the k13 run.)

Lazarus gate A9 at AMSA's bar: PASSING (rig build i4)
=====================================================

Bar: "really good, not perfect". A fault is fixed if it shows at the game camera (zoom 12 and 8) or in a medium close-up of the whole upper or lower body. Faults seen only in close crops are "accepted minor".

Versions
- Rig: build i4, tripo-rigs-lazarus cbe7926 (installed as assets/characters/guardians/lazarus/lazarus_tripo.glb). That branch first merges tripo-rigs 4125dfc (Lilith's approved tools: 60 fps prop gate, death props) and remesh_regions.py from lilith-remesh-r191-local (885c09a).
- Godot import and the ten tests (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props): ALL TESTS PASSED (`godot_tests_i4.log`).
- Caps: unchanged (no cap had to be tightened). Two new clip rules instead (below).
- Clips: still the stale A3 clips; they are re-keyed in the next round (gate B).

How it was checked
- New gate mode `gate_a.py BAR=1`: every pose of every bone sheet, the caps sheets, the combined sheet and the close-up pages (hands, shoulders, skull, trunk, skirt, knees/ankles, noose, elbows, hips, props), each in 10 views:
  - `z12`, `z8`: the whole body at the game camera, at the game's own pixel size for zoom 12 and zoom 8 (Godot ortho size, 720 px), enlarged 2.5x without smoothing.
  - `up_front/game/side/back`: medium close-up of the whole upper body (waist to crown).
  - `lo_front/game/side/back`: medium close-up of the whole lower body (waist to soles). The shield is hidden in his-left side views (it covers the body).
- `cols/`: one image per pose (the 10 views laid 5 x 2, half size), 379 poses. Tiles with a prop print the measured distance of the axe/shield to the skull and to the body (not counting the arm holding it).
- Four readers read every pose of build i1 (the re-mesh alone) at the bar. A fifth read every tile that changed from i1 to i4 (61 poses, `changed_tiles_i1_vs_i4.json`) against the old one. The last gate fixes were checked by me tile by tile (combined, elbow and knee pages).

Lessons applied
- Re-mesh first: the skirt was the only coarse bend region (strip edges 6-15 cm; his shirt and bones are 1-2 cm). remesh_regions re-meshes the strips to 2.5 cm with no texture bake: the old UVs are kept, seams and torn borders are held, and the weights are carried over and smoothed 3 passes along each strip. The texture and silhouette are unchanged (`proof/remesh_rest_texture_kept_i0_vs_i1.jpg`). His hair and other cloth are not in the region. The bake path that broke Lilith's hair lock was not used.
- Cloth driven from the thighs: each strip now first follows up to 0.6 of the swing of the thigh moving toward it, then the old clearance turns are added. The strips have five links (were four), and a kneecap ball joins the leg capsules.
- Every change got a full pass against the previous set.

Items (from the bar read of i1)
1. Femur out through the strips at hip fwd 45/70, left side views: FIXED. The strips now lie over the thigh. Proof: `proof/skirt_fwd45_fwd70_side_before_i1_after_i4.jpg` (top i1, bottom i4).
2. Right strips fanned out as stiff boards at hip fwd 70: FIXED. They follow the thigh. Same proof, right column.
3. Squat: kneecaps through the front strips, front strips as flat planks: FIXED. The strips drape over the thighs and stop at the knees. Kneel: FIXED, no plank jutting off the raised thigh. Proof: `proof/skirt_squat_kneel_before_i1_after_i4.jpg`.
4. Knee 120 crouch: FIXED. The old page put the thigh at fwd 80, past his hip cap 70. It now shows the knee cap with the thigh at the hip cap, and no strip boards. Proof: `proof/knee120_crouch_before_thigh80_after_thigh70_hipcap.jpg`.
5. Axe at his temple at elbow 100 with the arm hanging (4.4 cm, reads as touching at z8): FIXED by the clip rule. Rule 2 now starts at elbow 90 (axe forearm rolled -90). Measured 39.7 cm off the skull. Proof: `proof/axe_elbow100_hanging_before_roll0_after_rule2_roll90.jpg`.
6. Axe blade through the shield face, both elbows 135: FIXED by a new clip rule 5: the shield elbow stays at 60 or less while the axe elbow is past 125. Proof: `proof/combined_elbows135_before_axe_through_shield_after_rule5.jpg`. Tried first: a shield elbow of 100 still showed the blade through.
7. Axe in the skull at "elbow 140, arm hanging" (lowerarm/wrist sheets): NOT A CLIP POSE. The hanging elbow is capped at 100 (elbow_low, rule 1). The tiles are now labelled "never keyed". The same goes for the props page's demonstration columns of rules 2 and 4.
8. Shield through his waist at shield forearm roll ±130 (and ±80) with the elbow at 90 by his side: NEW CLIP RULE 6, not a cap. The shield forearm is not rolled past 45 while the elbow is bent at his side. The clips hold the shield before him (shield_low/shield_up), and the 60 fps prop gate checks every clip frame. Proof of the pose: `proof/shield_roll130_elbow90_rule6.jpg`.
9. Pale grey lower strips at rest and in every pose: RENDERER, not the paint. The paint is brown (mean 93/81/66 at hem height). In game it reads brown (`ingame/skirt_brown_in_game_zoom8_frames150_250_330.jpg`, Godot zoom 8). The review renderer's studio light and specular make it pale.
10. Shield face near-white at "upperarm.l twist in 40": RENDERER. It is the studio light's specular on the planks, at one angle only.

Accepted minor (close crops only, or at the edge of the bar)
- Hip fwd 70 / kneel: a strip lies along the raised thigh as one straight flat sheet; thin strip-edge slivers along the femur near the hip.
- Knee 120 crouch: kneecap seen in a gap between front strips (no crossing).
- Shoulders raised 120-150: a torn shirt piece by the armpit juts past the ribcage outline from behind; thin rag bits at the right armpit.
- Shield rim against the skirt front at elbow 60 hanging, 0.2 cm (no crossing seen).
- Axe blade tucks under the apron edge or rag at elbow 120-135 (rules 1-2 poses); hanging axe head grazes the front of the right thigh at roll -130.
- Belt rope tails swung fwd 45 read as straight rods (spring sway in game).
- Combined elbows-135 pose: the left fingers by the jaw (shield 7.0 cm off the skull).
- From the A8 list, still only in 3x crops: forearm-roll fin at the radius head, knee-wrap loops, waist notch, ulna/tibia notches.

Clip rules (for gate B; checked by the prop gate at 60 fps)
1. Elbow past 100 only with the upper arm 20 degrees or more off his side (cap elbow_low 100).
2. Axe forearm rolled -90 from elbow 90 (was 100), -120 past elbow 125.
3. Never both arms up-and-in together.
4. With the axe arm raised 60 degrees or more, the axe forearm is rolled -90 to -120 once the elbow bends past 35.
5. (new) The shield elbow stays at 60 or less while the axe elbow is past 125.
6. (new) The shield forearm is not rolled past 45 while the elbow is bent at his side.

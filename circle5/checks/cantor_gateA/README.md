# The Cantor of the Sullen (G5-4) - gate A

Gate A checkpoint for the Cantor of the Sullen, Guardian of floor 5-4 (code G5-4, rig id "cantor"). He is a huge, fat drowned choirmaster, 2.8 m tall in the game: a white surplice over a dark cassock, a pleated ruff, vines, and a bronze bell on a chain. He works mostly from the mud.
No clips are keyed. This pack waits for the owner's gate A review.

- Rig: `assets/characters/guardians/cantor/cantor_tripo.glb` on branch `c5-rig-cantor` (commit 2e919553). It is built by `tools/character_fit/rig_a.py` with his module `tools/character_fit/rig_c5_cantor.py`.
- Raw model: `tripo-models/characters/c5_cantor_tex.glb` (the fin4 body with new UVs). It is untouched; every build starts from it.
- Scale: 2.35 rig units equal his 2.8 m. The game scale in mob_models is 1.1915.
- Texture: the bell repaint from the texture worker (aged bronze with verdigris, the ghost bell on the robe painted out) is swapped into the exported glb as the last build step. **Bell swapped: yes.** Image `cantor_Color.jpg`, sha256 `da47cbbea6422e9e32c886e8d7b7aab1f6bdc27517fd42212fce03e728ac9163`, checked on every build.
- Sheets: build b4 (2026-12-25, 19:56-20:00 local, one Blender lock hold: build, bell swap, full gate, stand-in clip, mesh audit) (every bone, plus the necklace, jaw, robe, caps, shoulder, gait and his own pose pages). Full size, jpg q88.

## Props

- No held props. `handslot.l` and `handslot.r` exist for later; mob_models has `held: []`.
- The bell hangs on the two-bone necklace spring `spring_necklace_b_1` (ring, link and bell, each whole) and `spring_necklace_b_2` (the clapper). The front chain is whole on the chest. In the game they are HeroSprings "necklace" chains (stiff: stiffness 4, gravity 0.15) with the chest sphere and the NecklaceLimit.

## Mesh surgery (before rigging)

- Raw mesh: 17,222 vertices, 33,219 triangles, 109 islands.
- The surplice, cassock skirt and ruff are one single-sided hollow shell (no body inside, no upper arms, no legs above 0.58). Head, hands (five fingers apart), the two dark cassock forearm tubes, legs and feet, teeth, eyes, vein overlays, the neck band, the front chain, the bell pieces and about 90 vines are separate pieces.
- `robe_fine`: the coarse cassock is cut finer on the garment shell (4,955 faces cut, 33k to 49k faces), so the hem bends over the legs.
- `inner_sleeve`: each forearm tube's open top, inside the surplice sleeve, is carried up toward the shoulder in rings and closed with a fan. With the arm raised, the sleeve mouth shows the cassock sleeve going on up into it, never the hollow behind.
- `fill_holes` (this round, run last in the final hook): small open loops (up to 8 edges, under 0.30 m round) on the garment shell and both cassock tubes are closed with a fan from their centre. Each fan is wound against the neighbouring face and takes its material and UVs; the centre vertex takes the mean weights of its rim. The loops are found on the mesh welded by position, because the imported mesh is split along its UV seams. b4 closed 5: the hole at the back of each elbow in the cassock tubes (4 edges, about 6 cm round), a 5-edge crack at the back of the right elbow, an 8-edge hole low on the cassock front (0.07, -0.33, 0.40), and a pinhole at the back of the ruff.
- `sharp_folds`: split normals at folds turned more than 60 degrees on every non-skin piece. Tripo's folded-over pleat faces otherwise read as dark triangles through the double-sided material.
- Pieces riding on the cloth: short pieces (chain links, eyes, weed) ride whole; long vines and the neck band follow the cloth vertex by vertex.

## Skeleton

- 84 bones. Joints are measured from cross-sections of his own body: shoulder (0.41, 0.084, 1.76), elbow (0.565, 0.064, 1.54), wrist (0.75, -0.046, 1.33), hip (0.19, 0.064, 1.02), knee (0.22, 0.064, 0.60), ankle (0.27, 0.10, 0.13).
- Trunk: root > hips > spine > chest > head > jaw. Shoulders: chest > clavicle (`shoulder.*`) > upper arm.
- Helpers on each side: `deltoid`, `pit`, `upperarm_tw`, `elbow_h`, `forearm_tw`, `wrist`, `thigh_tw`, `knee_h`.
- Fingers: his own hands, with index, middle, ring, pinky and thumb `_1.._3` (the pinky stubs refit on the common knuckle line).
- `jaw`: the lower teeth, lip and chin (403 head vertices).
- Robe: the long closed robe on the legs (the floor-length method of Lilith, the Abbess and Gressil), hinged at his hips (z 1.15), plus four 3-bone spring panels `spring_robe_fl/fr/bl/br_1..3` for the low half's lag.

## Fixes made during gate A

Each fix lives in `rig_c5_cantor.py` and is commented there with the build that found the fault.

- b1: a tear under each arm (x123-176 at out 90 and in Mud Wave): heat left trunk-only vertices next to arm vertices on the surplice side. Fix: each surplice sleeve wholly the arm's; round the armhole the arm share is a metric harmonic field; the cassock forearm tubes wholly the arm's, their top rings riding the cloth round them. Arm poses went from x57-187 to x2.5-4.4.
- b1: the ruff flared off his chest when he nodded or turned his head. The ruff gives its head share to the chest (the inner rim keeps up to half), evened along the mesh.
- b1: the Mud Wave pose read shoulder raise 145, past the 140 cap. Now 138.
- b1: a ghost bell was painted on the robe behind the real bell. Fixed by the texture worker's repaint (above).
- b2/b3 (also the reviewer's F1): a pale triangle inside the dark sleeve at fwd 110-140, out 110-120 and up 110 bent. It is a 4-edge hole, about 6 cm round, in each cassock tube at the back of the elbow, and the pale surplice behind shows through it (offline: `py/pk/f1.py`, `f1b.py`). b3's first fill missed it: the tube is split into UV-seam islands in Blender, so the piece search failed. Fix: `fill_holes` rewritten on the welded mesh. The same pass closes a 5-edge crack at the back of the right elbow that the joint subdivision opens. Checked b3 against b4 at full size: 92_shoulderz_l fwd 120 front, fwd 140 game, out 120 side, and the audit elbow close-up (`evidence/F1_*`).
- b2: forearm roll 80 stretched the surplice sleeve's hem at the elbow front (x7.3-10.1): the sleeve's evening had spread `forearm_tw` over the sleeve. Fix: `garment_no_roll`, the surplice never rolls with the forearm (the cassock tube and the hand keep the roll). Offline: x2.4-2.5. Gate: roll +-80 now x2.4-2.5 (6-7 edges).
- b2: one robe vertex at the right back hem (-0.47, 0.15, 0.20) held the back spring panel and the hips among neighbours that also held the right leg, so hip forward 25 and the walk frames tore its two edges (x6.5). Fix: `despike`, a garment vertex far off its agreeing neighbours takes their mean. Gate: right hip fwd 25 x6.66 to x3.49, hip back 15 x4.78 to x2.31.
- b2: in Drag Under and the hymn (bent at the waist, spine plus chest 20-26 degrees) the bell, rigid with the chest, swung back and sank up to 12.7 cm into the belly. A man this fat leans from the hips: both poses now lean from the hips with the legs planted (spine plus chest 8-10 degrees), and the bell is turned back by the whole lean so it hangs plumb, as the clips will key it (clip rule 4). Offline, hung, it is clear in every lean measured. Bubble Burst leans the chest 6, so it hangs the bell too. Rigid, the bell sat 4.7 cm into the belly; hung, it sits 1.7 cm in, which is the ring resting on the chest as it does at rest.

## Self-review (guardian_lessons section 13)

- (a) Bell against the head: the gate's skull check is empty on every page. Offline, the bell stays at least 0.33 m from the head in every lean, the gait included. In Bubble Burst and both fwd 90 the hands are at least 0.44 m from the bell and the forearms at least 0.35 m (`py/pk/bb.py`). Where a hand overlaps the bell at the game camera, it is only in the picture, not in space.
- (b) Holes and dark wedges: the tube holes behind the pale triangle are closed (b4, checked b3 against b4). The dark wedges on the right sleeve at fwd 110 and up 110 bent went in b3 (`garment_no_roll`). Left over, close-up only: two small grey slivers inside the right tube mouth at fwd 120, a small dark notch in the right surplice hem at out 110, and grey shards inside the open mouth (the raw head's inner mouth).
- (c) Springs: `spring_dead` is empty. All 10 spring sheets differ from rest: necklace b_1 swings the whole bell, b_2 the clapper, and every robe panel moves.
- (d) Shading: hard pale and dark blocks show on his flank under a raised arm, in the side views from out 90 and up 140, and in Mud Wave and Choir Call (small at the game camera). They are an artefact of Blender's gate render, not something the game draws (open fault 1). Two other items are the raw texture or body, there at rest: a pale quad on the back of the left hand, and a grey oval on the top of the right sleeve.
- (e) The bell reads as an aged bronze bell at the game camera on every page.

## Mesh audit

- Alignment against the raw body: 1.04 mm. Triangles: 33,219 raw, 63,768 rigged (robe cut finer, joint rings, inner sleeves, fills).
- Raw surface not found in the rig: 463.6 cm² (b2/b3 513 cm²).
  - Right forearm 97.6 cm² and right upper arm 14.9 cm², left 0. This is the top of the right cassock tube that `inner_sleeve` carries up inside the surplice sleeve, hidden there by design. The fills took the elbow hole's rim off the list.
  - Small clusters inside the bell (65.5 cm²), inside the mouth (47.8 cm²) and behind the ruff (20-46 cm²): loose bits the debris pass removes. None shows in the sheets.
- Arm coverage at raise 140, three rings each:
  - Left arm: 100% everywhere.
  - Right forearm at t 0.3: 92% (100% on the body side), the same in b2, b3 and b4. The green-background close-ups show nothing see-through there; the rays leave between the tube top and the open surplice sleeve.
- The audit pictures and audit.json are in `audit/`.

## Independent reviewer

One Opus reviewer had the b3 sheets and the checklist only, not my findings. b4 changes only the hole fills and three gate poses (head over the ruff, Bubble Burst bell, Drag Under/hymn as in b3). I checked every flag myself at full size:

- F1, pale triangle inside the dark sleeve at fwd 120-140, out 110-120 and up 110 bent; the reviewer called it critical, in the game row. **Real. Fixed in b4.** It was the hole in each cassock tube at the back of the elbow, with the surplice showing through (`evidence/F1_*`).
- F2, flat pale or dark patches with hard, stepped edges on his flank under a raised arm (Mud Wave, Choir Call, both overhead, out 90-140 side, fwd 140 game); the reviewer called it critical. **Not in the game. A Blender render artefact, left as open fault 1 with the evidence.** The same blocks show in a plain-colour run of the gate (`evidence/F2_plain_*`), so they are not texture. Rendered with the rig's own normals skinned, as Godot does, the flank is smooth. Rendered the way Blender treats the imported mesh, the blocks come back exactly; see `evidence/F2_normals_*.jpg`, column A against B. The imported mesh is split along its UV seams, and each copy's custom normal follows only its own side's faces, so a few small UV islands on the flank shade flat once the cloth stretches. I did not change the gate render to hide them. Gate B must look at the flank in Godot at the game camera.
- F3, grey slivers and an oval on the top of the right sleeve at out 90/110 game; borderline. **Raw body, minor.** The oval is in the Godot-like render too and at rest (painted fold); the black sliver is a fold of the torn hem, close-up only.
- F4, belly "ledge" at spine bend fwd 25 and hip fwd 25; borderline. **Minor.** Spine fwd 25 is outside clip rule 4 (spine plus chest at most 10). At hip fwd 25 the walk contact frames read clean at the game camera (`97_zz_gait`, g rows).
- F5, sleeve underside webbing into the chest side at 140; borderline. **Accepted.** That is the surplice's side panel at the cap; the arm still leaves from the side, with no dome and no chest pull.
- F6, elbow 130 side view: the tube creases into a hard corner; borderline. **Open fault, minor.** At the game camera it reads as a bent sleeve.
- F7, hand over the bell in Bubble Burst and both fwd 90 at the game camera. **Not a fault:** hands at least 0.44 m from the bell. While checking it I found the bell sinking 4.7 cm into the belly in Bubble Burst (a chest lean of 6 with the bell rigid). That pose now hangs the bell, like the others.
- Minor, close-up only, accepted: saddle pinch or bulge at the back of the shoulder at out 90/110 and fwd 110; jagged sleeve-end flaps at roll -80; a pale rim inside the cuff at elbow 140 (past cap); the pale quad on the back of the left hand (raw texture); finger-web slivers; mouth shards; the ruff standing off as a hoop behind the head at nod 25, where the chin sinks into the ruff without a tear; robe panels lifting to show the under-hem at spring side 25.
- Gait: the trailing toes dip about 8 cm below the rest floor in the side views. The gate keeps the pelvis height, so walk clips must lower the hips (clip rule 7).
- Past-cap labels: across 30 (arm_across is 0, forbidden) and elbow 140 (cap 130) are past his caps, though the gate does not print "past cap" on them.

Reviewer verdicts: shoulders and armpits fail (F1, F2); elbows pass, borderline; hands pass; head, jaw and ruff pass; trunk borderline; bell and springs pass; robe, legs and gait pass; his own poses fail (F2). After my checks: F1 is fixed, and F2 is the Blender artefact explained above. Nothing else reads at the game camera.

## Clip rules (from these sheets)

1. Locomotion: the wading walk only, hip forward at most 25, knee at most 30 (the gait page). No run.
2. Shoulder raise at most 140, shoulder back at most 30, elbow at most 130, forearm roll at most 80, wrist at most 35, head turn at most 30, jaw open at most 12.
3. Arm across the chest is forbidden (cap 0); arm in at most 30.
4. Forward leans come from the hips (hips tilt up to 20, legs planted, so the thighs sit at hip forward at most 25). Spine plus chest forward at most 10 combined. In any forward lean, key `spring_necklace_b_1` back by the whole lean so the bell hangs plumb; rigid with the chest it sinks into the belly (3.9 cm already at spine 4 plus chest 4).
5. Robe spring panels are never keyed one by one; the springs move them.
6. Fingers: the fist and single-finger curls are clean; the left pinky curled alone opens a small dark crease at its root (hidden in the fist), so the pinky curls with the ring finger.
7. Walk clips lower the hips with the stride so the feet stay on the floor: the gate's gait poses keep the pelvis height and the trailing toes dip about 8 cm. Gate B measures foot plant.
8. Across 30 and elbow 140 (on the upper and lower arm sheets) are past his caps and never keyed.

## Open faults

1. Flank blocks under a raised arm (F2). They show in the gate's Blender render only; the game's skinned normals draw the flank smooth. **Gate B must confirm this in Godot at the game camera.** If it does show there, smooth the normals across those UV islands in the build.
2. The fan that closes the hem-front hole (0.07, -0.33, 0.40) has its rim across the robe's left/right leg split. Its edges stretch x7.3 at walk contact and wading, and that is now the worst number on every leg page. Zoomed b3 against b4, the dark cassock there looks the same, and nothing shows at the game camera. Next round: leave holes whose rim straddles the leg split open, or split their fan.
3. Belly fold at hip fwd 25 (and spine fwd 25, outside the clip rules): close-up only.
4. Elbow 130, side view: the tube creases into a hard corner.
5. Raw body or texture, there at rest: the pale quad on the back of the left hand, the grey oval on the top of the right sleeve, grey shards inside the open mouth.
6. Left pinky curled alone: a small dark crease at its root (hidden in the fist). Clip rule 6.
7. Small grey slivers inside the right tube mouth at fwd 120; a small dark notch at the right surplice hem at out 110. Close-up only.
8. In the game the bell is a HeroSprings "necklace" chain (stiff, gravity 0.15). Rigid with the chest it sinks into the belly in any lean, so the clips key `spring_necklace_b_1` back (clip rule 4). Gate B must check in Godot that the spring keeps the keyed hang.
9. Mesh audit: the right forearm ring at t 0.3 is 92% covered at raise 140 (nothing see-through in the close-ups).

## What I looked at myself (full size)

- Full-size crops (`py/crop.py`), b2 against b3 against b4 where something changed:
  - Both upper-arm sheets, all rows (shoulders front, side and game at fwd 60-140, out 90-160, up 140, up 110 bent, back 30, twist).
  - 92_shoulderz l/r (fwd 120, fwd 140, out 120).
  - Lower arms (elbow 90, roll +-80) and hands.
  - Fingers (fist, single curls).
  - The jaw page, the necklace and robe spring sheets, the head and chest sheets, clavicles, hips and spine.
  - Caps arm and caps leg (hip fwd 25 front, elbow 130 side and game).
  - The gait page (walk contact frames at the game camera).
  - 98_zz_cantor (Drag Under and hymn side and game with the bell; Bubble Burst side and game).
  - 99_zz_combined.
  - The audit close-ups (elbow side, upper arm inside, forearm inside).
- Offline checks (`E:/doh_work/c5/c5cantor/py/pk/`):
  - `geon.py`: normals as Godot does against Blender's split seams.
  - `unlit.py`: albedo only.
  - `f1.py`, `f1b.py`: the face under a pixel and the depth order.
  - `holes.py`, `rawholes.py`: open loops, rigged and raw.
  - `bell3.py`, `bb.py`: bell against belly, head and hands.
  - `despike_t.py`, `hem_bell.py`, `roll.py`: weight checks.
- The reviewer's crops: `E:/doh_work/c5/c5cantor/x/rev/`.

## Every deforming bone (79), its sheet and the gate's worst edge stretch over its poses

| bone | sheet | worst stretch | edges past 2.2 | past cap |
|---|---|---|---|---|
| hips | 00_hips.jpg | 1.00 | 0 | - |
| spine | 01_spine.jpg | 2.58 | 44 | - |
| chest | 02_chest.jpg | 3.30 | 45 | - |
| head | 03_head.jpg | 3.25 | 54 | head_turn 45>30 |
| jaw | 96_jaw.jpg | 3.19 | 214 | - |
| shoulder.l | 05_shoulder_l.jpg | 1.50 | 0 | - |
| deltoid.l | driven: on 06_upperarm_l.jpg | - | - | - |
| pit.l | driven: on 06_upperarm_l.jpg | - | - | - |
| upperarm.l | 06_upperarm_l.jpg | 4.27 | 513 | - |
| elbow_h.l | driven: on 07_lowerarm_l.jpg | - | - | - |
| lowerarm.l | 07_lowerarm_l.jpg | 2.97 | 34 | - |
| forearm_tw.l | driven: on 07_lowerarm_l.jpg | - | - | - |
| wrist.l | 90_wrist_l.jpg | 2.97 | 71 | - |
| hand.l | 08_hand_l.jpg | 2.97 | 37 | - |
| index_1.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| index_2.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| index_3.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| middle_1.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| middle_2.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| middle_3.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| pinky_1.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| pinky_2.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| pinky_3.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| ring_1.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| ring_2.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| ring_3.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| thumb_1.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| thumb_2.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| thumb_3.l | 09_fingers_l.jpg (fingers page) | 2.41 | 21 | - |
| upperarm_tw.l | driven: on 06_upperarm_l.jpg | - | - | - |
| shoulder.r | 10_shoulder_r.jpg | 1.45 | 0 | - |
| deltoid.r | driven: on 11_upperarm_r.jpg | - | - | - |
| pit.r | driven: on 11_upperarm_r.jpg | - | - | - |
| upperarm.r | 11_upperarm_r.jpg | 4.40 | 680 | - |
| elbow_h.r | driven: on 12_lowerarm_r.jpg | - | - | - |
| lowerarm.r | 12_lowerarm_r.jpg | 3.15 | 43 | - |
| forearm_tw.r | driven: on 12_lowerarm_r.jpg | - | - | - |
| wrist.r | 91_wrist_r.jpg | 3.15 | 83 | - |
| hand.r | 13_hand_r.jpg | 2.96 | 40 | - |
| index_1.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| index_2.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| index_3.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| middle_1.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| middle_2.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| middle_3.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| pinky_1.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| pinky_2.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| pinky_3.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| ring_1.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| ring_2.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| ring_3.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| thumb_1.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| thumb_2.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| thumb_3.r | 14_fingers_r.jpg (fingers page) | 3.36 | 24 | - |
| upperarm_tw.r | driven: on 11_upperarm_r.jpg | - | - | - |
| spring_necklace_b_1 | 15_spring_necklace_b_1.jpg | 1.00 | 0 | - |
| spring_necklace_b_2 | 16_spring_necklace_b_2.jpg | 1.00 | 0 | - |
| spring_robe_bl_1 | - | - | - | - |
| spring_robe_bl_2 | 17_spring_robe_bl_2.jpg | 1.48 | 0 | - |
| spring_robe_bl_3 | 18_spring_robe_bl_3.jpg | 1.36 | 0 | - |
| spring_robe_br_1 | - | - | - | - |
| spring_robe_br_2 | 19_spring_robe_br_2.jpg | 1.51 | 0 | - |
| spring_robe_br_3 | 20_spring_robe_br_3.jpg | 1.30 | 0 | - |
| spring_robe_fl_1 | - | - | - | - |
| spring_robe_fl_2 | 21_spring_robe_fl_2.jpg | 1.73 | 0 | - |
| spring_robe_fl_3 | 22_spring_robe_fl_3.jpg | 1.41 | 0 | - |
| spring_robe_fr_1 | - | - | - | - |
| spring_robe_fr_2 | 23_spring_robe_fr_2.jpg | 1.75 | 0 | - |
| spring_robe_fr_3 | 24_spring_robe_fr_3.jpg | 1.42 | 0 | - |
| upperleg.l | 25_upperleg_l.jpg | 7.42 | 311 | hip_back.l 25>15, hip_forward.l 30>25, hip_forward.l 45>25, hip_out.l 25>20 |
| knee_h.l | driven: on 26_lowerleg_l.jpg | - | - | - |
| lowerleg.l | 26_lowerleg_l.jpg | 3.51 | 90 | hip_forward.l 30>25, knee.l 55>30, knee.l 95>30 |
| foot.l | 27_foot_l.jpg | 2.06 | 0 | - |
| toes.l | 28_toes_l.jpg | 1.42 | 0 | - |
| upperleg.r | 29_upperleg_r.jpg | 5.92 | 272 | hip_back.r 25>15, hip_forward.r 30>25, hip_forward.r 45>25, hip_out.r 25>20 |
| knee_h.r | driven: on 30_lowerleg_r.jpg | - | - | - |
| lowerleg.r | 30_lowerleg_r.jpg | 4.05 | 89 | hip_forward.r 30>25, knee.r 55>30, knee.r 95>30 |
| foot.r | 31_foot_r.jpg | 2.28 | 3 | - |
| toes.r | 32_toes_r.jpg | 1.31 | 0 | - |

## Joint caps written in the glb (armature extras "joint_caps", degrees)

| joint | cap |
|---|---|
| arm_across | 0.0 |
| arm_in | 30.0 |
| elbow | 130.0 |
| forearm_roll | 80.0 |
| head_turn | 30.0 |
| hip_back | 15.0 |
| hip_forward | 25.0 |
| hip_out | 20.0 |
| jaw_open | 12.0 |
| knee | 30.0 |
| shoulder_back | 30.0 |
| shoulder_raise | 140.0 |
| wrist | 35.0 |

## Sheets

- 00_hips.jpg
- 01_spine.jpg
- 02_chest.jpg
- 03_head.jpg
- 05_shoulder_l.jpg
- 06_upperarm_l.jpg
- 07_lowerarm_l.jpg
- 08_hand_l.jpg
- 09_fingers_l.jpg
- 10_shoulder_r.jpg
- 11_upperarm_r.jpg
- 12_lowerarm_r.jpg
- 13_hand_r.jpg
- 14_fingers_r.jpg
- 15_spring_necklace_b_1.jpg
- 16_spring_necklace_b_2.jpg
- 17_spring_robe_bl_2.jpg
- 18_spring_robe_bl_3.jpg
- 19_spring_robe_br_2.jpg
- 20_spring_robe_br_3.jpg
- 21_spring_robe_fl_2.jpg
- 22_spring_robe_fl_3.jpg
- 23_spring_robe_fr_2.jpg
- 24_spring_robe_fr_3.jpg
- 25_upperleg_l.jpg
- 26_lowerleg_l.jpg
- 27_foot_l.jpg
- 28_toes_l.jpg
- 29_upperleg_r.jpg
- 30_lowerleg_r.jpg
- 31_foot_r.jpg
- 32_toes_r.jpg
- 90_wrist_l.jpg
- 91_wrist_r.jpg
- 92_shoulderz_l.jpg
- 92_shoulderz_r.jpg
- 93_necklace.jpg
- 94_robe_l.jpg
- 94_robe_r.jpg
- 95_capsarm_l.jpg
- 96_capsleg_l.jpg
- 96_jaw.jpg
- 97_capsarm_r.jpg
- 97_zz_gait.jpg
- 98_capsleg_r.jpg
- 98_zz_cantor.jpg
- 99_zz_combined.jpg

## Evidence and audit folders

- `evidence/F1_*`: the pale triangle in the sleeve (the tube hole), b3 against b4 at full size; the offline render with the tube in blue; the audit elbow close-up b3 against b4.
- `evidence/F2_*`: the flank blocks.
  - The b3 gate tiles textured against plain colour.
  - The normals renders: A is the rig's own normals skinned (what Godot draws), B is Blender's split-seam custom normals, C marks the UV seams in red.
- `evidence/hemfill_b3_b4_zoom2x.jpg`: open fault 2, the hem-front fan, zoomed 2x, b3 against b4.
- `evidence/gait_walk_contact_game.jpg`: the walk contact frames at the game camera.
- `evidence/bubble_burst_side_game_and_audit_elbow_b4.jpg`: Bubble Burst with the bell hung; the audit elbow close-up after the fill.
- `audit/`: the mesh audit's close-ups at the test pose (raise 140, elbow 106) and its stand-in clip frame. `_g` is on green, so a see-through hole shows green. Also `audit.json`.

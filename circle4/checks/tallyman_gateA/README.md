# Tallyman (C4 4-1 Guardian) - Gate A, Tripo body

Rig: `assets/characters/guardians/tallyman/tallyman_tripo.glb` (branch tripo-rigs-tallyman). The build is b7, made by `tools/character_fit/rig_a.py`, gid `tallyman`.
No game clips are keyed. That waits for the owner's Gate A approval.

## Sheets (gate g8 on b7: gate_a.py BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 ROBE_PAGE=1 CLEAR_DENSE=1)
- There is one sheet per deforming bone through its range, numbered 00-33:
  - hips, spine, chest, head;
  - shoulder.l/r (clavicle), upperarm, lowerarm, hand, fingers;
  - upperleg, lowerleg, foot, toes;
  - each coat-tail panel hinge kilt_* and its second hinge kilt_*_lo: kilt_l, kilt_lb, kilt_r, kilt_rb, kilt_b, kilt_bl.
- 90_wrist_l/r: the wrist page.
- 92_shoulderz_l/r: the shoulder page.
- 94_robe_l/r: coat over the legs.
- 95-98_caps*: the caps pages.
- 97_zz_gait: walk and run.
- 99_zz_combined.
- 94_zz_weapon_w7.jpg: weapon page, WEAPON_UP=15 WEAPON_EL=25.
- 94_zz_weapon_w7s.jpg: weapon page, WEAPON_UP=10 WEAPON_EL=85. This is the staff carried upright, as in the concept.
- report.json: stretch numbers for every pose.
- Mesh audit (audit.py, §21):
  - audit_seethrough_b7.jpg: z8 views plus armpit and elbow close-ups on green. No see-through.
  - audit_missing_faces_b5.jpg: raw faces missing from the rig, in yellow. That was before the b6/b7 coat fix. The coat side strips are now back.

## Caps (JOINTS["tallyman"]["caps"])
| Joint | Cap |
|---|---|
| shoulder raise | 140 |
| shoulder back | 30 |
| arm in | 30 |
| arm across | 0 |
| elbow | 130 |
| forearm roll | 80 |
| wrist | 35 |
| hip forward | 45 |
| hip back | 25 |
| hip out | 30 |
| knee | 90 |
| head turn | 30 |

- Coat-tail panels: kilt cap 45. The sheets prove swing out 30 and 50, in 10, and sideways ±15.
- Clip rule: hip forward stays at 45 or less. The coat flares wide on the squat (past cap).

## Weapons
- Abacus staff: `fourth/tallyman_abacus.glb` in handslot.r. Grip solved by fit_grip: pos [0.0172, -0.0002, 0.0088], rot 0, scale 1. All four fingers wrap the pole.
- Quill: `fourth/tallyman_quill.glb` in handslot.l. Grip pos [0.0186, 0, -0.0261], rot 0, scale 1. It is a closed fist on the shaft.
- The weapon GLBs come in through circle-four. They are not committed on this branch.

## Rig notes
- The Tripo coat is one island with the trunk and legs. It is cut into 6 panels, each with 2 hinges (kilt_* belt hinge and kilt_*_lo):
  - body_island, coat_green and side_abs split it;
  - side_strips blend 25°.
- Coat side seams are kept closed by open_tears (tears_keep_cloth). In b5 they were opened, which left black slits through the coat side at rest.
- Hands: CC0 bare hands with wrist_join. The raw hand's finger-end strays are cut, along with the wrist (late_rigid).
- Remeshed regions: sleeve, shoulder, knee and coat (remesh_last).
- Small pieces ride whole (rigid_bits + late_rigid). Floor sole and heel strips ride the feet (floor_to_feet).
- Helpers: clavicle, deltoid, pit, elbow_h, upperarm/forearm/thigh twist, knee_h. There are finger bones and handslot sockets.

## Self-review (§13)
See the bottom of this file.

### What I found and fixed before the review
- **b2-b3: the shoulder-seam studs (48-vertex islands) tore at the upper arm.**
  - Fixed with rigid_bits and late_rigid: the studs now ride whole.
  - Upper-arm x19-37 still shows in report.json. It comes from 5 mm UV-chart edges at the back armpit seam. No pieces leave the surface ($W/fly.py check). The arm reads clean at fwd 60/110, up 140 and across 30 in every view.
- **b4: raw finger-end strays floated 5-8 cm off the new hands.** Fixed by cutting them.
- **b4: floor sole and heel strips sat on the hips and stayed planted in the gait.** Fixed: they now ride the feet.
- **b5: black slits through the coat SIDE at rest, on both sides at thigh height.** Cause: open_tears had opened the front/side-back panel seam. Fixed in b7 with tears_keep_cloth and a 25° side blend.

### Independent reviewer (one subagent, checklist + sheets only) and what I did
1. **The staff hand hung open on the pole in the arm, wrist and gait sheets.**
   - Real, but a gate-tool gap: gate_a's GRIPS had no Tallyman entry, so the fingers were at rest.
   - Added the entry: right fist and left fist. In g8 the hand wraps the pole in every sheet.
   - Checked in g8 at up 110 bent, roll +80, run and wrist roll.
2. **The pole lies against the shoulder and face at elbow 130-140 (arm hanging).**
   - Real. Measured with CLEAR_DENSE (shaft sampled every 1 cm):
     - 6.5 cm at elbow 140;
     - 7.8 cm at elbow 130;
     - every other pose within caps is 8 cm or more.
   - This comes from bending the elbow while holding a 2.4 m staff. It is not a mesh fault.
   - **Clip rule:** with the staff, elbow flex stays at 120 or less, unless the wrist turns the staff away from his head.
3. **The axe-skull number missed the shaft.** Real. g8 uses CLEAR_DENSE=1.
4. **Cosmetic, left as is:**
   - kilt *_lo twist 15 is subtle;
   - the swung front panel's inner face is slightly faceted at swing out 50 (close-up only);
   - the left "fist (empty)" half-curls;
   - with the upright staff carry, the abacus frame can hide his face from the game camera. That is a staging note for the clips.
5. **Shoulder/armpit max-edge labels are high (x25-37).** Same cause as in the first section: tiny back-armpit seam edges, no visible stretch.

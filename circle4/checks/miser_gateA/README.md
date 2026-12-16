# The Miser (C4 Avarice Twins, minibosses.avarice_twins) - Gate A, Tripo body

Rig: `assets/characters/guardians/miser/miser_tripo.glb` (branch tripo-rigs-miser). The build is b7, made by `tools/character_fit/rig_a.py`, gid `miser`. It starts from the Tallyman's proven build: the same joint layout, helpers, caps and coat-panel system.
No game clips are keyed. That waits for the owner's Gate A approval.

## Sheets (gate g7 on b7: gate_a.py BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 ROBE_PAGE=1 CLEAR_DENSE=1)
- There is one sheet per deforming bone through its range, numbered 00-33:
  - hips, spine, chest, head;
  - shoulder.l/r (clavicle), upperarm, lowerarm, hand, fingers;
  - upperleg, lowerleg, foot, toes;
  - each coat-panel hinge kilt_* and its second hinge kilt_*_lo: kilt_l, kilt_lb, kilt_r, kilt_rb, kilt_b, kilt_bl.
- 90/91_wrist_l/r: the wrist page.
- 92_shoulderz_l/r: the shoulder page.
- 94_robe_l/r: coat over the legs.
- 95-98_caps*: the caps pages.
- 97_zz_gait: walk and run.
- 99_zz_combined.
- 94_zz_weapon_w7.jpg: weapon page (WEAPON_SIDE=lr WEAPON_UP=25 WEAPON_EL=70). The hook is up and ready in his right hand. The box is carried in front in his left. This is the idle, walk and run stance.
- report.json: stretch numbers for every pose.
- Mesh audit (handoff/tools/mesh_audit/audit.py, §21, stand-in raise clip):
  - audit_seethrough_b6.jpg (b6; b7 changed only the floor-strip weights): z8 views plus armpit, elbow and forearm close-ups on green. There are only specks, and no see-through.
  - audit_missing_faces_b6.jpg: raw faces missing from the rig, in yellow. They are the old hands and the lower edge of each coat cuff (the cuff ring cut with the old hand).

## Caps (JOINTS["miser"]["caps"], the Tallyman's)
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

- Coat panels: kilt cap 45. The sheets show swing out 30 and 50, in 10, and sideways ±15.
- The elbow and wrist rules from guardian_lessons apply: with flex over 110°, forearm roll stays within ±60°. The wrist gate is flex 40°, radial/ulnar 25° and hand roll 30°.

## Weapons
- Hook: `fourth/twins_hook.glb` in handslot.r. Grip solved by fit_grip: pos [0.0067, -0.0002, 0.0046], rot 0, scale 1. Fist on the haft.
- Box: `fourth/twins_box.glb` in handslot.l. Grip pos [0, 0.0004, -0.0045], rot 0, scale 1. Fist on the handle. The handle is short, so the pinky curls about 3 cm off it.
- The entry is `data/mob_models.json` "avarice_twins" -> "tripo". The key "miser" belongs to the ordinary mob. gate_a and fit_grip map the gid miser to avarice_twins.
- Game scale 0.953. This gives about 1.7 m at mobs scale 1.45, by the Tallyman's ratio (2.0 m = 1.016 x 1.6).
- Weapon GLBs are not committed on this branch. They already come in through circle-four.

## Clip rules (from the clearance numbers, CLEAR_DENSE)
1. **Hook arm:** elbow flex stays at 90 or less while the hook hangs. At elbow 130-140 with the arm down, the haft reaches the skull (0.1-0.3 cm). At elbow 90 it is clear by 14 cm or more. The ready stance (up 25, elbow 70) clears by 19 cm or more.
2. **Box arm:** elbow flex stays at 120 or less. At 140 the box is 0.6 cm from the chest and 11.6 cm from the skull. Forearm roll ±80 lays the box against his belly (0.2-0.5 cm), so keep roll within ±40 while he holds it. At up 110 bent, the box comes within 6.6 cm of his head.
3. **Run:** the gait page swings both arms freely. With the hook swung forward (run, left leg forward) it passes 2.4 cm from the skull. In clips the hook arm uses the ready stance (weapon page), never a free swing.
4. Both arms up and in together is never keyed, as for the Tallyman.

## Rig notes
- **Coat.** The Tripo coat (and sleeves) is one island. Under it are the tunic, the trouser seat and the legs, as separate islands.
  - The coat and tunic below the belt are cut into 6 panels, each with 2 hinges (kilt_* belt hinge at z 1.40 and kilt_*_lo), using panels mode, coat_island, side_strips and side_abs.
  - The trouser seat at the crotch is kept on the body (KILT exclude box; panels mode honours it now). In b5 all six panels met at the crotch and drew pale shards between his legs in the run (x34 there; x5 now).
- **Hands.** These are CC0 bare hands with wrist_join, sized to the hand frame.
  - The Tripo hand wore a fingerless knit glove. The new hand's skin is sampled from his own bare fingers (hand_skin_at_hand), so it is dark and mottled, not pink.
  - The old hand and glove go whole (hand_cut_all, only pieces up to 3000 vertices). This means the coat's cuff is never notched.
- **Sleeves.**
  - Coat sleeve vertices lying on the forearm's line but held by the trunk now ride the arm (arm_bits).
  - So do sleeve vertices with a part share of the trunk; that share is dropped.
  - These had drawn 60 cm spikes out of the cuff in the stand-in raise clip (b3 audit).
- **Soles.** The floor strips under the feet take their nearest neighbour's weights (floor_from_near), so the sole under the toes rides the toes. In g6 it stayed on the foot, and the toes split open at bend up 35 (x26); now x1.8.
- **Small pieces.** Padlocks, keys and chain links ride whole (rigid_bits + late_rigid). Small pieces on the shins (leg_bits) and arms (arm_bits) take the limb's weights.
- **Remeshed regions:** sleeve, shoulder, knee and coat (remesh_last), as for the Tallyman.
- **Helpers:** clavicle, deltoid, pit, elbow_h, upperarm/forearm/thigh twist, knee_h. There are finger bones and handslot sockets.

## Self-review (§13)
- **a. Shoulders.** Shoulder pages and upperarm sheets: no chest tenting or pec pull at fwd/out 90-140, back 30 or across 30, in any view. Worst numbers: up 140 x7 (left), fwd 110 x13 (right, tiny edges at the front armpit seam). The Tallyman's were x24/x37. Nothing visible at the game camera.
- **b. Elbows and wrists.** The elbow keeps its volume at 90 and 140. Roll ±80 is clean. The wrist reads clean at flex/extend 35 and side ±30.
  - The wrist's worst number is x12.7 at the left cuff, side +30. That is the cuff ring against the new wrist band.
  - The front of each cuff shows a dark opening in close-up, because the cuff's lower ring was cut with the old hand.
- **c. Legs and coat.** Knees hold at 90 and 100. Hips are clean at fwd 45, back 25, out 30. The coat panels follow the legs in walk and run with no shards; worst gait number is x5.2.
- **d. Debris.** No floating pieces in any sheet. Pale floor scraps seen in g1 are gone. The mesh audit shows no see-through.
- **e. Weapons.** The hook is up and ready, the box carried in front, the face visible from the game camera. See the clip rules for clearances.

### Faults that remain (good, not perfect; judged by the game camera)
- **Coat panels at swing out 50 (past the 45 cap):** the inside of the coat and tunic shows dark between the legs from the front. At 30 a smaller dark wedge shows. In the gait it is hidden.
- **Hands:** the knit fingerless glove of the concept is gone. They are bare CC0 hands in his finger colour. At the game camera they read as dark hands.
- **Cuff:** the lower edge of each coat cuff was cut with the old hand (audit, yellow). In close-up the cuff front is open; from the game camera it is not seen.
- **Head turn:** at 45 (past the 30 cap) the scarf stretches x8.6.

### Independent reviewer (one subagent, checklist and sheets only; g6 on b6) and what I did
1. **Toes split into two layers at bend up 35; the sole stayed on the floor (29/33 toes).** Real. The floor strips under the toes rode the foot. Fixed in b7 (floor_from_near): toes now x1.8 instead of x26/x17, and they lift whole.
2. **Hook against the skull at elbow 130-140 hanging (23_lowerarm_r, 97_capsarm_r, 99 combined).** Real, measured 0.1-0.3 cm. This comes from the haft's length, not the mesh. Clip rule 1: hook arm elbow ≤ 90 while the hook hangs.
3. **Hook passes the face in the run (97 gait, run left leg fwd, 2.4 cm).** Real. The gait page swings the arm freely. Clip rule 3: in clips the hook arm keeps the ready stance (weapon page, clear by 19 cm or more).
4. **Box against the coat front at elbow 130-140 and roll ±80. Box over the face at up 110-140 or across 30.** Real, measured. Clip rule 2. Arm across is capped at 0.
5. **Box through the head in "both up and in" (99 combined).** That pose is never keyed (clip rule 4).
6. **The hook hides behind the body in the front game view of the ready stance (94 weapon page, g_front).** True for g_front. It reads from 3/4 and side. This is staging, for gate B: in clips, turn the hook out to his right for the front camera.
7. **Right cuff flares into a hoop with a hollow at roll ±80 (91 wrist_r, side view).** Real, close-up only. The torn cuff cloth stands off the thinner CC0 wrist. The rule (roll ±60 with flex over 110) limits it in clips. Not fixed.
8. **The replacement hand is thinner than the sleeve opening, leaving a dark ring inside the cuff (audit diff).** Real, close-up only. It comes with the bare-hand swap. Not fixed.
9. **Fingers lie straight over the haft; the fist barely closes (25 fingers_r, side view).** Not borne out. In the front close-up (91 wrist_r roll +80) the four fingers and thumb wrap the haft. The side view only shows the backs of the fingers along it.
10. **Magenta specks at the armpit and collar in the see-through audit.** Real but tiny (2-32 px at 360 px tiles). No hole shows in the gate sheets. The blank top-right tile is an unused slot of the audit sheet layout.
11. **Left hand sinks into the box side at extend 35 / side ±30 (19 hand_l).** Close-up only: the fist is on the box handle, and the box turns with the wrist. Keep wrist bends small while he holds the box.
12. **Dark band at the top of the right thigh when kilt_r swings out 30/50. Spike at the kilt_bl belt edge at swing out 50 (x14.9).** The dark band is the inside of the coat panel (listed under faults that remain). The spike is at a panel seam at 50, past the 45 cap.
13. **No clearance numbers on the wrist pages.** That is how gate_a lays out those pages. The arm and caps pages carry the numbers.

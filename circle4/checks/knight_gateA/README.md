# Gilt Knight (gilt_knight, Circle 4 Guardian): gate A

Build: b13, made by `tools/character_fit/rig_a.py` on branch `tripo-rigs-knight` (worktree DoH_rigs_knight).
Raw body: `tripo-models/characters/c4_gilt_knight.glb`. Installed rig: `assets/characters/guardians/gilt_knight/gilt_knight_tripo.glb`.
Weapons: `fourth/knight_mace` in the right hand and `fourth/knight_shield` (1.58 m tower shield) on the left, from data/mob_models.json.
No game clips are keyed at gate A.

## Sheets

- `00_hips` to `18_foot_r`: one sheet per deforming bone. The toe bones carry no weight now (the sabatons are rigid), so they have no sheet. Columns are poses; rows are z12, z8 (the game zoom), up_front, up_game, up_side, up_back, lo_front, lo_game, lo_side, lo_back.
- `90/91_wrist_*`: the wrist pages.
- `92_shoulderz_*`: the shoulder pages.
- `93_flank_l/r`: the side-on flank page at rest, fwd 90, fwd 110 and up 140. The top row is a normal render. The bottom row hides back faces (FORCE_CULL), so any see-through shows black.
- `94_robe_*`: the tasset and skirt pages.
- `94_zz_weapon`: the weapon page.
- `95-98_caps*`: the caps pages.
- `97_zz_gait`: the gait page.
- `99_zz_combined`: the combined page.
- `80_weightmap_shoulder`, `81_weightmap_body`: skin coloured by bone share. Red is arm, green clavicle, blue trunk, yellow legs, cyan head, magenta hand.
- `audit/`: the mandatory mesh audit (audit.json plus its crops) and `missed_faces_raw.jpg`. In that image, red marks the large raw faces that the audit counts as lost; yellow marks the small ones.
- `report.json`: every pose's angles, stretch and clearances.

## Joint caps (written into the rig, armature extras `joint_caps`)

| joint | cap |
|---|---|
| shoulder raise | 130 |
| shoulder back | 30 |
| elbow (mace arm, upper arm forward) | 130 |
| elbow (shield arm), `elbow.l` | 90 |
| elbow with the upper arm hanging (under 20 off his side), `elbow_low` | 90 |
| forearm roll | 80 |
| forearm roll, mace arm (`forearm_roll.r`) | 120 |
| wrist | 35 |
| hip forward | 45 |
| hip back | 25 |
| hip out | 30 |
| knee | 90 |
| arm across | 0 |
| arm in | 30 |
| head turn | 30 |

## Clip rules (they depend on the arm, so they are not caps)

1. Past an elbow of 90, the upper arm must be at least 20 forward (`elbow_low`).
   - With the arm hanging at 110-140, the mace haft crossed his crown (0.1 cm) and the shield's rim his helm (0.4 cm). At 90 they clear by 27.7 and 45.6 cm.
   - The mace hand goes to 130 with the upper arm forward and the forearm rolled -120: the mace then clears by 28.9 cm (`97_capsarm_r`).
   - The shield arm stops at 90 (`elbow.l`). At 130 the shield was in his helm even with the arm forward.
2. The shield arm never hangs in a clip, because the shield then lies flat beside his leg. It rides in guard with the elbow at 80-100, as in the weapon page's "sword ready" poses. The gait page's arm swing is only a test: in the run poses the swinging shield crosses his legs.
3. On the shield arm, back is limited to 20 and wrist extension to 25. At 30 and 35 the shield touches his side.
4. No arm across his body: the shield covers his face.
5. The shield arm raises only in the block. At fwd 110 and up 110 bent, the shield hides his head at z8, so no idle or attack key sits there.
6. In the run, the mace arm is carried lower than the gait page's test swing. At "run, left leg fwd 45" the mace head reads as touching the helm at z8, although it is 10.5 cm away.
7. In ready poses, keep the mace head clear of the shield's edge. The weapon page's stock "ready" pose half-hides it at yaw 0 and +-20. The game clips set the real pose.

## Fixes made in this gate
- Pauldrons (reviewer flag 3): each pauldron is now one rigid piece on the deltoid helper, which takes half the arm's swing. Before, its weights graded from collarbone to arm, so the plate sheared and its rim curled into a hook under the raised arm (`pauldrons` `const`).
  - I also tried upper arm 0.65 + collarbone 0.35, which opened a pale gap at the back of the pauldron, and upper arm 0.6 + deltoid 0.4, which dropped the audit coverage to 48%. Neither is used.
- Sabatons (reviewer flag 11): at toes up 35 the toe cap lifted off its sole, so the toe forked. The toe weights now go to the foot (`toes_on_foot`), and the plate sabaton no longer bends.
  - In the foot page's lo_side views, the "second sole" that stays flat is the other foot standing behind it. Every sabaton vertex is on `foot.l`/`foot.r`, and lo_front shows one sabaton pitched whole.
- Elbow caps (reviewer flags 1-2):
  - `elbow_low` 90 with the arm hanging;
  - shield arm 90;
  - mace arm 130 with the arm forward and the forearm rolled, with the mace arm's roll cap raised to 120 (wrist page roll +-120 is clean).
  - Every pose within caps now keeps both props at least 8 cm from the head; only the never-keyed poses are closer.
  - I first tried a plain elbow cap of 110 (b10). It did not help: with the arm hanging the long haft still crossed the crown.

- Rivets: the rivets on the pauldrons are islands of their own and were weighted to the trunk, so they would have hung in the air when the arm rose. They now ride the pauldron under them (`ride_bits` with a new `host_bones` option). Weight map wm7 and `80_weightmap_shoulder` show every rivet red.
- Armhole: with back faces hidden, his flank under a raised arm showed black see-through slits (fwd 110, up 140). A mail gusset bowl now sits inside each armhole, rigid on the chest and textured from his own mail (`armpit_plug` gusset). The `93_flank` pages show no see-through.
  - I also tried opening the crease (`armpit_cut`, b3-b5). It halved the stretch numbers, but side-on the opened crease read as ragged dark shards, which looked worse, so it is not used.
- Hand shards: a 2 cm shard of the raw gauntlet floated 10 cm in front of each hand, cut loose when the hands were replaced. It is now dropped (`drop_late`).
- Shoulder cap: shoulder_raise is capped at 130, not 140 (see Remaining faults).

## Mesh audit (handoff/tools/mesh_audit)

- Alignment: 2.07 mm. Height: 2.452.
- Coverage:
  - In the audit clip (raise 130, the cap): 100%.
  - At the audit's fixed test pose (raise 140, past the cap), the upper arm at t=0.3 is 81% (79% on the right), and 50% on the body side. With the rigid pauldron riding half the swing, at 140 it lifts off the top of the rerebrace. From below you see the dark mail under it, not a hole (audit/test_upper_in).
- The audit's line for arm surface lost more than 2 cm above the wrist reads L 151 cm² and R 229 cm², which is over its 50 cm² FAIL line.
- I measured every one of those faces against the shipped surface. None is a hole: each lies 6-20 mm from the shipped surface, so the surface moved rather than disappeared. Of the arm total, 221 cm² lies 6-12 mm away and 87 cm² lies 12-20 mm away.
  - Most of the area is in five large raw triangles: three slivers 32-36 cm long on the pauldrons and two at the armhole.
  - The causes are subdivision of those big flat triangles and plate smoothing.

## Remaining faults

- Shoulder raise above about 110, and both arms overhead: the mail under the rerebrace stretches into a dark web below the arm (stretch x38-46 at the back of the armhole). It is visible in close-up front and back views. At the game camera (z8) it reads as the armpit's mail. The cap of 130 keeps clips out of the worst of it (140 and above).
- The shield's grip is borrowed from Gideon's mount (rot 0,-60,0), not solved; fit_grip's left-hand fit was poor, so the left fingers are a stock fist. The shield arm must ride in guard (clip rule 2).
- The right thumb sits loose, about 8 cm from the index (fit_grip). Visible only in close-up.
- Right armpit, side-on with back faces hidden: small see-through slivers (50-190 px of a 600 px tile at fwd 90/110/up 140) inside the armhole, under the arm. The game renders his material double-sided, so they show as dark there. Close-up only.
- Left back: one face on the lower back edge of the breastplate faces inward. It vanishes with back faces hidden (a 7-160 px triangle by the belt). It renders double-sided in game. Close-up only.
- At rest, the left hand lies open under the shield. The game clips close it on the shield's grip.
- Elbow-inside close-ups in the audit (test_fore_in, the audit's own elbow test pose) show small jagged shards at the inner elbow. They are close-up only and not see-through.
- At the gauntlet cuffs, the plates on the backs of the replacement hands show small gold slivers. Close-up only.
- Sabaton toes do not bend: the toe plates are rigid, and nothing splits.

## Self-review: the independent reviewer's flags (one subagent, sheets and checklist only), and what I did

1. CRIT: with the left arm hanging at elbow 130-140, the shield was in his helm.
   - Fixed: `elbow.l` 90 and `elbow_low` 90 (clip rule 1). The shield now clears the head by 28 cm or more at every pose within caps.
2. CRIT: with the right arm hanging at elbow 130-140, the mace went through his crown.
   - Fixed: `elbow_low` 90, plus 130 only with the upper arm forward and the forearm rolled -120. Clearance is 28.9 cm.
3. GAME: the pauldron bent like cloth, its rim hooking under a raised arm.
   - Fixed: the pauldron is rigid on the deltoid helper. `80_weightmap_shoulder` is all red, and `93_flank` fwd 90/110/up 140 shows a plate that stays rigid.
4. GAME: a black, stretched cavity in the right armhole at out 90/110.
   - Checked: it is the mail under the rerebrace, and with back faces hidden it does not open. Partly left; see Remaining faults (the mail web over 110).
5. Small back-face see-through:
   - In the right armpit, side-on: kept. The slivers are 50-190 px of a 600 px tile, close-up only, and the material is double-sided in game.
   - The left breastplate's back edge: kept, close-up only.
6. GAME: black mail stretched over the upper-arm plates at twist and out 90.
   - Kept. It is the same mail web as flag 4, which reads as the armpit's mail at z8 (Remaining faults).
7. The shield covers his face at fwd 110, up 110 bent, across 30, and run passing.
   - Clip rules 2, 4 and 5: no across, the shield raises only in the block, and it rides in guard.
8. The mace crowds the helm in "run, left leg fwd" and lies across the face at across 30.
   - Clip rules 4 and 6. Measured clearance in the run is 10.5 cm, which passes 8 cm.
9. At rest and in the walk the shield is carried flat like a tray and the mace sticks straight out.
   - Clip rule 2 (the shield rides in guard). These are gate test poses, not clips.
   - The pale-green speckle on the shield rim is the shield's own texture.
10. In the ready poses the mace head is half hidden behind the shield's edge.
    - Clip rule 7.
11. CU: the sabatons split at the toe on bend up/down.
    - Fixed: the sabaton is rigid on the foot (`toes_on_foot`). The forked look on the foot page was partly the other foot standing behind.
12. CU: shards in the audit's elbow and armpit close-ups.
    - Kept. They are close-up only, with no green (see-through) in any crop (audit/).
13. The left hand lies open on the tasset under the shield.
    - Kept for gate A: the clips close it on the shield's grip (Remaining faults).
14. CU: the shield's back face renders pale grey.
    - Kept. It is the shield asset's own back, seen only from behind.

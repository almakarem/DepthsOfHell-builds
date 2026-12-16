# Waster (C4 4-2 Guardian, game id avarice_waster) - Gate A, Tripo body

Rig: `assets/characters/guardians/waster/waster_tripo.glb` (branch tripo-rigs-waster).
- The build is b31, made by `tools/character_fit/rig_a.py`, gid `waster`.
- The source is `tripo-models/characters/c4_waster.glb`: 38.5k tris, now 59.3k with the CC0 hands and the new armpit surfaces.
- In game he is 1.55 (mobs.json) x 1.05 (tripo scale), about 2.0 m.

No game clips are keyed. That waits for the owner's Gate A approval.

## Sheets (gate g31 on b31: gate_a.py BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1 GAIT_PAGE=1 ROBE_PAGE=1 CLEAR_DENSE=1 WEAPON_PAGE=1 WEAPON_SIDE=l WEAPON_UP=30 WEAPON_EL=130)
- 00-21: one sheet per deforming bone through its range: hips, spine, chest, head, shoulder.l/r (clavicle), upperarm, lowerarm, hand, fingers, upperleg, lowerleg, foot, toes. He has no coat panels.
- 90/91 wrist, 92 shoulder, 94_robe (doublet skirt over the legs), 95-98 caps pages, 97_zz_gait (walk/run), 99_zz_combined.
- 94_zz_weapon: the sack in the slung carry (shoulder up 30, elbow 130), idle/walk/run.
- 94_zz_weapon_rot_trials_a/b: eight held-rot trials (rows: front, game 45, side R, side L). [0, 180, 0] is chosen.
- 93_hands_closeup: grey close-ups of both hands: open, fist, wrist flex 35 and extend 35.
- weightmap_b31: skin coloured by bone share (red upper arm, blue trunk, pink hand, orange forearm, cyan head).
- audit_seethrough_b31 + audit_b31.json: the mesh audit (handoff/tools/mesh_audit/audit.py) with a one-action stand-in clip (raise 130, elbow 98).
- flank_side_before_after.jpg: his left side at rest, fwd 90, fwd 110 and up 140 for b24 (reviewed), b26 (flush wall) and b31 (now).
- flank_game_before_after.jpg: the same poses at the game camera (z8) and the up_game close view, b26 vs b31.
- report.json: stretch numbers per pose.

## Caps (JOINTS["waster"]["caps"], the same as the Tallyman's)
| Joint | Cap |
|---|---|
| shoulder raise | 140 |
| shoulder back | 30 |
| arm in | 30 |
| arm across | 0 (forbidden: across 30 puts the sack on his face) |
| elbow | 130 |
| forearm roll | 80 |
| wrist | 35 |
| hip forward | 45 |
| hip back | 25 |
| hip out | 30 |
| knee | 90 |
| head turn | 30 |

Clip rules:
- Keep the slung carry (left shoulder raise of about 30, elbow about 130).
- Never cross the left arm over the chest.
- Hip forward stays at 45 or less. The breeches crotch goes pale and stretched at the half squat.

## Weapon
- twins_sack (`fourth/twins_sack.glb`) sits in handslot.l, held by its tied neck.
  - mob_models avarice_waster held: pos [0.0155, 0.0024, -0.0071], rot [0, 180, 0], scale 1.
  - The grip was solved by fit_grip (data/grips.json "waster", left fist on the neck, haft r 0.034).
- rot [0, 180, 0] puts the bulb up and behind the shoulder in the carry.
  - It clears the skull by 5.1-7.1 cm in idle and walk, and 12 cm or more in run.
  - With the arm hanging the bulb stands up like a balloon. The clips should keep the carry.
- `gate_a` GRIPS "waster" closes the left fist; the right hand stays open.
- The weapon glb is already tracked on the branch. No .import files are committed.

## Rig notes
- **Arm/trunk split (fused_arm):** the Tripo sleeve and doublet are one hull.
  - In a band (x 0.24-0.52, z 1.38-1.90) each vertex goes wholly to the arm or wholly to the trunk.
  - Faces that straddle the split are cut.
  - A closed tube lines the inside of each upper arm.
  - A wall closes each side of the trunk.
    - It is flush with the rim (wall_inset 0, wall_bulge 0.05). That is the reviewer's flag 1 fix; before it, the wall sat 1.2 cm deep and read as a notch.
    - It carries one lit doublet texel.
  - The pit helper's arm-side weight goes to upperarm.
  - Trunk fins are trimmed: boxes, plus inward/down-facing faces outside x 0.40 below z 1.60.
- **Lower legs (strip_low_bone):** the hips' weight fades out on the lower breeches and garters between z 0.86 and 0.62.
  - In g21 the garters kept hips weight and drew out 29x in every stride.
  - Walk contact went from 422 to 194 faces over x2. The worst is now at the cuff (x6), not the legs.
- **Breeches:** no_leg_tears. In g15, open_tears had opened 363 faces on the back of the breeches as see-through holes.
- **Hands:** CC0 bare hands with wrist_join. Stray finger and ring islands beside the hands are dropped (drop_late).
- **Proxy:** fit_heat has an opt-in heat_fill that caps the proxy's holes before the voxel remesh.
- **Helpers:** clavicle, deltoid, pit, elbow_h, upperarm/forearm/thigh twist, knee_h, finger bones, handslot sockets.

## Self-review (section 13)
- Every sheet was opened, plus the hand close-ups, the weight map and the audit crops.
- **Shoulder chart:** the deltoid cap is on the arm and the pec and belly are on the trunk, with no pec pull. There is no clavicle share on the trapezius: the split is hard by design.
- **Knee and hip volume:** holds at knee 60 and 100, and at hip forward 45 and back 25.
- **Audit coverage:**
  - 140 test pose: upperarm 100% at t 0.3, 0.5 and 0.7 on both sides (R t0.7: 94% all directions, 100% body side); forearm t0.3 81%.
  - Stand-in clip pose: upperarm t0.3 52% (32% body side). This is the cavity seen from inside the raised arm, close-up only; the z8 views show no see-through.

## Coordinator check after b26: the pale patches in the flank (fixed in b31)
- **What the coordinator saw:** large pale jagged patches in the left flank at fwd 90, fwd 110 and up 140, side-on. The largest was about a hand's size.
- **Root cause, proved:**
  - A diagnostic render coloured new single-texel faces green and back faces red. The cavity was the side wall (it reads dark red in the doublet texel), ringed by back faces.
  - Re-rendering the same sheet with FORCE_CULL=1 made every pale patch vanish.
  - So the patches were the INSIDE of the doublet shell: trunk faces at the armhole rim that turn in under the arm. The body's material is double-sided (in the gate and in the game), and Workbench studio light draws those back faces pale.
  - It was not the wall's UVs and not a split between the doublet and the wall.
- **Fix:** fused_arm's inward-facing removal now covers the whole armhole band: z up to 1.95, out from x 0.30, faces leaning in by more than 0.10. Faces looking up (n.z > 0.7, the shoulder top) are kept. That removed 1718 faces; the flush wall sits behind them.
- **Tried and rejected:** starting the wall lower (z 1.30). It pushed a flat flap out behind the sash.
- **Result (g31):**
  - The white patches are gone at all poses.
  - What remains side-on is grey shading in the recessed cavity at fwd 90/110, a shadowed fold rather than a hole.
  - The game views, the shoulder pages and the combined page are clean.
  - Audit coverage is unchanged.

## Independent reviewer (one subagent, checklist + charts + sheets only) and what I did
1. **Notched pale hole in the left flank under the armpit, side-on, whenever the arm is up.** Real.
   - The trunk wall sat behind the rim.
   - Fixed in b26 (flush wall) and b31 (the inward rim faces whose pale back side showed are removed). See flank_side_before_after.jpg.
2. **Grey smear on the right flank, side-on.** Same cause. Improved by the same fix; I see none at this scale in g26.
3. **Ragged strips at the armpit rim, and a pale sliver behind the left shoulder at fwd 90/110 (just visible at z8).** Real, small.
   - Peeling the strip faces (peel_strips, 19 faces) made no visible difference, so it is off.
   - Remaining fault.
4. **Breeches crotch/buttock pale and stretched at the half squat and hip fwd 45 (x12.7).** Real.
   - Barely visible from the game camera.
   - Clip rule: hip forward 45 or less; no squat.
   - Remaining fault.
5. **The sack covers his face in some side and run views (skull clearance 1.6-7 cm).**
   - Nothing clips.
   - This is staging: the carry reads well at g_front and fr45. It is lost at fl45 and side-on.
6. **The sack stands bulb-up when the arm hangs.** Real.
   - One held rot can't serve both the hang and the carry. The clips keep the carry.
7. **The sack touches the belly or thigh (0.2-0.6 cm) at roll 80, elbow 140 and side bends.** Contact only, no pass-through. Minor.
8. **Narrow join where the upper arm meets the deltoid puff at out 90/110.** Minor, no chest dome.
9. **Pale streaks on the breeches at hip fwd 30/45.** Minor, close-up.
10. **Gait stretch numbers.** At the crotch, same as 4.
11. **A ledge across the wrist join at flex 35, and a dark notch at the thumb.** Close-up only, minor.
12. **Past-cap poses (head 45, squat, both up and in).** Information only.

## Remaining faults
- Grey shading in the recessed armpit cavity, side-on, with the arm raised (no pale patches since b31); residual rim strips; a pale sliver behind the left shoulder at fwd 90/110 (z8, small).
- Breeches crotch stretch at the half squat and hip fwd 45.
- The sack hides his face from the fl45 and side views in the carry. With the arm hanging it stands bulb-up.
- The audit clip-pose upperarm t0.3 coverage is 52%.
- The audit reports a 50 cm² removed cluster at the back of the head (raw z 2.21). This is the raw shell cleanup; no hole shows on the head sheets.
- Small notches at rest at the front-top deltoid crease and the back elbow (close-up).
- The wrist join ledge (close-up).
- Not run in Godot at gate A: the import and in-game still wait for gate B, because Godot slots are shared with the Miser.

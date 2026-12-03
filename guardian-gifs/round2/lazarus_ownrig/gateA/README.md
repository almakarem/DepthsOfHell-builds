# Lazarus, gate A (rig rF, branch `tripo-rigs-lazarus`, commits 0ac1a09 + 5c5d2f9)

Every page is rendered by `tools/character_fit/gate_a.py`. Tiles are 700 px. Back faces are culled, as the game draws them. Both props are held, and both hands are closed on them (new: `GRIPS["lazarus"]`). The rows on every bone sheet are front, back, side and game camera. The first column is rest, then one column per pose. Each pose is built from rest.

**Old rig** means the committed Lazarus rig before this work (bb70c33). Rebuilding it with the scripts unchanged gives a byte-identical glb. Its sheets were rendered with the same gate for the before/after pages.

## Which model this is, and the chained look

- `lazarus` (Tripo M1: a skeleton in a leather apron and a torn shirt, a noose rope round his neck, a rope belt) is built by `rig_a.py` (FEAT `lazarus`). This is the rig in this package.
- `lazarus_chained` is a **separate model and a separate mob_models entry**:
  - Tripo M6, "skeleton wearing chains", with its own glb, `assets/characters/guardians/lazarus_chained/lazarus_chained_tripo.glb`.
  - It is still built by the old template fit (`fit_guardians.py` CFG `lazarus_chained`, on the KayKit Skeleton_Warrior rig).
  - It does **not** share this rig, and it has no `rig_a` JOINTS or FEAT entry.
  - Taking it through gate A is a job of its own: reading the joints off x-rays, a FEAT entry, and chains on spring bones with their own chain page.
  - **I did not do it in this pass.**
- Lazarus (M1) has **no chains and no spring bones**. The "chains page" therefore shows what hangs on him: the noose and the belt rope's ends.

## What changed (rig_a.py, FEAT `lazarus`; other Guardians untouched, every new switch defaults off)

1. **Ribs and shoulder blades were on the upper arms (critical).**
   - **What it was:** the old rule gave every bone vertex to the nearest bone line. The arm's line runs nearer the side ribs (x 0.2) than the spine does, so the side ribs, the upper rib ends and the shoulder blades were weighted to the upper arms. They flew out with every raise. The weight map shows them green: page `before_after_6`.
   - **Fix (`rigid_trunk`):** only pieces within an arm's reach can belong to the arm. A loose piece (a rib) is judged by its centre. The hand's reach is wider, because his thumb is a piece of its own.
2. **Trunk as a column.**
   - **What it was:** the ribcage and neck were split hard at the chest and head joints. The sternum tore at chest bend 25 (x18 stretch), and the neck tore at head turn 45 (x18).
   - **Fix:** hips, spine, chest and head now blend over a band at each joint, and each rib piece moves whole with its centre's blend. Only the collarbones' outer ends ride the collarbones (`trunk_column`). Worst stretch now: sternum x4.1 at bend 25, neck x2.3.
3. **Black holes behind both knees, at rest.**
   - **What it was:** the robe's mask reached past the apron hem into the shadowed backs of the knees, so the knee kept a hips/thigh blend. `open_tears` then cut it open at the knee cap.
   - **Fix:** below the hem, nothing on the leg bones is robe. The knee, wrist and ball of the foot are bridged by a thin blended band (`joint_blend`) that fades out at the edge of its reach.
   - Near-black pixels in the two knee boxes of `15_lowerleg_l` rest-back: old 733 / 945, rF 203 / 407. The rest is the real gap between femur and shin, where you see the background.
4. **Wrist wrung at roll 130.** The clips put the forearm roll on `forearm_tw` and the wrist, so the rigid forearm stayed still while the hand rolled. His forearm's bones now roll with the hand, graded out of the elbow over its first 1 to 9 cm. Roll ±130: old x20 to x25 with a torn, dark wrist; rF x3.2.
5. **Whole foot on the toes.** The foot is one piece from heel to toes, and the island vote gave all of it to `toes`, so the heel lifted with every toe bend. The foot pieces are no longer voted whole, and the ball of the foot is bridged.
6. **Fingers bent at the metacarpal bases.** At rest, the grip drew the metacarpal bases out into slivers.
   - The four fingers now bend at the knuckle (`bony_knuckle`).
   - The hand slot is pinned to its old place (`bony_slot` 0.071, 0.104, 0.042), so the props in mob_models.json sit where they were fitted.
   - The finger bones' heads moved (to the knuckles). All other bones' rest places are unchanged.
7. **Shirt torn into floating scraps at the shoulders.**
   - Each rag vertex copied the bone vertex under it, so the shirt stepped from trunk to arm within one edge and tore.
   - Now the shirt eases from trunk to arm over the shoulders (8 passes, through the rag only), and the trunk's rags are smoothed 4 passes.
   - The pieces a tear cuts loose (fewer than 60 vertices, and less than half of their piece) are removed: 213 vertices (`tear_scrap`).
8. **Build hygiene.** My Blender runs now use their own TEMP. `fit_guardians.textures()` writes to `%TEMP%\guardian_maps`, which the other worker's Blender shares. One of my builds crashed when the other run deleted its `_src_Color.png`, and mine may have done the same to theirs.

gate_a.py: `CAPS_PAGE=1` adds pages 95 to 98, with every cap written in the glb on each side. Debug hooks were added, all env-gated: `RIGDUMP`, `FINGDBG`, `TEARDBG`, `NO_LEG_TEARS`.

## Caps (written in the glb, `rig["joint_caps"]`; unchanged from the old rig, now each shown on pages 95 to 98)

| joint | cap | proven where | verdict |
|---|---|---|---|
| shoulder raise (fwd and out) | 160 | 95/97 raise 160, out 160 | clean; rag remnants on the humerus head, see below |
| shoulder back | 50 | 95/97 back 50 | clean |
| arm across (arm_in) | 60 | 95/97 across 60 | clean bone; the noose's strand lies across the upper arm |
| arm_across (cm past the breastbone) | 12 | not rendered separately (across 60 covers the reach) | not shown on its own |
| elbow | 145 | 95/97 elbow 145 | clean; the shield passes through the skull at this cap (prop, a clip concern) |
| forearm roll | 130 | 90/91 roll ±130 | clean (was torn) |
| wrist | 60 | 95/97 wrist flex/ext 60; 90/91 flex 35, side 30 | clean |
| hip forward | 60 | 96/98 hip fwd 60 | **borderline**, see below |
| hip back | 35 | 96/98 | clean |
| hip out | 40 | 96/98 | clean |
| knee | 125 | 96/98 knee 125; 15/19 knee 100 | clean (was holed) |
| head turn | (no cap key) | 03 turn ±45 | clean |

Worst edge stretch over every gate pose: x8.4 in a single curled finger (fingertips joined in the Tripo mesh). Everything else is x4.6 or less, against x18 to x25 on the old rig.

## Per sheet: what I looked at, and what is still wrong

I opened every sheet in 3-column crops at 0.45 scale, and every suspicious tile at full 700 px. I named artifacts with `PICK`.

- **00 hips, 01 spine, 02 chest:** front for the sternum, noose and apron bib; back for the spine and shirt; side for the ribcage; game for the overall read.
  - Clean. Side 15 and twist 25 are now x2 to x3, against x5 to x9 before.
  - At rest, the Tripo model has hair wisps by the skull and a few dark tatter tips by the apron. These are original geometry and do not move.
- **03 head:** front and back at the neck. Clean. The noose stays on the chest when the head turns, which is right for a rope round the neck bones.
- **04/09 shoulder (collarbone alone):** clean, no stretch.
- **05/10 upper arm:** front and back for the shirt over the shoulder; side for the ribs, which now stay put; game.
  - The ribs and shoulder blades no longer move with the arm.
  - **Still wrong 1:** at out 110, up 140 and up 110 bent, a few small pale, jagged rag remnants stay on the top of the humerus head. These are the shirt's shoulder top, weighted wholly to the arm (PICK: rest about 0.24, 0.05..0.12, 1.92). They are attached, not floating, but they read as little curled shards from the back and front.
  - **Still wrong 2:** the sleeve's tatters ride the arm rigidly. At up 110 bent, one thin tatter (rest 0.28, 0.0, 1.68) stands out edge-on beside the arm and reads as a sliver.
  - The shirt still parts at the shoulder seam on big raises (a tear, cut by `open_tears`). It looks like torn cloth, with no loose scraps left.
- **06/11 forearm:** clean through elbow 140 and roll ±80. The right forearm's rag wrap rolls with the bones.
- **07/12 hand, 08/13 fingers, 90/91 wrist:**
  - The wrist is clean: no slivers at rest, no wringing at roll 130. Side ±30 is x4.5.
  - **Still wrong 3:** on the right hand the axe haft lies across the middle phalanges, not in the palm. The fingertips hang below the haft and do not close round it. The left hand closes round the shield's bar.
    - The cause is the shared grip angles (`rig_a_grip.GRIP`) and the axe's fitted place. Both are unchanged from the old rig.
    - A fix needs a Lazarus grip, or a refit of the axe in mob_models. I did not do it, because the grip table is shared with Malakar and Lilith.
  - **Still wrong 4:** curling one finger alone (index or pinky) stretches x8 at a fingertip joined to its neighbour in the Tripo mesh. It is a few px.
- **14/18 thigh, 15/19 shin:** clean. The knees are closed at rest (fixed), and the apron rides the thighs at fwd 45.
- **16/20 foot, 17/21 toes:**
  - Clean, and the heel stays put now.
  - **Gate label note:** on this rig the tool's "toes up" turns the foot and toes down, and "toes down" turns them up. Both directions are rendered. The labels are mirrored for these two sheets.
- **95 to 98 caps:**
  - **Still wrong 5:** at hip fwd 60, front view, the thigh comes out through a parting in the pale under-skirt and shows in front of it, with no cloth pierced that I could see. Lilith's cap was cut to 30 for a shin through her underskirt. Here 45 (the standard gate) is clean, and 60 is borderline.
  - I did **not** lower the cap. Lowering it now would invalidate the existing lazarus clips before they are re-keyed. Decide when the clips are redone.
- **99 combined:** both overhead, up and in, fwd 90, out 90, elbows 140, squat and twist + reach are clean at full size. Stretch is x3.2 at most.
- **chains_rope_noose_belt** (he has no chains):
  - Both ropes are rigid on the trunk: the noose on the chest and neck, the belt rope's ends on the hips/apron.
  - In every swept pose (chest bend and twist, arms across and up 140, thighs fwd 45) neither rope cuts the ribs or apron.
  - **Still wrong 6:** at arm across 30/60, the noose's strand lies over the crossing upper arm. The rope cannot swing aside, because it has no spring bones.
  - The noose would want a spring chain if the clips cross the arms often.
- **Inner lining:** not applied. The apron and shirt are double-sided in the Tripo mesh; from behind you see their inside surface, not a void. Near-black inside the body is the real gaps between his bones. The near-black count is therefore only meaningful at the knees (above).

## Tests and timing

- Godot import is done, and `--only=guardian_tripo,joint_lock,held_stow,own_clips_only,skinning,mob_models,first_circle_guardians,guardian_clips,clip_events` reports ALL TESTS PASSED (337 ok).
- The existing `lazarus_clips.glb` (old clips) still plays on rF; joint_lock reports worst 0.000. Those clips were not re-keyed.
- Build takes 46 to 65 s. A full gate sweep (22 bone sheets, 2 wrist pages, combined) takes 42 to 49 s, or 56 s with the 4 caps pages. This is far under the expected ~25 min, while another worker's Blender ran in parallel.
- Each Blender process peaked at about 0.6 to 1.0 GB working set, and two to three blender.exe ran at once.

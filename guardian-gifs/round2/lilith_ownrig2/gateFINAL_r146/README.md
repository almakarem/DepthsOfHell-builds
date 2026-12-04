Lilith r146: close the faults a player can see (one complete set)
================================================================

Versions (every page here uses these)
- Rig r146 = build r185, tripo-rigs c483b06, installed as `assets/characters/guardians/lilith/lilith_tripo.glb`.
- Clips: lilith-clips fcbfd88 (baked on r185; merge of tripo-rigs c483b06 is d4ffef2). Events read again from these clips: unchanged.
- Tests (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props): ALL TESTS PASSED in both worktrees.
- Bake: CAPWARN on, 0 warnings. Prop gate every 60 fps frame: 0 crossings in all 16 clips (`gateB/prop_gate_60fps.json`; minimum distances equal to r145's table).
- Caps unchanged (shoulder 115 R / 85 L, elbow 140, wrist 35, roll 80 R / 60 L, hip fwd 30 back 25 out 25, knee 60, head turn 25).

What changed in the rig (rig_a.py)
- `geo_smooth` (FEAT kilt, robe_on_legs): each robe vertex's leg weights become the distance-weighted mean of the cloth within 6 cm (4 passes), across holes and layers, only above z 0.74 m, faded in over 10 cm. Fixes item 3.
  - Build r184 smoothed down to the hem and the self-pass found dark triangles at the front of the knees; r185 stops above the knees. The knee fronts match r145 (self-pass b1, b2, b4: same).
- `elbow_cloth_smooth` (left sleeve round the elbow): code kept, OFF by default. In r184 it opened a notch / wedge / slit at the left elbow (death 84-94, walk 0). So the left elbow is the same as r145 (self-pass b3: 0 changed pixels in the elbow area, death 84-94 side).

Lining audit (r185)
- Main gate A: 1 px outside the cuff; the pages pass: 0 px; shards 0 (0 of 17 lining islands under 12 triangles).
- The 1 px is in 05_upperarm_l, pose "across 30" (left shoulder raise 90 + arm in 30), front view, on one lining face at the right side of the collar behind the hair (rest centre -0.094, -0.057, 1.877). Raise 90 is past her left cap of 85, so no clip reaches this pose. The rendered 05_upperarm_l page is pixel-identical to r145 apart from the header. Tile: `proof/lining_1px_05_upperarm_l_across30_front.jpg`.
- (r184 had 3 px, all in "up 140", also past the cap.)

Items
-----
3. Pale glow at the torn hole by the right hip: FIXED.
   - Proof: `proof/item3_hiphole_run14_walk13_walk16_death54_game_3x.jpg`: top r145, bottom r146; run 14, walk 13, walk 16, death 54; game view; 3x.
   - The fold at run 14 went from 73 degrees to 8 degrees.
   - Self-pass confirms it on gate A 18/19 game, knees pages, run/walk frames, death 60-68 game.
   - What remains: at walk 16 a faint lighter lilac facet sits right of the hole (no white). At 4x a faint lavender rim shows on the hole's edge (run 8 game).
10. Left sleeve shard by the forearm, death f86-94: NOT FIXED.
   - Proof that it remains: `proof/item10_sleeve_shard_death86_90_side_3x.jpg` (r145 and r146 match).
   - Weight smoothing round the elbow removed the nub but opened a notch (r184; off again).
   - The fins are the torn sleeve's medial edges, seen from the inside by the side camera.
   - Clip pose overrides at f86/f90 did not hide them (elbow 22-68, forearm roll +-40, upper-arm twist +-30).
   - Moved to r147 as a clip fix (arm placement).
1. Thighs past the hem in mid-fall, death f84-92: NOT FIXED.
   - Proof that it remains: `proof/item1_death_thighs_f84_88_92_side_3x.jpg`.
   - The robe stays within 4 cm of the thigh line, so nothing covers knee-length bare legs at that hip/knee flex.
   - A dark slip under the robe was tried: the thighs pass outside it.
   - Moved to r147 as a clip fix (death_plant leg path).
9. Facets under the left arm at fwd 80, book 47-65: NOT FIXED.
   - Pages: `gateB/fwd80/book47-65_*`.
   - These are pose creases at shoulder raise 86-87 on the coarse Tripo mesh. Weight smoothing changed nothing.
   - Lowering the book to raise 75 gave a worse shard (dark triangle and beige gap).
   - Moved to r147 (regional re-mesh, then lower the arm).
4. Pale under-skirt crease (ashstep 47/50, ashstep_in 5/8) and the pale "M" strokes from behind: NOT FIXED.
   - The pale area is the robe's back hem: dark taupe paint lit pale by the review renderer. Darkening the paint changed the render only about 12%, so it was reverted.
   - Self-pass shows the ashstep 50 front crease slightly softer than r145.
   - Moved to r147 (regional re-mesh).
2. Twigs calf: FIXED / PROVEN in the game view.
   - Proof: `proof/item2_twigs66_69_game_3x.jpg`: twigs 66 and 69 game, 3x; only the foot shows below the robe.
   - In side views a thin pale strip still shows at the robe edge (twigs 36 lside, twigs 64 game r8c3 in frames). This is the same as r145.
11. Knee 50-60 frames: all on `gateB/knees/`.
   - Reached in book 13-19, brew 30-71, charms 9-14, death 6-144, pages 24-77 (peak 60), roar 14-19, run 1-19, skycurse 7-11, twigs 44-71 (peak 60), walk 12-38.
   - The dark hem tatter across the shin at knee 60 is unchanged (gate A 15 side). It is NOT FIXED.
6. Left cuff pinch at flex 35: NOT REACHED in clips. Her left wrist peaks at 29 (pages 37-49, charms 34-37). Still visible on gate A (07_hand_l, 90_wrist_l flex 35).
7, 5, 8 (chest-bend sleeve slivers, thumb-root crease, toe / ankle facets): not changed this round. Still as in r145 (self-pass a1, a2, a3).
Minors: unchanged from r145.
- Sleeve flap under the raised book: roar 40-104, skycurse 32-120, pages 24.
- Herb strands at death 80-85.
- Dark-red fins under the left forearm in roar 64-96 side.

Folder
------
- `gateA/png` + `gateA/sheets` (JPG): all 27 gate A sheets, report.json, report_pages.json. `gateA/changed_vs_r145.json`: 100 px cells that differ from r145.
  - Only pages 14, 15, 18, 19 (legs) and 99_zz_combined (squat column) changed. All other pages differ only in the header text.
  - `gateA/la185*.json`: lining audit data.
- `gateB/frames`: every 8th frame of 15 clips. `gateB/death`: every 4th frame 60-100 + 143, every frame 70-100, death curves. `gateB/fwd80`: book 47-65 and death 77-85, 3x on the left forearm. `gateB/knees`: knee peak pages. `gateB/changed_tiles_vs_r145.json`.
- `gateB/lilith_r146_review_30fps.mp4`: every clip, game camera + front. `gateB/lilith_r146_ingame.mp4` (+ `_sheet.jpg`): a real fight in the game with sound, 1280x720 60 fps.
- `proof/`: one crop per item (r145 top, r146 bottom).
- `selfpass_crops/` (BRIEF.txt, a1-a4 gate A, b1-b4 gate B): one crop per finding.

Own full-size pass
------------------
Every page was read at native size in pieces of 700 or 1000 px. That covers all 27 gate A sheets, the 15 frames pages, the death pages and curves, the fwd80 pages and the 12 knee pages. Every changed tile was also compared with r145.

Result: 0 regressions, 0 new defects. Checked specifically:
- Hip glow gone.
- Knee fronts the same as r145.
- Left elbow the same as r145.
- 99 squat (past her caps) is better: the dark triangles under the belt are gone.

Known minors that remain, all also in r145:
- Thin black slit in the pale under-skirt in front of each knee (front views).
- Thin hem slivers off the robe's outer edge (side views).
- Dark hem tatter over the left shin at ashstep 16 / ashstep_in 40 front.
- A tiny dark speck by the hem at ashstep 56-60 front.
- Pale faceted patch in the right armhole side (10_upperarm_r side).
- Sleeve shards under the raised left arm at up 85 + elbow 90 (96_shoulderpage_l front). This pose is at her cap; it is the most visible gate A item and is the same as r145.
- Hood facets at head turn 45 back.
- Ankle creases and foot-top facets (16, 17, 20, 21).
- The wrist pages show the hands without props, by design.

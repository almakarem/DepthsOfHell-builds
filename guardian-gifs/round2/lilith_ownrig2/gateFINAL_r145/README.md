Lilith r145: rig minors, clips re-baked, gate A + gate B (one complete set)
==========================================================================

Versions (every page in this folder uses these, unless a line says otherwise)
- Rig r145 = build r173 (`ls/w11/r173.glb`), tripo-rigs 6ab0282, installed as `assets/characters/guardians/lilith/lilith_tripo.glb`.
- Clips: lilith-clips 86b9286 (baked on r173 with the death foot fix), installed as `lilith_clips.glb`; events in `data/guardian_events/lilith.json` read again from these clips.
  - lilith-clips 1257eb4 was the first bake on r145. 86b9286 changes only the death after the hip lands (item D below).
- Tests: the ten tests (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props): ALL TESTS PASSED, 350 checks ok, 0 FAIL, in both worktrees (rig on tripo-rigs, clips on lilith-clips 86b9286).
- Bake: CAPWARN on, 0 warnings. Lining audit on r173: 0 px outside the cuff, 0 shards (0 of 17 lining islands under 12 triangles).

Folder
------
- `gateA/sheets/`: all 27 gate A sheets (JPG q90); `gateA/png/`: the same as PNG with report.json, report_pages.json.
- `gateA/diff/`: tile-by-tile diff against r144 (gateA10_r144), `changed_tiles.json`. `gateA/crops_rig/`: every changed region at full size, r144 | r145.
- `gateA/knees/`: knee peak pages on the r145 clips (specs as in r144: front/lside/game left, front/side/game right, ortho 0.77 on the lower leg). Death frames in these specs are before the landing, so the death fix does not change them.
- `gateA/la173.json`, `la173p.json`: lining audit data.
- `gateB/frames/`: every 8th frame of each of the 15 clips (front, side, back, game; 500 px).
- `gateB/death/`: every 4th frame 60-100 + 143 (four views), every frame 70-100 (side + game, 700 px), `death_curves_hips_head_feet.jpg`.
- `gateB/fwd80/`: every frame with the left upper arm forward past 80 (book 47-65, death 77-85; charms now peaks at 79), front / lside / game, close on the forearm (3x).
- `gateB/six/`: AMSA's six views old/new (`six_match.json` has the frames and the template-match boxes, scores 0.96-0.997).
- `gateB/lilith_r145_review_30fps.mp4`: every clip at game speed, game camera (close 3/4 camera for attacks) left, front right, back faces culled.
- `gateB/lilith_r145_ingame.mp4`: a real fight in the game, with sound (`--full_volume`; audio mean -19.6 dB, peak -0.5 dB). It is 1280x720, 60 fps, 32 s, at the game's camera (zoom 12).
  - Moves: twigs 9.6 s, pages 11.2, charms 13.0, pyre 14.6, brew 16.5, hit 17.5, skycurse 19.7, book 22.2, ashstep 23.4, roar 25.4, then death 27.7.
  - `lilith_r145_ingame_sheet.jpg` shows 12 moments.
- `gateB/lilith_r145_ingame_zoom.mp4`: a second take of the same fight at zoom 8. The dungeon is generated anew, so the room differs, and in some moments a wall stands between the camera and her.
- `gateB/prop_gate_60fps.json`: the prop gate, every 60 fps frame of every clip.
- `selfpass_crops/`: the full-size pass (see "Own full-size pass"), one folder per page group, a crop per finding.

Rig items (r145)
----------------
1. Death f85 thigh under the lifted side flap: PARTLY. FEAT kilt `side_leg` (0.10, 0.18, 0.95), front half only, and `front_split` 0.06 (kept from r168). The robe's side follows the thigh more; a smaller part of the thigh still shows under the flap at f84-85 and f92 side (`selfpass_crops/b4/d70_f085_side.jpg`, `a4/kneesR_rows10_r1c1_death92side.jpg`). What is left is a torn notch in the robe there, not a weight fault.
2. Twigs f67 calf: NOT PROVEN. Neither self-pass reader saw it in the knee pages (`gateA/knees/kneesL_rows25.jpg`, twigs 67 row, game). On r159/r168 close-ups (scratch `w11/b6/c168.jpg`) a thin strip of the left calf still shows past the robe's back-right edge.
3. Pale sliver at the torn hole by the right hip: NOT FIXED. Confirmed at run 14, death 54, walk 13/16 game (`selfpass_crops/a4/kneesR_rows20_r0c2_run14game.jpg`, `..._rows10_r0c2_death54game.jpg`, `..._rows25_r0c2_walk13game.jpg`) and in 18_upperleg_r fwd 30 game. The pale part is the inside of the robe behind the hole. Removing the flap on the hole's edge made it larger (reverted). The next step would be to tone the surface behind the hole dark, as armhole_tone does for the right armhole.
4. Hard crease in the pale under-skirt (ashstep 47/50, ashstep_in 5/8): NOT FIXED, not attempted this round. Confirmed (`selfpass_crops/a4/kneesR_rows00_r0c0_ashstep47front.jpg`, `b2/ashstep_f48_front.jpg`).
5. Thumb-root crease in the right palm: PARTLY. `thumb_web` 0.5 -> 0.85; softer, still visible in game views (`selfpass_crops/a2/13_fingers_r_fist_game.jpg`, `91_wrist_r_elbow90_game.jpg`).
6. Left cuff pinch at flex 35: NOT FIXED, not attempted (`selfpass_crops/a1/07_hand_l_flex35-front.jpg`, `a2/90_wrist_l_flex35_front.jpg`).
7. Chest-bend sleeve slivers (left): NOT FIXED, not attempted (`selfpass_crops/a1/02_chest_bendfwd25-back.jpg`, `a4/96_shoulderpage_l_r0c1_fwd60front.jpg`).
8. Toe facets and ankle seam: PARTLY. New FEAT `foot_relax` 0.05: the skin relax pass now also smooths her bare feet below 5 cm over the ankle joint. The facets on the top of the foot at bend up 35 / down 25 (game) are softer, and the toes are smoother. Proof: `gateA/crops_rig/17_toes_l_*.jpg` and `21_toes_r_*.jpg` (r144 | r145). Faint facets and an ankle crease line at toes down 35 / roll 15 remain (`selfpass_crops/a3/16_toesdown35_*.jpg`, `17_bendup35_game.jpg`). Tried and dropped: an extra joint subdivision at the ankle and ball (a dark notch at the big toe's root at rest).
9. Facets under the left arm at fwd 80 (book 47-65): NOT FIXED, not attempted (`selfpass_crops/b4/book_f050_lside.jpg`).
10. Sleeve shard by the left forearm (death f86-94): NOT FIXED after real attempts. The weight trace (RIGDBG_P) shows the strip takes lowerarm 0.99 in the sleeve flood (each sleeve vertex takes the weights of the arm skin nearest it). The strip is part of the sleeve's front panel: one texture island of 103 faces, sewn to the sleeve, not a loose piece.
    - Removing the whole island removed the shard at f90, but opened a black hole in the sleeve front at idle and book 50.
    - Removing only the faces 15 or 20 cm off the forearm line (16 or 7 faces) left the shard and still opened a smaller hole.
    - Earlier tries (upper arm/elbow helper weights, short-sleeve cut, rigid strips) are in the 1822 handoff.
    All reverted. Proof it remains: `selfpass_crops/b4/d86_f090_side.jpg`.
11. Dark hem tatter across the shin at knee 60: NOT FIXED. LIL_BACK_SHIN 0.65 gave no clear change (reverted). At knee 100 (past her cap of 60) the calf comes through the back panel and a tatter stretches across it on both legs (`selfpass_crops/a3/15_knee100_*.jpg`, `19_knee100_*.jpg`).

Kept as before: right underarm robe purple + inner core, staff_grip, book_grip, left shoulder mantle fix, hood_smooth, hem_no_roll, twig_cluster, lining 0/0. Caps unchanged.

What changed in gate A against r144 (`gateA/diff/changed_tiles.json`): 00_hips, 12_hand_r, 13_fingers_r (thumb_web), 14/15/18/19 legs (side_leg, front_split), 16/17/20/21 feet (foot_relax), 91_wrist_r, 99_zz_combined. All other sheets are pixel-identical to r144.

Clips and gate B
----------------
A. Bake on r145: 16 clips, 0 CAPWARN.
B. Prop gate, every 60 fps frame (`gateB/prop_gate_60fps.json`): 0 crossings in every clip, every region.

| clip | frames | crossings | min staff to head (m) | min left forearm to hair lock (m) | min book to own forearm (m) | min staff to book (m) |
|---|---|---|---|---|---|---|
| ashstep | 61 | 0 | 0.344 | 0.174 | 0.067 | 0.645 |
| ashstep_in | 61 | 0 | 0.320 | 0.170 | 0.067 | 0.634 |
| block | 37 | 0 | 0.343 | 0.191 | 0.036 | 0.645 |
| book | 97 | 0 | 0.295 | 0.096 | 0.010 | 0.386 |
| brew | 79 | 0 | 0.321 | 0.228 | 0.017 | 0.645 |
| charms | 79 | 0 | 0.314 | 0.089 | 0.031 | 0.405 |
| death | 145 | 0 | 0.294 | 0.109 | 0.034 | 0.645 |
| hit | 28 | 0 | 0.336 | 0.196 | 0.017 | 0.645 |
| idle | 241 | 0 | 0.321 | 0.190 | 0.028 | 0.603 |
| pages | 85 | 0 | 0.312 | 0.169 | 0.012 | 0.645 |
| pyre | 91 | 0 | 0.343 | 0.195 | 0.028 | 0.645 |
| roar | 127 | 0 | 0.344 | 0.109 | 0.008 | 0.555 |
| run | 30 | 0 | 0.457 | 0.199 | 0.044 | 0.771 |
| skycurse | 133 | 0 | 0.344 | 0.132 | 0.010 | 0.645 |
| twigs | 79 | 0 | 0.344 | 0.218 | 0.036 | 0.645 |
| walk | 49 | 0 | 0.297 | 0.191 | 0.036 | 0.651 |

C. Events: read again. Compared with 7333dd2, only volumes and small timings moved, plus in the death: step_r at 1.00 s and 1.317 s (were 0.983 and 1.30).
D. NEW fix found in the self-pass: death f94-95 foot pop. After the hip lands, the legs blend back from the planted-foot pose to the keyed lying pose. Where a leg cap needed it, that blend was cut in one frame: the right toes moved 26 cm in one 60 fps frame at f95, then went back and forth (11 / 1 / 11 cm).
   - Change (gmoves_c1 `death_plant`): the cap weights are found first, and the blend eases down to them at most 0.12 a frame. It starts after the landing (f93), so the feet stay planted until the hip is down.
   - Result: per-frame movement of the right toes f94-97 is 11.6 / 13.8 / 14.1 / 13.7 cm, then 3-5 cm, with no back-and-forth (old: 1.3 / 26.3 / 17.7 / 7.8 / 9.2 / 1.9 / 11.0 / 0.9 / 11.2).
   - Proof: `gateB/death/death_every_frame_86-100_side_game_rows08.jpg` (f94-100), and the curves.
   - The old crops of the pop are `selfpass_crops/b4/pop.jpg` (f94 | f95, old bake).
E. Death curves (`gateB/death/death_curves_hips_head_feet.jpg`): the hips land at f93. The feet stay down (0.040 m) until then and start drawing up only from f94.
F. Six views (`gateB/six/`): the beige patch under her right armpit (open in r141) is now the robe's purple in 2, 3 and 5. The book is cover-out and the staff is in hand in all six.

Own full-size pass
------------------
Every page was read at native size in pieces of 1000 px or less: the 27 gate A sheets, 12 knee pages, 15 frames pages, the death and fwd80 pages, and the six views. The video was checked on contact sheets (every 10th frame). Findings and crops are in `selfpass_crops/` (a1-a4 gate A, b1-b4 gate B, BRIEF.txt).
- The b4 crops of death f86-100 were taken on the first r145 bake, before fix D. The other gate B pages are unchanged by D.

Things still wrong (besides items 1-11 above)
- Beyond-cap gate A poses (left arm up 110/140 and out 110 past her left shoulder cap of 85; knee 100 past 60) show shredded sleeve cloth and black gaps under the raised left arm, and the calf through the back robe. These are outside her caps, so no clip reaches them (`selfpass_crops/a1/05_upperarm_l_up140-*.jpg`, `a3/15_knee100_*.jpg`).
- Left sleeve at roll +-80 side: rubbery fold at the elbow (`a1/06_lowerarm_l_roll+80-side.jpg`). Major on the sheet; her clips stay under 80.
- Right side under the arm, side view (10_upperarm_r): a pale grey faceted area in the robe's side (`a2/10_upperarm_r_across30_side.jpg`).
- Thumb roots on both wrist sheets render as a thin flat flap at rest and flex (`a2/90_wrist_l_rest_front_thumb.jpg`, `91_wrist_r_rest_front.jpg`). The wrist sheets show the hands without props, by design.
- 99_zz_combined "both up and in": the staff passes through the book (a gate A stress pose; the prop gate reports 0 crossings in every clip) (`a4/99_zz_combined_r3c2_upandin_game.jpg`).
- Small minors: the pale "M" strokes of the under-skirt between the calves from behind in every clip (`b1/block_f16_back.jpg`); a sleeve flap under the raised book (roar 48-96, skycurse 40-112 front; `b2/roar_f80_front.jpg`); the hood crease at head turn 45 (`a1/03_head_turn-45-back.jpg`); the herb strands behind her at death f80-83 (`b4/d70_f081_side.jpg`); a pale patch near the left elbow at book 47-65 game (`b4/book_f050_game.jpg`).

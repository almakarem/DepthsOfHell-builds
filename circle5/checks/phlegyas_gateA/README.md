# Phlegyas, the Boatman (G5-3) - gate A

Gate A checkpoint for Phlegyas, the Boatman, Guardian of floor 5-3 (code G5-3, rig id "phlegyas"). He is a heavy old ferryman, 2.4 m tall.
This pack is the gate A record. Clips are keyed in code inside these caps (builder `gmoves_c5_phlegyas.py`); they are checked in their own pack `phlegyas_clips`.

**Status: gate A complete for review (2026-12-28, c5phlegyas5).** The glb is round b4 (md5 dfb3b38d, unchanged since). The pole sheets 95 / 96 / 98 and `bar__98` are now gate A5 (round b5: the same glb, only the gate's pole poses re-solved; rendered 2026-12-26 08:32Z). The Godot shots of the b4 glb (`godot_b4__*`, 33 shots) are in. The coordinator's word decides gate A.

- Rig: `assets/characters/guardians/phlegyas/phlegyas_tripo.glb` on branch `c5-rig-phlegyas` (commit 43823da2, WIP). It is built by `tools/character_fit/rig_a.py` with his module `tools/character_fit/rig_c5_phlegyas.py`.
- Raw model: `tripo-models/characters/c5_phlegyas_tex.glb` (the fin6b texture with its new uv). It is untouched; every build starts from it.
- Scale: 2.4 rig units equal his 2.4 m. The game scale in mob_models is 1.0.

## Props

- The boat pole is the props worker's `phlegyas_pole.glb` rebuild t7 (the hook one smooth curve from its socket, no pinch; props commit 4866fe1b). Rounds b4 and b5 use it (md5 ad49bc06...).
- Its points, along the pole from the grip origin: the left grip 0.55, the socket 1.08, the hook 1.31, the spike's tip 1.54. It rides `handslot.r`; `fit_grip` wrote both fists' grips into `data/grips.json` (`phlegyas` r and l).

## Mesh surgery (before rigging)

- Raw mesh: 21,264 vertices (16,730 welded by position), 32,433 triangles, 41 islands, facing +X.
- The shirt front with the head, face and beard is one shell. It has no back and no upper arms: the coat is his back.
- The coat is one piece with its sleeves. The sleeve is the upper arm (nothing under it), rolled to a thick cuff at the elbow.
- Each forearm with its hand is one closed piece. His own fingers hang straight and coarse and cannot close on a pole, so the hands are the CC0 bare hands joined to his own forearms (as the Tallyman's).
- Breeches with bare shins, boots, the shirt tail (front only, down to z 0.97), the ponytail, the rope belt (four pieces), the rope coil (five pieces and a tassel, his right front), the iron hook with chain and ring (four pieces, his left front), pocket flaps, buttons, eyes, teeth, ear and hair locks.
- No hidden caps or cones inside the coat or the breeches (plane sections at x 0.15, y 0 and z 1.1 checked).
- Holes: ears 5-19 mm, mouth 32-40 mm, a 4-edge pinhole in the neck. Closed with fans (`fill_holes`).
- 13 pairs of faces wound against their neighbours (shirt tail, ponytail, belt, coil, teeth, a hair lock): turned to agree with their shells (`fix_flips`).
- Loose pieces ride whole on what they sit on:
  - crown, eyes, teeth and locks on the head; the beard wholly on the head (it hangs free in front of the throat);
  - the rope belt on the trunk under it;
  - the rope coil whole on the right front coat strip `kilt_fr`, the hook and chain whole on the left one `kilt_fl` (each hangs in front of its thigh and swings out with it);
  - the pocket flaps take the mean of the coat under them.
- The ponytail hangs on a two-bone spring chain, `spring_hair_t_1/2`; the hair tie stays on the head.

## Skeleton

- Every joint is placed on his own body, measured from plane sections (rig units = metres):
  shoulder (±0.335, 0.09, 1.86) inside the sleeve's deltoid ball; elbow (±0.53, 0.084, 1.50) under the rolled cuff; wrist (±0.666, -0.089, 1.23);
  hip (±0.16, 0.019, 1.08), a hand above the crotch at 0.97; knee (±0.215, -0.001, 0.61) at the top of the breeches' gather; ankle (±0.257, 0.059, 0.13).
- Shoulders: chest > clavicle (`shoulder.*`) > upper arm.
- Helpers on each side: `deltoid`, `pit`, `upperarm_tw`, `elbow_h`, `forearm_tw`, `wrist`, `thigh_tw`, `knee_h`.
- Fingers: index, middle, ring and pinky have `_1.._3`; the thumb has `_1.._3`.
- `handslot.*` sockets carry the pole.
- Coat skirt: hinged panels round his waist at z 1.28, each with a second `_lo` hinge halfway down. The front is three strips (`kilt_fl`, `kilt_f`, `kilt_fr`), the sides and back two strips each. The coat is one closed cloth: it is not cut into panels; the panels blend round him by angle.

## Weights (his module's hooks on top of rig_a)

- The beard is wholly on the head (its selection grows over the face shell's edges, so the tip is never split).
- The ponytail rides its two springs; the hair tie stays on the head.
- The rope belt is whole on the trunk; the coil whole on `kilt_fr` and the hook and chain whole on `kilt_fl`; the pocket flaps take the coat's mean under them.
- The breeches are on his own legs (`breeches`, with `breeches_precut` before rig_a's kilt cut, so no breeches face joining the coat's hem is opened).
- `sleeve_inner` (the Washer's fin fix): the inside of the sleeve where it has parted from his side belongs to the arm.
- `coat_pit`: the coat's side panel past the sleeve gives its arm shares to the trunk, eased in from the shoulder.
- Before the export (`final`):
  - `wrist_smooth` (b3): the hand / wrist / forearm blend widened over 5-7 cm round the wrist (only where those four bones hold the vertex);
  - `band_fix` (b3; its weights b4): the cloth band at each wrist re-laid on his own arm, its weights interpolated from the arm's skin face under each band vertex (see the fixes below);
  - `pit_smooth` (Ragnar's): the armpit ring where the shoulder re-mesh meets the old cloth evened out;
  - `armpit_even` (b3): the right shoulder takes the left's weights at the mirrored point, then both armpits' blends are spread over the coat round the armpit.
- Every step has an env switch (`PHLEGYAS_*=off`, listed at the top of the module) so a bad one can be turned off without editing code.

## Fixes by round (what each gate round showed, and what changed)

- **Gate A1 (b1)**
  - Beard tip: a thin dark line from the beard to the chest on nod, up and turn. The beard box floor was cut by about 1 mm, and the beard's selection now grows over the face shell's edges (the tip had been head 0.00 beside head 1.00).
  - Armpit web at out 90, out 110 and up 140, both sides: a sheet from the sleeve's underside down the coat side to the waist. rig_a's armpit rules act on the skin only, so his coat kept the raw heat weights (arm 10-50 % down to z 1.45). New step `coat_pit`.
  - Hands: the CC0 hand was 0.61 of its size, a slim hand in a 7 cm forearm with a lip like a pipe's end at the join. Now `hand_scale` 0.9 and `hand_thick` [1.45, 1.0, 1.45].
  - Holes in the breeches' front over both thighs: rig_a's kilt cut opened 143 faces before the module could move them. `cut_kilt_legs` is wrapped for him only (`breeches_precut`); now 0 faces open.
  - Slits across both knees' gather and holes through the boot cuffs' backs (open_tears): `no_leg_tears` and `shoe_fix`.
  - Pole poses: every grip was 4 cm off and the pole 25-40 degrees off its line. The elbow is now searched on its circle for the forearm most across the pole, and the hand target is corrected each pass by the grip's miss.
- **Gate A2 (b2)**, the real pole (props t6) in both fists. My review of every sheet at full size found:
  - (1) The armpit web was still there at out 110 and up 140 from the front, both sides.
  - (2) The right armpit hung a dark notched flap at out 90 and out 110.
  - (3) Jagged layered shards round both wrists, and a small slit on the back of the left hand at side +30.
  - (4) In the Pole Vault the right forearm and the pole crossed his face from the front and at the game camera, and both forearm rolls were past the 80 cap.
  - (5) Dark wedges on the coat's back in posed Blender views only.
  - (6) The left arm's worst edge on every arm sheet was at the collar by the neck, 9.5-16.6x.
  - The fixes are under gate A3.
- **Gate A3 (b3)**, the fixes for gate A2:
  - (1, 2) `armpit_even`:
    - The right shoulder and armpit take the left's weights at the mirrored point (the right held chest 0.7 where the left held 0.4 along the armpit's front fold).
    - The left collar by the neck takes the right's.
    - Both armpits' blends are spread over the coat round the armpit (60 passes).
    - Result: edges past 2.2 fell on every arm pose (left up 140 565 to 415, out 110 354 to 213; right up 140 594 to 410, out 110 324 to 182).
    - The right armpit's flap is gone and the left web much reduced.
  - (3) Wrists:
    - `band_fix` re-lays the cloth band on his own arm. rig_a's rays had started inside the off-axis forearm, so 308 / 351 of 864 band vertices lay off their ring.
    - `wrist_smooth` widens the hand / wrist / forearm blend: the hand's share had jumped from 0 to 0.3-0.7 within 1 cm.
    - The slit on the back of the hand at side +30 is gone.
  - (4) The Pole Vault re-aimed: the pole stays out on his right and is off his face from the front and at the game camera.
  - (5) A renderer test on the coat's back (arm bent 90, three ways):
    - with the imported normals: blotchy light patches;
    - with the normals cleared: hard-edged light facets;
    - with specular off: clean.
    - It is Workbench's studio specular on Blender's normals, not the mesh (see the Godot check below).
  - (6) The collar fell to 4x by the same `armpit_even` copy.
  - New in the A3 sheets:
    - The band copied the nearest skin vertex's weights, a band of steps. Under a forearm twist its faces stretched up to 55x, with a small dark notch on the back of the hand at flex 35.
    - The vault's left forearm roll was 126 (cap 80) and poling's right 123.
    - The Tow Hook thrust's arm_in.r was 42 (cap 30).
- **Gate A4 (b4)**, the fixes for gate A3:
  - The band's weights are now interpolated from the arm's skin face under each band vertex (barycentric), not copied from the nearest vertex.
    - Hand and wrist sheets: worst edge 13-17x down to 2.4-5.5x; edges past 2.2 down 50-90% (left flex 35: 38 to 9; right side +30: 33 to 13).
    - Every arm sheet lost the band's edges too (left up 140: 415 to 381; right out 110: 182 to 155).
  - The pole fists may sit at any turn about the pole: the turn with the least forearm roll.
    - Vault left roll 126 to 55; poling right 123 to 39.
  - The Tow Hook thrust's right fist went 10 cm further out on his right.
  - New in the A4 sheets:
    - The least-roll turn cocked the left wrist past its 35 cap, as the gate reads it, in five pole poses (38-53).
    - Poling: the left fist stopped 5.2 cm short of the pole, an open hand against it (plain in the front view).
    - The vault's left forearm still crossed under his mouth from the front.
    - Thrust arm_in.r was still 41.
- **Gate A5 (b5, b4's glb; only the gate's pole poses changed; rendered 2026-12-26 08:32Z, sheets 95 / 96 / 98 + bar 98, numbers in `report_A5.json`)**:
  - The fist's turn about the pole is now chosen by the excess over both caps (roll 76, wrist 32, 24 turns), then held to the wrist cap as the gate reads it.
  - The vault, the thrust and poling each search their own variants: trunk turn, right fist, pole line and the left fist's reach (24 / 12 / 27).
    - Each variant is scored by how far each fist is off the pole, the degrees past any cap, any arm, fist or pole crossing his face (front, game camera, game camera mirrored), and the pole's clearance of his skull.
    - The designed pose is kept unless a variant is clearly better. Each search's pick is printed in the gate log ("phlegyas pose search").

  - A5 results (looked at full size by c5phlegyas5: every tile of 98 front/back/side/game, every fist tile of 95 and 96):
    - No pose past a cap (`past_cap` empty in every pose). Wrists 1-4 in every pole pose (A4: 38-53). Thrust arm_in.r 29 (cap 30; A4 41). Vault left roll 59, poling right roll 23.
    - The search's picks: vault the designed fists with the pole turned (cost 2.0 vs 5.7: face overlap 0.037 -> 0); thrust the right fist 10 cm further back, turned 60 (caps 2 -> 0); poling turned 45 (caps 15 -> 0, face 0.060 -> 0).
    - Vault: the left forearm now passes under the beard from the front, the mouth clear; at the game camera the face is clear. Pole 25.5 cm off the skull.
    - Sweep wind-up / follow-through, tow thrust / pull: both fists closed on the pole, the fists lower (c5phlegyas4's armpit fix: fist z 1.13-1.21), the pole clear of the body.
    - Poling: the left grip is on the pole's line (1.0 cm off) but its fingers stay straight: an OPEN left hand against the pole (front and game close-ups). The vault's left hand is a loose cup with the pole across its fingers. The right fist is closed in every pose. See open faults.
    - The pole planted at rest: wrist.r 36 as the gate reads it (cap 35, under the gate's 1-degree tolerance; unchanged since A4).

## Open faults (A4 + A5 sheets) and what is accepted

- Fixed in b5 (above): the left wrist past its cap in five pole poses, the vault's left forearm under his mouth from the front, the thrust's arm_in.r 41.
- Open (gate page only, the rig is not at fault): the gate page's left fingers stay straight in poling and loose in the vault (the right fist and the left in the sweep and tow close fine, so the finger rig closes). The clips key their own finger curl; the gate B pages check every left hand on the pole.
- Accepted minor (close-up only; judged at the game camera they do not show):
  - Raise 140, both arms: a glossy stretched band down the coat's side under the armpit (edges past 2.2: left 381, right 383). It is clean at the game camera (bar sheets 25 / 30).
  - Out 90, right: a small dark notch at the top of the armpit.
  - The wrist band: at flex 35 a small dark notch at the band's rim on the back of the hand; at side -30 a smaller one; at roll +80 (left, the cap) a see-through slit in the band in the side view of the 0.3 m wrist tile. The front and game tiles of the same poses read clean. b4's band weights were the one honest try.
  - The coat's back: dark wedges in some posed Blender views only (Workbench specular; Godot is clean, see below).
  - `kilt_lb` swung out 50 alone folds a dark fin (never keyed alone, clip rule 4).
- The mesh audit (`audit__*`): 73,196 triangles (12,112 in the hands), 0 cm2 removed in the contact zones, 100 % coverage on both arms at raise 140 and on the left arm in the audit's clip test.
  - Pieces of the raw mesh left out of the rig (the same since b2): 31.5 cm2 at the back of the head (0.12, 0.21, 2.02), 23.4 cm2 at the coat hem's back-left vent corner (0.38, 0.23, 0.66), then 12.0, 8.8, 5.2 and 4.3 cm2. None shows on the sheets.


## Godot check (the game's own renderer)

- The A3 glb was posed in Godot 4.7 (Forward+, D3D12) with the same bone turns (`godot_b3__*`).
- The A4 (b4) glb, the glb on the branch: `godot_b4__*` (g2, 33 shots, 2026-12-26 06:46Z; import rc 0, shots rc 0). Looked at full size (c5phlegyas4 all 33; c5phlegyas5 re-checked r_out110_front and l_roll80_out):
  - backs at rest and with the left arm bent: the light/dark zig-zags on the coat's upper back are the texture's own paint (the same at rest), not deformation;
  - armpits out 90 / 110 / up 140: the left folds naturally; the right coat under the armpit is a smooth pale stretched band in the FRONT close-up only; clean at the game camera;
  - the wrist band at roll 80 / flex 35 / side 30 (0.28 m close-ups): layered flaps with ragged rims and small rim spikes (the band's own wrapped geometry; the same at rest in Blender). A few pixels at the game camera. Accepted minor.
- The coat's back with the arm bent is clean in Godot. The dark wedges and blotches in some posed Blender back views are Workbench's studio specular on Blender's normals. The `diag_b3__*` renders show the same pose three ways in Blender:
  - with the imported normals: patches;
  - with the normals cleared: facets;
  - with specular off: clean.
- The armpits at out 110 and up 140 read as stretched leather close up and clean at the game camera.

## Clip rules

1. No key past a cap in the glb's `joint_caps` (the table above). The gate shows some poses past a cap only to show how he fails there; they are marked on the sheets and never keyed:
   - both arms up and in (shoulder raise 154);
   - the squat (hip forward 60);
   - head turn 45;
   - knee 100.
2. Elbow 140 with the arm hanging is never keyed (his elbow cap is 130).
3. Both arms up and in past shoulder raise 140 is never keyed.
4. The coat panels (`kilt_*`, `kilt_*_lo`) are never keyed alone. The game drives them from the thighs (helpers_drive). A single panel swung out 50 alone folds its side edge into a dark fin (`13_kilt_lb`, swing out 50).
5. The pole:
   - It rides `handslot.r` (the right fist at the pole's origin). The left fist closes on the pole's own line, 0.35-0.80 up from the right.
   - Forearm roll stays within 80 and the wrist within 35, as the gate reads it (the fist's slot line against the forearm). The fist may sit at any turn about the pole: the gate page picks the turn with the least excess over both.
   - Neither the pole nor a forearm crosses his face at the game camera, and the pole's iron stays 8 cm or more off his head.
6. The ponytail (`spring_hair_t_1/2`) is a spring chain in the game, never keyed.
7. "axe-body" on a pole tile is the other fist on the pole: 0.1 cm there is the left hand on the haft, not a clip.

## Every deforming bone (86), its sheet and the gate's worst edge stretch over its poses

| bone | cap / range | sheet | worst stretch | edges past 2.2 | poses past a cap |
|---|---|---|---|---|---|
| hips | - | 00_hips.jpg | 1.00 | 0 | - |
| kilt_b | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 01_kilt_b.jpg | 4.72 | 278 | - |
| kilt_b_lo | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 02_kilt_b_lo.jpg | 3.11 | 26 | - |
| kilt_bl | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 03_kilt_bl.jpg | 4.38 | 321 | - |
| kilt_bl_lo | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 04_kilt_bl_lo.jpg | 2.82 | 24 | - |
| kilt_f | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 05_kilt_f.jpg | 4.66 | 357 | - |
| kilt_f_lo | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 06_kilt_f_lo.jpg | 2.77 | 22 | - |
| kilt_fl | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 07_kilt_fl.jpg | 4.58 | 148 | - |
| kilt_fl_lo | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 08_kilt_fl_lo.jpg | 2.84 | 38 | - |
| kilt_fr | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 09_kilt_fr.jpg | 4.92 | 276 | - |
| kilt_fr_lo | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 10_kilt_fr_lo.jpg | 2.50 | 6 | - |
| kilt_l | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 11_kilt_l.jpg | 3.84 | 124 | - |
| kilt_l_lo | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 12_kilt_l_lo.jpg | 2.42 | 6 | - |
| kilt_lb | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 13_kilt_lb.jpg | 31.51 | 249 | - |
| kilt_lb_lo | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 14_kilt_lb_lo.jpg | 18.14 | 37 | - |
| kilt_r | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 15_kilt_r.jpg | 8.89 | 174 | - |
| kilt_r_lo | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 16_kilt_r_lo.jpg | 5.37 | 29 | - |
| kilt_rb | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 17_kilt_rb.jpg | 8.67 | 249 | - |
| kilt_rb_lo | panel swing 45 (module FEAT kilt cap); driven by the legs in the game | 18_kilt_rb_lo.jpg | 5.28 | 29 | - |
| spine | - | 19_spine.jpg | 2.32 | 5 | - |
| chest | - | 20_chest.jpg | 2.68 | 5 | - |
| head | head_turn 30.0 | 21_head.jpg | 30.03 | 524 | head_turn 45>30 |
| spring_hair_t_1 | spring (game sways it) | 22_spring_hair_t_1.jpg | 1.42 | 0 | - |
| spring_hair_t_2 | spring (game sways it) | 23_spring_hair_t_2.jpg | 1.90 | 0 | - |
| shoulder.l | collarbone, driven from the arm | 24_shoulder_l.jpg | 2.11 | 0 | - |
| deltoid.l | helper, driven | driven: on 25_upperarm_l.jpg | - | - | - |
| pit.l | helper, driven | driven: on 25_upperarm_l.jpg | - | - | - |
| upperarm.l | shoulder_raise 140.0, shoulder_back 30.0, arm_across 30.0, arm_in 30.0 | 25_upperarm_l.jpg | 8.89 | 1778 | - |
| elbow_h.l | helper, driven | driven: on 26_lowerarm_l.jpg | - | - | - |
| lowerarm.l | elbow 130.0, forearm_roll 80.0 | 26_lowerarm_l.jpg | 5.55 | 120 | - |
| forearm_tw.l | helper, driven | driven: on 26_lowerarm_l.jpg | - | - | - |
| wrist.l | wrist 35.0 | 90_wrist_l.jpg | 5.55 | 149 | - |
| hand.l | wrist 35.0 | 27_hand_l.jpg | 3.85 | 29 | - |
| index_1.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| index_2.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| index_3.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| middle_1.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| middle_2.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| middle_3.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| pinky_1.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| pinky_2.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| pinky_3.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| ring_1.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| ring_2.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| ring_3.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| thumb_1.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| thumb_2.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| thumb_3.l | grip curl (fit_grip angles in the glb) | 28_fingers_l.jpg (fingers page) | 7.69 | 308 | - |
| upperarm_tw.l | helper, driven | driven: on 25_upperarm_l.jpg | - | - | - |
| shoulder.r | collarbone, driven from the arm | 29_shoulder_r.jpg | 2.23 | 1 | - |
| deltoid.r | helper, driven | driven: on 30_upperarm_r.jpg | - | - | - |
| pit.r | helper, driven | driven: on 30_upperarm_r.jpg | - | - | - |
| upperarm.r | shoulder_raise 140.0, shoulder_back 30.0, arm_across 30.0, arm_in 30.0 | 30_upperarm_r.jpg | 5.66 | 1676 | - |
| elbow_h.r | helper, driven | driven: on 31_lowerarm_r.jpg | - | - | - |
| lowerarm.r | elbow 130.0, forearm_roll 80.0 | 31_lowerarm_r.jpg | 3.79 | 115 | - |
| forearm_tw.r | helper, driven | driven: on 31_lowerarm_r.jpg | - | - | - |
| wrist.r | wrist 35.0 | 91_wrist_r.jpg | 3.91 | 152 | - |
| hand.r | wrist 35.0 | 32_hand_r.jpg | 3.91 | 37 | - |
| index_1.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| index_2.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| index_3.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| middle_1.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| middle_2.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| middle_3.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| pinky_1.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| pinky_2.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| pinky_3.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| ring_1.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| ring_2.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| ring_3.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| thumb_1.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| thumb_2.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| thumb_3.r | grip curl (fit_grip angles in the glb) | 33_fingers_r.jpg (fingers page) | 7.69 | 292 | - |
| upperarm_tw.r | helper, driven | driven: on 30_upperarm_r.jpg | - | - | - |
| upperleg.l | hip_forward 45.0, hip_back 25.0, hip_out 30.0 | 34_upperleg_l.jpg | 9.07 | 95 | - |
| knee_h.l | helper, driven | driven: on 35_lowerleg_l.jpg | - | - | - |
| lowerleg.l | knee 90.0 | 35_lowerleg_l.jpg | 9.82 | 91 | - |
| foot.l | - | 36_foot_l.jpg | 1.96 | 0 | - |
| toes.l | - | 37_toes_l.jpg | 1.31 | 0 | - |
| thigh_tw.l | helper, driven | driven: on 34_upperleg_l.jpg | - | - | - |
| upperleg.r | hip_forward 45.0, hip_back 25.0, hip_out 30.0 | 38_upperleg_r.jpg | 6.46 | 108 | - |
| knee_h.r | helper, driven | driven: on 39_lowerleg_r.jpg | - | - | - |
| lowerleg.r | knee 90.0 | 39_lowerleg_r.jpg | 8.85 | 89 | - |
| foot.r | - | 40_foot_r.jpg | 1.94 | 0 | - |
| toes.r | - | 41_toes_r.jpg | 1.31 | 0 | - |
| thigh_tw.r | helper, driven | driven: on 38_upperleg_r.jpg | - | - | - |

## Joint caps written in the glb (armature extras "joint_caps", degrees)

| joint | cap |
|---|---|
| arm_across | 30.0 |
| arm_in | 30.0 |
| elbow | 130.0 |
| forearm_roll | 80.0 |
| head_turn | 30.0 |
| hip_back | 25.0 |
| hip_forward | 45.0 |
| hip_out | 30.0 |
| knee | 90.0 |
| shoulder_back | 30.0 |
| shoulder_raise | 140.0 |
| wrist | 35.0 |

## Sheets

- 00_hips.jpg
- 01_kilt_b.jpg
- 02_kilt_b_lo.jpg
- 03_kilt_bl.jpg
- 04_kilt_bl_lo.jpg
- 05_kilt_f.jpg
- 06_kilt_f_lo.jpg
- 07_kilt_fl.jpg
- 08_kilt_fl_lo.jpg
- 09_kilt_fr.jpg
- 10_kilt_fr_lo.jpg
- 11_kilt_l.jpg
- 12_kilt_l_lo.jpg
- 13_kilt_lb.jpg
- 14_kilt_lb_lo.jpg
- 15_kilt_r.jpg
- 16_kilt_r_lo.jpg
- 17_kilt_rb.jpg
- 18_kilt_rb_lo.jpg
- 19_spine.jpg
- 20_chest.jpg
- 21_head.jpg
- 22_spring_hair_t_1.jpg
- 23_spring_hair_t_2.jpg
- 24_shoulder_l.jpg
- 25_upperarm_l.jpg
- 26_lowerarm_l.jpg
- 27_hand_l.jpg
- 28_fingers_l.jpg
- 29_shoulder_r.jpg
- 30_upperarm_r.jpg
- 31_lowerarm_r.jpg
- 32_hand_r.jpg
- 33_fingers_r.jpg
- 34_upperleg_l.jpg
- 35_lowerleg_l.jpg
- 36_foot_l.jpg
- 37_toes_l.jpg
- 38_upperleg_r.jpg
- 39_lowerleg_r.jpg
- 40_foot_r.jpg
- 41_toes_r.jpg
- 90_wrist_l.jpg
- 91_wrist_r.jpg
- 95_zz_phlhandl.jpg
- 96_zz_phlhandr.jpg
- 98_zz_phlegyas.jpg
- 99_zz_combined.jpg
- audit__clip_elbow_g.jpg
- audit__clip_elbow_n.jpg
- audit__clip_elbow_side_g.jpg
- audit__clip_elbow_side_n.jpg
- audit__clip_fore_in_g.jpg
- audit__clip_fore_in_n.jpg
- audit__clip_pit_g.jpg
- audit__clip_pit_low_g.jpg
- audit__clip_pit_low_n.jpg
- audit__clip_pit_n.jpg
- audit__clip_upper_in_g.jpg
- audit__clip_upper_in_n.jpg
- audit__test2_elbow_g.jpg
- audit__test2_elbow_n.jpg
- audit__test2_elbow_side_g.jpg
- audit__test2_elbow_side_n.jpg
- audit__test2_fore_in_g.jpg
- audit__test2_fore_in_n.jpg
- audit__test2_pit_g.jpg
- audit__test2_pit_low_g.jpg
- audit__test2_pit_low_n.jpg
- audit__test2_pit_n.jpg
- audit__test2_upper_in_g.jpg
- audit__test2_upper_in_n.jpg
- audit__test_elbow_g.jpg
- audit__test_elbow_n.jpg
- audit__test_elbow_side_g.jpg
- audit__test_elbow_side_n.jpg
- audit__test_fore_in_g.jpg
- audit__test_fore_in_n.jpg
- audit__test_pit_g.jpg
- audit__test_pit_low_g.jpg
- audit__test_pit_low_n.jpg
- audit__test_pit_n.jpg
- audit__test_upper_in_g.jpg
- audit__test_upper_in_n.jpg
- audit__z8_FL.jpg
- audit__z8_FL_g.jpg
- audit__z8_FR.jpg
- audit__z8_FR_g.jpg
- audit__z8_facing.jpg
- audit__z8_facing_g.jpg
- bar__25_upperarm_l.jpg
- bar__30_upperarm_r.jpg
- bar__98_zz_phlegyas.jpg
- bar__99_zz_combined.jpg
- diag_b3__A_import_bent.jpg
- diag_b3__A_import_rest.jpg
- diag_b3__B_cleared_bent.jpg
- diag_b3__B_cleared_rest.jpg
- diag_b3__C_nospec_bent.jpg
- diag_b3__C_nospec_rest.jpg
- godot_b3__00_rest_back.jpg
- godot_b3__01_bentL_back.jpg
- godot_b3__02_bentL_game.jpg
- godot_b3__03_l_out90_front.jpg
- godot_b3__04_l_out90_game.jpg
- godot_b3__05_l_out110_front.jpg
- godot_b3__06_l_out110_game.jpg
- godot_b3__07_l_up140_front.jpg
- godot_b3__08_l_up140_game.jpg
- godot_b3__09_r_out90_front.jpg
- godot_b3__10_r_out90_game.jpg
- godot_b3__11_r_out110_front.jpg
- godot_b3__12_r_out110_game.jpg
- godot_b3__13_r_up140_front.jpg
- godot_b3__14_r_up140_game.jpg
- godot_b4__00_rest_back.jpg
- godot_b4__01_bentL_back.jpg
- godot_b4__02_bentL_game.jpg
- godot_b4__03_l_out90_front.jpg
- godot_b4__04_l_out90_game.jpg
- godot_b4__05_l_out110_front.jpg
- godot_b4__06_l_out110_game.jpg
- godot_b4__07_l_up140_front.jpg
- godot_b4__08_l_up140_game.jpg
- godot_b4__09_r_out90_front.jpg
- godot_b4__10_r_out90_game.jpg
- godot_b4__11_r_out110_front.jpg
- godot_b4__12_r_out110_game.jpg
- godot_b4__13_r_up140_front.jpg
- godot_b4__14_r_up140_game.jpg
- godot_b4__15_l_roll80_out.jpg
- godot_b4__16_l_roll80_back.jpg
- godot_b4__17_l_roll80_front.jpg
- godot_b4__18_l_flex35_out.jpg
- godot_b4__19_l_flex35_back.jpg
- godot_b4__20_l_flex35_front.jpg
- godot_b4__21_l_side30_out.jpg
- godot_b4__22_l_side30_back.jpg
- godot_b4__23_l_side30_front.jpg
- godot_b4__24_r_roll80_out.jpg
- godot_b4__25_r_roll80_back.jpg
- godot_b4__26_r_roll80_front.jpg
- godot_b4__27_r_flex35_out.jpg
- godot_b4__28_r_flex35_back.jpg
- godot_b4__29_r_flex35_front.jpg
- godot_b4__30_r_side30_out.jpg
- godot_b4__31_r_side30_back.jpg
- godot_b4__32_r_side30_front.jpg
- report_A5.json
- wg__94_zz_weapon.jpg
- wg__97_zz_gait.jpg

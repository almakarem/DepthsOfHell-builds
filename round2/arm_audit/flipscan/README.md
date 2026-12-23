# Flipscan: single-frame WORLD-space arm flips, every Guardian clip (2026-12-23)

Read-only audit of origin/tripo-rigs ec8a6c43: 18 Guardians, every clip, both arms (Cerberus: the front legs, fleg chain), every 60 fps frame.
No Godot and no game commits.

Why: armfix_gideon_hoh found that Gideon HoH's swordcombo R flips the whole arm and blade 75-170 deg in one frame, at about 10 places. The existing gates miss it (the snaps gate measures the hand against the forearm, and they flip together), and the showcases missed it (GIFs at 30 fps or less).

## Method

- FK: arm_a's `Rig` (handoff/tools/arm_audit/arm_audit.py). All clips are keyed at exactly 1/60 s.
- Per frame, in the chest's frame (Cerberus: the `front` bone, so a body turn does not count), the step from the previous frame of:
  upper arm, forearm and hand world rotation; the held prop's line (handslot +Y, only while the slot is shown);
  the elbow pole (offset of the elbow from the shoulder-wrist line); the elbow az (forearm direction about the upper arm, from joint positions).
  Pole and az are flagged only at 60 < flex < 150 on both frames (undefined near straight and at full fold).
- FLAG: any step > 45 deg, or > 30 deg outside the strike windows (hit -0.20/+0.10 s, whoosh/swish -0.10/+0.10 s, as arm_a).
- Flagged frames are grouped into events (gap of 3 frames or less). Class, on the bone with the largest step:
  - **FLIP**: returns within 1-3 frames (there and back: an IK branch picked on single frames);
  - **CHATTER**: 3 or more frames over 45 that go back and forth (net under 0.6 x path): branch chatter or a roll spin;
  - **HOLD**: returns after 4-12 frames;
  - **SNAP**: does not return, and is an impulse (at least 2.5 x the median of its neighbours): a one-frame switch that stays;
  - **SWING**: does not return, smooth: a fast swing that continues.
- Strips: for every event of 45 deg or more, and the worst event of every flagged clip-arm, every frame around it in Blender
  (Workbench, real textures, held props attached with gmoves.attach_held): the game camera (38 deg pitch, zoom 8, native 1080p pixels) shown x2,
  a view 45 deg toward the arm's side x2, and a 480 px close-up of the arm and its prop. Red border = flagged frame, yellow = strike window.
  Each strip was then checked by eye: **YES** = a visible flip or pop, **SUBTLE** = visible when looked for, small at game scale or
  under the clip-start crossfade, **NO** = reads as a fast but continuous motion.

## Calibration: gideon_hoh swordcombo R (the reference)

Expected flips at about f19-21, f52-58, f66-74, f122, f138-151. Found:

| event | class | worst | by eye |
|---|---|---|---|
| f19-21 | SNAP | upper 128 @ f20 | YES |
| f33-37 | CHATTER (in strike) | 165 @ f37 | YES |
| f53-58 | CHATTER | hand 156 @ f57 | YES |
| f67-74 | CHATTER | upper 169 @ f72 | YES |
| f122-123 | FLIP, reverts in 1 | upper 157 @ f122 | YES |
| f138-151 | CHATTER (roll spin, 11 frames over 45) | upper 124 @ f148 | YES |
| f90-92 | HOLD | fore 49 | NO (fast overhead wind-up) |
| f14 | SWING | hand 37 | not drawn |

The L arm is clean. All 5 expected places are found; one more (f33-37) is inside the strike window.
In the data these flips happen while the arm passes nearly straight (flex 14-50): the IK has no stable roll there, so the whole arm
rolls 120-170 deg about its own line and the blade turns over with it.

## Findings

- **Real, visible flips (YES)**: gideon_hoh swordcombo R (6 places, above); evelyn combo R f49-50 (sword jumps to the face and back, hand 122);
  evelyn_judged verdict R f65 (one-frame snap into the plant, fore 69); cerberus death R f51 (front leg folds in one frame, paw 147, fore 144).
- **SUBTLE**: ravus cuts R f38-39 (sabre rolls about 160 deg about its line); gideon stagger R f48 (a stall-jump-stall hitch, 46);
  inquisitor roar R f1-2 and gorger roar R f1 (one-frame wrist flip at the clip start); the gorger L lead-in ham tip at f6 in 8 clips
  (arm_a's known item); Cerberus paw curls at the run/rush/lap loop ends and the run/rush R f5 landing (arm_a's known item); bell_ringer death R f5 (bell slot tips 50).
- **Clean** (no flagged frame in any clip, either arm): aria, isaac, lilith, olivier.
- Everything else flagged reads as a fast continuous swing (lazarus chop R 91, malakar march R 69, lucia dive R 52, abbess hook, and so on).
- Arm-fix workers already exist for evelyn, evelyn_judged, gideon_hoh, ravus, lucia and inquisitor: fold their rows below into those fixes
  (lucia's only event is NO; inquisitor's roar R f1 is SUBTLE).

Recommendation: run this world-space check (tools/flipscan.py) as a gate on every arm fix, next to the snaps gate; the snaps gate
cannot see a flip of the whole arm.

Tools (in tools/): flipscan.py (scan; `python flipscan.py GID --root <tripo-rigs checkout> --out DIR`), dump.py (per-frame steps of
one clip and arm), pick.py (strip jobs), flip_rend.py (Blender renders), flip_strip.py (strips). They import arm_audit.py from
handoff/tools/arm_audit/.


## Per Guardian

| Guardian | arm-fix worker | flagged clip-arms | events | classes | strips YES | strips SUBTLE | full table |
|---|---|---|---|---|---|---|---|
| abbess |  | 1 | 1 | SWING 1 | 0 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/abbess/abbess_flips.txt) |
| aria |  | 0 | 0 | - | 0 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/aria/aria_flips.txt) |
| bell_ringer |  | 2 | 2 | SNAP 1, SWING 1 | 0 | 1 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/bell_ringer/bell_ringer_flips.txt) |
| cerberus |  | 12 | 15 | FLIP 2, SNAP 13 | 1 | 8 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_flips.txt) |
| evelyn | yes | 1 | 2 | HOLD 1, SNAP 1 | 1 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/evelyn/evelyn_flips.txt) |
| evelyn_judged | yes | 2 | 2 | SNAP 2 | 1 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/evelyn_judged/evelyn_judged_flips.txt) |
| gideon |  | 4 | 4 | HOLD 1, SNAP 2, SWING 1 | 0 | 1 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon/gideon_flips.txt) |
| gideon_hoh | yes | 2 | 9 | CHATTER 4, FLIP 1, HOLD 1, SNAP 2, SWING 1 | 6 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon_hoh/gideon_hoh_flips.txt) |
| gorger |  | 9 | 10 | FLIP 7, SNAP 3 | 0 | 8 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gorger/gorger_flips.txt) |
| inquisitor | yes | 2 | 2 | SNAP 1, SWING 1 | 0 | 1 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/inquisitor/inquisitor_flips.txt) |
| isaac |  | 0 | 0 | - | 0 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/isaac/isaac_flips.txt) |
| lazarus |  | 3 | 5 | SNAP 1, SWING 4 | 0 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/lazarus/lazarus_flips.txt) |
| lazarus_chained |  | 1 | 2 | SWING 2 | 0 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/lazarus_chained/lazarus_chained_flips.txt) |
| lilith |  | 0 | 0 | - | 0 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/lilith/lilith_flips.txt) |
| lucia | yes | 1 | 1 | FLIP 1 | 0 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/lucia/lucia_flips.txt) |
| malakar |  | 6 | 8 | FLIP 1, HOLD 1, SNAP 5, SWING 1 | 0 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/malakar/malakar_flips.txt) |
| olivier |  | 0 | 0 | - | 0 | 0 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/olivier/olivier_flips.txt) |
| ravus | yes | 1 | 1 | HOLD 1 | 0 | 1 | [table](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/ravus/ravus_flips.txt) |

## Every flagged clip and arm

Events: frames, class, bone with the largest step, degrees@jump frame, frames to revert, IN = inside a strike window. Strips: every 60 fps frame around the event (rows: game camera x2, side 45 deg x2, close-up); verdict by eye.

| Guardian | clip | arm | flagged frames | events | strips (by-eye verdict) |
|---|---|---|---|---|---|
| abbess | hook | R | 2 | f53-54 SWING hand 36@f53 | [f053-054](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/abbess/abbess_hook_r_f053-054.jpg) **NO**: crozier twirl: turns over smoothly in 3 frames (36/frame), reads as a fast spin |
| bell_ringer | death | R | 1 | f5 SNAP prop 50@f5 IN | [f005-005](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/bell_ringer/bell_ringer_death_r_f005-005.jpg) **SUBTLE**: bell tips about 50 deg in one frame as the death starts (handslot key only, the hand does not move), then keeps swinging |
| bell_ringer | lash | L | 1 | f32 SWING hand 46@f32 IN | [f032-032](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/bell_ringer/bell_ringer_lash_l_f032-032.jpg) **NO**: empty L hand flung up, continuous |
| cerberus | death | R | 1 | f51 SNAP hand 147@f51 | [f051-051](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_death_r_f051-051.jpg) **YES**: R front leg folds from standing (flex 105) to tucked (flex 33) in ONE frame (paw 147, fore 144) and stays: a pop in the collapse |
| cerberus | land | L | 1 | f3 SNAP hand 33@f3 | [f003-003](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_land_l_f003-003.jpg) **NO**: 33 deg paw settle at the landing (not viewed alone; same step as R) |
| cerberus | land | R | 1 | f3 SNAP hand 33@f3 | [f003-003](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_land_r_f003-003.jpg) **NO**: 33 deg paw settle at the landing |
| cerberus | lap | L | 1 | f24 SNAP fore 50@f24 | [f024-024](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_lap_l_f024-024.jpg) **SUBTLE**: paw lifts and curls on the last 2 frames of the 26-frame burst gallop (fore 50); tiny at game scale |
| cerberus | lap | R | 1 | f25 SNAP hand 53@f25 | [f025-025](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_lap_r_f025-025.jpg) **SUBTLE**: paw curls up on the last frame (paw 53); tiny at game scale |
| cerberus | maul | L | 2 | f13-14 SNAP fore 51@f13 | [f013-014](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_maul_l_f013-014.jpg) **NO**: paw raised for the swipe, continuous |
| cerberus | pounce | L | 1 | f65 SNAP hand 34@f65 | [f065-065](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_pounce_l_f065-065.jpg) **NO**: paws plant on the landing, smooth |
| cerberus | pounce | R | 1 | f65 SNAP hand 34@f65 | [f065-065](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_pounce_r_f065-065.jpg) **NO**: paws plant on the landing, smooth |
| cerberus | run | L | 2 | f34-36 FLIP hand 77@f34 rev2 | [f034-036](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_run_l_f034-036.jpg) **SUBTLE**: 2-frame paw curl (pads up) at the loop end, there and back (paw 77, reverts in 2): arm_a's known Cerberus minor |
| cerberus | run | R | 2 | f5 SNAP hand 66@f5; f36 SNAP hand 47@f36 | [f005-005](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_run_r_f005-005.jpg) **SUBTLE**: the lifted, curled paw lands flat in one frame (paw 66, paw only); tiny at game scale<br>[f036-036](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_run_r_f036-036.jpg) **SUBTLE**: same loop-end paw curl as run L (not viewed alone) |
| cerberus | rush | L | 3 | f9 SNAP hand 30@f9; f36-38 FLIP hand 92@f36 rev2 | [f036-038](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_rush_l_f036-038.jpg) **SUBTLE**: 2-frame paw curl at the loop end (paw 92, reverts in 2), same as run |
| cerberus | rush | R | 2 | f5 SNAP hand 61@f5; f38 SNAP hand 53@f38 | [f005-005](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_rush_r_f005-005.jpg) **SUBTLE**: same paw landing snap as run R f5 (not viewed alone)<br>[f038-038](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/cerberus/cerberus_rush_r_f038-038.jpg) **SUBTLE**: same loop-end paw curl as rush L (not viewed alone) |
| evelyn | combo | R | 3 | f49-50 HOLD hand 122@f50 rev6 IN; f81 SNAP hand 47@f81 IN | [f049-050](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/evelyn/evelyn_combo_r_f049-050.jpg) **YES**: sword jumps to her right side and up at the face and back (hand 122, fore 94, prop 102, az 163), inside the strike; the known armfix item<br>[f081-081](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/evelyn/evelyn_combo_r_f081-081.jpg) **NO**: continuous fast swing (hand 47) |
| evelyn_judged | twohand | R | 1 | f104 SNAP fore 48@f104 IN | [f104-104](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/evelyn_judged/evelyn_judged_twohand_r_f104-104.jpg) **NO**: the same plant spread over about 3 frames (fore 48); reads natural |
| evelyn_judged | verdict | R | 1 | f65 SNAP fore 69@f65 IN | [f065-065](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/evelyn_judged/evelyn_judged_verdict_r_f065-065.jpg) **YES**: one-frame snap into the plant (fore 69, hand 49) that stays: the known whip into the plant |
| gideon | kneel | L | 1 | f51 SNAP fore 34@f51 | [f051-051](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon/gideon_kneel_l_f051-051.jpg) **NO**: shield turns over as he kneels, continuous (fore 34) |
| gideon | shieldwall_bash | R | 1 | f60 SNAP upper 33@f60 | [f060-060](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon/gideon_shieldwall_bash_r_f060-060.jpg) **NO**: quick sword raise that settles (upper 33) |
| gideon | stagger | R | 1 | f48 HOLD upper 46@f48 rev4 | [f048-048](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon/gideon_stagger_r_f048-048.jpg) **SUBTLE**: hitch, not a branch flip: the straight sword arm (flex 18) moves 18/frame, stalls on f47 (3), jumps 46 on f48, stalls on f49 (1): the sword goes from out-left to down in one frame |
| gideon | vigil | L | 2 | f42-43 SWING hand 32@f43 | [f042-043](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon/gideon_vigil_l_f042-043.jpg) **NO**: shield arm; the shield barely moves on screen |
| gideon_hoh | shieldthrow | R | 2 | f39-40 SNAP fore 53@f40 IN | [f039-040](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon_hoh/gideon_hoh_shieldthrow_r_f039-040.jpg) **NO**: empty R arm counter-swing during the throw (fore 53), natural |
| gideon_hoh | swordcombo | R | 37 | f14 SWING hand 37@f14; f19-21 SNAP upper 128@f20; f33-37 CHATTER upper 165@f37 IN; f53-58 CHATTER hand 156@f57 rev11; f67-74 CHATTER upper 169@f72 rev1 IN; f90-92 HOLD fore 49@f91 rev9; f122-123 FLIP upper 157@f122 rev1; f138-151 CHATTER upper 124@f148 rev2 | [f019-021](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon_hoh/gideon_hoh_swordcombo_r_f019-021.jpg) **YES**: blade jumps from long down-left to hidden to up-right in one frame (upper 128 at f20)<br>[f033-037](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon_hoh/gideon_hoh_swordcombo_r_f033-037.jpg) **YES**: inside the strike: the arm rolls and the blade pops every frame (165 at f37)<br>[f053-058](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon_hoh/gideon_hoh_swordcombo_r_f053-058.jpg) **YES**: blade direction changes every frame (hand 156 at f57)<br>[f067-074](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon_hoh/gideon_hoh_swordcombo_r_f067-074.jpg) **YES**: blade flicks f72-74 (upper 169 at f72)<br>[f090-092](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon_hoh/gideon_hoh_swordcombo_r_f090-092.jpg) **NO**: smooth fast overhead wind-up (fore 49)<br>[f122-123](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon_hoh/gideon_hoh_swordcombo_r_f122-123.jpg) **YES**: the arm rolls dark and the sword jumps horizontal for one frame and back (upper 157, reverts in 1)<br>[f138-151](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gideon_hoh/gideon_hoh_swordcombo_r_f138-151.jpg) **YES**: blade length and direction jitter for about 8 frames: a roll spin (upper 124 at f148) |
| gorger | chop | L | 1 | f6 FLIP hand 30@f6 rev1 | [f006-006](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gorger/gorger_chop_l_f006-006.jpg) **SUBTLE**: one-frame ham tip on f6 (tips in toward the belly, back on f7): arm_a's known L lead-in, inside the crossfade |
| gorger | club | L | 1 | f7 SNAP hand 30@f7 | [f007-007](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gorger/gorger_club_l_f007-007.jpg) **SUBTLE**: same one-frame ham tip on f6 |
| gorger | devour | L | 1 | f6 FLIP hand 30@f6 rev1 | [f006-006](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gorger/gorger_devour_l_f006-006.jpg) **SUBTLE**: shared L lead-in: the same one-frame ham tip |
| gorger | feast | L | 1 | f6 FLIP hand 30@f6 rev1 | [f006-006](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gorger/gorger_feast_l_f006-006.jpg) **SUBTLE**: shared L lead-in: the same one-frame ham tip |
| gorger | forks | L | 3 | f7 SNAP hand 33@f7; f91-92 SNAP hand 58@f91 IN | [f091-092](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gorger/gorger_forks_l_f091-092.jpg) **NO**: meat arm flung out sideways, continuous (hand 58) |
| gorger | rats | L | 1 | f6 FLIP hand 31@f6 rev1 | [f006-006](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gorger/gorger_rats_l_f006-006.jpg) **SUBTLE**: shared L lead-in: the same one-frame ham tip |
| gorger | retch | L | 1 | f6 FLIP hand 30@f6 rev1 | [f006-006](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gorger/gorger_retch_l_f006-006.jpg) **SUBTLE**: shared L lead-in: the same one-frame ham tip |
| gorger | roar | L | 1 | f6 FLIP hand 30@f6 rev1 | [f006-006](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gorger/gorger_roar_l_f006-006.jpg) **SUBTLE**: shared L lead-in: the same one-frame ham tip |
| gorger | roar | R | 1 | f1 FLIP hand 31@f1 rev1 | [f001-001](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/gorger/gorger_roar_r_f001-001.jpg) **SUBTLE**: cleaver tips about 45 deg inward on f1 and back on f2 (clip start; the crossfade likely hides it) |
| inquisitor | roar | R | 1 | f2 SNAP hand 30@f2 | [f002-002](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/inquisitor/inquisitor_roar_r_f002-002.jpg) **SUBTLE**: one-frame wrist flip on f1: hand 30 there (f1) and 30 back (f2); the hammer jumps toward the camera for one frame (clip start; likely under the crossfade) |
| inquisitor | shackle | L | 4 | f84-87 SWING prop 38@f85 | [f084-087](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/inquisitor/inquisitor_shackle_l_f084-087.jpg) **NO**: shackle hand lifts steadily (prop 38) |
| lazarus | chop | R | 3 | f38-40 SNAP hand 91@f39 IN | [f038-040](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/lazarus/lazarus_chop_r_f038-040.jpg) **NO**: continuous fast chop: overhead, out left, down-left, at the leg (hand 91; the elbow extends 120 to 5) |
| lazarus | emerge | L | 9 | f31-33 SWING hand 37@f31; f68-73 SWING hand 50@f71 | [f068-073](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/lazarus/lazarus_emerge_l_f068-073.jpg) **NO**: shield turns from edge-on to flat over 5 frames, smooth (50/frame) |
| lazarus | graves | L | 7 | f48-49 SWING hand 52@f48 IN; f99-103 SWING hand 36@f101 | [f048-049](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/lazarus/lazarus_graves_l_f048-049.jpg) **NO**: shield arm raised fast, continuous (52) |
| lazarus_chained | emerge | L | 9 | f31-33 SWING hand 36@f31; f68-73 SWING hand 50@f71 | [f068-073](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/lazarus_chained/lazarus_chained_emerge_l_f068-073.jpg) **NO**: same clip data as lazarus emerge: smooth shield turn |
| lucia | dive | R | 2 | f44-45 FLIP hand 52@f45 rev3 IN | [f044-045](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/lucia/lucia_dive_r_f044-045.jpg) **NO**: fast swing that settles (hand 52) |
| malakar | block | L | 3 | f3 SNAP hand 66@f3; f7-8 HOLD fore 45@f8 rev11 | [f003-003](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/malakar/malakar_block_l_f003-003.jpg) **NO**: L hand comes from the hip to the haft (straight arm, hand 66): a fast grab |
| malakar | block | R | 2 | f3-4 SNAP fore 36@f4 | [f003-004](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/malakar/malakar_block_r_f003-004.jpg) **NO**: axe brought across the body, continuous |
| malakar | chop | L | 5 | f14-15 FLIP fore 50@f15 rev1 IN; f121-123 SWING fore 37@f122 | [f014-015](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/malakar/malakar_chop_l_f014-015.jpg) **NO**: smooth axe raise |
| malakar | march | L | 1 | f53 SNAP hand 49@f53 IN | [f053-053](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/malakar/malakar_march_l_f053-053.jpg) **NO**: L hand regrips the haft during the chop, continuous |
| malakar | march | R | 2 | f52-53 SNAP hand 69@f53 IN | [f052-053](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/malakar/malakar_march_r_f052-053.jpg) **NO**: overhead chop: the axe goes from overhead to the floor in 2 frames, one direction (hand 69) |
| malakar | sweep | L | 1 | f50 SNAP hand 64@f50 IN | [f050-050](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/malakar/malakar_sweep_l_f050-050.jpg) **NO**: axe sweeps left, down, right: continuous |
| ravus | cuts | R | 2 | f38-39 HOLD hand 102@f39 rev8 IN | [f038-039](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan/ravus/ravus_cuts_r_f038-039.jpg) **SUBTLE**: the sabre rolls about 160 deg about its own line (hand 102, prop line only 24): the curve and knuckle-bow flip side, then come back |

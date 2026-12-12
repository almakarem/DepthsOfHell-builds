# Olivier gate B, bake k19: NOT READY (round-2 review flags fixed, prop_gate and strut still open)

Branch tripo-rigs-olivier (DoH_rigs_ol), commit 6f07f5d. Not merged.
Commits this round: 6128c64 (WIP k12, swinging pans), 0f9d182 (k16), a5b039d (k17), 6f07f5d (k19, final).

## Clips (60 fps)
idle 3.6 s loop, walk 1.5 loop, glide 1.1, turn 0.9, hit 0.5, stagger 1.6, sweep 2.0 (beats at 0.36 and 0.66), slam 2.0 (0.46), hook 1.8 (0.4), coins 1.7 (0.48), interest 2.4 (0.5), judgement 3.2 (0.42, held until 0.86), ledger 2.6 (flicks at 0.36, 0.56 and 0.76), tithe 1.8 (point 0.42, snap 0.7), phase 2.4 (0.44), death 3.0.

## Round-2 review flags
- **Death (fixed).** Root cause: the skinned Balance glb carries the importer's 1 m bone-shape Icosphere, and held_pts() counted it as part of the prop. That put the fallen Balance's floor target 1.17 m up, and it also skewed the held-prop tip clearance. Now only the skinned mesh counts. The Balance now falls at 0.03-0.17 and lies at (-1.45, 0.15), head back and out behind his right side, clear of where he folds. It bounces twice (the clatter), and the pans settle flat at 0.11-0.17. The ledger drops at 0.20-0.38.
- **Slam, both hands (fixed by the numbers, still slightly open in close-ups).** The open hand was his left, which drifted 10-60 cm off the pole between keys. A new per-frame pass, two_l, sets the left fist on the pole at the point nearest his left shoulder. In the windup and recovery it turns the pole toward his reach when needed, and it backs off toward the keyed arm before going past a cap. The windup pole is also nearer his centre (sl_rx -0.16). Measured (W/gprobe.py): the left fingertips are 2-4 cm from the pole axis over f18-42 and f54-102, the same as the right fist, and both curl symmetrically to the full grip. At the edges of the window (f6, f48, f108) the hand is still 9-28 cm off. In the up_game close-up the left fingers still read a little open.
- **Stowed Balance (fixed).** The stow is now hips pos [-0.82, 0.5, 0.0], rot [8, 90, 0]: it leans in at his right hip with its foot on the floor (the reviewer confirmed this on k16).
- **Interest chains (fixed).** The arm is held further out (ci_u, ci_tl 0.4) and arm_clear was added. Balance-to-head clearance went from 0.7 cm to 17.7 cm. The pans hang, with a stronger sway.
- **Judgement (fixed).** The pans sway (two periods), with the swing capped at 45 deg. The ledger stays in its cradle the whole clip, so the end pop and the pale-side flip are gone. Raising it out of the cradle put it into his face (k17 head 0.000).
- **Stagger (fixed).** The pan swing is capped at 35 deg in this clip, so no pan rides up near the top of the pole (checked at f6-18).
- **Phase (fixed).** The Balance is aimed upright with foot_set during the stamp. The ledger stays cradled, which also removes the pale-side flip.
- **Lookalikes (improved).** Tithe point: turn -24, lean 12, wider wings. Hook thrust: lunge 19. Silhouette IoU went from 0.61 to 0.57 for ledger vs tithe, 0.58 to 0.54 for sweep vs hook, and 0.565 to 0.543 for hook vs coins.

## Gates on k19 (gates_k19.txt; every frame)
- **olgate.** Head clearance is 8 cm or more for every prop in every clip (under8 0 everywhere). The smallest is hook at 8.3 cm. Past-cap frames:
  - ledger arm_in.r: 18 frames at 31-32 deg against a cap of 30 (the writing arm);
  - slam arm_across.l: 2 frames;
  - every other clip: 0.
- **Knee and hip.** Knee max 58 (cap 60). Hip forward max 35 (cap 35).
- **Floor.** FLOOR_TOTAL 0 (prop_gate).
- **Silhouettes.** No pair is above 0.85. The top attack pair is idle vs ledger flick at 0.695. Idle vs walk is 0.837 (the locomotion pair). The keys tool's own most-alike pair is 0.845.
- **Godot.** Import is clean. All 10 groups (guardian_tripo, joint_lock, held_stow, pan_springs, skinning, mob_models, guardian_death_props, own_clips_only, clip_events, spring_jumps) PASSED with --retries 0: 423 ok, 0 Parse Error, 0 SCRIPT ERROR (godot_tests_k19.log). The Godot keyframe stills are from k17 (godot_keyframes_k17.jpg). k19 differs from k17 only in the judgement and phase ledger and the ledger turn.
- **OPEN: prop_gate THROUGH is not 0.**
  - Balance through his own forearm (the bell sleeve round the fist): 50-780 faces in coins, hit, hook (782), interest, judgement, phase, slam, stagger, sweep and death. This is the older open item 1.
  - Balance through skirt_legs: slam 617 @56, sweep 552 @81, phase 252, stagger 145.
  - Slam Balance through hand_l and arm_l: the second fist round the pole, 671 and 316 faces.
  - Death ledger through skirt_legs: 1586 @36, while it is still falling from the cradle.
  - Ledger open book through the writing arm: 693 faces. Through his own forearm: 684 faces. Quill through its own sleeve: 190-310 faces.
  - Hair lock and forearm: 4-5 faces.
  - Glide, turn and walk are clean.
- **OPEN: strut (wing tool from Lucia).** 5597 poses over 0.25 m, max 0.59 m. The tool was not tuned for four wings, and this was not looked into.
- **OPEN: limb.** arm_l against the trunk is about 5 cm in every cradle frame. That is the cradle arm against his chest, by design. wing against head is about 2 cm.
- **OPEN: pops.** The hand or handslot jumps 0.3 m per frame on the strike frames of slam, stagger and phase, and death shows 0.14-0.17 m at f124. Not reviewed.
- **Slide.** Glide's right foot slides 18 cm (it is a dash), and death has small slides.

## Known limits
- Tithe and phase cannot swap the open ledger for the closed one mid-clip; that needs a timed swap when it is wired.
- In the game, DroppedProps does the death drop (the handslot positions are stripped by own_clips). The Blender data now lands the Balance too.
- The pans are on chain springs (pan_swing.py keys per clip plus hero_springs "pan"). pan_swing must be re-run after every bake.

Evidence:
- cs/ (every 6 frames, z12 / z8 / up_game)
- silhouettes.jpg and siliou.txt
- check_judgement_death_stagger_k17.jpg
- godot_keyframes_k17.jpg
- gates_k19.txt
- godot_tests_k19.log

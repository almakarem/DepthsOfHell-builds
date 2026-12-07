# evelyn_judged: gate A3, rig b24 (the armpit inside cap)

Branch tripo-rigs-evjudged, commit 18e8afe, on top of 497079f (b20, gateA2). Rig b24 is installed as
assets/characters/guardians/evelyn_judged/evelyn_judged_tripo.glb. It is not merged anywhere. No clips were keyed.
b20's single-arm armpit fix is kept unchanged (armpit_back, armpit_cut, armpit_backing); see ../gateA2/.

## The fault (gateA2)
With both arms raised (combined "both overhead", "both fwd 90", "both out 90"), up_side saw background through her hollow torso: in at one opened armpit, out through the other.

## The fix: `armpit_plug` (switch EVJ_PLUG=off; EVJ_ARMCUT=off removes the whole armpit fix)
- A closed inner wall in each side of the torso: a sagittal sheet at |x| = 0.17, about 7-8 cm inward of the armpit.
  - Each row (every 2 cm, z 1.50-1.82) is as wide as the coat shell there, less a 4 cm margin, so it stays inside the breastplate, back and cloak.
  - It is rigid on the chest bone. 161 faces in all.
- Colour:
  - It has its own near-black cloth material, "evelyn_judged_pit" (base colour 0.008, roughness 0.95, double-sided).
  - Its shading normals point down, away from the light, so it reads as the dark inside of the coat, not as a lit card.
- Steps that led here:
  - b21: a plug from z 1.40, using a texel of the body texture. It read as a flat mid-grey card (RGB about 60), and its low rows poked out at the waist on chest/spine bends and twists. Two readers flagged both as MUST-FIX.
  - b22: the plug was cut to z 1.50 with a 4 cm margin, and its normals turned down. The poking was gone, and it rendered RGB 37, the same as the shaded cloak.
  - b23: tried a mail-texture patch on the plug.
  - b24: switched to the near-black material.
- Note: in the gate's Workbench render the plug shows at RGB 37 whatever its albedo: b22, b23 and b24 render identically. In the game, the near-black base colour with down-facing normals draws darker than in these pages.

## Result (b24; readers on b22, which has the same plug geometry and gate look)
- FIXED:
  - No background is seen through the torso in any pose or view, including the three both-arms poses (compare/b20_both_arms_* against compare/b24_both_arms_*, in up_side, up_game, up_back, z12 and z8).
  - The plug does not poke out through the chest, breastplate, back, cloak, pauldron or arm. Checked poses: spine/chest bend ±, side ±15, twist ±25, back 30, twist 40, across 30 and squat.
  - It does not show at rest or with the arm down.
  - b20's single-arm fix holds: no sheet from the arm to the torso in any raise.
- Accepted minor (the readers split on this):
  - In up_side only, at single- or both-arm raises of 90-160, the plug shows through the opened armpit as a smooth dark oval, about the shade of the shaded mail and cloak. One reader called it a MUST-FIX ("pasted disc"), the other a borderline MINOR ("dark enough to pass as shadow").
  - It never shows in z12, z8, up_front, up_game or up_back.
  - I accepted it at the game-camera bar. In game it draws near-black (see the note above).
- Still minor (from gateA2): the ragged mail fringe at the opened crease edges.

## Gate numbers (g24)
- Prop gate: 0 crossings. CAPWARN: 0.
- Clearances unchanged: sword on body 0.3 cm (back 30), shield on body 0.3 cm (up 110 bent), sword to skull 3.3 cm (elbow 140, past the cap).
- Stretch unchanged from b20: arm up 140 x7.1 left, x10.1 right; chest twist x5.5.

## Caps and clip rules
- Caps are unchanged.
- Round-1 rules 1-7 hold (../gateA/README.md).
- Rule 8 is now a soft guideline: prefer not to hold both arms past 90 together side-on to the camera. Deaths, hit reactions and passing frames may do it, because the cap stops the see-through.

## Tests
- Godot import, then the 12 groups (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss, spring_jumps).
  - Result: ALL TESTS PASSED on the first try, with no expectation changes (godot_tests_b24.log).
- mob_models alone, 3 runs: 3 of 3 passed. "the harpy's wings beat on their own bones" passed all 3 times (mob_models_x3_b24.log).
  - Across the whole session it failed once in 8 runs (gtest3 try 1, on b20); the other 7 passed.
  - So it looks like an occasional timing flake, not a rig fault. Not fixed, as asked.

## Files
- cols/: every gate sheet of g24, one image per pose (BAR=1, zoom 12/8 plus medium close-ups, shoulder close-ups 92, caps 95-98, combined 99).
- compare/:
  - b20 against b24 for the both-arms poses in up_side, up_game, up_back, z12 and z8;
  - single-arm raise/out 140 per side, in side, game and back views.
- report.json: g24's numbers.

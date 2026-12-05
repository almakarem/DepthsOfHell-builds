# Lazarus clips, gate B (rig A9 build i4, tripo-rigs-lazarus 5a9ddd8)

All 18 clips re-keyed on the passing rig (gate A9, cbe7926 + 75e9428) and installed
(`assets/characters/guardians/lazarus/lazarus_clips.glb`). Not merged into tripo-rigs.

## Contents
- `pages/gB_<clip>_pNN.jpg`: every 8th frame (60 fps) of every clip, the death every frame.
  Columns: game camera at zoom 12 and zoom 8 (the game's pixels x2.5), then medium
  close-ups of the whole upper body (up_) and lower body (lo_) from the front, the game
  camera, his right side and the back.
- `lazarus_clips_review.mp4`: every clip at 30 fps, game camera and front side by side.
- `ingame/`: an in-game take with sound (guardian_fight, zoom 8, full volume, his own moves chop, guard, toss, roots, burrow, charge, graves, whirl, a hit and the death).
- `proof/`: the numbers (below).

## Items

1. **Shield wrist (~140 deg against the 60 cap): FIXED.** Two causes:
   - The arm solver used Lazarus's 3.7 cm `lowerarm` stub (A8 radius roll) as the
     forearm, so every hold was a straight arm reaching for a target it could not get
     to. `gmoves.two_bone` now uses the elbow to the hand's head.
   - The shield mount folded the hand back on itself, and showed the board's back
     (grip, handles and his fist) to the front. New mount (mob_models held[1]):
     rot [180, 0, 0], pos [0.0211, 0.0678, 0.1489] (Godot YXZ = Blender ZXY;
     a turn about X reads the same in both). The fist is on the wrapped grip behind
     the board and the planked front faces out.
   - The holds are strapped: the board is square to the forearm, so the wrist reads
     4-10 deg in every shield hold (rest 7). Proof: `proof/caps_scan_every_frame.txt`;
     `proof/shield_before_after.jpg`. The cap was not raised.
   - Where it sits: before his chest, the top at his collarbone (the approved look had
     it at the chin; one hand-width lower now so it clears his jaw in the idle's look
     round, prop gate rule).
2. **CAPWARN 0: FIXED.** The bake prints no CAPWARN (`proof/bake_capwarn_count.txt` = 0).
   Every 60 fps frame of every clip was also measured on the body: 0 frames past any cap
   (`proof/caps_scan_every_frame.txt`, slack 1 deg). Two causes besides the solver:
   - The radius-roll drive overwrote the forearm's roll each time a stored frame was
     driven again (the clip smoothing and the stance pass do that every frame). Block lost
     ~60 deg of roll and the board went edge-on. It now adds to the stored roll.
   - The forearm roll could come out as +115 in one key and -115 in the next, so the
     board swept through his chest between them. It is now found from one side.
3. **60 fps prop gate, 0 crossings: FIXED.** prop_gate.py on every frame of all 18 clips:
   no crossings of shield or axe with the head, torso, skirt/legs, either arm or hand, or
   each other (`proof/prop_gate_60fps_summary.txt`, `proof/pg19_*.json`).
4. **Death, feet planted until the hip lands: FIXED.** His knees go and each foot stays
   where it stood, rolling up onto its ball. The body is carried over the feet, and the
   hips land at f106. The feet then stay planted, toes tucked, lying face down.
   `proof/death_feet_per_frame.txt`: worst foot slide 0.1 cm (left), 0.9 cm (right) a
   frame. The right toe lifts 8 cm as he lays out (f84-106) without sliding. He now
   lies on the floor: hips 0.25-0.28 m, against 0.50 before. His belt's spring tassels
   had held him up, and his feet had been on their tips.
5. **Events: FIXED.** `data/guardian_events/lazarus.json` regenerated from the new clips
   (death: drop, bounce, 6 floor, scuffs; chop/toss: hit, whoosh, steps).
6. **Godot import + the ten tests: PASS** (`proof/godot_tests.log`, ALL TESTS PASSED,
   352 ok). No .import files or rewritten textures committed.
7. **Gate B pages, review video, in-game take: DONE** (above).

## My pass at the bar
- Checked by the gates on every 60 fps frame (caps, props against body and each other,
  the death's feet), by key-frame renders of all 18 clips at the game camera and front,
  by the chop and death pages, and by the in-game take (all his moves, a hit, the death).
  Not every page was looked at tile by tile: the reviewer should page through
  `pages/`. The fixes made while checking
  (each re-gated): the charge's axe now rides up at his shoulder (it hung beside
  his knee and its head went through it). The roar's flung arms are a little shorter
  (the straight arm bent the wrist past its cap). The emerge's raised shield now uses
  the graves' hold (coming down from overhead, the elbow folded shut for 2 frames).
  Toss swings the shield out first (the falling axe crossed it).
- Accepted minor: the death's planted right toe lifts 8 cm (no slide) in the last 20
  frames of the fall.
- NOT FIXED, to check in the take: lying face down, his belt's two spring tassels are
  keyed hanging straight down and dip up to 24 cm under the floor in Blender (left out
  of the lift so they no longer hold his body up). In game they are spring bones. They
  are small and under his body at the game camera.
- The death carries his body about 1.6 m forward over
  his planted feet (he falls full length ahead of where he stood).
- Changed from the approved look, on purpose: the board's FRONT now faces the enemy (it
  showed its back with his fist on it), and the board sits a hand lower in the idle.

## How it was made
`GM_BODY=<i4> GM_OUT=<out> CAPWARN=1 blender -P tools/character_fit/gmoves_c1.py -- lazarus`.
New env switches (all on by default) are named in the commit and in the code: LAZ_SHIELD_FLIP, LAZ_STRAP,
LAZ_ROLL_PRE, LAZ_SHIELD_WRIST, LAZ_SHIELD_ROLL, LAZ_SHIELD_BACK, LAZ_SH, LAZ_AXE,
LAZ_LIFT_FREE, LAZ_DPLANT, LAZ_DCUT, LAZ_DWRATE, LAZ_INSTEP, LAZ_LOWER. GM_ONLY=clip,.. bakes only those.

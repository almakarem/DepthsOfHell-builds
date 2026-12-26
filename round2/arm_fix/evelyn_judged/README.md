# Evelyn Judged arm fix, final: lunge, bound, sealslam, twohand and verdict R, and the black patch in her right vambrace (branch arm-fix-evelyn_judged)

Handoff item 3 (arm_fix_20261223.md) asked for two things:
- spread the verdict whip at f58-70 over more frames;
- re-key, with no exemptions, the inverted right elbows in twohand, bound, lunge, sealslam and verdict.

This README covers all five clips and replaces the set-1 README in this folder.

Before = tripo-rigs ec8a6c43. After = branch arm-fix-evelyn_judged 1b464e4308f3979620090b033d59d481a1650a78
(`assets/characters/guardians/evelyn_judged/evelyn_judged_clips.glb`, md5 3268d05d, and her mesh
`evelyn_judged_tripo.glb`, md5 c8c22394).
The versions before this one: 6a7755fe (the vambrace fix, before the finger fix below) and a168a394 (round 5).

## What changed since a168a394
- **twohand is the only clip that changed**. Its first two grip turns (into reverse, back to normal) are re-timed on the coordinator's option A,
  with the fist opening and the sword turning in the hand. f90-132 (the second swing, the f106 hit and the lift) is kept
  frame-exact from a168a394. See "twohand: the grip turns".
  - The right-hand finger and thumb channels differ from the source on twohand f4-86 only: the two re-timed turns (the
    fist opening and closing, f3-26 and f62-87) and, between them, the reverse fist held 96% closed (at most 1.8 deg off
    the source fist). Every other clip and frame keeps the source fingers.
  - In the two turns the hand opens only as far as the turning handle needs: a loose hand round the hilt, not a splayed
    flat one (the finger fix, new in this version; see the next section).
  - The first grip turn also swings her right elbow up, at most 15 deg about the shoulder-hand line on f7-21, so the open
    top of her right vambrace faces away from the camera there. The hand and the sword do not move (0.0 cm).
- **Her mesh, `evelyn_judged_tripo.glb` (AMSA: a mesh change, add-only)**: a small cover over the black part of her right
  vambrace's top flange, 46 triangles in her own material painted with her own plate metal. Nothing existing moves. With it
  and the f7-21 swing, the black wedge in the vambrace's open top (twohand f5-22, f47-76 with the worst at f55, and the
  f87 flash) is gone.
  See "twohand: the black patch at the top of the right vambrace".
- **lunge, sealslam, verdict and bound**: track-identical to a168a394 (raw/trackdiff_vs_a168a394.txt).
  - The verdict and bound grip turns are kept as they were, as are twohand's second-plant turns. The handle passes into
    the palm on some frames; the next section lists where, and says why this is kept.
- **Unchanged from a168a394, all five clips**:
  - Only the right arm is re-keyed: the upper arm (with its roll), elbow, wrist / forearm twist, hand and handslot.
    The deltoid, pit, upperarm_tw and elbow_h helpers follow the rig rules.
  - No other bone changes. Rests, clip lengths and hit/event times are the same.
  - Every elbow bends on its natural side.
  - The other 12 clips are track-identical to the source.

## This version: twohand's grip turns hold the hilt in a loose hand (fingers only)
The coordinator's full-size check of 6a7755fe passed the vambrace cover and the f7-21 swing. It found one fault: in both
re-timed twohand turns the fist opened to a fully splayed, flat hand. On f8-18 the sword lay across a flat open palm with
the fingers fanned, and on f66-80 the hand was a spread claw above the pommel with the sword hanging under it. At the game
camera, f72-74 read as her dropping the sword.

**What changed (against 6a7755fe):** only the right finger and thumb rotation channels of twohand, on f4-24 and f63-85
(tools/character_fit/armfix_evelyn_judged/fingclear.py, run by run.sh after the splice). No arm key and no other clip or
frame changed, and the hand, the sword, the timing and the crotch contact are exactly as before.
- Each finger now opens only as far as it has to for the turning handle. Per frame, it takes the most curl (k, the share of
  the source fist's flex from the straight rest hand) that keeps every vertex of that finger at least 4 mm off the sword
  over the handle's swept path, f-1 to f+1 in quarter frames. The handle is the same solid regrip_clear.py measures.
- The curl is capped at 85% of the source fist, a loose hand. Where the handle is away from the fingers (about f9-17 and
  f73-77) the uncapped curl closes to the full fist on nothing. Capped, the hand reads as round the hilt, not a clenched empty fist.
  85% was picked from numpy stills of k <= 1 / 0.85 / 0.70; the three differ little.
- Then the curl is eroded over one frame on each side and smoothed (1-2-1), so it never goes past any frame's own limit
  and never opens further than 6a7755fe did.
- The thumb keeps 6a7755fe's swing-away (it still swings 60 deg clear first); only its flex rises, from 15% to 85%.

| finger | 6a7755fe in the turns (k) | this version, first turn f4-24 | this version, second turn f63-85 | least clearance on a changed frame |
|---|---|---|---|---|
| index | 0.10 (fanned) | 0.78-0.85 | 0.78-0.85 | 4.2 mm |
| middle | 0.10 | 0.78-0.85 | 0.78-0.85 | 4.2 mm |
| ring | 0.10 | 0.68-0.85 | 0.68-0.85 | 4.3 mm |
| pinky | 0.10 | 0.80-0.85 to f19, then 0.72 / 0.53 / 0.24 / 0.10 on f20-23 | 0.10 / 0.25 on f64-65, 0.54-0.85 from f66 | 4.6 mm |
| thumb | 0.15, swung 60 deg clear | 0.85, swung 60 deg clear | 0.85, swung 60 deg clear | 66.5 mm |

- **Near-full opens: 2 frames per turn, the pinky only** (f22-23 and f64-65), where the handle really crosses its path as
  the sword settles into the new grip. On f23 and f64 even the fully open pinky meets the handle's f-1..f+1 sweep (7.9 mm
  into it), so those two frames keep 6a7755fe's open pinky; f22 and f65 ease into them. No other finger goes below 0.68.
- Per frame, every finger and the thumb (raw/fingclear.txt): k, 6a7755fe's k, and the least clearance over the sweep.

### Gates of the finger fix (this version against 6a7755fe)
| gate | result |
|---|---|
| palm / fingers / thumb in the sword, every twohand frame (regrip_clear.py; raw/twohand_palm.txt) | **palm 0 mm on every turn frame**; fingers and thumb 0 mm on f4-23 and f64-85 (the open turns); closed frames as the model's own fist: 7.0-7.2 mm (reverse grip) and 8.7 mm (normal), unchanged. The whole file is line for line the same as 6a7755fe's |
| fingers wrap the handle (fistwrap.py; raw/finger_wrap.txt) | where the handle is within the fingers' reach in a turn (f19-24, f63-71, f81-85): wrap 60-180 deg, nearest finger 2.8-5.1 cm from the handle's axis (6a7755fe: 40-130 deg, 3.8-16.2 cm). On f6-18 and f72-80 the handle has swung out of the fist's line (40-84 deg) and no finger is within 5 cm of its centre, in both versions; the hand is a loose fist beside it, held at the thumb-index crotch |
| only finger and thumb channels changed (trackdiff.py; raw/trackdiff_vs_6a7755fe.txt) | twohand: index, middle, ring, pinky and thumb _1/_2/_3 .r rotations (15 channels), on f4-24 and f63-85 only. Rests, channel sets and the other 16 clips identical |
| arm gates (arm_audit, arm_b, flipscan, elbow_gate s18, world turn s22, ev.py on every twohand frame) | identical to 6a7755fe's outputs, file for file (raw/*_after.txt, raw/per_frame_twohand.txt) |
| crotch contact (raw/twohand_turns.txt) | identical: gap 0.0 cm on f4-24 and f63-84 (1.2 cm at f85 as the fist re-seats). It reads only the hand and the slot, which do not move |
| hand, sword, timing (raw/twohand_turns.txt, raw/grip_in_fist.txt, raw/shield_gap.txt) | identical: the sword path, its turn per frame, the hand against the forearm, the grip angle and the arm-to-shield gap |
| rebuild (raw/rebuild_check.txt) | run.sh's new step, run on the earlier byte-exact rebuild (5bb2916d), gives this version's clips byte for byte (3268d05d); run twice, same bytes |
| s24 (Godot) | on this version's glbs in the worktree (headless Godot 4.7.2): import-log `p_blend_shapes.size() != blend_shapes.size()` lines 0; surfcheck.gd 0 fails over 138 files (her mesh: 3 surfaces, 0 blend shapes); bsaudit 0 fails (identical to 6a7755fe's); probe: 660 lines, rests identical (RESTS_DIFFER 0), Godot against numpy 0.00 cm / 0.00 deg on all five clips (raw/surfcheck.txt, bsaudit.txt, probe_cmp.txt, probe_godot.log, probe_godot_glb.txt) |

### In game (Godot 4.7.2, DX12 Forward+)
- `takes/fingers/`: this version's twohand f0-30 and f60-90 close-ups on the right hand, and f0-30 and f60-80 at the game
  camera. The same frames before the fix are `takes/take_twohand_f0-30_closeup`, `take_twohand_f60-90_closeup` and
  `take_twohand_f0-132_game`.
- `stills/fingers_3way_closeup_f12_f72_f76.jpg`, `fingers_3way_game_f12_f72_f76.jpg` and `fingers_3way_gamezoom_f12_f72_f76.jpg`
  (the game camera, cropped round the sword hand and enlarged 2x): a168a394 | 6a7755fe | this version.
  - f12 (the sword turning across the hand): 6a7755fe's flat palm with the fingers fanned is a loose hand curled under the
    handle, which turns in the thumb-index crotch.
  - f72 (the sword swinging down to the pommel): 6a7755fe's spread claw above the pommel is a loose fist beside it.
  - f76: the hand is curled over the pommel, holding it, where 6a7755fe's hung open above it; at the game camera it reads like
    a168a394's grip, not a drop.
- Every frame of both turns (f3-25, f62-87) was checked full size in the close-up take: no frame opens flat or splayed, and
  nothing pops between frames.
- a168a394's frames are from its clips and its mesh as committed (no cover); 6a7755fe's are frames of the final takes. The
  shading matches across the three.

## The media: what each file is
- **In-game takes** (`takes/`): Godot 4.7.2 in game, **DX12 (Forward+, `--rendering-method forward_plus
  --rendering-driver d3d12`)**, from 6a7755fe's clips (md5 6052db54, the same animation bit for bit as 6a7755fe's
  5bb2916d; see "Rebuild" under the gates) and the committed mesh, md5 c8c22394, with the vambrace cover. This version
  differs from those clips only in twohand's right finger and thumb keys on f4-24 and f63-85: those frames, as committed
  (3268d05d), are in `takes/fingers/`.
  Recorded with Godot's movie writer at a fixed 60 fps (1280x720) from tools/character_fit/armfix_evelyn_judged/take_all.tscn,
  one exact clip frame per drawn frame. Every image carries Godot's own label: clip, frame and camera.
  - `take_<clip>_f<a>-<b>_game.{mp4,gif}` and `_frames.jpg`: the game camera (orthographic, 38 deg down, 45 deg, size 8),
    the whole clip.
  - `take_<clip>_f<a>-<b>_closeup.{mp4,gif}` and `_frames.jpg`: the same camera angle, zoomed on the right hand (size 2.2),
    over each grip turn.
  - `takes/cover/before/` and `takes/cover/after/`: the vambrace fix, in the same Godot, DX12. Before = this branch before
    it (r10's clips, without the f7-21 elbow swing; her mesh as committed, no cover); after = this version (the swing and
    the cover). twohand f0-24 and f40-92 close on the right elbow (size 2.4), twohand f40-92 at the game camera, and f55 at
    the game camera with her turned +90 and -90 deg.
  - `takes/fingers/`: **this version** (the committed clips 3268d05d and mesh c8c22394), the same Godot, DX12 Forward+:
    `take_twohand_f0-30_closeup` and `take_twohand_f60-90_closeup` (size 2.2 on the right hand), `take_twohand_f60-80_game`
    and `take_twohand_f0-30_game` (the game camera, size 8). The same frames before the fix are the close-ups in `takes/`
    and `take_twohand_f0-132_game`.
  - The mp4s carry every frame. The gifs drop every 2nd frame (30 fps), because browsers slow faster gifs. The
    `_frames.jpg` grids show every 2nd clip frame.
- **Stills from the game** (`stills/`, Godot 4.7.2, DX12 Forward+, frames of the takes above):
  `fingers_3way_closeup_f12_f72_f76.jpg`, `fingers_3way_game_f12_f72_f76.jpg` and `fingers_3way_gamezoom_f12_f72_f76.jpg` (the finger fix:
  a168a394 | 6a7755fe | this version, one row per frame; a168a394's from its clips and its mesh as committed, without the
  cover; 6a7755fe's are frames of the takes above), `vambrace_cover_before_after.jpg`, `chest_twohand_f54-57_{game,closeup}_vs_a168a394.jpg` and
  `hit_<clip>_f<a>-<b>_{game,closeup}.jpg`.
- **Blender stills** (`stills/`, the rest): Blender renders (EEVEE, real textures) of glbs track-identical to the committed
  one on those frames. They were made for a168a394 (round 5): verdict and bound are identical in every clip frame, and
  twohand on f90-132. They show her mesh as committed before the cover; the cover sits inside the top of the right
  vambrace and does not change the hand and the sword they show.
  - `<clip>_turn_<in|out|plant_in|plant_out>_f<N>.jpg`: the close-up near the hand at the worst frame of each kept turn.
  - `<clip>_turn_..._game_f<a>-<b>.jpg`: the same frames at the game camera, cropped and enlarged 2x.
- **Sheets** (`sheets/`): round 5's Blender sheets for the clips and parts that are track-identical in this version:
  lunge, bound, sealslam, verdict, verdict_return and twohand2 (f96-132). BEFORE = the source, AFTER = a168a394 (the same
  tracks as this version). Each is `<sheet>_strip.jpg` (6 frames), `<sheet>_clip.gif` (every rendered frame, 2x2) and
  `<sheet>_allframes.jpg`. twohand f0-89, the only part that changed, is reviewed from the in-game takes: new Blender
  renders wait until AMSA is off the PC.
- **Raw numbers** (`raw/`): every gate output, per frame. `raw/README_raw.txt` lists them.

## twohand: the grip turns (the first two re-timed on the coordinator's option A; the second plant kept)
In a168a394 the twohand fist slid round the handle on all of its turns, as verdict and bound still do. On the first two
turns this version turns the sword in the hand instead:
- the fist opens;
- the sword pivots at the thumb-index crotch, and the hand slides along the grip towards the pommel;
- the fist closes again.

| turn | a168a394 | this version |
|---|---|---|
| into reverse, raising the guard | f6-23 (the fist slid round the handle) | fist opens f3-5, the sword turns f7-22 in the open hand, fist closed by f25 |
| reverse grip through the first hit (f55) | held | held |
| back to normal | f67-78 (the fist slid round the handle) | fist opens f62-64, the sword turns f66-78, fist closed by f86 |
| the second swing and plant (hit f106) | into reverse again f97-107, plant held in reverse, back to normal on the lift f111-131 (the fist slid round the handle) | **kept from a168a394, frame-exact on f90-132** (eased in over f86-89). See "Which arc twohand f90-132 follows" |

- **Fingers and thumb**: the right-hand finger and thumb channels differ from the source on f4-86 only: the two re-timed
  turns (f3-26 and f62-87) and the reverse fist held between them.
  - The fist opens over 2 frames before each turn and closes over 2 frames after it. The thumb swings clear first, so it
    never passes through the handle.
  - Open, each finger stays curled as far as the turning handle allows (index, middle, ring 68-85% of the source fist; the
    pinky opens near-fully on f22-23 and f64-65 only). 6a7755fe opened them to a flat, splayed hand. See "This version:
    twohand's grip turns hold the hilt in a loose hand".
  - Closed, the fingers sit at most 8.7 (normal grip) / 7.0 (reverse grip) mm into the handle, as the model's own fist does (8.7 mm).
  - Between the turns (f26-61) the reverse fist stays 96% closed, at most 1.8 deg off the source fist. Fully closed, a
    reverse fist puts the fingers 8.8-10.6 mm into the hilt; at 96% they stay within the 8.7 mm of the model's own fist.
- **Measured on every frame of the two re-timed turns** (raw/twohand_turns.txt, raw/twohand_palm.txt):
  - the crotch stays on the handle (gap 0.0 cm on both slide windows, f4-24 and f63-84; 1.2 cm at f85 as the fist re-seats);
  - the palm stays out of the handle (0.0 mm; the thumb at most 0.2 mm);
  - the blade stays within 3.0 deg of a168a394's.
- **Hits** (raw/twohand_hits.txt): at the f55 hit the fist is fully closed (96% / 100%, as above) and the sword is not
  turning, from 3 frames before to 2 frames after. The f106 hit is a168a394's (see below).
- **The sword in the follow-through after the first hit**:
  - From f58 the sword keeps a168a394's approved offset (10 cm forward, 6 cm to her right), so the arm clears the chest.
  - a168a394 eased the forward 10 cm out over f72-80. This version holds it to f78 and eases it out over f78-86, so the
    arm stays out of the chest while the grip turns back to normal.
  - Against a168a394 the sword is 1.3 to 7.5 cm off on f73-85 (peak 7.5 cm at f78-80, at most 6.8 px at the game camera)
    and 0 elsewhere (raw/twohand_turns.txt, "vs ref").
  - The f7-21 elbow swing (for the vambrace) leaves the hand and the sword where they were: hand and grip moved 0.000 cm,
    turned 0.000 deg (raw/twohand_elbow_swing.txt).
- **Chest depth** (raw/torso_depth.txt; cm of the right arm inside the body, source / a168a394 / this version):

| frame | source | a168a394 | this version |
|---|---|---|---|
| f55 (the hit) | 0.0 | 3.5 | 4.6 |
| f56 | 0.0 | 4.7 | 3.7 |
| f57 | 0.0 | 2.5 | 4.1 |
| f78 | 0.0 | 1.0 | 4.5 |
| f79 | 4.1 | 5.3 | 4.5 |
| f80 | 3.5 | 3.1 | 1.1 |

  - The deepest frame of f55-57 is 4.6 cm, against a168a394's 4.7. Frame by frame, f55 is 1.1 cm and f57 1.6 cm deeper
    than a168a394, and f56 1.0 cm shallower. This comes from option A's timing: the reverse grip is held into the hit,
    and the solver finds no arm-only pose that is shallower at f55 and f57. The coordinator accepted it.
  - f78 is 4.5 cm, within the coordinator's limit (source 4.1 + 0.5).
  - In game (`stills/chest_twohand_f54-57_game_vs_a168a394.jpg` and `_closeup_vs_a168a394.jpg`: Godot, DX12 Forward+, the
    same camera, a168a394 left, this version right): at the game camera the sword, the fist and the forearm over the chest
    read the same as a168a394's on f54-57. 400-990 pixels differ per frame (1.6-3.9% of the figure), all round the right
    forearm, the hand and the sword. The sword does not show any deeper in the chest than in a168a394. The close-ups also
    show the vambrace fix: a168a394's black notch in the top of the right vambrace is grey plate here.

### Which arc twohand f90-132 follows, and why
twohand f90-132 follows **a168a394's arc** (round 5, already published), not option A's.
- a168a394 tilts the blade 30 deg at f99-103 to let the reverse grip into the plant. Its tip runs up to 53.5 cm off
  option A's (the source's) path at f100-103, 36 cm at f104 and 18 cm at f105. At the f106 hit it is back on it: tip and
  handle centre 0.0 cm from the source (raw/twohand_blade_path.txt).
- The coordinator asked to finish twohand on option A's arc. Every arm-only solve that keeps the sword on that arc (tip
  within 2.5 cm) failed the arm gates on the second plant:

| try | what it changed | what failed |
|---|---|---|
| r9m1c1 | A's arc, normal grip through the plant | the elbow swings through inversion at f117-119 (az -115 / -148 / +173) |
| r9p300 | the blade leans up to 12 deg about its tip, towards 300 deg | the elbow swings through inversion at f110-113 (az -137 / -178 / +145); hand turn 42 |
| r9q300 | as r9p300, the elbow kept on the "+" side | wrist total 89 / 86 at f93-94 (limit 85); hand turn 49 / 50 / 47 at f103-105 (limit 30) |
| r9q0, r9q0b | the lean towards 30 then 0 deg | the wrist winds a full turn after the hit (total +97 to +380, f105-132) |
| r9r1 | lean 30 deg at f92-95, then round to 300 | f93-94 pass; still hand turn 49 / 50 / 47 at f103-105, world turn 46.1 at f104 |
| r9r2 | r9r1 with the elbow made to rise 10 deg a frame over f96-104 | wrist deviation -36 to -69 and flex -51 to -69 at f97-102 |
| r9fa | a short open-hand reverse-grip return at the plant | wrist flex 52 at f103, a 108 deg hand flip at f132, humeral twist -93 |

- Why: on A's arc the swing needs the elbow on one side of its hinge, and the f106 hit and the lift need it on the other.
  Crossing slowly breaks the wrist (r9r2); crossing in two frames snaps the hand (r9q300, r9r1); crossing the other way
  inverts the elbow (r9m1c1, r9p300).
- a168a394's f90-132 passes the arm gates: wrist flex / deviation 39 / 23, total at most 83, elbow az at most 56 at flex
  over 60, 0 inverted frames. Its one exception is a168a394's approved hand turn of 17.8 at f122.
- What comes with it: a168a394's second-plant turns slide the closed fist round the handle, as verdict and bound do. The
  palm goes into the hilt on f100-105 (into reverse; deepest 13.8 mm at f101) and f114-130 (back to normal; deepest 20.9 mm at f128). The next section lists those frames with verdict's and bound's.

## twohand: the black patch at the top of the right vambrace (fixed: an elbow move on f7-21, and a MESH change)
In a168a394 / r10 a black wedge showed in the open top of her right vambrace whenever the elbow came round toward the
camera: twohand f5-22 (the first grip turn), f47-76 (the reverse-grip hold through the f55 hit) and a one-frame flash at
f87. Worst at f55.

**What it is.** The vambrace's top flange (the curved metal lip round the plate's open top) is a separate piece of her
mesh (167 triangles, all on the right forearm). Below the lip, 23 of its triangles are painted near-black in her texture
(RGB about 28 / 26 / 27, the Tripo bake's shadow). Where the elbow turns toward the camera you look into the open top and
see them; the in-game light leaves them black. The camera sees both faces of that dark part (its inside through the open
top, its outside from other angles).

**1. Elbow, f7-21 (arm bones only; option "c3").** The elbow is swung up to 15 deg about the shoulder-hand line on f7-21,
so on the first grip turn the open top faces away from the camera. The hand does not move (0.0 cm), the elbow moves at
most 5.6 cm (f13) from r10's and is never farther from the source's elbow than r10's. f22-132 are r10's (within 0.07 deg).

**2. A cover over the dark part (MESH change, `evelyn_judged_tripo.glb`; AMSA: this is the one change to her model).**
- One new primitive in her own material: two copies of those 23 dark triangles, one 0.5 mm in front of each face, painted
  with a plain patch of her own plate metal (her atlas at about (1164, 1988): RGB 76 / 72 / 68; the vambrace plate is
  77 / 75 / 75). Through the open top you now see the plate's grey metal, not a black hole.
- Each cover vertex copies the bone weights of the vertex it lies over, so the cover moves exactly with the flange in every
  clip. Add-only: no existing vertex, triangle, material, bone or animation changes (asserted byte for byte).
  Her mesh has no blend shapes, so the cover has none.
- Not covered, on purpose: the chainmail seen through the couter's oval window (its pattern has dark holes, but it is
  meant to be seen) and the thin dark strips under the couter's rim (its own shading).
- Built by `tools/character_fit/armfix_evelyn_judged/vambrace_cover.py` from ec8a6c43's mesh; run.sh rebuilds it byte for byte.

**Measured** (raw/vambrace_cover.txt; the game camera with the take's sun; px of the black wedge left visible, in vambrace.py's
unit of 5 mm squares at the game camera: the 1280x720 takes draw 6.25 mm per pixel, a 1920x1080 screen 4.2 mm):

| twohand frames | this version's clips, her mesh as committed | with the cover |
|---|---|---|
| f0-24, the first grip turn | max 28 px (f6); over 8 px on f5-7 and f22 | 0 |
| f47-77, the reverse grip through the f55 hit | max 40 px (f49), f55 34 px; over 8 px on 29 frames | 0 |
| f87, the flash | 40 px | 0 |
| every other frame | at most 6 px | 0 |
| all 133 frames | over 8 px on 34 frames, 1,156 px in all | 0 on every frame |

- The f7-21 elbow swing on its own (before the cover) took f9-17 from r10's 9-15 px to 0-6 px (older count below;
  raw/twohand_elbow_swing.txt). f5-7 and f22, just outside the swing, still showed 12-28 px; the cover takes those too.

- The older count (vambrace.py, every dark texel near the elbow, including the window mail and the rim strips, which are
  meant to show): max 44 px (f55) -> 10 px, over 8 px on 35 frames -> 2 (f48 and f55, 10 px each), 1,229 px in all -> 61.
  Against that count's old limit (8 px, or the source's own where higher) one frame is over: f48, 10 px against 8. What
  is left on f48 and f55 is all the chainmail in the couter's window (meant to show), none of it the flange.
- **Poke-through** (every frame of all 17 clips, every cover vertex against every surface near it): nothing goes through the
  gauntlet, the sleeve or the body. 12 clips: 0. On 5 frames of 2 clips one or two cover vertices pass through the couter
  (the elbow plate) or the mail in its window by at most 0.41 mm: twohand f39 (0.41 mm) and f95 (0.14), scales f62, f66 and
  f82 (0.24-0.38). On those frames the flange itself comes within 0.1-0.4 mm of the couter (the source's two plates nearly
  touch at that bend), so a cover 0.5 mm off it crosses: under a tenth of a pixel at the game camera, under a quarter in
  the close-ups.
  - Where the flange's own lip folds back over the dark part (bound, lunge, twohand, verdict), one cover vertex passes
    through the lip by at most 0.5 mm: the same piece of metal, in the same grey.
- **Seen where it should not be** (every 2nd frame of all 17 clips, her right arm at the game camera's angle with her facing
  as spawned and turned +90, -90 and 180 deg): at most 7 cells (0.4 cm each, about 0.8 game px) on any one frame and
  facing where the cover shows over a surface of another colour (death f84, turned +90); 0.3-0.8 cells on average per clip. Those cells are a hairline along
  the flange's lip where it meets the window mail (`raw/vambrace_cover_view_worst.png`: the three worst frames, before /
  after / those cells in red, at 1.5 mm), under one game pixel wide.
- The source has its own dark patch at f100-104 (17-27 px by the older count, at the second plant). It comes from the
  source's pose, not from this fix: this version (round 5's f90-132) shows 0 px there, with or without the cover.

**Tried and dropped: moving the elbow out on f45-78 (the "c2" family).** Swinging the elbow out on the reverse-grip hold
hid the wedge, but it put her upper arm into her side (8.6 cm deep at f55 against r10's 4.6, up to 8.4 cm on f70-77 where
r10 is clear) and bent her wrist sideways 58 deg (limit 25, r10 24) on f43-61. No arm-only pose cleared the wedge without
one of those, so the wedge is fixed in the mesh instead.

In game (Godot, DX12 Forward+; `takes/cover/`; before = this branch before the fix: r10's clips, without the f7-21 swing,
and her mesh as committed; after = this version: the f7-21 swing and the cover):
- `stills/vambrace_cover_before_after.jpg`: the right elbow close-up at f12, f55, f74 and f87, and the game camera at f55
  (also turned +90 and -90).
- `takes/cover/{before,after}/take_twohand_f0-24_closeup_elbow.*`, `..._f40-92_closeup_elbow.*`, `..._f40-92_game.*`.

## For AMSA: the verdict, bound and twohand second-plant grip turns (kept as in a168a394)

In verdict and bound, and on twohand's second swing, Evelyn changes grip twice:
- from the normal grip (blade out of the thumb side) to the reverse grip (blade out of the little-finger side);
- and back again.

The sword's path through the air is fixed. It stays on its approved arc, and the hits land where and when they land now.
In this version the fist slides round the handle during each turn, so on some frames the handle sinks into the palm.
These six turns are kept exactly as in a168a394 (twohand's two from f90 on; see "Which arc twohand f90-132 follows").

### Where the handle goes into the hand
Depth is how far the hand's mesh goes into the handle's solid, measured per frame by regrip_clear.py
(raw/r8_palm_in_hilt.txt; twohand f86-132 in raw/twohand_palm.txt). A closed fist on the grip already sits 8.7 mm into the handle with its fingertips (the model's
own grip), so only depths past that show.

| turn | frames with the palm in the handle | deepest | worst frame (close-up still) |
|---|---|---|---|
| verdict, into reverse (f39-69, hit f66) | f67 only, 0.4 mm. The thumb and fingers go in instead: thumb 19.7-21.0 mm at f63-64, fingers 13.0-20.5 mm at f62-67 | thumb 21.0 mm (f64) | `stills/verdict_turn_in_f064.jpg` |
| verdict, back to normal (f111-133) | f114-129 (16 frames) | palm 22.3 mm (f126) | `stills/verdict_turn_out_f126.jpg` |
| bound, into reverse (f5-30) | f8-29 (22 frames) | palm 17.0 mm (f28). The shield hides the hilt from f20 on, at both cameras | `stills/bound_turn_in_f014.jpg` (14.2 mm, the worst frame you can see); f28 is in `stills/bound_turn_in_f028_behind_shield.jpg` |
| bound, back to normal (f67-96) | f68-93 (26 frames) | palm 22.2 mm (f91) | `stills/bound_turn_out_f091.jpg` |
| twohand second plant, into reverse (f97-107, hit f106) | f100-105 (6 frames) | palm 13.8 mm (f101); fingers 20.1-21.6 mm at f101-105 | `stills/twohand_turn_plant_in_f101.jpg` |
| twohand lift, back to normal (f111-131) | f114-130 (17 frames) | palm 20.9 mm (f128) | `stills/twohand_turn_plant_out_f128.jpg` |

The stills are Blender close-ups (the "hcam" camera, near the hand) of the committed glb. The game-camera strips of the
same frames, cropped and enlarged 2x, are `stills/<clip>_turn_<in|out>_game_f<a>-<b>.jpg`. At the game camera each turn
reads as the fist rolling on the hilt; the sinking shows only in close-up. The twohand stills come from a168a394's
Blender renders, which match this version frame for frame on f90-132.

### Two hits land while the sword is still turning in the fist
At every hit the fingers are keyed to her own fist (the source's closed pose, 100%; 96% at twohand f55) from 3 frames
before to 2 frames after (raw/twohand_hits.txt). Her model's fist is not a tight one: in close-up the fingers read a
little loose round the grip. At two hits, both on kept turns, the sword is still sliding round inside that fist:

| hit | frames | fist closed (fingers / thumb) | sword turning in the fist, deg per frame | fingers into the hilt, mm |
|---|---|---|---|---|
| verdict f66 | f63-68 | 100% / 100% | 22, 27, 29, 27, 22, 15 | 20.5, 17.8, 20.1, 20.1, 19.6, 12.8 |
| twohand f106 | f103-108 | 100% / 100% | 28, 25, 19, 11, 5, 1 | 21.2, 20.6, 21.3, 12.0, 11.1, 10.6 |

The other two hits do not turn: twohand f55 (96% / 100%, fingers 7.0 mm) and bound f45 (100% / 100%, 11.0 mm).
In game (`stills/hit_verdict_f63-68_{game,closeup}.jpg`, `stills/hit_twohand_f103-108_{game,closeup}.jpg`, Godot frames
from the takes) the fist sits on top of the grip, and the guard rolls about 70-90 deg under it over 3 frames
(f63-65, f103-105), then stays level. At the game camera this reads as a quick twist of the blade on the stab, not as the
sword passing through the hand; the handle's depth in the palm is hidden under the fist from that angle.

### Why it cannot be fixed without breaking her wrist
To turn the sword properly, the fist would open and let the sword pivot at the thumb-index crotch, then close again. In
every one of these turns the hand then has to turn 180 deg against the sword, while the sword itself only follows its
arc. That turn has to come from the wrist.

A wrist only rolls as far as the forearm turns, and it bends at most 40 deg and tilts sideways at most 25 deg.
Five solver versions tried it, every one with the sword pinned to its approved arc:
- r9h: the crotch pivot, 12-14 frame turns;
- r9h0: the same without the slide along the hilt;
- r9i / r9j: long free windows, so the solver could pick its own turn frames;
- r9k: the turns moved onto free frames away from the hits.

Every one breaks the wrist or the elbow on these turns (raw/turn_attempts_verdict_bound.txt):

| version | verdict (both turns) | bound (both turns) |
|---|---|---|
| limits | twist 85, bend 40 / tilt 25, hand turn 15 (30 in strikes), no inverted elbow | same |
| **kept (a168a394)** | twist 78, bend 36 / tilt 23, hand turn 14.6, 0 inverted | twist 61, bend 37 / tilt 18, hand turn 9.5, 0 inverted |
| r9h | twist 286 (24 frames over), bend 97 / tilt 86, hand turn 31.5 | twist 350 (18 frames over), bend 62 / tilt 49, hand turn 34.8 |
| r9h0 | twist 305 (15 frames over), bend 80 / tilt 47, hand turn 35.1 | twist 353 (18 frames over), bend 49 / tilt 41, hand turn 17.5 |
| r9j | twist 286 (23 frames over), bend 69 / tilt 51, hand turn 31.6 | twist 351 (18 frames over), bend 62 / tilt 49, hand turn 34.8 |
| r9k | twist 305 (15 frames over), bend 75 / tilt 46, hand turn 31.5; the elbow bends backwards for 10 frames at the hit (f63-76) | twist 346 (3 frames over), bend 62 / tilt 49, hand turn 34.8; the turn back went the wrong way round, palm 22.4 mm into the handle |

"Twist" is the hand's total turn against the forearm. 286-353 deg means the wrist spun most of a full turn.

So the choice is:
- a broken wrist or elbow on screen for 12-16 frames per turn;
- or the handle passing into the palm, mostly in close-up.

The coordinator chose the second, for AMSA to see here.

The r9j and r9k attempts are in `review_r9j/` and `review_r9k/`: Blender close-up and game-camera sheets, source / a168a394
/ attempt.

## Gates, before -> after (R arm)
Run on the committed glb (raw/*_after.txt; before = the source ec8a6c43, raw/*_before.txt). lunge, sealslam, verdict and
bound are track-identical to a168a394, so their rows match round 5's. twohand's rows are the same as before the f7-21
elbow swing (r10): it changes no gate maximum. The finger fix changes no arm key: every arm gate output below is identical,
file for file, to 6a7755fe's.

| gate | lunge | bound | sealslam | twohand | verdict |
|---|---|---|---|---|---|
| arm_audit verdict | CAP 0/34 -> PASS | CAP 16/34, WRIST 25f -> PASS | CAP 0/20 -> PASS | CAP 47/83, WRIST 21f, SNAP -> CAP 21/0 (*), SNAP (**) | CAP 57/65, WRIST 75f, SNAP -> PASS |
| inverted elbow (b), arm_audit: CAP>120 at flex>30 (frames) | 34 -> 0 | 34 -> 0 | 20 -> 0 | 83 -> 0 | 65 -> 0 |
| inverted elbow (a), arm_b: abs(az)>90 at flex>60, or az jump >30 | INV 27f -> PASS | INV 38f, wrist 25f -> PASS | INV 61f -> PASS | INV 92f, POP 1f, wrist 21f -> no INV/POP, wrist ok, snaps 2f out of window (**) | INV 67f, POP 2f, wrist 75f -> PASS |
| wrist s19 joint/total/flex/dev (limits 30/85/40/25) | 3/20/10/14 -> 22/70/38/24 | 30/108/10/15 -> 22/64/37/18 | 13/79/10/10 -> 13/32/10/10 | 32/109/11/13 -> 22/83/39/24 | 38/116/11/11 -> 22/83/36/23 |
| hand turn vs forearm, max deg/frame (15 out of window, 30 in, 45 never) | 4 -> 19 (in window) | 14 -> 12 | 5 -> 6 | 33 -> 27 (in window); out of window 17.8 at f122 (**) | 50 -> 27 (in window, f66) |
| flipscan (world flip) flags | 0 -> 0 | 0 -> 0 | 0 -> 0 | 1 (SNAP f104) -> 0 | 1 (SNAP f65) -> 0 |
| s22 world turn (45 any frame, 30 outside windows, spikes) | PASS -> PASS | PASS -> PASS | PASS -> PASS | FAIL f104 (fore 47.5) -> PASS (max 32.2, hand f104, in window) | FAIL f65 (fore 69.4) -> PASS (max 33, hand f66, in window) |
| elbow_gate (s18) | PASS -> PASS | PASS -> PASS | PASS -> PASS | PASS -> PASS | PASS -> PASS |
| humeral twist, max abs (limit about 90) | 42 -> 68 | 42 -> 67 | 4 -> 70 | 36 -> 90 (f15-16 and f22, the first turn) | 36 -> 89 |
| handle out of the fist line, frames > 10 deg (raw/grip_in_fist.txt; source 0) | 0 -> 4 | 0 -> 50 (the two turns) | 0 -> 0 | 0 -> 47 (the four turns; a168a394: 56) | 0 -> 46 (the two turns) |
| probe_cmp (Godot vs numpy FK, 11 times, 132 samples per clip; raw/probe_cmp.txt) | PASS (0.00 cm, 0.00 deg) | PASS | PASS | PASS | PASS |
| visor: held props against the helm, Blender FL / FR / front / game / game 2D (raw/visor_before_after.txt) | same as the source | shield rows same; sword rows same or better (game 2D 10 -> 8 crossing frames) | same as the source | FL 23 -> 25 crossing frames (***); game 2D 34 -> 32; the rest same or better | same; FR gap 0.49 -> 0.43 m, no crossing |

(*) twohand's strict CAP<=60 row in the raised guard, the approved hold at CAP<=85 (round 5: 22 frames, now 21).
(**) a168a394's approved one-off on the lift out of the second plant, kept with f90-132: the hand turns 17.8 deg at f122
(arm_b counts f121-122 outside its window).
(***) FL looks at the raised sword from the front-left. Both the source and this version cross at f0-5, f91-98 and f123-132;
this version also crosses at f6 (by 0.1 cm, the first turn starting) and f99 (by 2.2 cm, round 5's second wind-up). The
f7-21 elbow swing changes no visor row (twohand's rows equal r10's). The props' other crossings are authored and unchanged.

- **Every frame, every gate** (raw/per_frame_*.txt): twohand fails only on the two items above. bound and sealslam: 0.
  - verdict f132 and f134 show azimuth jumps of 166 and 32 deg at flex 14-22: the arm is almost straight, so the bend
    direction has no meaning there. arm_b and arm_audit do not count them. a168a394 has the same.
  - lunge f36-39 turn the hand 15.2-19.4 deg/frame on the lunge's strike (in window by arm_b and s22). a168a394 has the
    same.
- No other arm_audit or arm_b row changed in any clip. The L shield rows are untouched.
- The 30 deg flex floor holds: no re-keyed frame straightens below 30 deg where the source was at or above it. The only
  frames under 30 are twohand f5-7 (21 / 15 / 25, the same as the source) and verdict f131-134 (23 / 14 / 14 / 22; the
  source 19 / 9 / 13 / 22): straight-arm swings in the source too (raw/flex_under30.txt).
- **Arm to shield** (raw/shield_gap.txt): closest 9.8 cm (twohand f13, where the elbow swings up for the vambrace;
  source 12.2 cm at f51). Nothing touches.
- **Elbow moved from the source path**, at most: lunge 26 cm, bound 20, sealslam 8, twohand 52 (f117, a168a394's lift),
  verdict 49.
- **Every glb changed** (s24): evelyn_judged_clips.glb and evelyn_judged_tripo.glb (the vambrace cover).
  - bsaudit static: 0 fails (16 morph-target meshes in the worktree, all ok; neither of her glbs has morph targets;
    raw/bsaudit.txt).
  - surfcheck.gd: 0 fails over 138 files; her mesh loads 3 surfaces for its 3 glTF primitives (body, hands, the cover),
    0 blend shapes (raw/surfcheck.txt).
  - Import-log lines `p_blend_shapes.size() != blend_shapes.size()`: 0 (headless import of the worktree).
  - probe_cmp (Godot against numpy, with the cover in place): PASS, 0.00 cm / 0.00 deg on all five clips.
- **Rebuild**: `tools/character_fit/armfix_evelyn_judged/run.sh` rebuilds both committed glbs from the source
  (ec8a6c43): byte for byte. The committed clips glb IS run.sh's output (md5 5bb2916d) and her mesh rebuilds to
  c8c22394 (raw/rebuild_check.txt).
  - The solver reads her mesh (her forearm skin profile), so run.sh solves on ec8a6c43's mesh, the one every clip was
    solved on (`EJ_RIG`). Solved on the mesh with the cover, forearm_tw would drift by up to 0.056 (lunge test in the raw file).
  - **Bookkeeping, for the record (6052db54 -> 5bb2916d):** the takes, stills and gates were made on clips md5 6052db54. That
    file and the committed 5bb2916d carry the same animation bit for bit: all 17 clips x 231 channels have identical key
    times, values and interpolation, and the nodes, rests and skin are identical too. They differ only in unused data:
    6052db54 had been through a post-step that dropped 99 samplers no channel uses but kept 106 unused data blocks;
    run.sh's output keeps those samplers. Nothing plays them, so every frame in the media is the committed clip.
    - The §24 checks re-run in Godot on the committed bytes (5bb2916d) give: 0 blend-shape import-log lines, surfcheck 0 fails
      over 138 files (her mesh: 3 surfaces), and all 660 probe lines identical to 6052db54's (raw/rebuild_check.txt).
  - the clips: ej_arm.py on spec.json, then round 5's twohand (spec_twohand_r5.json) spliced in on f90-132 (splice.py).
    Round 5's twohand re-solves track-identical to a168a394.
  - the mesh: vambrace_cover.py on ec8a6c43's evelyn_judged_tripo.glb.

## Review
One independent reviewer (a fresh agent), who saw only the media in this folder (takes, stills, sheets) and the raw gate
numbers (raw/), not these notes. This review was of 6a7755fe, before the finger fix; the finger fix is shown in
`takes/fingers/` and the 3-way stills, with its gates above.
**Verdict: ship.** All five clips PASS at the game camera: lunge, bound, sealslam and verdict outright, and twohand with
notes. No inverted elbow in any clip. Every wrist peak is within its limit, and no hand turn is over 45. The sword stays
at least 34 cm from her head, and Godot matches numpy (0.00 cm).
- Vambrace: the black patch is gone in "after". In the twohand f40-92 grids, 563 near-black pixels (elbow close-up) and 252
  (game camera) turn mid-grey, and nothing else changes. The f87 flash is gone. The cover does not show where it shouldn't:
  the f55 views turned +90 / -90 are pixel-identical before and after, and the view check's worst slivers are a few pixels
  along the rim. Its sub-0.5 mm pokes are invisible at the game camera.
- verdict: the f57-69 whip now reads as one continuous overhead cut. The hand turns at most 23-27 deg per frame there,
  down from 50.
- Noted, none blocking (each carried over from a168a394 or from the source):
  - twohand's grip turns (f8-20, f70-77, f99-105) show an open hand with the sword across the palm (0 cm gap, not
    floating). At the game camera they read as a twirl.
  - In close-up her fingers read a little loose at the hits (verdict f64-65, twohand f103-104). That is her model's own
    fist: the fingers are keyed to the source's closed pose. The hit stills' captions said "closed fist" and now say "fist".
  - bound f84-98: the sword turned out of the fist line looks short, like a dagger: a reverse-grip flourish.
  - twohand f54-57: the forearm overlaps her belt, the same as a168a394 (stills/chest_twohand_*).
  - Gates at or over a limit:
    - the hand turns 17.8 deg/frame at twohand f122, out of a strike window (a168a394's approved one-off; the source turned
      about 21 there);
    - elbow flex is under 30 at twohand f5-7 and verdict f131-134 (under 30 in the source too, and never straighter:
      raw/flex_under30.txt);
    - humeral twist sits exactly at the limit, 90 at twohand f15-16 and f22;
    - the blade turns 39.2 and 35.8 deg/frame at twohand f104-105, in the strike window (source 32.6 and 26.7; the
      hand-turn and world-turn gates pass there).
- Evidence gaps it found, now fixed: raw/twohand_hits.txt and the grip-turn spans section of raw/grip_in_fist.txt had
  crashed (the solve data they read was missing). Both are re-made from run.sh's own solve of the committed glb, and give
  the same numbers as the tables in this README. It also noted the 6052db54 / 5bb2916d bookkeeping (see "Rebuild").

Earlier rounds: see the round-5 README (a168a394) and `review_r9j/`, `review_r9k/` for the verdict / bound turn attempts.

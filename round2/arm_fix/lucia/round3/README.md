# Lucia round 3: what ships (c23)

**Renderer for every take on this page: DX12 Forward+.** That's Godot 4.7.2 with `--rendering-method forward_plus
--rendering-driver d3d12` on an AMD RX 9070 XT, the renderer AMSA plays on. (The earlier A/B page, round2/arm_fix/lucia/ab/,
was taken on OpenGL / gl_compatibility.)

Rows in every sheet, strip and full-size frame set, top to bottom: **SOURCE**, **ROUND 2 (before)**, **ROUND 3 (new)**.

- The kneel and standup takes are labelled "ROUND 3 ONE-FRAME re-grip (a1x)", from the c20 build. Those two clips in
  c23 are byte-identical to c20, so the takes are the same.
- The feathers takes are labelled "ROUND 3: feathers = round 2 (right arm) ...", from the c23 build.

Branch arm-fix-lucia: commit ce1af887 holds c23 as lucia_clips.glb (md5 565dedc3).

## In plain words

Lucia turns her sword over into the other grip four times.

- **Kneel f14-15 and standup f41-42: fixed.**
  - Her hand stays on the hilt every frame, and the sword re-seats in her hand in one frame. That frame moves the blade
    about 18 cm.
  - Her hand is behind her tabard and hip there: at most 5% of the hand shows at kneel and 15% at standup, at the best
    facing. So what you may see is the blade's quick jump.
  - In round 2 her closed hand passed through the hilt here.
- **Feathers f26-41 and f61-76: kept exactly as round 2** (coordinator ruling, option 3).
  - In each flip the sword turns end over end in her hand, 176° over about 15 frames. Her fingers stay closed round it.
  - **The loose hold:** for those frames the hilt turns up to 82° off the line of her fist (at f33-34 and f68-69), and
    it passes through her palm. Up to 35 palm verts are inside the hilt (f30-38 and f63-72), against 0 when she holds
    it normally.
  - It reads as the sword turning inside her hand, and it never sits outside her hand's outline: see
    takes/feathers/stills/fullsize_feathers_f33-34-35_closeup_turn0.jpg.
- We tried five ways to fix the feathers flips (below). None of them works without breaking her wrist or leaving the hilt
  outside her hand.

## Proof that the feathers flips are round 2's

c23's feathers right arm, sword (handslot) and all 15 finger and thumb bones were compared with round 2's on every key
of the clip: 109 keys, 0-1.8 s.
- The worst difference is **0.00001°** in rotation and **0.0000 mm** in position, local and world, in both windows.
- The finger bones carry float32 rounding: round 2 keys them with 2 keys, and c23 holds them on the clip's full timeline.
  The handslot keys differ by at most one float32 step (6e-8). Every other bone is exactly 0.
- File: gates/trk23_feathers_r_c15_vs_c23.txt.

gates/trackdiff_r2.txt still lists handslot.r and the fingers as "changed" for feathers. It compares the raw key arrays
exactly, so it counts the 2 → 109 key change and that one float step. Played per frame, they are round 2's.

Feathers clearance and hand-in-body come out identical to round 2's (below).

## Why the feathers flips are not fixed

Round 2's sword turns 177.7° across her hand from f25 to f42 (and from f60 to f77), from one grip into the other. Roll
about the hilt is 0.1-0.3° a frame. Both ends of each window are round 2's arm and sword, so the hilt has to come round
about 176° across her hand inside the window. A closed hand can let a hilt slide or roll, but not turn end over end.

| try | rule | result |
|---|---|---|
| A | arm fixed, spread over 6 frames, ≤4 cm a frame | no path (dies at f34→35 or f37→38; f68→69 or f72→73) |
| R | short release: hand open, 1-3 cm clear, ≤6 frames | no path: no open-hand position within 12 cm at f33-34 and f67-68 |
| A2 | hand touching every frame, blade leaning ≤10° off round 2's line | no path (dies at f34→35, 20 cm, at every lean; f70→71, 18 cm) |
| 2 | her forearm and wrist follow the flip, hand closed on the hilt (the source look) | impossible: her arm would have to add 82° at f33-34 on top of round 2's wrist (total already -24 → +44, limit 85), and the grip still switches by 178° between f33 and f34 |
| c20 | one-frame re-grip | built, but the hilt sits outside her open hand on f33-35. Not shipped: takes/rejected_c20_feathers/ |

Tables: tables/round2_turn_in_hand_feathers.txt, tables/wrist_scope_option2.txt, tables/spread_tests_R_A2.txt.

## What changed from round 2

- **Kneel and standup, right arm:** this is round 3's arm, not round 2's.
  - It's the round-3 base used by every round-3 build: the hand re-slid along the hilt, smoothing, and IK. Against
    round 2: upper arm up to 13.3°, elbow (lower arm) up to 12.9°, hand moved up to 4.0 cm. The hand's world turn is
    round 2's (0.00002°). Files: gates/trk23_kneel_r_c15_vs_c23.txt and trk23_standup_r_c15_vs_c23.txt.
  - In the re-grip windows (the frames where the blade differs from round 2's: kneel f8-23, standup f34-49), the sword's
    place in her hand (the handslot) and her finger and thumb keys are re-solved.
  - Kneel uses the body-clearance cost (CLRW 10), with the same hop and tip speed as a1x. Standup is a1x.
  - (The round3 page published earlier, c86da242, said the arm keys were round 2's everywhere. That was wrong for kneel
    and standup.)
- **Lance and constellation, right arm:** round 2's, with the fingers wrapped round the shaft (the tilt is kept).
- **Feathers, left arm:** the v4 left arm, the residual-4 fix (the smaller L upper-arm roll, un-inverted). The forearm
  twist is re-keyed (share 0.85).
- **Feathers, right arm, sword and fingers:** round 2's.
- **Left forearm twist** (forearm_tw.l): re-keyed in kneel, standup, lance and constellation as well, from the round-3 base.
- **Clip lengths, hit and event times, and bone rests are unchanged.** trackdiff PASSes against source and round 2, with
  only arm and finger bones changed. 11 clips are untouched (0 changed): death, dive, eclipse, hit, idle, roar, run, shard,
  starfall, supernova and walk.

| turn | blade step in the re-grip frame | angle to round 2's tip motion | tip speed now (round 2) cm/f | clip's tip peak now / round 2 |
|---|---|---|---|---|
| kneel f14→15 | 18.0 cm | 103° | 18.9 (11.0) | 19.9 / 19.9 |
| standup f41→42 | 18.7 cm | 95° | 23.9 (16.6) | **23.9 / 16.7** (accepted by the coordinator) |

## Gates (every frame, on the built c23 glb)

- arm_a PASS. arm_b: 0 of 32 clip-arms failing.
  - Right-wrist totals: kneel 73.4, standup 74.5, feathers 75.1 (limit 85).
  - Flex / deviation: kneel 30.1 / 23.5, standup 30.2 / 23.0, feathers 23.5 / 13.3 (limits 40 / 25).
- Elbow gate: 0 of 16 failing (both definitions).
- flipscan: 0 flags. wsflip: 0 frames over 45°/f, 0 over 30 outside strikes, 0 reversing spikes.
- rollrate: 0 spikes. The feathers handslot peaks at 25.8°/f (f39) and 21.3°/f (f67); that's round 2's own sword turn.
- trackdiff PASS against source and against round 2.
- Fingers wrap OK on lance and constellation.
- turnchk: held-grip fingers match round 2's baseline. The feathers flip numbers are in the loose-hold line above.
- §24:
  - bsaudit: 0 DROP (gates/bsaudit_c23.txt). Lucia's meshes carry no blend shapes, so none of hers is listed. The 16
    meshes that do carry them are all ok.
  - Import logs of c23 and of the restore: 0 lines of `p_blend_shapes.size() != blend_shapes.size()`.
  - surfcheck (Godot 4.7.2 headless, glTF primitives == ImporterMesh surfaces, on the worktree at ce1af887): exit 0,
    `SURFCHECK lucia fails=0 files=138`. Her mesh lucia_tripo.glb: prims 5 = surfaces 5. lucia_clips.glb (the file this
    branch changes) holds 16 animations and no mesh, so there is nothing in it to drop. File: gates/surfcheck_c23.txt
    (missing-texture lines for other characters, from the worktree's partial import cache, are left out).

## Body clearance against round 2 (the rule: a part under 8 cm that's >0.5 cm nearer, or >5 more verts inside)

**13 frames meet the rule, all at kneel and standup.** Feathers has none, because it is round 2's. All are listed in
gates/clearance_vs_round2.txt:

- kneel f13: inside 12 → 19 verts (source 22)
- kneel f14: legs 1.1 → 0.1 cm (source 1.0)
- kneel f20: legs 1.5 → 0.7 cm; inside 22 → 30 verts (source 17)
- kneel f21: torso 1.8 → 1.1 cm (source 1.2)
- standup f37, f39-45, f48: the blade sits closer to her torso and legs, as close as 0.2-0.4 cm at f40, f42 and f43
  (round 2: 0.4-2.6). Inside goes 4-9 → 11-21 verts at f41-43. These verts show from some facings: at f43, up to 21
  visible against round 2's 5.

Visible from the camera (24 facings at pitch -38): 32 frames show more inside verts than round 2 at some facing
(kneel 15, standup 17, feathers 0). See gates/clrviscmp.txt.

## Known and pre-existing

- **The feathers loose hold** (above): round 2's, kept on purpose by the coordinator's ruling.
- **Her right hand pressing into her hip / tabard at kneel and standup.** It was there in the source and in round 2.
  Not fixed here.

R-hand verts inside her body, summed over each turn:

| turn | source | round 2 | round 3 (c23) |
|---|---|---|---|
| kneel f4-30 | 9431 | 9740 | 8914 |
| kneel f4-26 | 7218 | 7434 | 6893 |
| standup | 7654 | 8871 | 7566 |
| feathers in | 4037 | 3490 | 3490 (= round 2) |
| feathers out | 6195 | 5941 | 5941 (= round 2) |

Kneel f19 from the game camera: takes/kneel_standup/stills/fullsize_kneel_f19_gamecam.jpg.

## Files

- **extra/** (added 12-26): whole-clip DX12 takes of lance, constellation, kneel and standup, with round 2 and round 3
  side by side at half speed. They cover the changes outside the re-grip windows: the finger wrap, the left forearm
  twist, and the round-3 base arm. They come with the gates for round 2 and round 3, and my full-size review. Verdict:
  confirm. See extra/README.md.

- **takes/feathers/** (source / round 2 / c23):
  - video/: half-speed close-ups of feathers in at turns 0 and -30, and feathers out at 0, -30 and +90, plus the game
    camera, 30 fps.
  - sheets/: f30-36 and f66-72.
  - stills/fullsize_*: f33|f34|f35 (turns 0 and -30) and f68|f69|f70 (turns 0 and +90).
  - stills/: single frames at f32-35 and f68-70.
  - strips/: the game camera, every frame.
- **takes/kneel_standup/** (source / round 2 / round 3):
  - video/: half-speed close-ups (kneel at 0 and -45, standup at 0 and +60) and the game camera.
  - stills/fullsize_*: standup f41|f42|f43 (game camera, and close-up at +60) and kneel f19 (game camera).
  - sheets/: kneel f12-18 and standup f39-45.
  - strips/: the game camera, every frame, re-grip boxed.
- **takes/rejected_c20_feathers/**: the one-frame feathers build that doesn't ship, with its tables and its hand
  visibility at the re-grips.
- **tables/**: per-frame kneel and standup tables (now against round 2 against source), and the three feathers analysis
  tables listed above.
- **gates/**: arm_a, arm_b, elbow, flipscan, wsflip, rollrate, trackdiff, fingers wrap, turnchk, clearance, visibility
  (clrvis / clrviscmp), hand-in-body, hand visibility at the kneel / standup re-grips (viewfind), the per-frame
  comparisons with round 2 (trk23_*), and bsaudit.

Not in this set: the mesh items (the armpit layer pick and the residual-3 cap).

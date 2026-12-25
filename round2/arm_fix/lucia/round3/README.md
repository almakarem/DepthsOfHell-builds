# Lucia round 3: the one-frame re-grip (c20) on all four turns

**Renderer for every take on this page: DX12 Forward+.** That's Godot 4.7.2 with `--rendering-method forward_plus
--rendering-driver d3d12` on an AMD RX 9070 XT, the renderer AMSA plays on. (The earlier A/B page, round2/arm_fix/lucia/ab/,
was taken on OpenGL / gl_compatibility.)

Rows in every sheet, strip and full-size pair, top to bottom: **SOURCE**, **ROUND 2 (before)**, **ROUND 3 one-frame (c20)**.
The re-grip frame is boxed orange.

## In plain words

In four places Lucia turns her sword over into the other grip:
- kneel f14-15
- standup f41-42
- feathers in f32-33
- feathers out f68-69

In round 2 her closed hand passed through the hilt there. In round 3 her hand stays on the hilt every frame, and the sword
re-seats in her hand in **one frame**. That frame moves the blade about 18 cm in one step.

- **Kneel and standup:** her hand is behind her tabard and hip from almost every side. At most 5% of the hand shows at
  kneel and 15% at standup, at the best facing. So what you may see is the blade's quick jump, not the hand.
- **Feathers in and out:** her hand is in plain view, 90-98% visible from the front half.
  - At feathers **f33** the hilt rests against the outer edge of her open hand. It's touching, but from the front the
    sword reads as hanging off the side of the hand for that one frame.
  - At feathers **f69** the jump runs with the fast swing (28° from the tip's motion), so it reads as the blade speeding up.
  - **The coordinator ruled earlier that the one-frame feathers re-grip does not ship.** The two spread versions asked
    for, R and A2, cannot be built (see the next section). So **feathers needs a ruling.** Kneel and standup are the
    accepted a1x.

## Why there is no spread version of the feathers re-grip

Round 2's sword turns **176° end over end in her hand** over f27-41, and again over f62-76. It goes from one grip to the
other in about 15 frames:
- Across the blade, 5 → 15.9° a frame and back down. The peak is at f34 and f69.
- About the blade's own axis (roll): 0.1-0.3° a frame.
- Details: tables/round2_turn_in_hand_feathers.txt.

The hilt has to come round across her closed hand. Whatever the hand does, the places where it can touch the hilt
before and after the halfway point are 18-22 cm apart.

| version | rule | result |
|---|---|---|
| A | arm fixed, spread over 6 frames, ≤4 cm a frame, 7 or 12 mm contact | no path. Feathers in dies at f34→35 (21 cm) or f37→38 (17 cm); feathers out at f68→69 (19 cm) or f72→73 (14 cm) |
| R | short release: hand open, 1-3 cm clear of the hilt, ≤6 frames, ≤4 cm a frame | no path. At f33-34 and f67-68 there is no open-hand position within 12 cm. Dies at f34→35 (22 cm) and f68→69 (19 cm) |
| A2 | hand touching every frame, blade leaning ≤10° off round 2's line, ≤4 cm a frame | no path. Dies at f34→35 (20 cm, at every lean) and f70→71 (18 cm) |

Solver output for R and A2: tables/spread_tests_R_A2.txt.

A 10° lean takes at most about 20° off a 176° flip. A roll in the hand doesn't help, because the turn is not a roll.

## What changed from round 2 (c20)

- **The four re-grip windows** (the frames where the blade differs from round 2's: kneel f8-23, standup f34-49,
  feathers f26-41 and f61-76): only the sword's place in her
  hand (the handslot) and her finger and thumb keys change. Round 2's arm and round 2's sword turn are kept. The arm
  keys are round 2's everywhere.
  - Kneel uses the body-clearance cost (CLRW 10). It keeps the same hop and tip speed as a1x.
  - Feathers in uses the clearance cost (CLRW 3) with a tip-speed cap of 54.2 cm/f.
  - Standup and feathers out are a1x.
- **Lance and constellation, right arm:** round 2's, with the fingers wrapped round the shaft (the tilt is kept).
- **Feathers, left arm:** the v4 left arm. The forearm twist is re-keyed (share 0.85).
- **Clip lengths, hit and event times, and bone rests are unchanged** (trackdiff PASS against both source and round 2).

| turn | blade step in the re-grip frame | angle to round 2's tip motion | tip speed now (round 2) cm/f | clip's tip peak now / round 2 |
|---|---|---|---|---|
| kneel f14→15 | 18.0 cm | 103° | 18.9 (11.0) | 19.9 / 19.9 |
| standup f41→42 | 18.7 cm | 95° | 23.9 (16.6) | **23.9 / 16.7** (accepted by the coordinator) |
| feathers in f32→33 | 17.6 cm | 68° | 18.8 (2.8): **the blade is nearly still in round 2 here** | 54.1 / 54.9 |
| feathers out f68→69 | 17.7 cm | 28° | 54.8 (38.6) | 54.8 / 54.9 |

## Gates (every frame, on the built c20 glb)

- arm_a PASS. arm_b: 0 of 32 clip-arms failing.
  - Right-wrist totals: kneel 73.4, standup 74.5, feathers 76.9.
  - Flex and deviation inside the limits: kneel 30.1 / 23.5, standup 30.2 / 23.0, feathers 23.5 / 16.3.
- elbow gate 0 of 16 failing (both definitions). flipscan 0. wsflip 0. rollrate 0 spikes.
  - Feathers handslot peaks at 25.8°/f (f39) and 21.3°/f (f67). Those are round 2's own sword turn.
- trackdiff PASS against source and against round 2.
- Fingers wrap OK on lance and constellation.
- turnchk: the held-grip fingers in the hilt match the earlier held-grip baseline. Palm and thumb are 0 everywhere.

## Body clearance against round 2 (the rule: a part under 8 cm that's >0.5 cm nearer, or >5 more verts inside)

**16 frames meet the rule** (a1x had 18). All of them are listed in gates/clearance_vs_round2.txt:

- kneel f13: inside 12 → 19 verts (source 22)
- kneel f14: legs 1.1 → 0.1 cm (source 1.0)
- kneel f20: legs 1.5 → 0.7 cm; inside 22 → 30 verts (source 17)
- kneel f21: torso 1.8 → 1.1 cm (source 1.2)
- standup f37, f39-45, f48: the blade sits closer to her torso and legs, as close as 0.2-0.4 cm at f40, f42 and f43
  (round 2: 0.4-2.6). Inside goes 4-9 → 11-21 verts at f41-43. These verts show from some facings: at f43, up to 21
  visible against round 2's 5.
- feathers f63: torso 0.4 → 0.1 cm; inside 17 → 24 verts (source 7)
- feathers f65: torso 10.5 → 7.4 cm; wings 1.2 → 1.1 cm
- feathers f66: wings 9.8 → 3.7 cm (source 9.7)

Compared with a1x, kneel f11, f19 and f23 and feathers f39 and f40 are cleared. Kneel f13, f20 and f21 are new.

Visible from the camera (24 facings at pitch -38): 45 frames show more inside verts than round 2 at some facing (a1x: 51).
That's kneel 15, standup 17 and feathers 13; the per-frame list is in gates/clrviscmp.txt.

## Known and pre-existing

**Her right hand pressing into her hip / tabard at kneel and standup.** It was there in the source and in round 2. Not
fixed here.

R-hand verts inside her body, summed over each turn:

| turn | source | round 2 | round 3 (c20) |
|---|---|---|---|
| kneel f4-30 | 9431 | 9740 | 8914 |
| kneel f4-26 | 7218 | 7434 | 6893 |
| standup | 7654 | 8871 | 7566 |
| feathers in | 4037 | 3490 | 3713 |
| feathers out | 6195 | 5941 | 6366 |

Kneel f19 from the game camera: takes/stills/fullsize_kneel_f19_gamecam.jpg.

## Files

- takes/video/: half-speed takes per version, 30 fps.
  - Close-ups on the right hand: kneel at turns 0 and -45; standup at 0 and +60; feathers in at 0 and -30; feathers
    out at 0 and +90.
  - Plus the game camera (size 8) for each turn.
  - Each covers the whole turn: kneel f6-26, standup f36-50 (inside it f38-47), feathers f26-41 (inside it f28-37) and f61-76 (inside it f64-73).
- takes/stills/fullsize_*: full-size frames side by side, rows = versions.
  - standup f41|f42|f43 (game camera, and close-up at +60)
  - feathers f32|f33 (close-up at 0, and game camera)
  - feathers f68|f69 (close-up at 0 and +90, and game camera)
  - kneel f19 (game camera)
- takes/stills/: single frames at every re-grip, per version and camera.
- takes/strips/: the game camera, every frame of each turn, re-grip boxed.
- takes/sheets/: close-up crops of kneel f12-18, standup f39-45, feathers f30-35 and f66-71.
- tables/table_{kneel,standup,feathers_in,feathers_out}.txt: per frame, now against round 2 against source.
  - Columns: blade drift, step, tip speed, hand slide on the hilt, R wrist, blade to torso and legs, verts inside,
    the visible inside count, hand-in-body, and the rule flag.
- tables/round2_turn_in_hand_feathers.txt, tables/spread_tests_R_A2.txt: why there is no spread feathers version.
- gates/: arm_a, arm_b, elbow, flipscan, wsflip, rollrate, trackdiff, fingers wrap, turnchk, clearance, visibility
  (clrvis), hand-in-body, and hand visibility at the re-grips (viewfind).

Not in this set: the mesh items (the armpit layer pick and the residual-3 cap).

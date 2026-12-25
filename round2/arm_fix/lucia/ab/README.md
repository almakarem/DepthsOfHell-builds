# Lucia round 3: the kneel re-grip A/B

**Coordinator ruling (2026-12-25): a1x.** It is being built on all four reverse-grip turns (kneel, standup, feathers in,
feathers out). This page is the A/B that the pick was made from. Only the kneel turn is shown here.

The kneel's reverse-grip turn (f7-24) can't keep her hand on round 2's grip and also keep round 2's sword path.
So she re-grips in one quick move: for one frame her hand slides about 19 cm along the hilt while the sword
keeps going. Every other frame she is touching the hilt, and the sword stays within 12 cm of round 2's path.

**The "along the swing" rule couldn't be met.** The best hop that solves runs at **74 deg** to round 2's tip
motion (a1h75). With the hop held within 35 or 60 deg of the swing, there is no path. The release-and-catch
option (a3) has no path either: not at 12 cm drift, and not at 16 cm.

Both a1 versions start from the same base. That is round 2 with the fist slid back to the source's grip spot
on the hilt. Its sword path is identical to round 2 (tip 0.0 cm apart on every kneel frame; the hand moves up
to 4.0 cm along the hilt). Arm bones and fingers only. The clip length, the events (whoosh f1, step_l f52) and
the blade line are kept.

## The three versions

| | ROUND 2 (shipped, before) | a1h75 | a1x |
|---|---|---|---|
| glb | the clips on arm-fix-lucia fb7cc5c8 | (work file a1h75.glb) | (work file a1x.glb) |
| re-grip | none (the hand passes inside the hilt) | one frame, **f15 -> f16** | one frame, **f14 -> f15** |
| hop: in the hand / sword drift change | - | 20.0 cm / 19.1 cm | 18.8 cm / 18.0 cm |
| hop angle to round 2's tip motion | - | **74 deg** | **103 deg** (sideways, a little backward) |
| tip speed at the hop (round 2 there) | 12.8 cm/f at f16 | **25.7 cm/f**: +29% over round 2's clip peak of 19.9 | 18.9 cm/f (11.0): stays under round 2's clip peak |
| max sword drift vs round 2 | 0 | 10.6 cm (f15) | 12.0 cm (f15) |
| other frames' drift change | - | <= 2.6 cm/f | <= 2.4 cm/f |
| hand on the hilt | 0 frames touching through the turn | touching every frame f8-23, gap 2.0-2.9 mm, 0 verts inside | same |
| fingers | - | ease open 0.1-0.4; closed at f14-15 | ease open 0.1-0.4; closed at f15-16 |
| blade vs source | - | <= 7.7 deg | <= 7.7 deg |
| hits | kneel has none | | |

The trade-off: **a1h75** follows the swing better (74 deg) but whips the blade 29% faster than round 2 ever
does. **a1x** stays within round 2's speed but jumps sideways (103 deg).

## Gates (kneel, every frame)

- **arm_b:** both versions PASS on both arms.
  - R: wrist ok, total 73.4, joint 21.3, flex 30.1, deviation 23.5; elbow ok; snaps ok, max 12.4.
  - L: unchanged, PASS.
  - The arm is identical in the two versions, because only the sword's seat in the hand differs.
  - Round 2 shipped: R total 72.3, joint 21.0.
- **arm_a:** PASS. **flipscan:** 0 flags on both arms.
- **Body clearance vs round 2.** Rule: a part under 8 cm is more than 0.5 cm nearer the blade, or more than 5
  extra body verts are inside the sword. Frames marked * meet the rule; the rest are smaller changes.
  - **a1x** (11 frames nearer or more inside; 4 meet the rule):
    - *f11: legs 3.1 -> 1.8 cm, torso 1.9 -> 1.6, inside 0 -> 1
    - *f14: legs 1.1 -> 0.1 cm
    - *f19: inside 18 -> 26 verts, torso 0.8 -> 0.7, legs 0.5 -> 0.4
    - *f23: inside 99 -> 107 verts, torso 1.2 -> 0.6 cm
    - smaller:
      - f8: inside 2 -> 6
      - f9: inside 5 -> 10
      - f12: inside 7 -> 11
      - f13: inside 12 -> 16
      - f20: inside 22 -> 26, legs 1.5 -> 1.0
      - f21: torso 1.8 -> 1.4
      - f22: inside 39 -> 41
  - **a1h75** (13 frames; 6 meet the rule):
    - *f11: the same as a1x
    - *f12: inside 7 -> 14
    - *f13: inside 12 -> 18
    - *f14: inside 19 -> 30, legs 1.1 -> 0.2 cm
    - *f19: inside 18 -> 26
    - *f23: inside 99 -> 107
    - smaller:
      - f8, f9, f20, f21, f22: the same as a1x
      - f15: torso 0.3 -> 0.1
      - f18: legs 0.3 -> 0.2
  - **Against the source**, by the same rule:
    - round 2: 13 frames worse (15, 17, 19-27, 30, 34);
    - a1x: 13 frames worse. It clears round 2's f15 and f17 but adds f11 and f14;
    - a1h75: 14 frames worse (adds f11, f14, keeps f15).

## Tables and media

- Per-frame tables (hand-to-handle gap, hand slide, sword drift tip/guard, drift change and its angle to the
  swing, tip speed new (round 2), blade vs source, fingers, R wrist new and round 2, blade-to-legs, verts inside):
  tables/ab_table_a1h75.txt and tables/ab_table_a1x.txt (+ .csv).
- Godot, in game: two ogodot holds, 1280x720, one clip frame per image. **Renderer: OpenGL** (Godot 4.7.2, the
  project's gl_compatibility method, OpenGL 3.3 Core on the AMD RX 9070 XT). They were not taken on DX12 Forward+, which
  is what AMSA plays on; the round-3 takes from here on use --rendering-method forward_plus --rendering-driver d3d12. Versions: ROUND 2 / a1h75 / a1x.
  - z8 game camera, three rows, f8-23, hops boxed: takes/ab_kneel_z8_strip_f8-23.jpg
  - close-up sheets, f12-18, hops boxed: takes/sheets/ab_closeup_turn{+0,+50,-50,+90,-90,+135,-135,+180}_f12-18.jpg
    - the camera follows her right hand; her turn off facing the game camera, pitch -38, ortho 1.6 m;
  - half-speed mp4s, f6-26: takes/video/<tag>_kneel_f6-26_{closeup_turn<T>,z8}_halfspeed.mp4
  - full-size stills at f14, f15 and f16: takes/stills/<tag>_kneel_f6-26_closeup_turn<T>_still_f<N>.jpg (JPEG q95, full size)
- **In game, the re-grip itself can't be seen.** From f13 to f17 her right hand and the hilt are hidden behind
  her tabard and hip from every facing. A depth check over 24 facings at the game pitch found at most 21% of the
  hand and 20% of the grip and guard visible on f13-15. The player sees the blade jump:
  - a1x: about 18 cm sideways at f14-15;
  - a1h75: about 19 cm along the swing, and faster, at f15-16.

  At z8 that is about 27 px, and the three rows look almost the same.
- Flagged and not yet confirmed: through the turn, her right wrist passes 8-10 cm from her hips joint, the same
  in the source, round 2 and a1. So her hand may be partly inside her pelvis or tabard. The gates check only the
  sword against her body, not the hand.

## Gate files

- gates/: the arm_b, arm_a and flipscan output for each version, and the clearance table (source / round 2 / new) for each.
  - clearance_vs_round2.txt: every frame where a1x or a1h75 is nearer than round 2.
  - pivot_*.txt: the solver's own per-frame report.

## README line once the coordinator picks

- a1h75: "she re-grips in one quick move at f15-16 (and the other turns), shown in close-up still <a1h75 ... still_f16>"
- a1x: "she re-grips in one quick move at f14-15 (and the other turns), shown in close-up still <a1x ... still_f15>"

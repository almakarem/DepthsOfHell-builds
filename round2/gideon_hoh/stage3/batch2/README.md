# Gideon, Hand of Heaven: stage 3 batch 2 (INSTALLED on tripo-rigs-hoh e8124479)

All 17 attack/reaction clips were gated on EVERY frame. idle, walk, run and empty are unchanged.

## Main sheets
- `silhouette_21_part1..3.png`: all 21 clips at the game camera, 10 frames each. Each clip has an INSTALLED 1c row (before) and a BATCH 2 row (after).
- `sky_before_after.png`: heaven's sky.
  - Installed: 1.12 s / 1.8 s.
  - New: the 1.8 s hold (blade ~1.09 m over the head on screen) and the 2.38 s peak (1.45 m). Both are beside the helm and clear of the visor and halo.
- `heaven_drive_strip.png`: heaven from 2.3 to 3.3 s (game, fl and fr views): the peak, the twirl, the REVERSE-GRIP plunge straight down (blade (0,-0.99,0.13)) and the pull-out.
  - The reverse grip is `handslot.r` keyed turned 180°. BoneAttachment3D follows it, so there is no code change.
  - The `wrist/heaven_reverse_grip_drive.png` close-up shows the reverse grip. `wrist/heaven_raw_drive.png` is the same frame before the slot flip.
- `swordcombo_hand_turn.png`: hand-vs-forearm turn per frame, before vs after. The maximum went from 172°/frame to 29°/frame. The data is in `turn_before.csv` and `turn_after.csv`.
- `wrist/<clip>.png`: forearm/wrist close-ups (fl, fr, side) at each clip's worst TOTAL-pronation frame.
- `wrist/groundstorm_haul_forearm_r.png` and `_l.png`: both forearms at the worst frame of the exempt haul (1.917 s). No candy-wrapper or pinch.
- `lunge_peak_*.png`: the lunge thrust peak at full size, installed vs new (reviewer follow-up).
- `gates/`: every-frame gate outputs (see below) and `import_probe_tests.txt`.
- `work/`: intermediate renders.

## Gates (asm_b4 = installed glb)

| Gate | Result |
|---|---|
| visor, every frame (fl/fr/front/game/game2d) | 0 prop crossings |
| wrist (§19) | 0 fails, except groundstorm 73 frames inside the exempt 0.85-2.05 s haul |
| hand turn | 0 over the limit (15° outside / 30° in strike windows / 45° never) |
| clearance | ≥ 0.085 m |
| shield vs legs | ≥ 0.084 m |
| shield start frames (thunderstep, swordcombo, stagger) | at idle level |
| in game | import 0 errors, RESTS_DIFFER 0, PROBE_CMP PASS (heaven 0.31°), ALL TESTS PASSED |
| events | regenerated; identical |

Reviewer: READY-WITH-NITS. See the report.

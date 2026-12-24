# HoH kneel k7: the cape re-keyed only (for review, not committed)

**k7 changes the cape keys only.** The body bake, the torso numbers and the arm gates are all unchanged from k6.

## What changed

The cape solve now has a bend cost between its links:

- The cape tilts back as one piece off his calves.
- Its lower link hangs toward the floor instead of kicking out flat behind him.
- The max-hold window is now +/-2 frames (k6 used +/-5).

Each row in the `*_k6_vs_k7.png` pictures is labelled at its left edge, k6 above k7. Each picture holds the game, fl and fr cameras in that order.

## Pictures

- **`view_enter_k6_vs_k7.png`**: kneel_enter at 0.15-0.40 s.
- **`view_rise_k6_vs_k7.png`**: kneel_rise at 0.45-0.70 s.
- **`view_enter_game_z.png` and `view_rise_game_z.png`**: the game camera at full size, k6 on top and k7 below.
  - enter covers 0.25-0.40 s.
  - rise covers 0.45-0.60 s.
- **`view_enter_fl_z.png`, `view_enter_fr_z.png` and `view_rise_flfr_z.png`**: the side cameras at full size, k6 above k7.
- **`loop_side_k6.png` and `loop_side_k7.png`**: the held kneel from both sides.
  - k6: the cape falls straight down, then shelves out flat at calf height.
  - k7: it slopes in one piece over his calves.
- **`faults_after_k7_side.png`**: close side views of the frames the earlier rounds flagged.

## Numbers

**Cape angles.** phi is the max bend of the cape's three links, top to bottom, in degrees.

| clip | k6 | k7 |
|---|---|---|
| enter | 40 / 95 / 48 | 60 / 60 / 44 |
| loop | 15 / 87 / 47 | 60 / 52 / 44 |
| rise | not recorded | 60 / 60 / 44 |

**Cape lowest point** (rule: at least 0.005 m above the floor):

| | enter | loop | rise |
|---|---|---|---|
| k7 | 0.019 m | 0.021 m | 0.0095 m |
| k6 | 0.039 m | 0.039 m | 0.039 m |

**Other gates:**

- **Leg gap:** the cape clears his legs by 1.4 / 2.5 / 2.1 cm more than the 2 cm it needs. k6 cleared by 1.6 mm more.
- **Export skin:** cape lowest 0.0186 / 0.0214 / 0.0095 m.
- **Unchanged from k6** (same bake):
  - CLOTHCHK cloth-in-legs 0.078 / 0.072 / 0.079 m;
  - visor 0.103 m;
  - CLEAR 0.426 m;
  - torso per frame: enter chest 1.69, head 2.41 deg; rise chest 1.51, head 1.96 deg; no whips.

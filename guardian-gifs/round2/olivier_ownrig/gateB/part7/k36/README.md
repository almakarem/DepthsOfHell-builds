# Olivier k36 vs k34b (part 7) at the game camera

Each `<clip>_<t>.jpg` has 4 panels: yaw 0 k34b, yaw 0 k36, yaw 45 k34b, yaw 45 k36 (Godot `tools/clip_shots`, game ca50994a). Coins and interest are byte-identical clips (shown because they had not been viewed before).

- **Slam.**
  - The Balance is raised beside his right shoulder, slid 0.65 m up through both fists, and the face is clear.
  - The generator's hand turns now pivot on the right fist's own point on the pole (piv_), and the pole is snapped through that fist every frame (tl_rsnap).
  - Blender, every frame: right fist 0.080-0.081 m from the pole line (the rest grip reads 0.080); left fist <= 0.075 over f12-100 (two-handed).
  - Head on screen clear at yaw 0 and -45 on all 121 frames, and at yaw 45 over f30-107 (0.5-1.78 s). At yaw 45, f0-29 and f108-120 are the raise from and return to the idle hold, which overlaps there even at f0.
  - 3D clearance: head 26.7 cm, wings 31 cm. Hit frame unchanged (slide hit_frame 50).
- **Tithe.** The Balance stands upright in the world in his left fist (0.90). At the hand-off (1.17) the pole is upright with its foot on the floor (lowest 0.004 m; k34b -0.048). Skirt contact is gone.
- **Ledger.** The open ledger sits by his left wrist on the forearm: head 16.7 cm (k34b 0.1 cm), torso 13.4 cm (k34b 0). The right wrist stays within its cap (past-cap 0; k34b 27 frames).
- **Open items.**
  - The open ledger crosses the Balance pole held in the same fist: prop_gate "ledger_open through stowed Balance", 3164 faces in ledger and 3725 in tithe. Moving the book toward the elbow brings it to the torso instead (probed).
  - The tithe hand-off frames f71-77 put the props through the hands.
  - Slam pops: handslot.r 0.156 at f42 (> 0.15).

Gate numbers: `gates_k36.txt`. Shared DroppedProps check: `dropped_props_pairs.jpg` (see pkg/README.md).

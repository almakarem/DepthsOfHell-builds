# Gideon HoH: k11 cape ease in his kneel and prayer (gideon-hoh-k11), W2's takes

Published by gf_pub on 2026-12-28 from W2's (gf_wipes) work dir `E:/gf_work/w2` (takes from 2026-12-26). Nothing re-rendered here.

- Tree: `E:/gf_work/w2/DoH_k11`, branch **gideon-hoh-k11 947fae6b** (8803b954 CapeEase helper + 947fae6b HoH kneel/prayer ease),
  on top of gideon-hoh-warn 9568f0ac. **Local only**, not on origin. Glb in the tree: k10.
- Renderer: **D3D12 Forward+** for every take ("D3D12 12_0 - Forward+" in each log), 1280x720, 60 fps, field arena, phase 2, seed 52.
- k11_c_before = the same tree with `GIDEON_HOH_CAPE_EASE=0` (his springs as before, "k10"); k11_c_after = the ease on.
  Both close camera, same steps (`wait=1.5;kneel=6;wait=1.0`), 546 frames, COMPLETE.
- Kneel timing in the take: arms laid f112, kneels f140 (0.9 s down), rises f400 (1.0 s).

## Files
- `k10_vs_k11_close_strip.png`: crop (300,60)-(900,590) of the close takes, rows k10 above k11, frames f130 f150 f170 f200 / f300 f400 f420 f440.
- `k10_vs_k11_kneel_close.mp4`: both close takes side by side (left k10, right k11), full length, k11's sound.
- `k11_game_f0200.png`, `k11_game_f0420.png`, `k11_kneel_game.mp4`: k11_g_after, game camera, COMPLETE.
- `prayer_answer_k11_f1000.png`: dx_pray_g5 (k11 tree, prayer + Heaven's answer, same steps and seed as dx_pray_g3), f1000.

## Tests (W2's hold, not re-run)
- tk11 on 947fae6b: 348 ok, **1 FAIL**: "HoH loco: his cape springs ease off in 5 frames of his kneel's three clips and the
  prayer..." (k11 numbers: idle 1.0, kneel/prayer 0.0, "out 0.53 s" 0.0, lunge 0.33). The test expected the springs back
  after 0.5 s; they read 0.0 at 0.53 s.

## Seen at full size (notes)
- The close camera looks at his front: the planted shield and his body hide most of the cape, so the k10/k11 difference is
  small on screen (clearest round f170-f200 and f420-f440 behind his hip).
- Close crops: his head is cut at the top at f130/f150; the HUD line "Kneel. Heaven has opened its hand." sits over him.
- Game camera: the shield covers his legs and most of the cape; his halo floats beside his head (f420).
- Prayer still f1000: the gold shafts are very bright, near-saturated yellow; one shaft covers Gideon's upper body, the
  shield hides the rest; the hero is not in the shot.

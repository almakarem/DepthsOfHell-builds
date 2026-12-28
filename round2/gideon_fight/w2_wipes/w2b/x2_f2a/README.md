# x2_f2a: fight 2's rain volley, the overlap proof (gideon-hoh-warn)

- Tree: `gideon-hoh-warn` @ 9568f0ac (commits A 9bd2e0ed, B 3b3eabf3, a merge of 948174cd, C 9568f0ac)
- Renderer: D3D12 Forward+
- Take: the field arena, phase 2, seed 52, game camera zoom 8
  - The moves are regroup, rain, regroup, Ground the Storm, regroup, Rapture.
  - 1280x720 at 60 fps; 1137 frames plus an end shot.
  - The take finished with 0 script errors and 0 shader errors.
- Clip: x2_f2a.mp4 (18.9 s, scaled to 1280 wide, crf 30, with sound)

| sheet | frames |
|---|---|
| x2_f2a_f0250_before_after.png | f250: the rain volley's warnings overlapping |
| x2_f2a_f0290_before_after.png | f290: the same volley, later in the overlap |

BEFORE is x_f2a on 3b3eabf3 + dc895088. There, overlapping strike warnings drew as separate rings whose outlines cross each other (no overlap merge). AFTER is x2_f2a on 9568f0ac. There, overlapping warnings merge into one outer cloud outline (Telegraph.overlap), with no lines crossing inside.

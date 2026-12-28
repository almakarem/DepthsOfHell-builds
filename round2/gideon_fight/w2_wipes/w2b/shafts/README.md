# Heaven's answer: soft light shafts, never solid tubes over him (gideon-hoh-k11)

Review item: prayer_answer_k11_f1000. When his prayer's count ran out, Heaven's answering shafts drew as solid, opaque yellow-orange tubes that hid Gideon.

Fix (gideon_hoh_reads.gd, d0a5fea4):
- Each shaft is additive light (blend_add, depth_draw_never, unshaded, fog off) and adds at most +0.34 of its colour.
- Its sides are soft, and it fades into the stone at its foot and into the sky at its top.
- Its colours are amber-gold `source_color` values, never yellow-white; the core is (1.0, 0.66, 0.22).
- Forward+ exposure is taken back through `fx_gain_add`.
- Gideon and the hero show through the shafts.

- Tree: `gideon-hoh-k11` (the nb line). BEFORE = 947fae6b (shot 12-26; the shaft code is the same at dbfd35dd), AFTER = the w2-fx-local tip 928dfdd5, which carries d0a5fea4 plus the count and crown fixes.
- Renderer: D3D12 Forward+, guardian_fight in the field arena, phase 2, seed 52, game camera (38 deg, zoom 8), HUD on.
- Steps: `wait=1.5; prayer=99; behind; dead=1.0` (the prayer is never broken, so Heaven answers at f967 in both takes).

| file | what |
|---|---|
| shafts_f0975_before_after.png | f975: the shafts come down |
| shafts_f1000_before_after.png | f1000: full strength (the review's frame) |
| shafts_f1030_before_after.png | f1030: the hero falls, Gideon still visible behind the shaft |
| dx_pray_g5_before.mp4 / w2b_pray.mp4 | both takes, 1280x720, crf 30, with sound (1067 frames, ending at their own quit step) |

# Heaven's answer, softer (gideon-hoh-k11 b9e4f621)

Coordinator's review of w2b at f1000: the shafts were still saturated orange columns, they dyed the hero orange, and they ended in bright round caps.

Fix (b9e4f621, gideon_hoh_reads.gd):
- Colours are pale warm gold at about half the saturation. Core (0.92, 0.76, 0.54), saturation 0.41 (it was 0.78); never yellow-white.
- Peak: a shaft adds at most +0.2 of its colour (it was +0.34).
- The core's falling end no longer has a bright head. Its lit part grows in over a long soft gradient, so it has no round cap.
- The foot fades over the column's lowest ~2 m, so a hero standing in it is barely tinted. The top still fades into the sky over its upper part.
- The strike's floor pool is a wide soft edge at most 0.42 strong, gone as it spreads: no solid disc.

- BEFORE = w2b_pray on 928dfdd5. AFTER = w2c_pray on b9e4f621.
- Renderer: D3D12 Forward+, guardian_fight in the field arena, phase 2, seed 52, game camera (38 deg, zoom 8), HUD on.
- Steps: `wait=1.5; prayer=99; behind; dead=1.0`. Heaven answers at f967 in both takes. The AFTER take is complete (1067 frames, ending at its own quit step) with 0 script and 0 shader errors.

| file | frame |
|---|---|
| shafts_f0975_before_after.png | f975: the shafts coming down |
| shafts_f1000_before_after.png | f1000: full strength (the review's frame) |
| shafts_f1030_before_after.png | f1030: the hero down, Gideon in plain view behind a shaft |
| w2c_pray.mp4 | the AFTER take, 1280x720, crf 30, with sound |

The soft amber marks left on the floor where shafts struck (seen at f1000) are the strike's scorch, not the shaft.

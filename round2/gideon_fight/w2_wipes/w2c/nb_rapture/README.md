# Next-build proof: Rapture's band and shock ported to next-build (gideon-hoh-warn-nb a81bd9cc)

- Port: gideon-hoh-warn-nb a81bd9cc (on top of f5cf0c7e) is a hand port of the nb line's 3b3eabf3, its GideonHohReads part only:
  - Rapture's dashed band is gone; the lift motes stay.
  - A shock (Rapture's landing, Heaven's bite) is his gold scorch (`zone()`, telegraph.gdshader) spreading out, then fading over 0.3 s. It used to be a gold ring.
  - DISC shader modes 2 and 3 were removed.
  - Nothing from gideon_hoh_wipes.gd was ported.
- Take tree: LOCAL `w2c-nbproof` @ 69b3168a = next-build dc701351 + flash-nb 8aedee8a + warn-nb f5cf0c7e + a81bd9cc, each cherry-picked cleanly. BEFORE is plain dc701351 (the w2c take).
- Settings: D3D12 Forward+, guardian_fight showcase room, floor 12, seed 52, zoom 8.
  - Moves: rain, Ground the Storm, then Rapture (12.9 s).
  - The AFTER take is COMPLETE: 1136 frames plus the end shot, 0 script errors, 0 shader errors.
  - The two takes do not place the bodies the same way, because the fight AI does not run identically.

| file | frames | BEFORE (dc701351) | AFTER (+ a81bd9cc) |
|---|---|---|---|
| nb_rapture_f0840_before_after.png | f840, f860 (wind-up) | a thick dashed orange band round him | no band: only his thin gold scorch warning and the lift motes |
| nb_rapture_f0880_before_after.png | f880, f900 (landing) | the dashes plus a red-orange shock ring | a dark scorch spreading out behind a warm gold front, the same family as his warnings |

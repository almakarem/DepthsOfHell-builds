# Fight 1 -> 2 transition: the big bolt no longer blows Gideon out (gideon-hoh-flash)

Review item: the rain proof's f300 (round2/dx12_srgb/gideon_rain, `rain_f0300_gl_dx_before_after.png`), where the lightning column read near-white over Gideon's head and body on both renderers.

Diagnosis (FLASH_DIAG printed by the take tool at each still): his body was already out of every light of ours. Fight 1's body is on GideonArcs.CHAR_LAYER, and the Hand of Heaven's goes there through his aura from his reveal on. The big bolt's light (GideonArcLight, energy 2.2 down to 0.6) never reaches CHAR_LAYER. The light was not the cause. The two big bolts were drawn from the sky to the stone at his feet, so they passed through him, and their gold-white core and glow shell drew over his head and body while he knelt under them.

Fix: both big bolts now end 0.32 m over the higher of his two bodies' head bones (BIG_CROWN; 2.4 m up if there is no head). The crack, the scorch, the floor arcs, the light, the flash and the timing are unchanged.

- next-build branch: `gideon-hoh-flash-nb` @ 8aedee8a (off next-build 1b80bde0; merges cleanly onto c6d1d793)
- nb line: `gideon-hoh-k11` (928dfdd5, same change)
- Takes: field arena, fight 1's prayer start, game camera (38 deg, zoom 8), 1280x720 stills at transition time t (s).
  - BEFORE = dbfd35dd's gideon_transition.gd (bolts to the stone)
  - AFTER = 928dfdd5 (onto his crown)
- Renderers: D3D12 Forward+ and GL Compatibility

| sheet | moment |
|---|---|
| flash_t04.47_dx_before_after.png | the big bolt lands (fight 1's body, struck) |
| flash_t04.55_dx_before_after.png | the reveal: the Hand of Heaven kneels under the bolt |
| flash_t04.70_dx_before_after.png | the column at its widest, the floor arcs out |
| flash_t04.55_gl_before_after.png | the same reveal on GL Compatibility |

Test (gideon_transition): both big bolts end at his crown height (1.2-6 m up) over his spot.

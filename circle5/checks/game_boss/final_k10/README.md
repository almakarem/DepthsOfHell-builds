# Gressil (5-6, the Mire): rounds k8 to k10, pushed as c5g-boss cad1400c

c5g-boss on origin moved from b7d50832 to **cad1400c**: d2dbc4f0 plus 22 commits, all by almakarem, with no .import or _Color.jpg files.
It is READY in handoff/c5_merge_queue.md.
The coordinator looked at every pair below at full size before the push.

## Trees and renderer
- **k8 and k9 stills:** the local take tree (c5g-boss plus next-build 4d444db1, never pushed).
  On that tree ENV_MIRE's shared Cinematic keys (cine_moon, cine_haze, cine_falloff) are live, so it shows the shipping look.
- **k10 stills:** c5g-boss cad1400c itself.
  Without next-build's Lighting those keys are inert, so the Mire renders darker and more violet there.
  Ajvar's luma after: 31.9 on c5g-boss vs 38.3 on the take tree; frame 32 vs 43.
  Judge the k10 stills for shape and glare, not for overall light.
  The pair z25_after_k9_takeTree_vs_k10_c5gboss.jpg shows the difference.
- **Renderer:** all stills on Forward+ / Direct3D 12, 1920x1080, hidden desktop, memcap 5, own APPDATA.
  The fight movie (k9) is 1280x720.

## Fixes and their proof

| fix | proof | verdict |
|---|---|---|
| Puddle: soft radial shore matching its zone (visible shore 1.48-1.50 m for a 1.50 m zone) | puddle_x4_k8_vs_k9.png | accepted |
| Fouled spring: the k8 black beads and cartoon scum blotches removed | spring_x4_k5_vs_k8.png, spring_x4_k9_vs_k10.png | it reads as foul at the game camera (a dark olive disc against the turquoise clean springs); not blocking |
| Islands: uneven outline (radius within 12 % of r; measured 2.42-2.90 m), floor-material top, thin bank edge instead of an even dark band | islands_preflood_t61.5_k8_vs_k9.jpg | accepted |
| Flood: the rising mud now shows. MireFight._flood_look takes the mud's own sheets to no dry skin, glossy, rippling, darker olive. It is restored when he falls, on a rematch, or when the floor is left | islands_midflood_t77_k8_vs_k9.jpg, islands_midflood_t77_k9_x2.png, islands_fullflood_t86_k8_vs_k9.jpg | accepted |
| Flood glare: the brazier reflections are glints, not big orange blobs (flooded roughness 0.15, specular 0.45) | flood_game_k10.jpg, flood_island_k10.jpg, flood_glints_right_x1.png (a forced flood still: islands up, tide step 2) | accepted |
| No light of its own | EMIT: puddle 1/1, fouled spring 18 meshes / 3 materials, flood 82 / 2, islands 49 / 5; emission 0 on all | - |

**Follows in c5-light:** the fouled spring's in-surface polish.
- Scum moves into the sheet's own shader (0.8), with an in-surface muck/tide edge band.
- The smears go inside the stones (r 0.6-0.85).
- No separate meshes.

## Tests

| run | tree | groups | result |
|---|---|---|---|
| k9b | 8c931695 | G1-G3 | import 0, PARSE_ALL 493/0, ok 720, scripterr 0 |
| k9t | 636a9b6e | gressil_phase3 + gressil_floor | ok 58, FAIL 0 |
| k10 | cad1400c | import, parse, gressil_phase3 + gressil_floor; takes | import 0, PARSE_ALL 493/0, ok 58, FAIL 0; takes scripterr 0 |

k9b had two FAILs:
- "every mob, Guardian… own line": the known voices check, also in k3, k5 and k8, and not this branch's.
- My new flood test: it compared against the skin value while the first step's tween was already running.
  Fixed in 636a9b6e by checking against Liquids' dry bog skin.
  Green in k9t and k10: "skin 0.70 -> 0.00, roughness 0.15, and back to 0.70".

**Co-op:** k7c on 797d9c1a passed gressil_coop at 99/0.
diffstat_797d9c1a_cad1400c.txt shows the changes since then, in 4 files:
- gressil_fx.gd and mire_fight.gd: looks;
- c5_gressil_tests.gd;
- the takes tool.

The only networked part is the flood look on the guest. It rides the pre-existing gr_tide message (payload unchanged), which now also calls _flood_look.
So there was no k9c. The integrator's co-op run on circle-five checks the guest's flood look.

## Shared files
These are named in MERGE_NOTES and in the READY line:
- **scripts/world/dungeon_builder.gd:** the `no_cauldron` guard is inert unless a layout flags it. Only mire_arena sets it, and a test proves both ways.
- **scripts/world/brazier.gd:** `ignite(quiet := false)` is additive. Only MireFight passes true; the default path is unchanged.
- **scripts/main.gd:** the ENV_MIRE line only.

diffstat_origin_b7d50832_cad1400c.txt is the whole push.

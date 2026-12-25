# D3D12 sRGB audit: shader colour uniforms with no `source_color` (round 2)

gf_srgb, 2026-12-25. Read-only. Branches: **origin/tripo-rigs** (33cf6637) and **next-build 80dbfd11** (tripo-rigs is an ancestor of it).

**The bug.** Forward+ (D3D12, AMSA's renderer) works in linear light: a `vec3`/`vec4` uniform with no `source_color` (or old `hint_color`) is taken as linear, and a value meant as sRGB comes out about v^(1/2.2): pale. A Vector3 sent to a `source_color` uniform skips the conversion too (Godot converts only Color values). The game's OpenGL (Compatibility) draws them as written, so it is the reference look. The fix is the one in arm-fix-gideon_hoh 41ff902d: `: source_color` on the uniform and Color values (not Vector3) in `set_shader_parameter`.

**Columns.** *GL* is the main colour as written (the OpenGL look, 0-255); *D3D12* is what Forward+ shows, (v^(1/2.2)) x 255. For a lit shader's tint the same holds for its multiplier. Line numbers are the same on both branches unless shown as `tr N / nb M`.

## Summary

- 91 colour uniforms pale on D3D12 with no colour hint, 15 more set from a Vector3 into a `source_color` uniform (also pale), 9 multipliers > 1 (skip), 21 not colours (skip).

- By owner (both kinds): Gideon 28, Eclipse gem 9, Olivier 8, Lazarus 7, World 7, Gideon HoH 6, Verrier 5, Hero skills 5, Twilight Oath 5, Dawn Arc gem 4, Whole Knight 4, World / hero skills 3, The Pit 3, Aria 2, Sun Sigil gem 2, Shared scorch (7 owners) 2, Lazarus Chained 2, Malakar 2, Ravus 2.

- Taken by other threads (leave alone): shaders/lava.gdshader ("Fix ugly lava, water and liquids"). Landing scorches (the shared EvelynFx.scorch_mark and its 7 owners' rims / bodies, and Aria's, Lazarus's, Lazarus Chained's, Malakar's and Ravus's own scorch shaders, 12 rows): taken: dx12-colours (the effects thread, 10bea3b8, unmerged), which makes them source_color and passes Colors to scorch_mark. Its test agrees with this audit: a source_color default is converted on Forward+, a Vector3 set into one is not. W3, in progress: the Dawn Arc gem rows (dawn_arc.gd) and the Sun Sigil gem rows (boss_gem_fx.gd RAY_SHADER). The status column says which rows are open.

- Also made source_color on dx12-colours 10bea3b8 (unmerged): Lazarus's lazarus_fx.gd 622/623 and 766/767, shaders/court_seal.gdshader 13/14, shaders/defiance_rune.gdshader 18-20 (status column).

- Fixed already: Gideon fight 1's gideon_fx.gd colours on branch gideon-fx-srgb (this round, not merged): the wave, spear and Judgement column, the light shapes and slabs, Sun Brand's flames, the Final Judgement's lit field, solid shafts, god rays and light pools (all but its heat layer, see its row); Gideon HoH's answering shafts (GideonHohReads.answer_shaft, its SHAFT colours, Vector3 -> Color: gideon-fight-wipes only, not on these branches) fixed on gideon-fight-wipes (W2); Gideon HoH's RIBBON / CRACK on arm-fix-gideon_hoh 41ff902d (not merged). On next-build, shaders/lava.gdshader is rewritten with source_color and shaders/gideon_warn.gdshader is gone (the floor-warnings merge), so those rows are tripo-rigs only.

- Darks suffer most: a scorch body of 0.11 shows as 0.37 (28 -> 94 of 255), so every landing scorch reads as a grey-brown smudge on D3D12, not a burn.

## Colour uniforms with no source_color / hint_color

| file:line | uniform | owner | branch | set from | GL (0-255) | D3D12 (pale) | status |
|---|---|---|---|---|---|---|---|
| assets/characters/guardians/gideon/gideon_plate.gdshader:23 | `steel_tint` | Gideon (fight 1): the steel pass over his plate armour | both | default only | (219, 242, 219) | (238, 249, 238) | fixed on gideon-fx-srgb, its own commit (a character-look change: AMSA decides) |
| assets/characters/guardians/gideon_hoh/gideon_hoh_plate.gdshader:26 | `steel_tint` | Gideon, Hand of Heaven (fight 2): steel pass over his plate | both | default only | (219, 242, 219) | (238, 249, 238) | fixed on gideon-fx-srgb, its own commit (a character-look change: AMSA decides) |
| assets/characters/guardians/olivier/olivier_robe.gdshader:33 | `cream_hi` | Olivier: the cream pass over his robe and wings | both | default only | (214, 176, 110) | (236, 215, 174) | open |
| assets/characters/guardians/olivier/olivier_robe.gdshader:34 | `cream_lo` | Olivier: robe pass | both | default only | (102, 66, 33) | (168, 138, 101) | open |
| assets/characters/guardians/olivier/olivier_robe.gdshader:38 | `gold_hi` | Olivier: robe pass (gold trim) | both | default only | (143, 107, 51) | (196, 172, 123) | open |
| assets/characters/guardians/olivier/olivier_robe.gdshader:39 | `gold_lo` | Olivier: robe pass (gold trim) | both | default only | (51, 26, 6) | (123, 90, 48) | open |
| assets/characters/guardians/olivier/olivier_robe.gdshader:43 | `hair_hi` | Olivier: robe pass (hair) | both | default only | (219, 181, 97) | (238, 218, 164) | open |
| assets/characters/guardians/olivier/olivier_robe.gdshader:41 | `skin_lo` | Olivier: robe pass (skin) | both | default only | (76, 38, 15) | (148, 108, 71) | open |
| assets/characters/guardians/olivier/olivier_robe.gdshader:42 | `skin_mid` | Olivier: robe pass (skin) | both | default only | (209, 133, 51) | (233, 189, 123) | open |
| assets/characters/guardians/olivier/olivier_robe.gdshader:46 | `tint` | Olivier: his cursed tint (olivier.gd, CURSED_TINT tween) | both | Vector3 (olivier.gd 258/382/385) | (158, 128, 117) | (205, 186, 179) | open |
| scripts/combat/aria_fx.gd:1115 | `body` | Aria: her landing scorch | both | default only | (13, 2, 8) | (65, 28, 52) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/aria_fx.gd:1114 | `rim` | Aria: her landing scorch | both | default only | (92, 26, 61) | (160, 90, 133) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/boss_gem_fx.gd:1398 | `ember` | Eclipse gem: the corona's ember rays | next-build only | default only | (242, 102, 41) | (249, 168, 111) | open |
| scripts/combat/boss_gem_fx.gd:1397 | `gold` | Eclipse gem: the darkened sun's corona | next-build only | default only | (255, 204, 107) | (255, 230, 172) | open |
| scripts/combat/boss_gem_fx.gd:1241 | `cold` | Eclipse gem: the twilight floor | next-build only | default only | (143, 107, 255) | (196, 172, 255) | open |
| scripts/combat/boss_gem_fx.gd:1240 | `deep` | Eclipse gem: the twilight floor (dark half) | next-build only | default only | (9, 3, 18) | (56, 34, 76) | open |
| scripts/combat/boss_gem_fx.gd:1239 | `gold` | Eclipse gem (hero skill): the twilight floor | next-build only | default only | (255, 199, 97) | (255, 228, 164) | open |
| scripts/combat/boss_gem_fx.gd:1340 | `deep` | Eclipse gem: the mark under an enemy | next-build only | default only | (8, 3, 15) | (52, 31, 71) | open |
| scripts/combat/boss_gem_fx.gd:1339 | `gold` | Eclipse gem: the mark under an enemy | next-build only | default only | (255, 204, 102) | (255, 230, 168) | open |
| scripts/combat/boss_gem_fx.gd:1341 | `steel` | Eclipse gem: the mark under an enemy | next-build only | default only | (178, 158, 255) | (217, 205, 255) | open |
| scripts/combat/boss_gem_fx.gd:tr 1130 / nb 1919 | `core` | Sun Sigil gem (Gideon's, hero skill): the ray blades (sun_flash, sun_flare) | both | default only | (255, 199, 87) | (255, 228, 156) | W3, in progress |
| scripts/combat/boss_gem_fx.gd:tr 1131 / nb 1920 | `rim` | Sun Sigil gem: the ray blades | both | default only | (219, 112, 26) | (238, 176, 90) | W3, in progress |
| scripts/combat/boss_gem_fx.gd:1423 | `gold` | Eclipse gem: the light streaks | next-build only | default only | (255, 209, 115) | (255, 233, 177) | open |
| scripts/combat/dawn_arc.gd:297 | `core` | Dawn Arc gem (Gideon's, hero skill): the blade gleam | both | default only | (255, 214, 117) | (255, 236, 179) | W3, in progress |
| scripts/combat/dawn_arc.gd:298 | `rim` | Dawn Arc gem: the blade gleam | both | default only | (235, 140, 36) | (246, 194, 104) | W3, in progress |
| scripts/combat/dawn_arc.gd:358 | `body` | Dawn Arc gem: the blade ribbon (Ribbon) | both | default only | (204, 97, 20) | (230, 164, 81) | W3, in progress |
| scripts/combat/dawn_arc.gd:359 | `edge` | Dawn Arc gem: the blade ribbon (Ribbon) | both | default only | (255, 178, 61) | (255, 217, 133) | W3, in progress |
| scripts/combat/evelyn_fx.gd:243 | `body` | Shared landing scorch (as above), its dark middle | both | Vector3 (evelyn_fx.gd 274), from each owner's SCORCH_BODY | (28, 13, 20) | (93, 65, 81) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/evelyn_fx.gd:242 | `rim` | Shared landing scorch (EvelynFx.scorch_mark): Evelyn, Evelyn the Judged, Cerberus, Gideon, Gideon HoH, Gorger, Lucia; each passes its own rim | both | Vector3 (evelyn_fx.gd 273), from each owner's SCORCH_RIM | (56, 31, 33) | (128, 97, 101) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/gideon_fx.gd:tr 1847 / nb 1844 | `amber` | Gideon: Final Judgement's lit field | both | default only | (242, 140, 33) | (249, 194, 101) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:tr 1848 / nb 1845 | `deep` | Gideon: Final Judgement's lit field | both | default only | (178, 76, 13) | (217, 148, 65) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:tr 2390 / nb 2387 | `amber` | Gideon: Final Judgement's heat haze tint | both | default only | (230, 115, 26) | (243, 177, 90) | skipped on gideon-fx-srgb: the heat layer reads the screen texture and does its own pow 2.2, so a hint would convert twice; needs a renderer-aware fix (open) |
| scripts/combat/gideon_fx.gd:tr 1951 / nb 1948 | `core` | Gideon: Final Judgement's solid shafts | both | Vector3 FJ_SOLID_CORE | (255, 184, 71) | (255, 220, 143) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:tr 1952 / nb 1949 | `edge` | Gideon: Final Judgement's solid shafts (silhouette) | both | default only | (115, 43, 5) | (177, 114, 43) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:tr 1950 / nb 1947 | `gold` | Gideon: Final Judgement's solid shafts (fj_solid, the default) | both | Vector3 FJ_SOLID_GOLD | (242, 143, 31) | (249, 196, 97) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:630 | `core` | Gideon: Final Judgement's falling column | both | default (judgement); Vector3 FJ_CORE (fj_shafts) | (255, 194, 102) | (255, 225, 168) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:629 | `gold` | Gideon: Final Judgement's falling column (fight 1 judgement; the FJ shafts too when GIDEON_FJ_SOLID=0) | both | default (judgement); Vector3 FJ_GOLD (fj_shafts) | (255, 189, 82) | (255, 222, 152) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:757 | `core` | Gideon: light shapes (lance link, shield burst, thrust light, Rising Dawn pillar, Sun Brand flames; the thrust wake and sun rays via light_slab) | both | default (light_shape); Vector3 BRAND_CORE (light_slab) | (255, 178, 66) | (255, 217, 138) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:758 | `rim` | Gideon: light shapes (as above) | both | default (light_shape); Vector3 BRAND_RIM (light_slab) | (204, 92, 18) | (230, 160, 76) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:442 | `core` | Gideon: Lance of Light's spear | both | Vector3 LANCE_CORE | (255, 178, 66) | (255, 217, 138) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:443 | `rim` | Gideon: Lance of Light's spear | both | Vector3 LANCE_RIM | (209, 92, 15) | (233, 160, 71) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:292 | `amber` | Gideon: Dawn Arc's floor wave | both | default only | (199, 92, 18) | (228, 160, 76) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:291 | `gold` | Gideon fight 1: Dawn Arc's floor wave (also the Dawn Arc gem's wave, dawn_arc.gd, defaults) | both | default only | (255, 173, 61) | (255, 214, 133) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_ground.gd:31 | `crack_gold` | Gideon: GideonGround cracks | both | default; Vector3 HALLOWED_CRACK (circle) | (242, 143, 36) | (249, 196, 104) | open |
| scripts/combat/gideon_ground.gd:24 | `gold` | Gideon: GideonGround floor light (the Lance's floor line; Consecrate's k28 circle when GIDEON_SEAMS=0) | both | default (lance line); Vector3 HALLOWED (circle) | (255, 184, 76) | (255, 220, 148) | open |
| scripts/combat/gideon_ground.gd:25 | `umber` | Gideon: GideonGround floor light | both | default only | (64, 38, 15) | (136, 108, 71) | open |
| scripts/combat/gideon_hoh_fx.gd:139 | `dark` | Gideon HoH: hammer crack decal. Fixed on arm-fix-gideon_hoh 41ff902d | both | Vector3 CRACK_DARK | (18, 11, 6) | (76, 62, 48) | fixed on arm-fix-gideon_hoh 41ff902d |
| scripts/combat/gideon_hoh_fx.gd:140 | `seam` | Gideon HoH: hammer crack seam. Fixed on arm-fix-gideon_hoh 41ff902d | both | Vector3 CRACK_SEAM | (178, 82, 13) | (217, 152, 65) | fixed on arm-fix-gideon_hoh 41ff902d |
| scripts/combat/gideon_hoh_fx.gd:110 | `core` | Gideon HoH: crack wakes, bolts, sky strikes (also tinted by WkFx._tint for the Whole Knight's holy strikes, Vector3). Fixed on arm-fix-gideon_hoh 41ff902d, not merged | both | Vector3 CORE | (242, 153, 41) | (249, 202, 111) | fixed on arm-fix-gideon_hoh 41ff902d |
| scripts/combat/gideon_hoh_fx.gd:112 | `edge` | Gideon HoH: wakes/bolts (as above) | both | Vector3 EDGE | (138, 59, 10) | (193, 131, 59) | fixed on arm-fix-gideon_hoh 41ff902d |
| scripts/combat/gideon_hoh_fx.gd:111 | `gold` | Gideon HoH: wakes/bolts (as above) | both | Vector3 GOLD | (214, 107, 20) | (236, 172, 81) | fixed on arm-fix-gideon_hoh 41ff902d |
| scripts/combat/gideon_trail.gd:17 | `body` | Gideon: his sword trails (GideonTrail) | both | default only | (204, 97, 20) | (230, 164, 81) | open |
| scripts/combat/gideon_trail.gd:18 | `edge` | Gideon: his sword trails (GideonTrail) | both | default only | (255, 178, 61) | (255, 217, 133) | open |
| scripts/combat/lazarus_fx.gd:622 | `body` | Lazarus: the shield ward's dome (WardShell) | both | default only | (41, 122, 235) | (111, 183, 246) | fixed on dx12-colours (10bea3b8, unmerged) |
| scripts/combat/lazarus_fx.gd:623 | `rim` | Lazarus: the ward dome's silhouette | both | default only | (204, 242, 255) | (230, 249, 255) | fixed on dx12-colours (10bea3b8, unmerged) |
| scripts/combat/lazarus_fx.gd:638 | `col` | Lazarus: the ward's halo | both | default only | (107, 204, 255) | (172, 230, 255) | open |
| scripts/combat/lazarus_fx.gd:564 | `body` | Lazarus: his landing scorch | both | default only | (8, 11, 18) | (52, 62, 76) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/lazarus_fx.gd:563 | `rim` | Lazarus: his landing scorch | both | default only | (31, 69, 107) | (97, 141, 172) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/lazarus_fx.gd:766 | `head` | Lazarus: his whirl's arcs (WhirlArcs) | both | Vector3 HEAD | (158, 219, 255) | (205, 238, 255) | fixed on dx12-colours (10bea3b8, unmerged) |
| scripts/combat/lazarus_fx.gd:767 | `tail` | Lazarus: his whirl's arcs (WhirlArcs) | both | Vector3 TAIL | (36, 122, 242) | (104, 183, 249) | fixed on dx12-colours (10bea3b8, unmerged) |
| scripts/combat/lazchained_fx.gd:722 | `body` | Lazarus Chained: his landing scorch | both | default only | (6, 13, 13) | (48, 65, 65) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/lazchained_fx.gd:721 | `rim` | Lazarus Chained: his landing scorch | both | default only | (18, 74, 64) | (76, 145, 136) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/malakar_fx.gd:486 | `body` | Malakar: his landing scorch | both | default only | (28, 5, 8) | (93, 43, 52) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/malakar_fx.gd:485 | `rim` | Malakar: his landing scorch | both | default only | (76, 15, 18) | (148, 71, 76) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/ravus_fx.gd:598 | `body` | Ravus: his landing scorch | both | default only | (23, 26, 31) | (85, 90, 97) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/ravus_fx.gd:597 | `rim` | Ravus: his landing scorch | both | default only | (76, 84, 97) | (148, 154, 164) | taken: dx12-colours (10bea3b8, unmerged) |
| scripts/combat/twilight.gd:271 | `ember` | Whole Knight: the Twilight seam line | next-build only | Vector3 LINE_EMBER | (255, 115, 46) | (255, 177, 117) | open |
| scripts/combat/twilight.gd:270 | `gold` | Whole Knight: the Twilight arena's turning seam line | next-build only | Vector3 LINE_GOLD | (255, 237, 191) | (255, 247, 224) | open |
| scripts/combat/wk_fx.gd:184 | `tint` | Whole Knight: the shield / flail star flash (WkFx._star) | next-build only | Vector3 (WHITE / EMBER) | (255, 87, 20) | (255, 156, 81) | open |
| scripts/items/twilight_oath.gd:270 | `col` | Twilight Oath (hero weapon, the Whole Knight's drop): the crescent | next-build only | Vector3 CRESCENT col | (235, 51, 10) | (246, 123, 59) | open |
| scripts/items/twilight_oath.gd:271 | `core` | Twilight Oath: the crescent's hot edge | next-build only | Vector3 CRESCENT core | (255, 148, 41) | (255, 199, 111) | open |
| scripts/items/twilight_oath.gd:368 | `dark_col` | Twilight Oath: the twilight disc (dusk half) | next-build only | Vector3 DUSK_FLOOR | (250, 76, 15) | (253, 148, 71) | open |
| scripts/items/twilight_oath.gd:367 | `light_col` | Twilight Oath: the twilight disc (light half) | next-build only | Vector3 GOLD (WkFx) | (255, 199, 92) | (255, 228, 160) | open |
| scripts/items/twilight_oath.gd:369 | `seam_col` | Twilight Oath: the disc's seam | next-build only | Vector3 WHITE (WkFx) | (255, 247, 224) | (255, 251, 241) | open |
| shaders/court_seal.gdshader:13 | `brass` | Verrier: the Court of Edicts' floor seal (also the Edict gem in boss_gem_fx) | both | default only | (143, 107, 51) | (196, 172, 123) | fixed on dx12-colours (10bea3b8, unmerged) |
| shaders/court_seal.gdshader:14 | `bright` | Verrier: the court seal while an Edict is in force | both | default only | (255, 204, 82) | (255, 230, 152) | fixed on dx12-colours (10bea3b8, unmerged) |
| shaders/defiance_rune.gdshader:20 | `core` | Verrier: the Defiance rune | both | default only | (255, 199, 115) | (255, 228, 177) | fixed on dx12-colours (10bea3b8, unmerged) |
| shaders/defiance_rune.gdshader:18 | `dim` | Verrier: the Defiance rune in his court floor | both | default only | (158, 26, 18) | (205, 90, 76) | fixed on dx12-colours (10bea3b8, unmerged) |
| shaders/defiance_rune.gdshader:19 | `hot` | Verrier: the Defiance rune | both | default only | (255, 92, 31) | (255, 160, 97) | fixed on dx12-colours (10bea3b8, unmerged) |
| shaders/flood_water.gdshader:tr 9 / nb 18 | `deep` | World: standing water / mud (Second, Third Circle floods) | both | default only | (5, 8, 11) | (43, 52, 62) | open |
| shaders/flood_water.gdshader:tr 10 / nb 19 | `sky` | World: standing water's sky reflection | both | default only | (41, 48, 64) | (111, 120, 136) | open |
| shaders/gideon_warn.gdshader:22 | `dark` | Gideon: his warning telegraphs (fill) | tripo-rigs only (fixed or gone on next-build) | default only | (11, 7, 4) | (62, 50, 39) | open |
| shaders/gideon_warn.gdshader:21 | `gold` | Gideon: his warning telegraphs (warn_style) | tripo-rigs only (fixed or gone on next-build) | default only | (168, 92, 20) | (211, 160, 81) | open |
| shaders/gideon_warn.gdshader:20 | `steel` | Gideon: his warning telegraphs | tripo-rigs only (fixed or gone on next-build) | default only | (18, 17, 15) | (76, 74, 71) | open |
| shaders/ground.gdshader:26 | `ash_color` | World: dungeon floors, ash near lava (data/ground.json lava_ash) | both | Vector3 (ground.gd 272) | (18, 15, 15) | (76, 71, 71) | open |
| shaders/ground.gdshader:25 | `grime_color` | World: dungeon floors, the grime by the walls | both | default only | (8, 6, 6) | (52, 48, 48) | open |
| shaders/lava.gdshader:7 | `cool` | World: lava crust | tripo-rigs only (fixed or gone on next-build) | default only | (89, 8, 3) | (158, 52, 31) | TAKEN: "Fix ugly lava, water and liquids" |
| shaders/lava.gdshader:6 | `hot` | World: lava pits and the boss fire | tripo-rigs only (fixed or gone on next-build) | default only | (255, 140, 31) | (255, 194, 97) | TAKEN: "Fix ugly lava, water and liquids" |
| shaders/pit_ground.gdshader:69 | `ash_glow` | The Pit: floor ash glow | next-build only | default only | (26, 20, 9) | (90, 81, 56) | open |
| shaders/pit_ground.gdshader:28 | `grime_color` | The Pit: floor grime | next-build only | default only | (8, 6, 6) | (52, 48, 48) | open |
| shaders/pit_wall.gdshader:21 | `top_tint_dark` | The Pit: wall tops, dark-half tint | next-build only | Vector3 (pit_look.gd 642) | (115, 92, 82) | (177, 160, 152) | open |

## Has source_color, but set from a Vector3 (conversion skipped: pale too)

(Not on these branches, so not a row of its own: scripts/combat/gideon_hoh_reads.gd answer_shaft's `core` / `gold` on gideon-fight-wipes: fixed on gideon-fight-wipes (W2).)

| file:line | uniform | owner | branch | set from | GL (0-255) | D3D12 (pale) | status |
|---|---|---|---|---|---|---|---|
| scripts/combat/gideon_fx.gd:tr 2069 / nb 2066 | `col` | Gideon: Final Judgement's light pools | both | Vector3 FJ_POOL_COL into a source_color uniform | (242, 140, 41) | (249, 194, 111) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:tr 2046 / nb 2043 | `col` | Gideon: Final Judgement's god rays | both | Vector3 FJ_RAY_COL into a source_color uniform | (235, 133, 36) | (246, 189, 104) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:1123 | `amber` | Gideon: Sun Brand's flames and char | both | Vector3 SB_AMBER into a source_color uniform | (122, 54, 11) | (183, 125, 62) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:1124 | `chr` | Gideon: Sun Brand's char | both | Vector3 SB_CHAR into a source_color uniform | (33, 17, 8) | (101, 74, 52) | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:1122 | `gold` | Gideon: Sun Brand's flames and char | both | Vector3 SB_GOLD into a source_color uniform | (163, 107, 33) | (208, 172, 101) | fixed on gideon-fx-srgb |
| scripts/combat/wk_fx.gd:829 | `edge_col` | Whole Knight: the light/dark flood's edge | next-build only | Vector3 literal into a source_color uniform | (255, 89, 26) | (255, 158, 90) | open |
| shaders/flame.gdshader:13 | `color` | World / combat: FlameBody fires (torches, burning, the Pit's hell/holy fires) | both | Vector3 into a source_color uniform (flame_body.gd 58, pit_look.gd 809) | (255, 128, 38) | (255, 186, 108) | open |
| shaders/fx_fireball.gdshader:8 | `color` | Hero skills (ElementFx.fire_core) | both | Vector3 into a source_color uniform (element_fx.gd 701) | (255, 115, 26) | (255, 177, 90) | open |
| shaders/fx_flare.gdshader:6 | `color` | Hero skills (ElementFx.flare) | both | Vector3 into a source_color uniform (element_fx.gd 626) | (255, 204, 128) | (255, 230, 186) | open |
| shaders/fx_shaft.gdshader:8 | `color` | Hero skills (ElementFx.shafts) | both | Vector3 into a source_color uniform (element_fx.gd 1470) | (255, 217, 115) | (255, 237, 177) | open |
| shaders/fx_shell.gdshader:6 | `color` | Hero skills (ElementFx.shell) | both | Vector3 into a source_color uniform (element_fx.gd 1856) | (153, 204, 255) | (202, 230, 255) | open |
| shaders/fx_vortex.gdshader:7 | `color` | Hero skills (ElementFx.vortex) | both | Vector3 into a source_color uniform (element_fx.gd 1221) | (140, 38, 230) | (194, 108, 243) | open |
| shaders/liquid.gdshader:10 | `deep` | Hero skills / world: flowing water (ElementFx.water_material) | both | Vector3 WATER_DEEP into a source_color uniform | (13, 56, 115) | (65, 128, 177) | open |
| shaders/liquid.gdshader:12 | `foam` | Flowing water (as above) | both | Vector3 literal into a source_color uniform | (230, 247, 255) | (243, 251, 255) | open |
| shaders/liquid.gdshader:11 | `light` | Flowing water (as above) | both | Vector3 WATER_LIGHT into a source_color uniform | (89, 178, 255) | (158, 217, 255) | open |

## Multipliers > 1: not a plain colour, skip

Floor and wall tints in data/ground.json are brightness multipliers (most 1.5 - 4.0) over sRGB-decoded textures. They want linear (or a retune), not source_color; listed so nobody 'fixes' them blindly. Their hue tilt (e.g. [3.3, 2.9, 2.4]) is flattened on D3D12 as well.

| file:line | uniform | owner | branch | set from | verdict |
|---|---|---|---|---|---|
| shaders/ground.gdshader:15 | `tint_a` | World: dungeon floor surface A tint (data/ground.json surfaces.*.tint, mostly 1.5-4.0) | both | Vector3 (ground.gd 291, pit_look.gd 586) | multiplier, mostly > 1: wants linear, skip |
| shaders/ground.gdshader:16 | `tint_b` | World: dungeon floor surface B tint (as above) | both | Vector3 (ground.gd 291, pit_look.gd 587) | multiplier, mostly > 1: wants linear, skip |
| shaders/pit_ground.gdshader:21 | `tint_a` | The Pit (Whole Knight's arena): floor tint | next-build only | Vector3 (pit_look.gd 586) | multiplier, mostly > 1: wants linear, skip |
| shaders/pit_ground.gdshader:22 | `tint_b` | The Pit: floor tint B | next-build only | Vector3 (pit_look.gd 587) | multiplier, mostly > 1: wants linear, skip |
| shaders/pit_wall.gdshader:18 | `tint` | The Pit: walls, tint | next-build only | Vector3 (pit_look.gd 639) | multiplier, mostly > 1: wants linear, skip |
| shaders/pit_wall.gdshader:19 | `tint_dark` | The Pit: walls, dark-half tint | next-build only | Vector3 (pit_look.gd 640) | multiplier, mostly > 1: wants linear, skip |
| shaders/pit_wall.gdshader:20 | `top_tint` | The Pit: wall tops, tint (default [1.5, 1.3, 1.0]) | next-build only | Vector3 (pit_look.gd 641) | multiplier, mostly > 1: wants linear, skip |
| shaders/wall.gdshader:15 | `tint` | World: dungeon walls (WallKit), tint from data/ground.json | both | Vector3 (wall_kit.gd 131) | multiplier, mostly > 1: wants linear, skip |
| shaders/wall.gdshader:16 | `top_tint` | World: dungeon wall tops (WallKit) | both | Vector3 (wall_kit.gd 132) | multiplier, mostly > 1: wants linear, skip |

## Not colours: skip

| file:line | uniform | branch | verdict |
|---|---|---|---|
| scripts/combat/gideon_fx.gd:tr 1851 / nb 1848 | `vec3 f` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/gideon_fx.gd:tr 1850 / nb 1847 | `vec3 s` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/gideon_fx.gd:tr 2393 / nb 2390 | `vec3 f` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/gideon_fx.gd:tr 2392 / nb 2389 | `vec3 s` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/gideon_fx.gd:tr 2464 / nb 2461 | `vec3 f` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/gideon_fx.gd:tr 2458 / nb 2455 | `vec3 o` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/gideon_fx.gd:tr 2463 / nb 2460 | `vec3 s` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/gideon_fx.gd:tr 2095 / nb 2092 | `vec3 c` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/gideon_fx.gd:tr 2098 / nb 2095 | `vec3 f` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/gideon_fx.gd:tr 2097 / nb 2094 | `vec3 s` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/lazarus_fx.gd:643 | `vec3 plane_n` | both | not a colour (position / direction / rect / array): skip |
| scripts/combat/lazarus_fx.gd:642 | `vec3 plane_p` | both | not a colour (position / direction / rect / array): skip |
| shaders/cloth.gdshader:14 | `vec3 out_dir` | both | not a colour (position / direction / rect / array): skip |
| shaders/flame.gdshader:18 | `vec3 lean` | both | not a colour (position / direction / rect / array): skip |
| shaders/flood_water.gdshader:17 | `vec4 mask_rect` | next-build only | not a colour (position / direction / rect / array): skip |
| shaders/lava.gdshader:24 | `vec4 mask_rect` | next-build only | not a colour (position / direction / rect / array): skip |
| shaders/pit_flat.gdshader:18 | `vec3 line_c` | next-build only | not a colour (position / direction / rect / array): skip |
| shaders/pit_ground.gdshader:51 | `vec4 calm` | next-build only | not a colour (position / direction / rect / array): skip |
| shaders/pit_ground.gdshader:70 | `vec3 drop_c` | next-build only | not a colour (position / direction / rect / array): skip |
| shaders/pit_ground.gdshader:31 | `vec3 line_c` | next-build only | not a colour (position / direction / rect / array): skip |
| shaders/pit_wall.gdshader:31 | `vec3 line_c` | next-build only | not a colour (position / direction / rect / array): skip |

## Vertex colours as albedo without `vertex_color_is_srgb` (Gideon files, round 3)

StandardMaterial3Ds with `vertex_color_use_as_albedo` and no `vertex_color_is_srgb`: Forward+ takes the vertex / particle-ramp colours as linear (pale); Compatibility already works in sRGB (`vertex_color_is_srgb` does nothing there). Grepped on tripo-rigs 33cf6637, gideon-fight-int 0fa116ca, arm-fix-gideon_hoh 5ae03c4d, gideon-fight-wipes ff212cce, gideon-fight-drops 05954e47, gideon-fight-arena ac409f32, gideon-fight-story f313118b. None was tuned around the pale look (their colours were tuned on OpenGL; no D3D12 retune in their history), so the flag alone matches D3D12 to OpenGL.

| file:line | owner | branches | what | colours | status |
|---|---|---|---|---|---|
| scripts/combat/gideon_fx.gd:tr 1641 (int / story 1650) | Gideon fight 1: GideonFx.horns (the crown's horns on the hero, lit) | all | horn vertex colours | from _horn_mesh | fixed on gideon-fx-srgb 2556f3f3 |
| scripts/combat/gideon_fx.gd:tr 1735 (int / story 1744) | Gideon fight 1: GideonFx.leap_mark (unshaded, transparent floor rings) | all | ring vertex colours | from its rings | fixed on gideon-fx-srgb 2556f3f3 |
| scripts/combat/gideon_hammer_charge.gd:183 | Gideon HoH: the hammer charge's sparks (CPUParticles3D) | all | colour ramp | (255, 199, 97) -> (217, 128, 31) | fixed on gideon-hoh-srgb d0adc34f (off arm-fix-gideon_hoh, for its owner to cherry-pick) |
| scripts/combat/gideon_spear_charge.gd:91 | Gideon HoH: the spear charge's sparks | all | colour ramp | (255, 199, 97) -> (217, 128, 31) | fixed on gideon-hoh-srgb d0adc34f |
| scripts/combat/gideon_holy_aura.gd:111 (int / wipes / story 112) | Gideon HoH: the holy aura's motes | all | colour ramp from MOTE_COL | (255, 173, 61) -> (217, 107, 20) | fixed on gideon-hoh-srgb d0adc34f |
| scripts/combat/gideon_hoh_reads.gd:165 (int / wipes / story 383) | Gideon HoH reads: GideonHohReads.motes (gold motes) | all | colour ramp | (255, 179, 66) -> (217, 107, 20) | fixed on gideon-wipes-srgb 77c3cb51 (off gideon-fight-wipes, for its owner to cherry-pick) |
| scripts/world/field_of_two_weeks.gd:701 (int 672) | Gideon's arena: the rain | arena, int | white ramp (its colour is albedo_color, a Color: converted) | white | skip: white is the same in both spaces |

(Not Gideon, for the effects thread: scripts/combat/twilight.gd:238 and wk_fx.gd:353 / 400 on int, wipes, drops, arena, story.)

## Colour textures through a `sampler2D` with no `source_color` (Gideon / HoH / drops / arena / wipes / story, round 3)

None. Every hint-less sampler2D in those branches' Gideon, HoH, drops, arena, wipes and story files is data, read for one channel: boss_gem_fx.gd:1506 `sheet` (int, drops; the sun column's ray mask, `.r`), shaders/field_fog.gdshader:10 and field_shaft.gdshader:8/10 `noise_tex` (noise, `.r`), shaders/field_ground.gdshader:13/15 `macro` (macro noise, `.r`): correct as they are. Their colour textures (plate albedo, field grass / earth albedo) already have source_color.

## Notes

- Scope: every `uniform vec3`/`vec4` in .gdshader files and in shader code strings inside .gd files (tests excluded), on both branches, with every `set_shader_parameter` in .gd and `shader_parameter/` in .tres/.tscn traced to its material by hand. Default-only uniforms are included: their vec3 literal is sRGB-meant and equally pale.

- The shared scorch (EvelynFx.scorch_mark), each owner's rim / body, GL -> D3D12: Evelyn (56, 31, 33) / (28, 13, 20) -> (128, 97, 101) / (93, 65, 81); Evelyn the Judged (61, 43, 23) / (28, 19, 10) -> (133, 114, 85) / (93, 79, 59); Cerberus (158, 51, 10) / (20, 8, 5) -> (205, 123, 59) / (81, 52, 43); Gideon (61, 41, 18) / (31, 20, 10) -> (133, 111, 76) / (97, 81, 59); Gideon HoH (38, 22, 9) / (13, 9, 5) -> (108, 83, 56) / (65, 56, 43); Gorger (107, 76, 31) / (26, 18, 8) -> (172, 148, 97) / (90, 76, 52); Lucia (51, 38, 71) / (23, 15, 36) -> (123, 108, 143) / (85, 71, 104).

- Not covered: colour literals inside shader code (`ALBEDO = vec3(...)`) and Effekseer effects; they have the same linear/sRGB gap on Forward+.

- `source_color` uniforms left at their default are not listed (their default is a colour literal on a colour uniform); this audit did not test whether Godot linearizes such defaults, so the gideon-fx-srgb fix sets its Colors explicitly.

- tests/run_tests.gd reads some of these defaults by regex (`_test_vfx_gideon`, `uniform vec3 %s = vec3(`; and `steel_tint` at ~28812 on next-build): adding `: source_color` needs the regex to allow it (gideon-fx-srgb does this for the Gideon one).


# Second pattern: transparent / unshaded effects with no fog_disabled (D3D12 fog over them)

On Forward+ the environment's fog is applied to transparent and unshaded materials unless they opt out (`render_mode ... fog_disabled` in a shader, `disable_fog = true` on a Standard/ORM material), so a card or ribbon's transparent area takes the fog colour: the purple rectangles on floor 12. The game's OpenGL draws them without it.

**Counted:** spatial shaders (.gdshader files and shader strings in .gd files; not tests or addons) whose render_mode is `unshaded` or `blend_add/sub/mul/premul_alpha`, or that write ALPHA, with no `fog_disabled`; StandardMaterial3D / ORMMaterial3D made in .gd (the 40 lines after `.new()`) or in .tres/.tscn that are transparent (transparency not DISABLED) or unshaded, with no `disable_fog = true`; particle draw materials are among them (marked `particle draw`, the material made next to a GPUParticles3D/CPUParticles3D or a draw_pass). .tres/.tscn: none found outside addons/ (every effect material here is made in code).

**Summary:** 175 rows (tripo-rigs 155, next-build 80dbfd11 171); by kind: shader 101, StandardMaterial3D 74. By owner: Gideon 21, World 20, Abbess 13, Hero element skills 11, Aria 9, Evelyn 9, Gideon HoH 8, Olivier 8, Whole Knight 7, Boss gems 6, Ravus 6, Lazarus 4, Bonus stage 3, Stock combat effects 3, Luvart 3, Verrier 3, Hero weapon coats 3, The Pit 3, Dawn Arc gem 2, Inquisitor 2, Lazarus Chained 2, Twilight Oath 2, Story 2, Every character's hit flash overlay 2, Stock particles 2, Particle sheets 2, Dev tool 2, Bonus stage mobs 1, Bell Ringer 1, Malakar 1, Hero skill synergies 1, Hero weapon trail 1, Infinite mode 1, Hub 1, Hero weapon aura 1, FlameBody fires 1, Stock hit cards 1, Stock ground marks 1, Hero water skills / world water 1, Lucia 1, Stock ground marks / hero skills 1, Painted particle sheets 1, Every floor warning 1, Floor warning glyphs 1.

- TAKEN by other threads (leave alone): shaders/fx_sprite.gdshader, the shared hit-card shader (the known one, already routed) and shaders/telegraph.gdshader, by "Improve attack effects, floor warnings and loot beams"; shaders/lava.gdshader by "Fix ugly lava, water and liquids". W3, in progress: dawn_arc.gd and the Sun Sigil part of boss_gem_fx.gd. Every other row is open (status column).

- Gideon fight 1 (scripts/combat/gideon_fx.gd): its 9 shaders and 2 StandardMaterial3Ds without it get fog_disabled / disable_fog on gideon-fx-srgb (this round, not merged).

- Lit passes over a body (Gideon's and Gideon HoH's plate, Olivier's robe) write ALPHA but are lit surfaces in the room: fog on them is right; listed for completeness, skip.

| file:line | owner | branch | kind | why it counts | render_mode / material | status |
|---|---|---|---|---|---|---|
| assets/characters/guardians/gideon/gideon_plate.gdshader:10 | Gideon (plate pass on his body: lit, fog is wanted) | both | shader | writes ALPHA | `render_mode blend_mix, depth_draw_never, cull_back, diffuse_burley, specular_schlick_ggx;` | open |
| assets/characters/guardians/gideon_hoh/gideon_hoh_plate.gdshader:13 | Gideon HoH (plate pass on his body: lit, fog is wanted) | both | shader | writes ALPHA | `render_mode blend_mix, depth_draw_never, cull_back, diffuse_burley, specular_schlick_ggx;` | open |
| assets/characters/guardians/olivier/olivier_robe.gdshader:23 | Olivier (robe pass on his body: lit, fog is wanted) | both | shader | writes ALPHA | `render_mode blend_mix, depth_draw_never, cull_back, diffuse_burley, specular_schlick_ggx;` | open |
| scripts/bonus/bonus_stage.gd:611 | Bonus stage | both | StandardMaterial3D | unshaded | `var shine := StandardMaterial3D.new()` | open |
| scripts/bonus/bonus_stage.gd:678 | Bonus stage | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/bonus/bonus_stage.gd:961 | Bonus stage | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/bonus/platform_mob.gd:72 | Bonus stage mobs | both | StandardMaterial3D | unshaded | `var em := StandardMaterial3D.new()` | open |
| scripts/combat/abbess_fx.gd:636 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:660 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:788 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:937 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:1033 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:1096 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:1185 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:1311 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:1593 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:1716 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:1832 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:1895 | Abbess | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/abbess_fx.gd:1431 | Abbess | both | StandardMaterial3D | transparent | `_wmat = StandardMaterial3D.new()` | open |
| scripts/combat/aria_fx.gd:309 | Aria | both | StandardMaterial3D (particle draw) | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/aria_fx.gd:758 | Aria | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;` | open |
| scripts/combat/aria_fx.gd:1167 | Aria | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;` | open |
| scripts/combat/aria_fx.gd:988 | Aria | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/aria_fx.gd:1111 | Aria | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/aria_fx.gd:1319 | Aria | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/aria_fx.gd:1452 | Aria | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/aria_fx.gd:1623 | Aria | both | StandardMaterial3D | unshaded | `_mat = StandardMaterial3D.new()` | open |
| scripts/combat/aria_fx.gd:1628 | Aria | both | StandardMaterial3D | unshaded | `var ol := StandardMaterial3D.new()` | open |
| scripts/combat/bell_ringer_fx.gd:263 | Bell Ringer | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/combat/boss_gem_fx.gd:tr 66 / nb 70 | Boss gems (hero skills: Sun Sigil, Eclipse, Edicts ...) | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/boss_gem_fx.gd:tr 79 / nb 83 | Boss gems (hero skills: Sun Sigil, Eclipse, Edicts ...) | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/boss_gem_fx.gd:1527 | Boss gems (hero skills: Sun Sigil, Eclipse, Edicts ...) | next-build only | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/boss_gem_fx.gd:tr 1129 / nb 1918 | Boss gems (hero skills: Sun Sigil, Eclipse, Edicts ...) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | W3, in progress (Sun Sigil) |
| scripts/combat/boss_gem_fx.gd:tr 1450 / nb 2239 | Boss gems (hero skills: Sun Sigil, Eclipse, Edicts ...) | both | shader | unshaded, blend_premul_alpha, writes ALPHA | `render_mode unshaded, blend_premul_alpha, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| scripts/combat/boss_gem_fx.gd:tr 1537 / nb 2326 | Boss gems (hero skills: Sun Sigil, Eclipse, Edicts ...) | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/combat/dawn_arc.gd:293 | Dawn Arc gem (hero) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;` | W3, in progress |
| scripts/combat/dawn_arc.gd:357 | Dawn Arc gem (hero) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | W3, in progress |
| scripts/combat/effects.gd:tr 121 / nb 161 | Stock combat effects (Effects, shared by every mob and the hero) | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/combat/effects.gd:tr 282 / nb 332 | Stock combat effects (Effects, shared by every mob and the hero) | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/combat/effects.gd:tr 150 / nb 190 | Stock combat effects (Effects, shared by every mob and the hero) | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/element_fx.gd:843 | Hero element skills (ElementFx) | both | StandardMaterial3D | transparent | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/element_fx.gd:1540 | Hero element skills (ElementFx) | both | StandardMaterial3D | transparent | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/element_fx.gd:1375 | Hero element skills (ElementFx) | both | StandardMaterial3D (particle draw) | transparent, unshaded | `var lm := StandardMaterial3D.new()` | open |
| scripts/combat/element_fx.gd:1647 | Hero element skills (ElementFx) | both | StandardMaterial3D | transparent | `var mat := StandardMaterial3D.new()` | open |
| scripts/combat/element_fx.gd:1926 | Hero element skills (ElementFx) | both | StandardMaterial3D (particle draw) | unshaded | `var bm := StandardMaterial3D.new()` | open |
| scripts/combat/evelyn_fx.gd:180 | Evelyn | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;` | open |
| scripts/combat/evelyn_fx.gd:239 | Evelyn | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/evelyn_gather.gd:28 | Evelyn | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/evelyn_trail.gd:69 | Evelyn | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| scripts/combat/evelyn_trail.gd:78 | Evelyn | both | shader | unshaded, blend_add | `render_mode unshaded, blend_add, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| scripts/combat/evelyn_trail.gd:91 | Evelyn | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/evelyn_trail.gd:108 | Evelyn | both | StandardMaterial3D | transparent, unshaded | `var ms := StandardMaterial3D.new()` | open |
| scripts/combat/evelyn_wings.gd:47 | Evelyn | both | StandardMaterial3D | transparent, unshaded | `var ms := StandardMaterial3D.new()` | open |
| scripts/combat/evelyn_wings.gd:58 | Evelyn | both | StandardMaterial3D | transparent, unshaded | `var ml := StandardMaterial3D.new()` | open |
| scripts/combat/gideon_arcs.gd:31 | Gideon | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;` | open |
| scripts/combat/gideon_arcs.gd:45 | Gideon | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, depth_draw_never, cull_back, shadows_disabled;` | open |
| scripts/combat/gideon_fx.gd:290 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:1196 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:tr 1788 / nb 1785 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:tr 1846 / nb 1843 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:441 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:756 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:tr 1368 / nb 1365 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:tr 1946 / nb 1943 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:624 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_front, shadows_disabled;` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:1286 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_fx.gd:tr 1732 / nb 1729 | Gideon (fight 1); fixed on gideon-fx-srgb (fog_disabled / disable_fog) | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | fixed on gideon-fx-srgb |
| scripts/combat/gideon_ground.gd:19 | Gideon | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/gideon_hammer_charge.gd:180 | Gideon HoH (hammer charge) | both | StandardMaterial3D (particle draw) | unshaded | `var sm := StandardMaterial3D.new()` | open |
| scripts/combat/gideon_hoh_fx.gd:109 | Gideon HoH | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled, skip_vertex_transform;` | open |
| scripts/combat/gideon_hoh_fx.gd:138 | Gideon HoH | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/gideon_hoh_reads.gd:38 | Gideon HoH (reads) | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/gideon_hoh_reads.gd:55 | Gideon HoH (reads) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/gideon_hoh_reads.gd:162 | Gideon HoH (reads) | both | StandardMaterial3D | transparent, unshaded | `var mm := StandardMaterial3D.new()` | open |
| scripts/combat/gideon_holy_aura.gd:34 | Gideon (holy aura) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/gideon_holy_aura.gd:108 | Gideon (holy aura) | both | StandardMaterial3D | transparent, unshaded | `_mm = StandardMaterial3D.new()` | open |
| scripts/combat/gideon_seams.gd:49 | Gideon (Consecrate seams) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/gideon_spear_charge.gd:88 | Gideon HoH (spear charge) | both | StandardMaterial3D (particle draw) | unshaded | `var sm := StandardMaterial3D.new()` | open |
| scripts/combat/gideon_trail.gd:16 | Gideon (sword trails) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/gideon_transition.gd:659 | Gideon (fight 1 -> 2 transition) | both | StandardMaterial3D (particle draw) | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/inquisitor_fx.gd:238 | Inquisitor | both | shader | unshaded, writes ALPHA | `render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| scripts/combat/inquisitor_fx.gd:272 | Inquisitor | both | StandardMaterial3D | transparent | `_water = StandardMaterial3D.new()` | open |
| scripts/combat/lazarus_fx.gd:560 | Lazarus | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/lazarus_fx.gd:620 | Lazarus | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/lazarus_fx.gd:762 | Lazarus | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/lazarus_fx.gd:634 | Lazarus | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled, skip_vertex_transform;` | open |
| scripts/combat/lazchained_fx.gd:718 | Lazarus Chained | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/lazchained_fx.gd:998 | Lazarus Chained | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/malakar_fx.gd:482 | Malakar | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/olivier_brass.gdshader:19 | Olivier | both | shader | unshaded | `render_mode unshaded, cull_back, depth_draw_opaque;` | open |
| scripts/combat/olivier_fx.gd:227 | Olivier | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/olivier_fx.gd:366 | Olivier | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/olivier_fx.gd:388 | Olivier | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/olivier_kit_fx.gd:519 | Olivier | both | StandardMaterial3D | transparent | `var mat := StandardMaterial3D.new()` | open |
| scripts/combat/olivier_trail.gdshader:9 | Olivier | both | shader | unshaded, writes ALPHA | `render_mode unshaded, cull_disabled, depth_draw_never, blend_mix;` | open |
| scripts/combat/ravus_fx.gd:594 | Ravus | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/ravus_fx.gd:957 | Ravus | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/ravus_fx.gd:677 | Ravus | both | StandardMaterial3D | transparent | `_mat = StandardMaterial3D.new()` | open |
| scripts/combat/ravus_fx.gd:1154 | Ravus | both | StandardMaterial3D | transparent | `_mat = StandardMaterial3D.new()` | open |
| scripts/combat/ravus_fx.gd:857 | Ravus | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;` | open |
| scripts/combat/ravus_fx.gd:1014 | Ravus | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, cull_disabled, shadows_disabled;` | open |
| scripts/combat/synergies.gd:tr 1162 / nb 1167 | Hero skill synergies | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/combat/twilight.gd:251 | Whole Knight (Twilight arena) | next-build only | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/twilight.gd:269 | Whole Knight (Twilight arena) | next-build only | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/weapon_trail.gd:tr 104 / nb 111 | Hero weapon trail | both | StandardMaterial3D | transparent, unshaded | `_mat = StandardMaterial3D.new()` | open |
| scripts/combat/wk_fx.gd:183 | Whole Knight | next-build only | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/combat/wk_fx.gd:405 | Whole Knight | next-build only | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/wk_fx.gd:452 | Whole Knight | next-build only | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/wk_fx.gd:889 | Whole Knight | next-build only | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/combat/wk_fx.gd:827 | Whole Knight | next-build only | shader | unshaded, writes ALPHA | `render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| scripts/enemies/luvart_look.gd:315 | Luvart | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/enemies/luvart_look.gd:481 | Luvart | both | StandardMaterial3D | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/enemies/luvart_tether.gd:30 | Luvart | both | StandardMaterial3D | transparent, unshaded | `_mat = StandardMaterial3D.new()` | open |
| scripts/enemies/olivier.gd:206 | Olivier | next-build only | StandardMaterial3D | transparent | `var mat := StandardMaterial3D.new()` | open |
| scripts/enemies/verrier.gd:695 | Verrier | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/enemies/verrier.gd:1369 | Verrier | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/infinite/segment_chain.gd:505 | Infinite mode | both | StandardMaterial3D | unshaded | `_void_mat = StandardMaterial3D.new()` | open |
| scripts/items/twilight_oath.gd:269 | Twilight Oath (hero weapon) | next-build only | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/items/twilight_oath.gd:366 | Twilight Oath (hero weapon) | next-build only | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| scripts/story/talitha.gd:541 | Story (Talitha) | next-build only | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/story/talitha.gd:641 | Story (Talitha) | next-build only | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/atmosphere.gd:104 | World (atmosphere) | both | StandardMaterial3D (particle draw) | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/bonus_portal.gd:54 | World (bonus portal) | both | shader | unshaded, blend_add | `render_mode unshaded, cull_disabled, blend_add, depth_draw_never, shadows_disabled;` | open |
| scripts/world/chapel_look.gd:187 | World (Luvart's chapel) | both | StandardMaterial3D (particle draw) | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/world/chapel_look.gd:214 | World (Luvart's chapel) | both | StandardMaterial3D (particle draw) | transparent, unshaded | `var m := StandardMaterial3D.new()` | open |
| scripts/world/dungeon_builder.gd:tr 1395 / nb 1524 | World (dungeon builder) | both | StandardMaterial3D | unshaded | `var sky := StandardMaterial3D.new()` | open |
| scripts/world/dungeon_builder.gd:tr 1510 / nb 1639 | World (dungeon builder) | both | StandardMaterial3D | unshaded | `var sky := StandardMaterial3D.new()` | open |
| scripts/world/dungeon_builder.gd:tr 1556 / nb 1685 | World (dungeon builder) | both | StandardMaterial3D (particle draw) | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/dungeon_builder.gd:tr 1686 / nb 1801 | World (dungeon builder) | both | StandardMaterial3D (particle draw) | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/dungeon_builder.gd:tr 1584 / nb 1713 | World (dungeon builder) | both | StandardMaterial3D (particle draw) | unshaded | `var dm := StandardMaterial3D.new()` | open |
| scripts/world/floor_pieces.gd:111 | World (floor pieces) | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/hall_wings.gd:443 | World (hall wings) | next-build only | StandardMaterial3D | transparent | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/hall_wings.gd:476 | World (hall wings) | next-build only | StandardMaterial3D | transparent | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/hub.gd:tr 210 / nb 218 | Hub | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/remains.gd:166 | World (remains) | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/storm.gd:54 | World (storm) | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/storm.gd:79 | World (storm) | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| scripts/world/wall_kit.gd:tr 164 / nb 167 | World (walls) | both | StandardMaterial3D | transparent | `var m := StandardMaterial3D.new()` | open |
| scripts/world/weapon_aura.gd:134 | Hero weapon aura | both | StandardMaterial3D | transparent, unshaded | `var mat := StandardMaterial3D.new()` | open |
| shaders/coat_bolt.gdshader:2 | Hero weapon coats (WeaponCoat) | both | shader | unshaded, blend_premul_alpha, writes ALPHA | `render_mode unshaded, blend_premul_alpha, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/coat_flame.gdshader:2 | Hero weapon coats | both | shader | unshaded, blend_premul_alpha, writes ALPHA | `render_mode unshaded, blend_premul_alpha, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/defiance_rune.gdshader:11 | Verrier (Defiance rune) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/flame.gdshader:2 | FlameBody fires (torches, burning) and weapon coats | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/flood_water.gdshader:tr 7 / nb 11 | World (standing water, Liquids) | both | shader | writes ALPHA | `render_mode blend_mix, depth_draw_never, cull_back;` | open |
| shaders/fx_fireball.gdshader:2 | Hero element skills (ElementFx) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, cull_back, depth_draw_never, shadows_disabled;` | open |
| shaders/fx_flare.gdshader:2 | Hero element skills (ElementFx) | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled;` | open |
| shaders/fx_frost.gdshader:2 | Hero element skills (ElementFx) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/fx_shaft.gdshader:2 | Hero element skills (ElementFx) | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/fx_shell.gdshader:2 | Hero element skills (ElementFx) | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/fx_sprite.gdshader:2 | Stock hit cards (ElementHit, PaintedFx): the KNOWN one, already routed | both | shader | unshaded, blend_premul_alpha, writes ALPHA | `render_mode unshaded, blend_premul_alpha, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled;` | TAKEN: "Improve attack effects, floor warnings and loot beams" |
| shaders/fx_vortex.gdshader:2 | Hero element skills (ElementFx) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/gideon_warn.gdshader:7 | Gideon (warnings; gone on next-build) | tripo-rigs only | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| shaders/ground_decal.gdshader:2 | World (floor decals, Ground) | both | shader | writes ALPHA | `render_mode blend_mix, depth_draw_never, cull_back;` | open |
| shaders/ground_mark.gdshader:2 | Stock ground marks (GroundMarks, shared) | both | shader | writes ALPHA | `render_mode blend_mix, depth_draw_never, cull_back, shadows_disabled;` | open |
| shaders/hit_flash.gdshader:2 | Every character's hit flash overlay (CharacterModel) | tripo-rigs only | shader | unshaded, writes ALPHA | `render_mode unshaded, cull_back, depth_draw_never, shadows_disabled;` | open |
| shaders/hit_flash.gdshader:2 | Every character's hit flash overlay (CharacterModel) | next-build only | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, cull_back, depth_draw_never, shadows_disabled;` | open |
| shaders/lava.gdshader:2 | World (lava, Liquids) | tripo-rigs only | shader | unshaded | `render_mode unshaded;` | TAKEN: "Fix ugly lava, water and liquids" |
| shaders/liquid.gdshader:2 | Hero water skills / world water | both | shader | writes ALPHA | `render_mode cull_disabled, depth_draw_opaque;` | open |
| shaders/lucia_telegraph.gdshader:2 | Lucia (warnings; gone on next-build) | tripo-rigs only | shader | unshaded, writes ALPHA | `render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/painted_mark.gdshader:2 | Stock ground marks / hero skills (painted) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/particle_add.gdshader:2 | Stock particles (Effects, shared) | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/particle_mix.gdshader:2 | Stock particles (Effects, shared) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/particle_sheet_glow.gdshader:2 | Painted particle sheets (PaintedFx) | both | shader | unshaded, blend_premul_alpha, writes ALPHA | `render_mode unshaded, blend_premul_alpha, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/particle_sheet_mix.gdshader:2 | Particle sheets (ElementFx, WeaponCoat) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/particle_sheet_rgba.gdshader:2 | Particle sheets (PaintedFx, WeaponCoat) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/pit_abyss.gdshader:9 | The Pit (Whole Knight's arena) | next-build only | shader | unshaded | `render_mode unshaded, shadows_disabled;` | open |
| shaders/pit_haze.gdshader:5 | The Pit | next-build only | shader | unshaded, writes ALPHA | `render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| shaders/pit_shaft.gdshader:6 | The Pit | next-build only | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled;` | open |
| shaders/telegraph.gdshader:2 | Every floor warning (Telegraph; not to be edited by workers) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;` | TAKEN: "Improve attack effects, floor warnings and loot beams" |
| shaders/telegraph_glyph.gdshader:2 | Floor warning glyphs (Telegraph) | both | shader | unshaded, writes ALPHA | `render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/wall_glow.gdshader:2 | World (wall glow, FlickerLight) | both | shader | unshaded, blend_add, writes ALPHA | `render_mode unshaded, blend_add, cull_disabled, depth_draw_never, shadows_disabled;` | open |
| shaders/weapon_coat.gdshader:2 | Hero weapon coats | both | shader | unshaded, blend_premul_alpha, writes ALPHA | `render_mode unshaded, blend_premul_alpha, cull_back, depth_draw_never, shadows_disabled;` | open |
| tools/mob_sheet.gd:112 | Dev tool | both | StandardMaterial3D | transparent | `var fm := StandardMaterial3D.new()` | open |
| tools/warn_looks_mock.gdshader:2 | Dev tool | next-build only | shader | unshaded, writes ALPHA | `render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;` | open |

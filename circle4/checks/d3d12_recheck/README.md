# Circle 4 renderer recheck: OpenGL vs Forward+ D3D12

Worker d3d12_recheck, 2026-12-25. Read-only check: nothing in the game was changed or fixed.

- **Code:** origin/next-build `80dbfd11` (the b1839 line). Fresh worktree `E:\DoH_Projects\DoH_d3d12chk` (detached), full clean `--import` (867 s, 0 script errors).
- **Godot:** 4.7.2 stable console exe, on an AMD Radeon RX 9070 XT.
- **OpenGL side:** no render args (project default `gl_compatibility`). Log: `OpenGL API 3.3.0 Core Profile ... Compatibility`. HUD corner: `OpenGL`.
- **D3D12 side:** `--rendering-method forward_plus --rendering-driver d3d12`. Log: `D3D12 12_0 - Forward+ - Using Device #0: AMD - AMD Radeon RX 9070 XT`. HUD corner: `DirectX 12`. Every D3D12 take was checked for this line.
- **Both sides:** `--resolution 1920x1080`, `--seed=52` (lairs `--seed=7`). Stills add `--fixed-fps 60 -- --shot=<png>`. Movies use `--write-movie <dir>/f.avi` (MJPEG, locked to 60 fps) and also write an end shot.
- **Movie size:** movie mode uses the project viewport size (1280x720), so the worktree got an untracked `override.cfg` (window size override 1920x1080, `movie_writer/mjpeg_quality=0.95`). It only affects the size and quality of the take, not the look. It is not committed.
- **Settings:** default settings. The defaults are already Lighting **High** and Graphics **Cinematic**, so the D3D12 column *is* "D3D12 + Lighting High". Cinematic is Forward+ only: it halves the room's ambient (0.5), scales the moon by 0.6 and adds SSAO, SSIL, volumetric fog and tonemap exposure 2.5 (`data/render.json`). To pull those apart, some takes also have:
  - `dxstd` = D3D12 + `--set=graphics:standard` (no cinematic look; exposure 2.5 kept)
  - `dxlow` = D3D12 + `--set=lighting:low`
- **Matching:** each pair is the same command twice. Fights are seeded but the fight AI is not frame-deterministic between runs, so a movie pair shows the *same move at the same moment* (lined up through the `FIGHTLOG_MOVE` clock), not identical poses or camera spots. In a few pairs (Golden Calf most of all) the camera ended up on a different side of the arena. The `combat` floor stills are only roughly matched.

Side-by-sides are 1920 wide (OpenGL left, D3D12 right, each at half size). Crops are 1:1 from the full 1080p frames.

## The common cause behind most flags

Forward+ runs with tonemap exposure **2.5** (`data/render.json` "forward_plus" and "cinematic"; `scripts/world/lighting.gd` `match_renderer` / `apply_graphics`). That lifts lit surfaces back to the OpenGL look. Unlit effects are meant to be pulled back down through the global `fx_gain` / `fx_gain_add` (`Lighting.set_fx_gain`, used by `shaders/particle_mix.gdshader`, `particle_add.gdshader`, `fx_sprite.gdshader`, `hit_flash.gdshader`, `Effects.gained`).

Materials that **do not** go through `fx_gain` are still lifted 2.5x, and cinematic also halves the light around them. So they come out flat, pale and much brighter than the room. Every flagged item below, apart from the darkness ones, is one of these:
- `shaders/telegraph.gdshader` (warning fills)
- `Remains.scorch` (`scripts/world/remains.gd`, unshaded alpha marks)
- `FourthLook.gild` emission (`scripts/world/fourth_look.gd`)
- the glossy ink material `_ink()` (`scripts/combat/olivier_fx.gd:387`)
- fire-zone lights (`Effects.transient_light` energy 2.0, `scripts/combat/damage_zone.gd`)
- volumetric fog lit by local lights (cinematic `fog`)

This is a likely reason, not a proven one: nothing was changed to test it.

## Pairs

Args after `--` are the game's. Every take: `Godot_v4.7.2-stable_win64_console.exe --path <worktree> [D3D12 args] --resolution 1920x1080 ...`.

| # | Pair | Args | Images | Result |
|---|---|---|---|---|
| 1 | Infinite lair portals: Luvart, Behemoth, Olivier, Verrier (left to right) | still, boot scene `harness/boot_lairs.tscn` (adds the three other lairs' portals beside the Behemoth one with `InfinitePortal.create`), `--scenario=inf_lair --seed=7` | `lairs_sbs.jpg` | OK on D3D12. OpenGL is the one that blows the discs and floor to white; D3D12 keeps the swirl. Luvart and Verrier are very white on both. |
| 2 | Way-on: portal, loot ring + label plates, altar | still, `--scenario=counting_way_on --seed=52 --loot-seed=7 --zoom=16` | `wayon_sbs.jpg`, `wayon_crop_gold.png`, `wayon_crop_chest.png`, `wayon_crop_portal.png` | **FLAG** gold piles, red chests (F1, F2). Floor much darker. Portal column redder. Label plates OK. Altar position differs (timing). |
| 3-7 | Floors 4-1 .. 4-5 (18-22) | still, `--scenario=combat --seed=52 --floor=N --delay=3` (rough match only) | `floor18_sbs.jpg` .. `floor22_sbs.jpg`, `floor20_crop_hero.png`, `floor21_crop_hero.png` | **FLAG** hero ground disc (F4), dark floors (F10). Dust puffs read bright white. |
| 8 | Tallyman | movie, `--scenario=guardian_fight --zoom=9 --hide_hero=1 --chase=2 --circle=1 --after=3 --seed=52 --mob=tallyman --floor=18 --moves=tally_sweep,bead_shot,ink_line,audit_stamp,settle_up`, renders gl, dx, dxstd | `tally/*_sbs.jpg` (dx), `tally/*_dxstd_sbs.jpg`, `tally/tally_tri_*.jpg` (gl, dx, dxstd), `tally/tally_crop_ink_line_f0813.png` | **FLAG** ink_line (F3), telegraph fills (F5); both also on Graphics: Standard. Bead shots OK. |
| 9 | Gilt Knight | movie, `--scenario=guardian_fight --zoom=9 --hide_hero=1 --chase=2 --circle=1 --after=3 --seed=52 --mob=gilt_knight --floor=22 --moves=mace_combo,shield_bash,gold_leaf,melt_down` | `knight/*_sbs.jpg`, `knight/knight_crop_gold_leaf_f0592.png`, `knight/knight_crop_molten_f0772.png` | **FLAG** gold_leaf cloud, melt pools (F6), telegraphs (F5), Knight hard to see (F10). |
| 10 | Madame Usury | movie, `--scenario=guardian_fight --zoom=9 --hide_hero=1 --chase=2 --circle=1 --after=3 --seed=52 --mob=madame_usury --floor=21 --moves=interest_bolts,signed_contract,collection_hands,foreclose,ledger_swipe` | `usury/*_sbs.jpg`, `usury/usury_crop_collection_hands_f0557.png`, `usury/usury_crop_loan_seal_f0288.png` | **FLAG** collection_hands circles (F7). Interest bolts OK. Loan seal: the dark contract is a dark pool on both, minor. |
| 11 | Golden Calf | movie, `--scenario=guardian_fight --zoom=9 --hide_hero=1 --chase=2 --circle=1 --after=3 --seed=52 --mob=gilded_calf --floor=20 --moves=idol_charge,calf_gore,gilded_stomp,worship` | `calf/*_sbs.jpg`, `calf/calf_crop_stomp_f0547.png`, `calf/calf_crop_worship_f1050.png` | **FLAG** stomp patches, worship disc (F8), gore cone telegraph (F5). Camera ended on another side of the arena in this pair. |
| 12 | Avarice Twins | movie, `--scenario=guardian_fight --zoom=9 --hide_hero=1 --chase=2 --circle=1 --after=3 --seed=52 --mob=avarice_twins --floor=19 --pair=1 --moves=twin_hook,twin_rake,hoard_shield,tug_of_war,w:gold_hurl,w:coin_spill,w:sack_slam` | `twins/*_sbs.jpg` | Effects OK (gold hurl, coin spill, sack slam read the same). Telegraph cone solid pink (F5). Scene much darker. |
| 13 | Olivier, floor 4-6: each phase, cursed form, cursed altar, after-death | movie, `--scenario=guardian_fight --zoom=10 --hide_hero=1 --chase=2 --circle=1 --after=13 --seed=52 --mob=olivier --floor=23 --spot=-5.5,-11 --no_kneel --moves=olivier_slam,olivier_coins,olivier_ledger,olivier_foreclose,hp=0.6,olivier_interest,olivier_toll,olivier_wings,hp=0.3,olivier_judgement,olivier_audit,ol_crystals=400,ol_bk_throw,ol_cursed,olivier_foreclose` | `olivier/olivier_<move>_fNNNN_sbs.jpg` (moves up to wings), `olivier/olivier_<move>_gNNNN_xNNNN_sbs.jpg` (later moves, each side on its own clock), `olivier/olivier_after_*`, `olivier/olivier_end_shot_sbs.jpg`, crops `olivier_crop_red_slab_*`, `olivier_crop_cursed_altar.png` | **FLAG** red column after death (F11), gold piles and chests (F1, F2), dark arena (F10). Ruled ladders, coins, wings, the cursed altar's pentagram and orb read the same. |
| 14 | Whole Knight's Pit (coordinator lead) | still, `--scenario=wk_pit --still --seed=52` | `pit_sbs.jpg`, `pit_crop_ellipse.png`, `pit_crop_lightside.png` | **FLAG** pale ellipse and shafts (F9): reproduced, D3D12 only. |
| 15 | Floor 2-6 start (coordinator lead) | still, `--scenario=quest_journal --view=tracker --floor=11 --seed=52 --delay=2.5` | `f26start_sbs.jpg`, `f26start_crop_corridor.png` | **FLAG** near-black on D3D12 (F10): reproduced. |

Not done in this round (stopped for the PC restart, then rescoped into round 2): the 8 C4 mob attacks, and the Lighting Low / Graphics Standard stills of the way-on, lairs, floor 22, Pit and 2-6 start. Only Tallyman has a Graphics: Standard version here.

## Flagged

Paths are relative to this folder. "Likely cause" is a reading of the code, not tested.

- **F1. Gold coin piles / drifts are flat, unshaded yellow blobs.** `wayon_crop_gold.png`, Olivier frames (e.g. `olivier/olivier_olivier_coins_f0467_sbs.jpg`). Material: `FourthLook.gild` emission (`scripts/world/fourth_look.gd`) on coin_pile, coin_drift, treasure_stack, sack_pile. Likely cause: the emission floor taken from the albedo is lifted by exposure 2.5, while Cinematic halves the light around it.
- **F2. Red-wood chests turn pale flat salmon/pink.** `wayon_crop_chest.png`, `olivier/olivier_olivier_toll_f1264_sbs.jpg`. Same `FourthLook.gild` emission on money_chest / wood_red_grimy.
- **F3. Tallyman ink_line: a dark strip on OpenGL, pale bluish-white on D3D12.** It is the same on Graphics: Standard. `tally/tally_crop_ink_line_f0813.png`, `tally/tally_tri_ink_settle_f0813.jpg`. Material: `OlivierKitFx._ink()` (`scripts/combat/olivier_fx.gd:387`, roughness 0.1, metallic_specular 0.9) and possibly the `Effects.scorch` ink patches (`scripts/world/remains.gd`). Likely cause: the glossy specular reflection under Forward+, plus exposure.
- **F4. The hero's dark ground disc becomes a pale white-grey disc.** `floor20_crop_hero.png`, `floor21_crop_hero.png`. Likely `Remains.scorch` (unshaded, alpha, no fx_gain).
- **F5. Telegraph fills are a solid pale cream / red / pink film, not a faint darkening.** Seen on every Guardian and on Graphics: Standard. `tally/tally_tri_sweep_f0287.jpg`, `calf/calf_calf_gore_f0410_sbs.jpg`, `twins/twins_most_white_dx_vs_gl_f1833_sbs.jpg`. Shader: `shaders/telegraph.gdshader` (unshaded, no fx_gain). Its own comment says Forward+ can outshine a dim floor.
- **F6. Gilt Knight gold_leaf cloud is a bright opaque cream cloud; melt_down molten pools are pale haze discs with a big glow blob, and the flames are whiter.** `knight/knight_crop_gold_leaf_f0592.png`, `knight/knight_crop_molten_f0772.png`. Likely: fire `DamageZone` `Effects.transient_light` energy 2.0 (`scripts/combat/damage_zone.gd`) in HDR plus volumetric fog, and the leaf particles' material.
- **F7. Usury collection_hands: the circles are filled with a pale white-grey haze.** `usury/usury_crop_collection_hands_f0557.png`. Telegraph shader and/or a light in fog.
- **F8. Golden Calf: blocky square pale glow patches round it on gilded_stomp; an opaque cream ellipse under it on worship.** `calf/calf_crop_stomp_f0547.png`, `calf/calf_crop_worship_f1050.png`. Likely `Effects.dust` quads (`particle_mix`) and the worship `Effects.burst` glow, lit in volumetric fog.
- **F9. Whole Knight's Pit: a flat pale ellipse on the dark half beside the hero, and pale vertical shafts on the light half.** D3D12 only; OpenGL shows plain floor. `pit_crop_ellipse.png`, `pit_crop_lightside.png`. Likely: Cinematic volumetric fog (`data/render.json` cinematic.fog, density 0.02) lit by the Pit's local lights (`scripts/world/pit_look.gd`). Not tested on Graphics: Standard yet.
- **F10. Darkness: C4 floors, Olivier's arena and the 2-6 start are much darker; the 2-6 start corridor is near-black and the void goes from violet to black.** Guardians and mobs read poorly; the Gilt Knight on 4-5 is nearly invisible. `f26start_crop_corridor.png`, `floor22_sbs.jpg`, `usury/usury_foreclose_f0870_sbs.jpg`. Likely: Cinematic `ambient` 0.5 and `moon` 0.6 with the ambient tint, so places lit mostly by ambient lose most of their light.
- **F11. Olivier: a large translucent red column on the floor near the cursed altar, from about 4 s after his death to the end of the take.** D3D12 only; nothing there on OpenGL. `olivier/olivier_crop_red_slab_dx_end_1to1.png`, `olivier/olivier_end_shot_sbs.jpg`, `olivier/olivier_after_g3150_x3178_sbs.jpg`. Source not identified. Its shape (rounded top, slightly wider at the bottom, grid showing through) suggests a red light seen through volumetric fog, or an unshaded red mesh lifted by exposure.

OK on D3D12: lair portals (better than OpenGL), label plates, bead shots, interest bolts, Twins' gold effects, Olivier's ladders, coins and wings, the cursed altar's ring and orb.

## Log check

All 51 logs in `runs/` (pairs, multi-run trails and the import) were grepped:
- `SCRIPT ERROR` / `Parse Error`: **0** in every log.
- `ERROR`: only `ERROR: N resources still in use at exit`, 15 times, one per movie take (tally, knight, usury, calf, twins, olivier; gl, dx, dxstd and the superseded 720p tally). It is an exit-time leak note, not a run error. The still takes have 0 errors.
- All runs exited rc=0. The import ended rc=139 after `[ DONE ] import`: a Rust addon panic printing to a closed stdout pipe.
- `godot.reaped.log`: one line for this worker (08:08:55, lairs_gldx), from my own kill of a broken first harness, not a cut take.
- Olivier's first try was stopped by c4guard for memory (not counted) and re-run whole.

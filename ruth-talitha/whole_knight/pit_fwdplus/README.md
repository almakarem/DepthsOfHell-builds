# Whole Knight Pit on Forward+ (D3D12 / Vulkan): before / after

Branch `wk-pit-fwdplus` (off story-systems cbf8497e). It is not merged anywhere; that waits for AMSA's go-ahead.

| commit | what it does |
|---|---|
| `29f5baa9` | Gideon's 41ff902d, cherry-picked with -x (HoH crack and wake colours as sRGB) |
| `7db601b4` | the Pit on Forward+: no cream discs; the seam, cracks and drop lava kept at their GL look; colour hints |
| `6e7b2378` | DX12 audit, our rows: colours as Color, added cards out of Cinematic's fog, lint test `wk_pit_d3d_lint` |

Every take comes from a local take-only tree: `wk-pit-fwdplus` merged with next-build 80dbfd11, branch `take-pitfp`. It is never pushed.

- **BEFORE** = that tree with our Pit look files set back to story-systems' versions (next-build doesn't change any of them).
- **AFTER** = the branch, plus `wk_unlit_fxgain.patch` (see below). **The AFTER set includes that post-merge patch.**

All takes run with `--fixed-fps 60 --seed=7`, at the game camera (zoom 8), 1600x900.

## The cause

The Pit's soft glows were tuned by eye on OpenGL (Compatibility):
- the even "calm" glow and the ash glow round every fighter (`pit_ground` `calm_glow`, `ash_glow`);
- the twilight seam;
- the rim chains' faint glow;
- the lava under the dropped floor.

The two renderers treat those glow numbers differently:
- **OpenGL** adds a glow to the colour you see about one for one: a 0.08 glow lifts the floor by about 0.07.
- **Forward+** takes the same number as linear HDR light. It multiplies it by the project's Forward+ exposure (2.5, `data/render.json`) and then applies the sRGB curve, so a 0.1 glow comes out near 0.5 on screen.

Result: the calm and ash round each fighter became a big cream disc with a hard rim, at 2.06x the surrounding floor on D3D12 against 0.84x on OpenGL. Dark bosses read as black cutouts on it, and the seam became a hot blade.

Colour uniforms have the same problem. A raw `vec3` without `source_color`, or a Vector3 sent into a `source_color` uniform, shows as typed on OpenGL. Forward+ reads it as linear, so it comes out pale.

## The fix (our files only)

OpenGL keeps its own code path, unchanged (`#if CURRENT_RENDERER == RENDERER_COMPATIBILITY`). The changes are in the `#else` branch, in `source_color` hints (OpenGL ignores them) and in fog flags (volumetric fog runs on Cinematic Forward+ only).

**`shaders/pit_ground.gdshader`**

On Forward+ the calm and the ash give **no light at all**. The ash patch is now the stone itself, lit by the room like the floor round it:
- a little lighter (`fp_ash_lift` 3.5, albedo clamped to 1);
- duller;
- rougher (`fp_ash_rough`).

It fades over a long soft edge, from 0.1 to 1.15 of the calm radius.

The seam, the cracks of Judgement and the lava under the dropped floor go through `fp_glow`. It turns a glow's brightness into linear light and keeps its hue. Anything at or above 1 stays hot.

**`shaders/pit_wall.gdshader`, `shaders/pit_flat.gdshader`**

The seam and the faint glows (rim chains, gilt) go through `fp_glow`. The coals stay hot.

**Colour hints (7db601b4)**

These uniforms were raw vec3 and now take `source_color`, set as `Color`:
- `pit_ground` `grime_color`;
- `wk_fx` `_star` `tint`;
- `twilight` seam `gold` and `ember`;
- `twilight_oath` crescent `col` and `core`, disc `light_col`, `dark_col` and `seam_col`;
- `boss_gem_fx` Eclipse floor (`gold`, `deep`, `cold`), mark (`gold`, `deep`, `steel`), corona (`gold`, `ember`) and streak (`gold`).

## DX12 audit, our rows (6e7b2378)

| row | result |
|---|---|
| Eclipse colours 1239-41, 1339-41, 1397-98, 1423 | **already fixed** by 7db601b4 (the audit read next-build, which doesn't have it) |
| Eclipse fogged materials | **fine**: its shaders already had fog_disabled; its StandardMaterials (wisps, dark sun) are mixed |
| twilight.gd colours 270-71 | **already fixed** (7db601b4) |
| twilight.gd fog 251 (halves) | **fixed** for the added light half (`disable_fog = sgn > 0`); the dark half is mixed |
| twilight.gd fog 269 (seam, blend_add) | **fixed**: fog_disabled |
| wk_fx colour 184 (star tint) | **already fixed** (7db601b4) |
| wk_fx colour 829 / 860 (flood edge_col, a Vector3) | **fixed**: sent as Color |
| wk_fx flail crack `seam` (282), slash `core`/`gold`/`edge` (308-10), all Vector3 | **fixed**: sent as Color (found by the lint) |
| wk_fx fog 183 (star, blend_add) | **fixed**: fog_disabled |
| wk_fx fog 405, 452 (waves, gap marks: ADD if holy, else MIX) | **fixed** for holy only (`disable_fog = holy`) |
| wk_fx fog 827 (flood, mixed) | **fine** (mixed card) |
| wk_fx fog 889 (line wash, ADD) | **fixed**: disable_fog |
| twilight_oath colours 270-71, 367-69 | **already fixed** (7db601b4) |
| twilight_oath fog 269, 366 (blend_mix) | **fine** (mixed cards) |
| pit_ground ash_glow | **fixed**: source_color. Only the OpenGL path uses it, so nothing changes on screen |
| pit_ground grime_color | **already fixed** (7db601b4) |
| pit_wall top_tint_dark (pit_look 642) | **skipped**: one of four brightness multipliers (tint 1.5, tint_dark 1.6, top_tint 1.55, top_dark 0.8); hinting it alone darkens the wall tops against their sides |
| pit_look 809, Vector3 into flame.gdshader's `color : source_color` | **fixed**: sent as Color (the Pit's fires only) |
| pit_abyss fog (opaque unshaded) | **fine**: not an added card. On D3D12 Cinematic the abyss sinks into a dark violet fog, which reads as depth |
| pit_haze fog (blend_mix) | **fine** (mixed card) |
| pit_shaft fog (blend_add) | **fixed**: fog_disabled |

**Lint `wk_pit_d3d_lint`.** It covers wk_*, twilight*, pit_*, whole_knight.gd and the Eclipse block of boss_gem_fx.gd, and fails on:
- a raw vec3/vec4 colour uniform;
- a Vector3 sent into any `source_color` uniform in the project;
- an additive or premultiplied card (shader or StandardMaterial3D) without fog_disabled / disable_fog.

Rows it lets through are listed in `LINT_OK` with a reason each: the Pit's tint multipliers and positions. warden_* files are reported only.

**Lint over the warden branches (report only, not changed):**
- warden-fight ab7bc586: `warden_fight_standin.gd` has unshaded added StandardMaterial3D without disable_fog at 180 and 1388.
- warden-fx ac34ca31: `warden_fx.gd` has 1 blend_add shader without fog_disabled, and added StandardMaterial3D without disable_fog at 558 and 573.
- warden-audio and warden-body: clean.

## Post-merge patch (in the AFTER shots, not on the branch yet)

`wk_unlit_fxgain.patch` (applies cleanly on 6e7b2378) sends our unshaded effects through next-build's global `fx_gain` / `fx_gain_add` (`Lighting.set_fx_gain`). Without it, Forward+'s exposure draws them 2.5x too bright.
- `fx_gain` (mixed): the Oath crescent and disc, the Eclipse floor and mark covers.
- `fx_gain_add` (light): the Eclipse floor/mark light, corona and streaks, the WkFx star, the Twilight stand-in seam.

story-systems doesn't declare those globals yet, so the patch goes in as a follow-up commit once next-build is in story-systems. On OpenGL both gains are 1.

## Results

Floor patch value vs the floor round it (the hero on the hellfire half, mid-island; `floor/`):

| | BEFORE | AFTER |
|---|---|---|
| D3D12 Cinematic | 2.06x (cream disc) | 1.04x |
| D3D12 Standard | 2.10x | 1.13x |
| D3D12 Cinematic + Lighting Low | 2.06x | 1.04x |
| Vulkan Cinematic | 2.05x | 1.04x |
| Vulkan Standard | 2.08x | 1.14x |
| Vulkan Cinematic + Lighting Low | 2.07x | 1.04x |
| OpenGL | 0.84x | 0.84x (same) |

Saturation of the patch on D3D12 Cinematic: 0.79 against 0.84 for the floor round it (less saturated, as asked).

**OpenGL is unchanged.** The before/after floor stills match pixel for pixel except where the fires flicker and their light moves. That flicker is random per run: 0.06% of pixels in the mid still and 0.2% in the edge still differ by more than 8/255. The crack, seam and calm areas are identical.

**WK on D3D12** (WK fight take: intro, bash, holy, sweep, dawn combo, Eclipse notch and wedge, split, pair, Judgement, end):
- The calm round every fighter is a soft worn patch, no disc. The WK and the Warden read against the floor, not as cutouts.
- The Eclipse wedge is dark, with no fog square over it.
- The twilight seam is a thin hot core with an ember edge, no wide blade.
- The Judgement cracks and the drop lava stay hot (above 1 they're kept).
- next-build's telegraph rewrite shows the Judgement columns as rings.

**Judgement on D3D12:** the column light pools read as bright soft patches under each column. That's light from the columns, not our calm (Judgement's calm has no ash, so no lift).

**Twilight Oath on D3D12** (spark, block, carry): the colours match OpenGL with the hints. **Still open:** the twilight burst disc reads as a near-solid orange-gold plate for a few frames on D3D12, even with fx_gain. It's a mixed card, so fx_gain scales its colour but not its alpha. The OpenGL take doesn't catch the disc at the same moment (the Oath take isn't frame-locked across renderers), so I haven't changed it; it needs a look on D3D12 by the Oath's owner.

## Merge with next-build (80dbfd11)

The merge itself had no conflicts. Git auto-merged:
- `tests/wk_pit_tests.gd`, changed on both sides in different hunks;
- `data/render.json`, `scripts/world/lighting.gd`, `shaders/telegraph.gdshader` and `shaders/lava.gdshader`, changed by next-build only.

Cherry-picking the audit commit onto the take tree hit two conflicts, both resolved:
- `twilight_oath.gd` render_mode, against the fx_gain patch;
- the `run_tests.gd` test list, against next-build's list.

## Tests

Every run below shows "every game script compiles". The failures are load-timing or sound-timing types: all of the same checks passed in t3 on the same tree, and the WK mix check also fails on the baseline (t4).

| run | tree | result |
|---|---|---|
| t3: wk_, eclipse, oath_ | take tree (merge, before the fx_gain patch and the audit) | 351 ok, **ALL TESTS PASSED** |
| t4: wk_, eclipse, oath_ | take tree with our look files put back (baseline) | 357 ok, 4 FAIL. One of them is the new Forward+ test, which fails on the old shaders as it should |
| t5: wk_, eclipse, oath_ | take tree, final (patch + audit) | 349 ok, 4 FAIL: WK mix duck, WK voice after a death, WK restart sound stop, Pit Judgement drop at its wait cutoff. **Lint: 19 files, 0 hits** |
| t6: re-run of t5's failed groups + lint | take tree, final | WK mix, WK voice and WK restart again (sound timing under load); Pit Judgement drop passed this time; WK Judgement collapse failed once |
| t7: wk_pit_, wk_twilight, oath_ | wt (the branch itself, story-systems base) | 162 ok, 3 FAIL: shield slide speed, Pit calm list two frames in, Pit Judgement drop (0.00). **Lint: 17 files, 0 hits** |

The audit commit changes only colours, fog flags and a test, so it can't move sounds or timings. The Pit calm check passed on the take tree (t5) with the same pit_look.gd.

## Outside our files (reported, not changed)

- **`shaders/ground_mark.gdshader`** (shared): kind 2's hot scorch has a raw `EMISSION = vec3(1.0, 0.33, 0.06) * hot * heat * 2.5`, not scaled in next-build either. It leaves a glowing pool on D3D12.
- **`shaders/telegraph.gdshader`**: on story-systems a 0.65-alpha disc is near-opaque on Forward+. next-build's rewrite fixes it.
- **`shaders/lava.gdshader`**: raw `hot` / `cool`. Replaced by next-build's new lava.
- **`boss_gem_fx.gd` `RAY_SHADER`** and **`dawn_arc.gd`** (Gideon's): being fixed on the Gideon side.
- **The Swallows chains** (`warden_fight_standin.gd` / `warden_fx.gd` `chained_island`): StandardMaterial `emission = DULL x 0.8`. Same cause.
- **The Warden lava uplight**: warden_fight's. Not touched.

## Files

- `pairs/<config>__<mark>.jpg`: BEFORE | AFTER side by side, full size, WK fight take.
- `crops/<config>__<mark>_crop.jpg`: full-size crop of the middle, before over after.
- `floor/`: the calm patch stills, before | after, every config.
- `oath/`: the Twilight Oath, before | after, D3D12 and OpenGL.
- `audit/`: D3D12 Cinematic and OpenGL, before the audit and the fx_gain patch (round 8) | after.
- `wk_unlit_fxgain.patch`: the post-merge follow-up.

## Update: the Pit light shafts (30455c9f, verified)

The coordinator caught wide cream shafts in `d3d_cin__17_pair_fighting_a120`. They come from our `shaders/pit_shaft.gdshader`, not from fx_gain or next-build's column light.

The cause is the same as the cream discs: the added light goes through exposure 2.5. The fog was only dimming the shafts a little in the before. 30455c9f gives Forward+ its own path, scaling the shaft by `fp_shaft = 0.3`. OpenGL keeps its own path.

Empty-Pit stills, hero on the light half, shaft vs floor (`shaft/`):

| setup | before the fix | after 30455c9f |
|---|---|---|
| D3D12 Cinematic | 1.39x (1.32x with fog left on) | **1.22x** |
| D3D12 Standard | 1.42x | **1.22x** |
| OpenGL | 1.15x | 1.13x (same code path; flame flicker) |

Frame 17, re-shot after the fix. Value of the shafts at the same spots (right / left), with the floor between them:

| setup | BEFORE | AFTER |
|---|---|---|
| D3D12 Cinematic | 0.69 / 0.36, floor 0.28 | **0.63 / 0.32**, floor 0.30 |
| D3D12 Standard | 0.81 / 0.66, floor 0.36 | **0.72 / 0.48**, floor 0.35 |

The shafts are now dimmer than in the before. The D3D12 Cinematic and Standard pairs in `pairs/` and `crops/` are the re-shoots. The rings in 17 are next-build's `telegraph.gdshader`, identical in both trees and not in our diff. They're absent at this moment in the after take, which isn't frame-locked to the before.

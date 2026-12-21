# Third Circle (C3) floor variants, 3-1 Sleet Fields

DepthsOfHell branch `tripo-mobs-fv-c3` (f06a06f9), rebased on tripo-mobs 7299ab3f (the C2 merge). The variants are wired in `data/mob_models.json` as tripo "floors" blocks keyed `"3-1"`. That is the only C3 floor where these two C2 mobs walk.

All changes are albedo only, with no emissive anywhere.
- The paints are made by script from the shipped Color maps (`tools/mob_tripo/fv_c3/fv_paint_c3.py`).
- The hood comes from the huntsman's hood generator, cut for a rigid piece (`tools/mob_tripo/fv_c3/fv_hood_build.sh`).

**Start here:** `c3_lineup_z8.jpg`. It is in game on 3-1, in the mire room in the rain, under the floor's own light (no key light), at the z8 game camera, CURRENT vs VARIANT per line.
- The extra columns are z8 from behind for rows 1 and 2.
- Row 3 is a wide z8 and z12 view of lost_soul next to rain_wraith, which shares her MB7 body on 3-1.
- The full frames are in `ingame/` (`cur_*`, `var_*` and `empty_31m_z8`). `var_31m_attack_z8` holds the attack pose.
- `look_blender.jpg` holds the Blender look renders under a neutral light and an approximate C3 light.

The shots use a new guardian_look flag, `--theme=mire`: the biggest room of that theme. Without it, the shot tool picks 3-1's biggest room, which with seed 52 is a warm-lit refectory rather than the mire.

## Lines

| # | mob | MB body | floor key | what changes | new files |
|---|---|---|---|---|---|
| 1 | tormentor | MB6 (mb6_torm_tripo.glb) | 3-1 | Mud caked to the knees: dried ochre-umber, a ragged noisy edge round the knee, a few splash flecks up the thigh, wetter at the soles. Shirt, vest and trousers greyed and grease-dark (half their colour out, x0.93). The face, neck and chest skin are kept. Piece: the MB6 huntsman's hood in sodden olive oilcloth (#4c4d38), worn up, as a RIGID held piece on `head` (not skinned). | mb6_c3_torm.jpg 583 KB, mb6_c3_torm_remesh.jpg 562 KB (his second Color map, the remeshed bends), mb6_c3_hood.glb 119 KB (1412 tris) |
| 2 | lost_soul | MB7 (mb7_tripo.glb) | 3-1 | Sallow grey-olive skin, its value kept. The shroud is caked in umber mire up to the waist, with a ragged tide line: a thin darker band of dried scum and a faint stain above it. The hands hanging below the line are only half dipped. No piece. | mb7_c3_lost.jpg 567 KB |

About 1.8 MB in all. There is no new body glb: both lines are paint swaps plus one rigid held glb.

## Gates

### Godot

There were two glock holds; the reason is under Flags. Both ran with a compile gate and `--only=floor_variants,mob_tex_shared,guardian_tripo,mob_models,own_clips_only,third_circle_mobs,tripo_ghost,variety,warmup`.

| check | result |
|---|---|
| tests | ALL TESTS PASSED (442 ok, 0 FAIL) in each hold |
| SCRIPT ERROR / Parse Error | 0 in the tests |
| "couldn't resolve track" | 0 |
| blend-shape-count drop in the import log | none |
| mob_tex_shared | green: the hood embeds its own paint, and no image is duplicated in the MB6 or MB7 family |
| "every floor variant points at files that exist" | ok |

The tree tested is identical to the rebased branch: the 7299ab3f merge has the same tree as the C2 base 708b7941.

### No emissive

`mb6_c3_hood.glb` has no `emissiveFactor` and no `KHR_materials_emissive_strength`. Its material is rough 0.62, non-metallic. The jpgs are albedo only, and MobModels.paint turns emission off on the painted copies. 99th-percentile texel saturation is 0.35 (tormentor) and 0.24 (lost_soul), so nothing is over-bright or over-saturated.

### Rigid hood: 0 crossings (`gates/rg_hood.txt`)

`fv_rigid_gate` ran on every frame of all 14 clips in mb6_clips.glb. That covers the tormentor's own IdleT, WalkT, RunT, HitT, Death, HookThrow, Lash and Rend, plus the huntsman's clips. It checked the head, neck, chest, shoulders and his hook and gaff.
- **Crossings:** 0 with the body and 0 with the props in every clip.
- **Nearest clearance:** 0.011 (rest units).

The huntsman's skinned hood drapes onto the shoulders. The first rigid cuts at that length crossed:
- his collar and upper back: up to 113 faces in HitT and Death;
- his left deltoid when his head lolls in Death: 51 to 70 faces.

So the rigid hood's rim stops above the collar:
- `HOOD_COLLAR` 1.98;
- raised 16 degrees behind the neck (`HOOD_BACK`, new) and over the shoulders (`HOOD_SIDE` 16);
- a 2.4 cm margin, so it clears the fringe.

No fallback to paint only was needed. The rim was gated with `RG_WHERE` (new), which prints where on the piece it crosses.

### Face check (`gates/occ_hood_face.txt`)

This is face_occlusion with the hood alone (`OCC_ONLY=mb6_c3_hood`). The new `OCC_FACE` mode is face line only: the frontal head vertices from chin to brow. A hood covers the whole head box by design, so that box is not the measure here.

**Game camera, worst frame per clip:**

| clip | worst |
|---|---|
| IdleT | 5.8% |
| WalkT | 2.2% |
| RunT | 2.0% |
| Rend | 2.8% |
| Lash | 10.2% |
| HookThrow | 11.0% |
| HitT | 11.1% |

All are under the 15% limit.

Over the limit:
- **HitT, front-left view only:** 16.3% at f10, as his head whips back. The game camera is 11.1% there.
- **Death from f32 on:** he pitches forward and lies face down, so from above the camera sees the hood on the back of his head while his face is to the floor. The bare head hides his face the same way. See the Death f40, f80 and f108 rows of `gates/hood_closeups.jpg`.

`gates/hood_closeups.jpg` shows front, left, back, right and game views for each clip. Each clip has its rest frame and its nearest-rim frame, plus HitT f10, Lash f30 and Death f40/f80.

### Body luma at z8 (`gates/lineup_luma.json`)

The method is the C2 r2 one: the mean luma over the mob's own pixels, found against the empty-floor shot (`ingame/empty_31m_z8`) and matched to each shot's exposure on the box border. The mask includes his shadow and held props.

| line | view | current | variant | change |
|---|---|---|---|---|
| 1 tormentor 3-1 | front | 0.182 | 0.172 | -6% |
| 1 tormentor 3-1 | back | 0.182 | 0.177 | -3% |
| 2 lost_soul 3-1 | front | 0.215 | 0.203 | -6% |
| 2 lost_soul 3-1 | back | 0.206 | 0.200 | -3% |

All four are within the 10% target.

Texture-level body luma, base Color vs variant over the mesh texels (`gates/paint_report.txt`):

| paint | change |
|---|---|
| tormentor body | +4% (the lighter dried mud on the dark boots balances the greyed clothes) |
| tormentor remesh | +3% |
| lost_soul | -4% |

## Flags

- **Hood shape:** a rigid cowl cannot meet the collar without crossing it when the head moves.
  - The rim stops a little above his shirt's own down-hood. From behind, at close range, some neck hair shows in the gap.
  - At z8 and z12 it reads as a dark olive hood up over the head (lineup row 1).
  - Choosing a rigid hood keeps the variant at 1.8 MB instead of about 5.4 MB.
- **lost_soul vs rain_wraith:** the mire room's own light is a warm and violet mix in this spot, not neutral grey. Under it:
  - the grey-olive cast of her skin mostly goes;
  - she is told apart from the wraith (lineup row 3) by the dark umber lower half and tide line against the wraith's near-white sleet shroud and dark hood.

  If AMSA wants the skin hue itself to read, the olive could be pushed. That would make her more saturated.
- **Tormentor's mud** reads as pale tan shins at z8 (it is dried mud, lighter than his dark boots). The body luma is still -6% overall.
- **Two Godot holds:** I edited main.gd (the `--theme` flag) while the first hold was still filming. Every later shot in that hold failed on a GDScript type-inference error, which is now fixed (`var themed: bool`). Its tests had already passed. The second hold re-ran the import, the tests and every shot.
- **Shared tools generalised:** the C2 outputs are unchanged.
  - `fv_paint.Body`: an image name, skipping stray-UV faces, and a height range. MB6's main surface has 189 faces spanning the whole atlas, which would have overwritten the real islands.
  - `fv_wire`: merges every circle's spec. A mob in two specs gets one block with both keys (lost_soul: c2 and 3-1). It now asserts that the tripo line is inside the mob's own block.
  - `fv_review` / `fv_sheet`: `FV_SPEC` and a `c3` light.
  - `fv_rigid_gate`: `RG_WHERE`.
  - `face_occlusion`: `OCC_FACE` / `OCC_FACE_TOP`.
  - `variant_props`: `HOOD_RGB`, `HOOD_BACK`, `HOOD_GRAIN`, `HOOD_STREAK` and `HOOD_ROUGH`.

## Tweak: lost_soul mud warmer (coordinator review)

At z8 the 3-1 mire read only as "darker". The mud colour went from `#776c5a` to `#7a6a54`, a warmer umber: HSV saturation 0.24 to 0.31 at the same value (`tint()` keeps each texel's own luma). The skin olive is unchanged, and the texture luma is still -4% against today.

`lostsoul_31_mud_tweak.jpg` shows it at z8 in the 3-1 mire room under the floor light: today, the variant before the tweak, and after. The full frame is `ingame/var_tw_31m_z8.jpg`.

| still | body luma at z8 |
|---|---|
| today | 0.215 |
| before the tweak | 0.203 |
| after the tweak | 0.204 |

**Honest note:** under this room's violet and warm light, the shift shows only as a slightly warmer brown on the lower shroud. The mire half's screen saturation is about 0.61 in all three stills, because the light dominates it.

Tests were re-run in one glock hold:
- ALL TESTS PASSED;
- 0 SCRIPT ERROR or Parse Error;
- 0 "couldn't resolve track";
- no blend-shape-count drop.

## Tweak 2: dried-mud band under the tide line (coordinator option b)

This adds a band of dried mud just under the lost_soul's 3-1 tide line, lighter and yellower than the wet mud below it. The aim is for value contrast to carry the mud where the mire light eats the hue.
- **Colour:** `#9e8a5e`, about 0.50 value with the texel's own shading kept at a quarter.
- **Cap:** luma 0.48, under the shroud's own mean of 0.51, so it never reads pale or lit.
- **Shape:** soft and ragged. Its bottom edge and its strength both follow noise, about 6 to 13 % of the figure's height under the line.
- **Unchanged from eed87a82:** the wet mud, the dark scum line and the skin.

`lostsoul_31_mudband.jpg` shows it at z8 in the 3-1 mire room under the floor light only: today, eed87a82, then the band, with front and back rows. The full frames are `ingame/var_band_31m_z8*.jpg` and `ingame/var_tw_31m_z8_back.jpg`.

The luma is the mean over the figure's own pixels against the empty floor (`gates/lostsoul_31_mudband_luma.json`):
- **under-waist:** 45 to 60 % down the figure on screen;
- **hem:** 70 to 95 % down.

| view | still | body | under-waist | hem |
|---|---|---|---|---|
| front | today | 0.215 | 0.208 | 0.174 |
| front | eed87a82 | 0.204 | 0.122 | 0.173 |
| front | with the band | 0.205 | 0.172 | 0.177 |
| back | today | 0.206 | 0.229 | 0.174 |
| back | eed87a82 | 0.198 | 0.166 | 0.176 |
| back | with the band | 0.196 | 0.158 | 0.174 |

- **Front:** the band lifts the under-waist zone by 41 % over eed87a82. It reads as a lighter, browner zone under the dark scum line.
- **Back:** the zone is level (-5 %). The back of the shroud under the line takes less of the band, and the rain streaks also fall in that crop.
- **Body luma** against today: -5 % front and -5 % back, inside the 10 % target. Texture luma is -4 %.

Tests were re-run in one glock hold:
- ALL TESTS PASSED;
- 0 SCRIPT ERROR or Parse Error;
- 0 "couldn't resolve track";
- no blend-shape-count drop.

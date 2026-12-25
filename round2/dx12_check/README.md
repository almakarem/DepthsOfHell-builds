# DX12 check: Gideon's drops, Dawn Arc and Sun Sigil (W3 gf_drops, round 2, 2026-12-25)

**Renderers.** Each picture names its renderer:
- **OpenGL 3.3 (Compatibility)**: `--rendering-driver opengl3 --rendering-method gl_compatibility`.
- **DirectX 12 (Forward+)**: AMSA's renderer, run as `--rendering-method forward_plus --rendering-driver d3d12`. The log shows `D3D12 12_0 - Forward+ - Using Device #0: AMD - AMD Radeon RX 9070 XT`. The game applies the cinematic look there (data/render.json): exposure 2.5, Filmic, and volumetric fog (density 0.02, albedo #b8a8c8).

**How the takes were made.** All takes are fx_capture on floor 12 / seed 52, with `--fixed-fps 60`, at 1920x1080, on the hidden desktop.
- A take passes only with fx_capture's end line and the exact frame count: drop 43, Dawn Arc 49, Sun Sigil 47. Every take used here passed.
- Before = gideon-fight-drops b407a045.
- After = **a9f8bced** (pushed). The OpenGL after-takes and the DX12 Dawn Arc takes are on the final tree. The DX12 drop and Sun Sigil takes are on the same values one step earlier; the only later change is the Dawn Arc glint motes.

## The fix (a9f8bced, scripts/combat/boss_gem_fx.gd + dawn_arc.gd)
1. **Haze off.** Every light of the drop, the Dawn Arc and the Sun Sigil gets `fog_disabled`: the ray blades, the sun column, the gleam and the ribbon. The landing ring gets `disable_fog`. The shared shaders they borrow (GideonFx's wave, fx_sprite for the riposte cut, particle_mix for the glint motes) each get their own fog_disabled copy; the shared shaders themselves are left as they are. The bug: on Forward+, a premultiplied card took the fog's colour over its whole quad and showed as a pale purple rectangle round each column.
2. **source_color.** These colour uniforms are now `source_color` and set from script as Colors: the ray blades' core/rim, the gleam's core/rim, the ribbon's body/edge, and the wave copy's gold/amber. Without it, Forward+ took the sRGB gold for linear and drew it pale. These are the six "Dawn Arc gem 4 / Sun Sigil gem 2" rows in round2/dx12_srgb/AUDIT.md. The glint motes take the particle's sRGB COLOR to linear, but only where the output is linear (`!OUTPUT_IS_SRGB`).
3. **Forward+ factors.** `BossGemFx.FP_GAIN` scales each light on Forward+ only: column .25, ray .75, ring .6, gleam/ribbon/wave/glint .75, streak .5. OpenGL keeps 1. The values were picked by comparing takes side by side at the game camera (see `tuning/`).

## OpenGL is unchanged
`shader_ab/shader_ab_gl_dx.png` draws each fixed shader twice, old code and new code, under both renderers. The tool is `shader_ab/shader_ab.gd`.
- **OpenGL:** pixel-identical, max diff 0 on all four (Sun Sigil ray blade, Dawn Arc gleam, ribbon, wave).
- **DX12:** the old code draws near white; the new code draws gold.

| shader (DX12, mean of its pixels) | old b407a045 | new a9f8bced | OpenGL (both) |
|---|---|---|---|
| Sun Sigil ray blade | (251,240,201) b/r 0.80 | (247,209,136) b/r 0.55 | (189,134,67) b/r 0.35 |
| Dawn Arc gleam | (251,236,202) b/r 0.80 | (240,206,157) b/r 0.65 | (158,123,81) |
| Dawn Arc ribbon | (237,219,183) b/r 0.77 | (231,191,146) b/r 0.63 | (152,114,70) |
| Dawn Arc wave (copy) | (240,218,177) b/r 0.74 | (234,183,136) b/r 0.58 | (161,109,61) |

DX12 stays brighter than OpenGL: that is the cinematic exposure, and that test scene's lit grey background lifts the blue. In the takes the gold reads on the dark floor.

The whole takes are not frame-identical between runs (rain, timing), so OpenGL is judged on these stills and by eye on the takes.

## Sheets: `drops/` (top row BEFORE, bottom row AFTER; left OpenGL, right DX12; full size, JPEG q93 4:4:4)
| sheet | effect | verdict on DX12 |
|---|---|---|
| 01, 02, 03 | sun columns over the drops (game cam z8 f18/f30, close-up f18) | **Fixed.** The purple rectangles are gone and the blown-out yellow block is now soft gold rays with no card edges. Still a little brighter than OpenGL, because the DX12 floor is darker (see R1). |
| 01, 03 | landing rings | **Fixed.** Pale cream became amber gold. They stand out more than on OpenGL because of the darker floor. |
| 04 | Dawnbreaker + Sun Sigil lying on the floor (close-up f42) | Fine. The models are unchanged. The stock legendary beam over the sword is routed (R2/R3). |
| 05, 06 | Dawn Arc charge: blade gleam + glint motes (f17) | **Fixed.** The pale yellow puff is now the orange glow OpenGL shows (`tuning/glint_linear_close_f17.png`). |
| 07, 08 | Dawn Arc sweep ribbon (f30) | **Fixed.** Cream became deep gold. |
| 09 | Dawn Arc wave on the floor (f36) | **Fixed.** The crescent is amber. The white spiked ring and burst at the hit are stock hit FX and are white on OpenGL too. |
| 10, 11 | Sun Sigil burst (f07 / f06) | **Fixed.** The blades are gold, not cream. |
| 12, 13 | Sun Sigil ray-blade wheel (f15) | **Fixed.** |
| 14, 15 | Sun Sigil riposte (f22 / f23) | **Mine fixed** (the streak cut is fogless, at .5). The purple square and diamond, the white burst and the white ring are the stock hit cards (R4). |

## Clips: `clips/` (12 fps; OpenGL left, DX12 right)
There are two clips per view, before and after: drop_floor, drop_close, arc_game, arc_close, sigil_game, sigil_close.

## Not W3's: frames for routing only, nothing changed (`route/`)
- **R1 floor 12 / seed 52 haze (f00).** The cinematic fog turns the warm floor dark purple and hazy on DX12. Every effect here is judged against that floor.
- **R2/R3 stock legendary beam (scripts/world/pickup.gd).** It is brighter on DX12 and ends in a hard disc on the floor. Untouched (shared pickup.gd).
- **R4 stock hit cards.** shaders/fx_sprite.gdshader (PaintedFx), shaders/particle_add.gdshader and particle_mix.gdshader (Effects), and GideonFx.WAVE_SHADER all lack `fog_disabled`. On Forward+, every hit that uses them shows its quad as a pale purple square or diamond. That covers the riposte, the Dawn Arc's hit and any crit. W3 only borrows fogless copies, so the fix belongs to whoever owns those shaders. round2/dx12_srgb/AUDIT.md marks fx_sprite (and the loot beams) as taken by "Improve attack effects, floor warnings and loot beams".

## Arm fixes on DX12: spot check (`arms/`)
Coming in the next commit on this branch: Ravus's elbow cap, Cerberus death f50 and Evelyn's cut f50 on 3db4aa39, OpenGL | DX12 with the same cameras.

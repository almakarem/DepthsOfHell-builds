# DX12 check: Gideon's drops, Dawn Arc and Sun Sigil (W3 gf_drops, round 2, 2026-12-25)

**Renderers.** Each picture names its renderer:
- **OpenGL 3.3 (Compatibility)**: `--rendering-driver opengl3 --rendering-method gl_compatibility`.
- **DirectX 12 (Forward+)**: AMSA's renderer, run as `--rendering-method forward_plus --rendering-driver d3d12`. The log shows `D3D12 12_0 - Forward+ - Using Device #0: AMD - AMD Radeon RX 9070 XT`. The game applies the cinematic look there (data/render.json): exposure 2.5, Filmic, and volumetric fog (density 0.02, albedo #b8a8c8).

**How the takes were made.** All takes are fx_capture on floor 12 / seed 52, with `--fixed-fps 60`, at 1920x1080, on the hidden desktop.
- A take passes only with fx_capture's end line and the exact frame count: drop 43, Dawn Arc 49, Sun Sigil 47. Every take used here passed.
- Before = gideon-fight-drops b407a045.
- After = **a9f8bced** (pushed). The OpenGL after-takes and the DX12 Dawn Arc takes are on the final tree. The DX12 drop and Sun Sigil takes are on the same values one step earlier; the only later change is the Dawn Arc glint motes.
- **Update, 05954e47 (pushed): the landing rings are feathered on Forward+.** The coordinator's full-size check of 47da668 found the two big landing rings read as flat, hard-edged amber bands of even opacity on DX12, stickers on the floor. On Forward+ each ring is now a fogless shader band (`RING_SHADER`), with both edges fading in smoothly across it, at `FP_GAIN.ring_alpha` 0.5 of its opacity, so the stone reads through. It stays amber. OpenGL keeps its StandardMaterial3D unchanged, so its AFTER stands.
  - Sheets 01-03 and the drop_floor / drop_close after-clips are rebuilt on 05954e47.
  - `tuning/ring_feather_f14/f18.png` compare OpenGL, a9f8bced (flat), and feathered at .5 and .35. The .5 and .7 drop_floor takes passed too.
  - Tests on 05954e47: gideon_drops + boss_gems, 204 ok / 0 FAIL.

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
| 01, 03 | the two big landing rings | **Fixed (05954e47).** A feathered amber band, soft at both edges, with the stone reading through it, as on OpenGL. |
| 01, 02, 03 (blue boxes) | the narrow tube with its end disc, and the small bright ring at the sword | **Stock, routed.** These are the legendary loot beam and ring (pickup.gd `_add_beam` / `_add_ring`). The loot-beam thread is replacing them for every legendary. |
| 03 (blue box, top left) | the lighter strip with the hard bottom edge, DX12 | **Floor lighting, not an effect.** It is floor 12's own lighting: there at f00 before the drop, and in BEFORE. It goes with R1. |
| 04 | Dawnbreaker + Sun Sigil lying on the floor (close-up f42) | Fine. The models are unchanged. The stock legendary beam over the sword is routed (R2/R3). |
| 05, 06 | Dawn Arc charge: blade gleam + glint motes (f17) | **Fixed.** The pale yellow puff is now the orange glow OpenGL shows (`tuning/glint_linear_close_f17.png`). |
| 05, 06 | the loose round motes round the blade and legs (cream, about (236,212,186), on DX12 before and after) | **Stock, routed.** They are not the Dawn Arc glint: they are SwingPose's charge motes (scripts/player/swing_pose.gd `ChargeEnergy`, drawn with shaders/particle_add.gdshader), in world space, so they trail the swing and linger about 0.5 s after the release. On Forward+ they get the haze and their colour is not taken to linear (R4). No local override: the code stays at 05954e47, the DX12 candidate. |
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
This is the arm-fix spot check on arm-fix integration 3db4aa39. Each mob was taken with pk_take (AMSA package 1's tool) under OpenGL and then DX12, with the same cameras: the OpenGL run wrote the cameras and the DX12 run read them back. Every take passed with ALLDONE and the planned PNG count: Ravus 5/5, Cerberus 2/2 and Evelyn 2/2 under each renderer. Frames are 1080x1080; the game view is cropped to 720.

| sheet | what | DX12 vs OpenGL |
|---|---|---|
| ravus_rv_gallows_{game,close,ptRB}_0024 | Ravus Gallows f24: the elbow cap, the grip on the noose | Same pose and deformation; the elbow cap holds. The backdrop is a little darker and the shadows softer (the renderer's lighting), with no mesh difference. |
| ravus_rv_count_{game,ptRB}_0080 | Ravus Count f80: the forearm | Same. A soft blue mote shows through the sleeve on DX12 (ptRB). It is one of Ravus's blue motes, a particle that sits elsewhere on OpenGL (small dots in the game view), not the mesh. |
| cerberus_cb_death_{game,close}_0050 | Cerberus death f50 | Same pose; the fur reads the same. |
| evelyn_ev_cut_{game,close}_0050 | Evelyn's cut (evelyn_combo) f50 | Same pose and grip. The tabard's cream is a touch brighter on DX12. |

Verdict: the arm fixes render the same on DX12. There are no renderer-specific joint, skinning or clipping faults; only the global light and shadow softness differ.

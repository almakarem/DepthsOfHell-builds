# Gideon's rain on D3D12: Forward+ exposure taken back, thinner alpha, no fog (gideon-rain-srgb)

Published by gf_pub on 2026-12-28 from gf_srgb's proof stills in `E:/gf_work/gfx_w/rain/` (made 2026-12-26 10:59-11:06).

- Branch **gideon-rain-srgb 092ea80e** (pushed; one commit on gideon-fight-nb 40782dc8), worktree `E:/gf_work/gfx_rain`.
- BEFORE = 40782dc8's `scripts/combat/gideon_transition.gd` put in for the run; AFTER = 092ea80e's. Same tree otherwise.
- Tool: `tools/rain/rain_take.gd` (copied in as tools/gfx_rain/ for the run). Args: `--scenario=field_arena --phase=1
  --look=-10,-4 --mob=gideon --mob_at=-10,-4 --hero=-8.02,-5.98 --at=60 --frames=100,240,300,390`, 1920x1080 stills, 60 fps fixed.
- Renderers: **GL Compatibility** (`gl_compatibility / opengl3`) and **D3D12 Forward+** (`forward_plus / d3d12`).
- Rain material read back by the take (RAIN_MAT): before albedo (0.6, 0.66, 0.76, 0.3), fog on; D3D12 after
  (0.392, 0.433, 0.501, 0.2), disable_fog true, fx_gain 0.4. GL after = GL before (fx_gain 1.0).

## Files
- `rain_f0100/f0240/f0300_gl_dx_before_after.png`: 2x2 full-size grid, top GL before | after, bottom D3D12 before | after.
- `norain_f0240_gl_dx_before_after.png`: the same at f240 with the rain hidden (the take's `_norain` stills), to show nothing
  else changed.

## Missing
- **f390**: asked for, but no f390 still was written in any of the four runs (only f100, f240, f300 and their _norain).

## Known issues
- Each run logged 5-7 SCRIPT ERRORs (floor_pieces.gd:37 and spike_trap.gd:31 null instantiate, character_model.gd:100/604,
  rain_take.gd:75). The stills were written anyway.

## Seen at full size (notes)
- D3D12 BEFORE: the rain streaks are bright pale blue-white lines over everything, much stronger than on GL. D3D12 AFTER:
  thinner, dimmer streaks, close to GL.
- GL before and after look the same, as intended.
- f300: Fight 1's lightning column blows out Gideon (near-white core over his head and body) on both renderers, before and after.
- With rain hidden, D3D12 is darker and warmer than GL (renderer difference, not this change).

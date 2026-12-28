# Gideon's rain on D3D12: Forward+ exposure taken back, thinner alpha, no fog (gideon-rain-srgb)

Published by gf_pub on 2026-12-28 from gf_srgb's proof stills in `E:/gf_work/gfx_w/rain/` (made 2026-12-26 10:59-11:06).

- Branch **gideon-rain-srgb 092ea80e** (pushed; one commit on gideon-fight-nb 40782dc8), worktree `E:/gf_work/gfx_rain`.
- BEFORE = 40782dc8's `scripts/combat/gideon_transition.gd` put in for the run; AFTER = 092ea80e's. Same tree otherwise.
- Tool: `tools/rain/rain_take.gd` (copied in as tools/gfx_rain/ for the run). Args: `--scenario=field_arena --phase=1
  --look=-10,-4 --mob=gideon --mob_at=-10,-4 --hero=-8.02,-5.98 --at=60 --frames=100,240,300,390`, 1920x1080 stills, 60 fps fixed.
- Renderers: **GL Compatibility** (`gl_compatibility / opengl3`) and **D3D12 Forward+** (`forward_plus / d3d12`).
- Rain material read back by the take (RAIN_MAT): before albedo (0.6, 0.66, 0.76, 0.3), fog on; D3D12 after
  (0.392, 0.433, 0.501, 0.2), disable_fog true, fx_gain 0.4. GL after = GL before (fx_gain 1.0).

## Re-take 2026-12-28 21:04-21:08 (gf_srgb): all sheets below replaced, f390 added, 0 errors
- All four runs again (same branch, same args, same seeds), **0 SCRIPT ERROR and 0 ERROR: lines** in every log.
- Tree fix: the worktree lacked 37 gitignored import-made glb textures (and their .import), e.g.
  `assets/props/floor/spikes_spikes_spike.png`, `assets/props/tripo/chest/chest_chest_color.jpg`,
  `assets/characters/npc/merchant/merchant_merchant_Color.jpg`; copied from `E:/gf_work/DoH_gf_nb` (same base 40782dc8).
  .import count now 5391 = DoH_gf_nb's; preflight OK.
- Take-tool fix: it now starts the prayer the game's way (Gideon.prayer_start without the walk to the stone: kneel,
  Hand of Heaven parked, then GideonTransition). Before, it started GideonTransition bare, so there was no Hand of Heaven,
  fight stayed 1 and the transition's restart guard (fight 1 past 5.0 s) freed it and the rain at ~f300: that is why f390
  was missing. So from f270 on (the reveal) the Hand of Heaven now stands where he knelt (f300, f390).
- Labels on each quarter (top-left).

## Files
- `rain_f0100/f0240/f0300/f0390_gl_dx_before_after.png`: 2x2 full-size grid, top GL before | after, bottom D3D12 before | after.
- `norain_f0240/f0390_gl_dx_before_after.png`: the same with the rain hidden (the take's `_norain` stills), to show nothing
  else changed.

## The first take's errors (explained, all gone in the re-take; none from gideon-rain-srgb)
- `scripts/world/floor_pieces.gd:37` and `scripts/world/spike_trap.gd:31` (null instantiate / null .name): spikes.glb failed to
  load, its texture `spikes_spikes_spike.png` missing (tree, pre-existing).
- `scripts/world/character_model.gd:100` and `:604` (null instantiate / add_child): merchant.glb failed to load, its
  `merchant_merchant_Color.jpg` / `_Normal.png` missing (tree, pre-existing). chest.glb likewise (ERROR: lines only).
- `tools/gfx_rain/rain_take.gd:75` ('visible' on a previously freed object): the take tool (see above).

## Seen at full size (notes)
- D3D12 BEFORE: the rain streaks are bright pale blue-white lines over everything, much stronger than on GL. D3D12 AFTER:
  thinner, dimmer streaks, close to GL.
- GL before and after look the same, as intended.
- f390 (new): D3D12 BEFORE thick bright white streaks; D3D12 AFTER thin pale blue-grey streaks like GL's (a touch
  bluer and more visible than GL, as at f100-f300). GL before = after. The Hand of Heaven rising, haloed, on all four.
- f300: Fight 1's lightning column blows out Gideon (near-white core over his head and body) on both renderers, before and after.
- With rain hidden, D3D12 is darker and warmer than GL (renderer difference, not this change).

# Renderer check: the Unbroken Prayer and Heaven's answer, OpenGL | D3D12

Gideon, the Hand of Heaven, fight 2: the prayer path that ends in Heaven's answer. The count runs out and the hero dies.
Field arena, phase 2, floor 12 seed 52, steps `wait=1.5;prayer=99;behind;dead=1.0`. The take's RNG is seeded from the
steps, so each pair runs the same fight on the same frames (hammer thrown f169, Heaven answers f967).

Renderers, as each take's log names them:
- **OpenGL**: `gl_compatibility`, the project default ("OpenGL API 3.3.0 Core Profile ... Compatibility").
- **D3D12**: `--rendering-method forward_plus --rendering-driver d3d12`, the renderer AMSA plays ("D3D12 12_0 -
  Forward+").

Game tree: gideon-fight-wipes b6c76ac9, plus the shaft fix below for `dx_pray_g3` and `dx_pray_c`.

| take | renderer | camera | frames | verdict |
|---|---|---|---|---|
| gl_pray_g | OpenGL | game | 1064 (quit f1063) | COMPLETE |
| dx_pray_g | D3D12 Forward+ | game | 1066 (quit f1065) | COMPLETE (before the shaft fix) |
| dx_pray_g3 | D3D12 Forward+ | game | 1066 (quit f1065) | COMPLETE (shaft colours as Colors) |
| gl_pray_c | OpenGL | close (zoom 4) | 1064 (quit f1063) | COMPLETE |
| dx_pray_c | D3D12 Forward+ | close (zoom 4) | 1067 (quit f1066) | COMPLETE (shaft fix; the close does not frame the field shafts) |

## What D3D12 changed

1. **Heaven's answer shafts were cream-white on D3D12. Fixed.** OpenGL draws them saturated gold. On D3D12 their cores
   came out cream-white (`game_f1000.png`, `game_f1040.png`). `GideonHohReads.answer_shaft` set the SHAFT shader's
   colours as Vector3. They are `source_color` uniforms, and Forward+ takes a Vector3 there as linear: the same cause
   as HoH's cracks and wakes (arm-fix 41ff902d). They are set as Colors now. On D3D12 the brightest 2% of each answer
   frame (f990-1046) went from (251, 235, 170), B/R 0.68, to (250, 216, 109), B/R 0.44 (`answer_brightest.txt`).
   See `answer_gl_dxbefore_dxafter.png`, `answer_fixed_f1000.png`, `answer_fixed_f1040.png` and
   `answer_game_gl_dxfixed.mp4`.
2. **Cracks and wakes are orange on D3D12** (the 41ff902d mirror, wipes d7068930). The hammer's wake on its way out
   and its crack in the stone keep their orange; nothing draws pale yellow (`wake_crop_f182.png`,
   `crack_crop_f236.png`). On OpenGL's effect pixels, f160-300: OpenGL (237, 157, 27), D3D12 (203, 157, 55); 3.6% of
   them read pale on D3D12 (`srgb_wake_crack.txt`). The crack's seam is darker on D3D12, under the haze below.
3. **The field arena sits under a brown haze on D3D12. Not the wipes; routed to W1.**
   - The whole field is darker and hazy, with weak shadows.
   - Close up, Gideon is nearly lost in it (`prayer_close_gl_dx.mp4`).
   - At f600 a bright diagonal beam shows where OpenGL has a dark band (`game_f600.png`).
   - It looks like the arena environment's fog and glow, which Compatibility does not draw.
4. **gideon_fx.gd** (the fight-1/r2 effects) has colour uniforms with no `source_color`, and `source_color` ones set as
   Vector3, so they are likely pale on D3D12. Routed to gf_srgb, which owns that file's D3D12 fix.

## Blown-out areas, discs, white cores (glow_game.txt, glow_close.txt)

Per frame (every 2nd) between the boss bar and the skill bar: pixels clipped white (all channels >= 250), near-white
(>= 235), and the mean luma, on each renderer.
- **Nothing blows out on D3D12.** It clips far fewer pixels than OpenGL. Game camera:
  - his kneel and prayer (f300-960): OpenGL ~75 per frame, D3D12 2-3;
  - Heaven's answer (f990-1050): OpenGL ~100, D3D12 2-5;
  - D3D12's brightest frame (f44): 56, OpenGL 210 there.
  OpenGL's clipped pixels are its sunlit grass patches. No disc or blown area on either.
- **D3D12 is darker overall**: mean luma ~15 lower through the prayer (77 vs 91). That is the haze (3 above).
- **White cores**: only the answer shafts' cream-white cores on D3D12 (1 above), fixed.
- **Close camera (zoom 4), glow_close.txt.** The worst frame on both renderers is f20, a bright ring at his spawn.
  On OpenGL the ring and the grass inside it go flat white (54,797 pixels clipped, 75,876 near-white). On D3D12 it
  is a soft gold ring with a thin white inner edge (241 clipped, 949 near-white). See `close_f20_ring_gl_dx.png`.
  - **It is not the fight's.** A probe take (every visible node near him, frame by frame) shows it is the take
    scenario's run start: the hero's 13 level-ups for the skipped floors. Each level-up spawns its ring, burst and
    light flash at the hero's spot, the world origin, in the first frame. There are 13 additive rings stacked and up to 6 flashes.
  - The origin is the field's centre (his spawn), so they show as the field appears (f18-20), while they still fade.
  - Captures only. The fix is the scenario's, not the wipes'. His bark ("Kneel. Heaven has opened its hand.") only
    lands on the same frames.
  After that:
  - his kneel and prayer (f300-960): OpenGL 50-60 per frame, D3D12 0-2;
  - Heaven's answer (f990-1050): OpenGL 106-116, D3D12 2-4.
  Up close the luma gap closes: D3D12 is 1-3 brighter through the prayer (75-83 vs 73-80), because the close frames
  less of the hazy field.

## Files
- `prayer_game_gl_dx.mp4`: the whole prayer, game camera, OpenGL left, D3D12 right (before the shaft fix), from f90.
- `prayer_close_gl_dx.mp4`: the same, close camera (D3D12 with the shaft fix).
- `answer_game_gl_dxfixed.mp4`: the count's end and Heaven's answer, game camera, OpenGL left, D3D12 with the shaft
  fix right, from f880.
- `game_f182.png` (the wake), `game_f236.png` (the crack), `game_f600.png` (the prayer's ring and count),
  `game_f1000.png` and `game_f1040.png` (the answer): full-size OpenGL | D3D12 before the shaft fix.
- `answer_fixed_f1000.png`, `answer_fixed_f1040.png`: full-size OpenGL | D3D12 with the shaft fix.
- `answer_gl_dxbefore_dxafter.png`: OpenGL | D3D12 before | D3D12 after, f1000 and f1040.
- `wake_crop_f182.png`, `crack_crop_f236.png`: 2x crops, OpenGL | D3D12.
- `close_f20_ring_gl_dx.png`: close camera f20, the brightest frame on both, full size OpenGL | D3D12.
- `glow_game.txt`, `glow_close.txt`, `srgb_wake_crack.txt`, `answer_brightest.txt`: the per-frame numbers.

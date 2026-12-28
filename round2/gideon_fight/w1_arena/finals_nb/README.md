# Gideon's field arena: the finals on gideon-fight-nb 40782dc8 (W1, gf_arena)

Published by gf_pub on 2026-12-28 from W1's work dir `E:/gf_work/w1_arena` (stills and takes from 2026-12-26 08:43-11:40).

- Tree: `E:/gf_work/DoH_gf_nb`, detached at **gideon-fight-nb 40782dc8** (pushed). Its .godot came from W1's scratch merge;
  the only extra files in the tree are untracked generated textures (`*_malakar_hands.png`, gideon glove/sleeve pngs).
- Renderer: **D3D12 Forward+** for every still and take ("D3D12 12_0 - Forward+" in each log).
- Prep hold: import x2, 0 errors; gideon_field_arena ALL TESTS PASSED (06:41 and again 11:06).

## Stills (`stills/`, 16 PNGs, 1280x720, as rendered)
p1 = fight 1's field (phase 1), p2 = the Hand of Heaven's rain field (phase 2). Cameras from stills_int.txt: door (-14.5,0.5),
centre (-4,0), wide (zoom 24), stone (-8,-7), far (-9,-13), near (9,10), east (13,-6, p1 only), tufts_game (zoom 4),
tufts_side (zoom 2.5, pitch -10), close (p2, zoom 4). Hero hidden except in the door shots. Per-still stats: no lime, no cyan,
no near-black (stills/int_stats.txt).

## Takes (re-encoded to H.264 6 Mb/s for GitHub; originals 77-95 MB)
Seed 52, zoom 8, field arena, `--chase=1.0 --circle=0.5 --gap=2.8 --keep_off=2.6`.
- `f1a.mp4`: fight 1, Oath, Dawn Arc, Consecrate, Judgement. OK, 1260 frames, end.png.
- `f2a.mp4`: HoH, rain, Ground the Storm, Rapture. OK, 1137 frames.
- `f2b.mp4`: HoH, Thunderstep, Heaven, javelin. OK, 987 frames.
- Each take logged 1 error: "5 resources still in use at exit" (at quit).
- **f1b is not here**: it crashed (rc 139, 1004 of 1100 frames, no end.png); the crash videos (f1b, c6r*, efr*) are left out.

## Seen at full size (notes)
- p1 (fight 1): a grey-brown field with a pink/red haze at the edges: strong red vignette ring in p1_wide; pink haze at the
  bottom of p1_near and the bottom-right of p1_east; brown haze at top-left of p1_door.
- p2 (rain): grey-green field; p2_wide has a heavy grey-green fog round the edge and pale light shafts in the corners;
  p2_near is fogged over its lower half.
- The hero's sword reads pale/white in p1_door and p2_door.
- No white/pale rings, no cyan or lime, no glowing characters in the stills.
- The mp4s were not watched frame by frame here; only re-encoded.

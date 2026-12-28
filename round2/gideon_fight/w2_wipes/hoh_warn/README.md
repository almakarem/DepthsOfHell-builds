# Gideon HoH: warnings in the game's scorch (gideon-hoh-warn), W2's takes

Published by gf_pub on 2026-12-28 from W2's (gf_wipes) work dir `E:/gf_work/w2`. The takes are from 2026-12-26.
Nothing was re-rendered for this folder. Every take is **D3D12 Forward+** (`--rendering-method forward_plus --rendering-driver d3d12`,
"D3D12 12_0 - Forward+" in each log), 1280x720 at 60 fps, the game camera, field arena, phase 2, seed 52.

## Trees
| Take | Tree | Notes |
|---|---|---|
| nb f2a (BEFORE) | gideon-fight-nb **40782dc8** (gf_nb's smoke take) | f2a = rain, Ground the Storm, Rapture, zoom 8 |
| w_f2a, w_prayer | DoH_warn at gideon-hoh-warn **3b3eabf3** (commit A 9bd2e0ed + B, on nb 40782dc8) | COMPLETE, 0 script errors |
| x_f2a | local take tree: 3b3eabf3 + a merge of dx12-warn-curse **dc895088** (ember rim on DX12) | 1137 frames, but **14 SCRIPT ERRORs** (floor_pieces.gd:37 / spike_trap.gd:31 null): the hold called it FAILED |
| x2_prayer, x_storm_all, x_storm_wipe | DoH_wtake = gideon-hoh-warn tip **9568f0ac** (A, B, merge 7eaefbbe of telegraph-overlap 948174cd, C) | x2_prayer and x_storm_all COMPLETE; x_storm_wipe hit the 900 s timeout (rc 124, no quit step) but has 3858 frames incl. the wipe |

gideon-hoh-warn (9568f0ac) is **local only**, not on origin.

## Missing
- **x2_f2a was never filmed.** hold_x2.sh (f2a on 9568f0ac) exists but there is no output from it. So there is no f2a take on
  9568f0ac: the rain volley's overlap change (Telegraph.overlap, commit C) has **no filmed proof**. The f2a sheets show nb |
  A+B | A+B+dc895088 instead.

## Files
- `f2a_fNNNN_nb_warnAB_warnAB+dc895088.png` (f290 rain warnings, f560 Ground the Storm, f880 Rapture warning, f960 Rapture
  strike): three full-size frames side by side. The takes are not frame-locked: the hero stands in a different place in each.
- `prayer_fNNNN_3b3eabf3_vs_9568f0ac.png` (f300 kneel zone + count, f460 hammer's way home, f570 hammer down): w_prayer | x2_prayer.
- `x_storm_all_f0200/f0300/f0540.png`, `x_storm_wipe_f1215.png`: Ground the Storm on 9568f0ac (warning, landed, pull, the wipe).
- `prayer_9568f0ac.mp4` (x2_prayer), `storm_all_9568f0ac.mp4`, `storm_wipe_9568f0ac_f0000-1500.mp4` (wipe at f1208),
  `f2a_3b3eabf3+dc895088.mp4` (x_f2a, the take with script errors). Re-encoded H.264 from the PNG frames with the take's sound.

## Seen at full size (notes, not verdicts)
- **Pale rings:** in w_f2a (3b3eabf3, no dc895088) every warning ring is a pale cream/off-white (f290, f560, f880, f960).
  The same rings are gold in x_f2a (with dc895088). nb 40782dc8 had saturated orange outer rings and a pale salmon inner ring
  over a red fill.
- w_f2a f880: the Rapture outer ring is broken into arcs on the left (gaps near the sword cluster).
- Prayer: x2_prayer and w_prayer are near identical; the hammer's way home edge is pale cream in w_prayer and gold in x2_prayer (f460).
- Props/bodies over faces: x_f2a f880 and nb f880 have Gideon (halo, body) in front of the hero; x_storm_all f200 his halo
  sits at the hero's head; f960 frames have the hero mostly off the top edge.
- x_storm_all f540: the count number "12" overlaps the BREAK label and the "Pulling 47%" text sits by the minimap corner.
- x_storm_wipe f1215: hero in the red hit flash, red screen vignette (the wipe), bright orange bolt.
- HUD corner tag "DirectX 12 · 5 FPS" is the game's renderer tag; 5 FPS is the movie writer's pace.

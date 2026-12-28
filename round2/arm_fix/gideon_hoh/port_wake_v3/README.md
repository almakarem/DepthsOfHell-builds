# Gideon HoH port: the hammer's wake tail, v3 re-take (gideon-hoh-port)

Published by gf_pub on 2026-12-28 from armfix_gideon_hoh's work dir `E:/armfix_work/gideon_hoh` (strips made 2026-12-26 10:24).

- Branch **gideon-hoh-port**, worktree `E:/armfix_work/gideon_hoh/port`, local HEAD **9ccb1fae** ("the hammer's trail eases out
  from its tail and keeps 0.3 m off him on screen"). **Not pushed** (no gideon-hoh-port on origin).
- **v3 is uncommitted**: the re-take ran on the working tree, `scripts/combat/gideon_hoh_fx.gd` blob **47884b83**
  (HEAD's is 5f7e3ac2), plus uncommitted tests/run_tests.gd and the gideon_hoh_loco README. v3 = 0.18 s ramp, 0.3 m off
  his outline (bone capsules, cape, props), return-leg fix.
- Renderer: **D3D12 Forward+** (`--rendering-method forward_plus --rendering-driver d3d12`), 1080x1080, 60 fps, the pk_throw
  rig scene (`tools/character_fit/amsa_pkg_hoh/pk_throw.tscn`), throw only. TAKE_OK, 169 frames (pkg/takes/summary.txt).

## Files (the worker's own `_v2` strips, renamed)
- `hammer_release_f55-66_strip.png`: release f58, then 8 frames in flight. Rows: BEFORE (shipped), arm-fix v8b 412e04bc,
  port take 1 (09:00, 0.075 s ease), **port re-take (v3)**, each at the game camera and close-up.
- `hammer_return_f121-131_strip.png`: the hammer's last frames home into his fist, same rows.

No mp4 of the v3 take exists (the before/after mp4s in pkg/out_port are from take 1, 09:06), so none is published.

## Tests (worker's 09:44 hold on the v3 code, not re-run)
- port_new_b1 (thrown_props, jav, vfx_gideon): the new "HoH release (wake tail)" check passes; **2 FAIL**: "HoH release
  (Fable pass) ... (inf m; 0 frames)" and "the hammer comes home into his fist ... (never arrived)".
- bench_tail_b1: did not run (parse error in scr/port/bench_tail.gd:23).
- Baselines in the same hold (nbclean, base_*) failed as well, so these were not clean comparisons.

## Seen at full size (notes)
- Release, v3 rows: the trail is drawn only as a small orange stub at the cell's lower right from f60 on; the crop is tight
  on him, so most of the flight is outside the frame. No trail over his body.
- Return, every port row and v8b: no trail is visible coming home; the hammer crosses in front of his chest and arm f123-f126
  before it reaches his fist (prop over the body).
- BEFORE rows: the old wide pale-yellow trail runs over his legs.

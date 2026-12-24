# HoH's kneel in the game, round 2: the after-rise flash (fixed) and the enter's cape (NOT fixed) (gf_wipes)

## Game commits on `gideon-fight-wipes`

- `db63d66c`: no summon flash on an arm caught back in his hand. Needed, but on its own it did not fix the take.
- `6d788ab2`: an arm caught back in his hand is held on game time, not the wall clock. **This fixes the after-rise.**
- `3b192698`: the enter's cape re-solved (k9), glb only. **Its message says the cape no longer flips up. That is wrong: in the game the flip is still there (below).**

**Tests (hold q13t, on all three):** 494 ok, 0 FAIL, 0 script errors, ALL TESTS PASSED (gideon_hoh_wipes, gideon_hoh_thrown_props, gideon_transition, spring_jumps, guardian_clip_import, clip_events, own_clips_only).

## After the rise: fixed

- **Before (k8 take, f465-482):** both his arms vanished from his hands for about 10 frames (f465-477). A thick gold strand lay where the hammer had been.
- **After (k9e take):** hammer and shield stay in his hands from the moment they land to the take's end.
  - The arms' own arrival flash stays: thin arcs at his fist and a small crescent on the shield, about f458-467.
  - The thin gold arcs along the hammer head after that are the held hammer's normal crackle in phase 2. The same arcs are on it at f56-64, before the kneel.
- **The cause:**
  - A caught arm is held at full size for up to 2 s, because his rise clip still keys his hand slots away. That 2 s ran on the wall clock.
  - Takes record at 4% of real time (about 0.33 s a frame), so the hold ran out some 6 frames after his arms landed. Both shrank into the empty slots, with a dismiss flash along each.
  - The headless tests run at about real time, so they never saw it. A long frame in real play could do the same.
- **The fix (`6d788ab2`):** the hold's end is counted in physics frames. This covers the kneel's caught arms and the thrown hammer's catch.
  - New test: an arm caught back is still held after 2.1 s of wall clock with no game frame passing.
  - The old wall-clock code fails this test.

## The enter's cape: NOT fixed

- **Seen in both takes (close, f164-180):** the cape swings up behind him as a flat sheet as he drops, then settles on his calves (f184 on).
  - k8 and k9d look almost the same: `kneel_enter_close.png` and the close clip.
  - The frame difference is on the cape only. k9d's sheet sits a little closer to him at f162 and is shaped a little differently at f170, but it still stands out flat behind him.
- **Why k9 did not help:**
  - k9 lowered the upper link (at most 30 deg back, k8 49 deg).
  - The lower links went further back to clear his calves and heels as his legs fold under the cape, and 2 cm off the stone: link 2 at 66-69 deg and link 3 at 88-92 deg at clip f24-30 (take f164-170).
  - So links 2 and 3 still make the same flat panel behind him. The sheet is the lower two-thirds of the cape, not the upper link.
- **A real fix** needs the lower cape to ride on his calf and drop past his heel, not stay clear of his legs as a rigid chain. That is a different solve.
- **The k9 numbers, all within its rules:**
  - lowest point 2.01 cm;
  - top at most 1.07 m (his shoulders at least 1.27 m);
  - joins the hold with no step;
  - no cape vert inside his real skinned mesh;
  - only the enter's 6 cape link channels differ from 91e928b1.
- **A trap in comparing takes:** from run to run, the take puts Gideon either left or right of the hero, with the same script and seed.
  - The k9_c take (q12) came out in the other layout from the k8 close take, so it showed a different side of the cape and looked better than it is.
  - k9e_c (this round) is in the same layout as the k8 close take (k_new_c2). That is the fair comparison.

## The takes

- **Setting:** field arena, phase 2, floor 12, seed 52, the wipes take script `wait=1.5; kneel=6; quit=0.2`.
- **Before:** k8 (d52d209c / 91e928b1), the takes published at 94f171c (k_new_g, k_new_c2).
- **After (k9e):** `6d788ab2`, with all three commits (k9e_g, k9e_c).
- **Game camera** (`*_g`): the game's take zoom (8), focus weight 0.3.
  - The before take has Gideon left of the hero and the after take has him right, so each side has its own crop.
- **Close** (`*_c`): zoom 4, focus weight 0.85. Both takes are in the same layout, with the same crop.

## Files

- `kneel_close_ba.mp4` (in the next publish; the encode waits for the CPU slot): close, before | after, f90 to the end (the enter, the hold, the rise).
- `kneel_game_ba.mp4` (in the next publish): game camera, before | after, f90 to the end.
- `kneel_enter_close.png`: the enter, close, f150-198. Rows alternate before (k8) and after (k9e).
- `kneel_enter_game.png`: the enter, game camera, f150-192.
- `after_rise.png`: after the rise, game camera, f458-484.
- `after_rise_fists.png`: after the rise, his hammer fist, every frame f462-485.

# Circle 4: boss portals keep clear of loot (c4_portal_safe, 2026-12-23)

Branch `c4-portal-safe` (from circle-four), head 11de1d66, not merged.

What changed:
- 4-6, Olivier: the way down opens on open floor 10 m and more from where he fell, off his desk and clear of his
  drops (b121e5de, a48aca9e). Before, it could open on his loot, and walking to a drop stepped you into it.
- Every boss portal: loot lying in its pull when it opens, or landing there later, is moved out past the pull and
  1.5 m (3abc0aa3). Only the drops next to the portal are looked at: a ring round it (physics layer 10, pickups
  only) sees them, so no per-frame scan of the floor (16a5ef7a).
- Co-op: only the host moves loot; guests are told where it went ("loot_move"), so everyone sees it in the same
  spot (16a5ef7a). The new co-op test group is `coop_portal`.
- Fixes: 15fe4abc (a parse error, two locals named `cyl`), 0b7c274c (co-op tests: each game copy can wait for a
  memory gate before it starts, `C4_SPAWN_WAIT`), 11de1d66 (the portal test closes a journal page the player's way).

Files:
- counting_way_on_still.png: game camera on 4-6 after Olivier falls. The way on (the orange beam) stands on open
  floor; his drops lie round the cursed altar, well apart from it. Measured: way on at (1.0, -1.0), he fell at
  (0.0, -11.7), 10.7 m off; nearest drop 9.4 m, altar 10.2 m.
- test_runs.txt: every run, its counts and each FAIL line. Run logs: p2_*, p3_olivier_run1/2, p4_*, p5_*, p6_*,
  p7_still, p8_*. memguard_lines.txt: this worker's c4guard start/end lines (none was killed).

Results:
- All portal checks pass solo (p8: 28/0) and in co-op (p6: 12/0, Bob sees each moved drop where the host put it,
  to the 0.0001 m). fourth_circle groups 270/0, boss_altars 20/0, luvart_flow 18/0. No SCRIPT ERROR or Parse
  Error after 11de1d66.
- olivier: run 1 failed the Sweep coin check, run 2 passed it (solid 1.0, tail_mix 1.0, 5 coins) but failed
  "his account goes with him" and the second Worth plate check (3 plates). None of these is touched by this branch
  (the coins are plain effect nodes, not pickups); the same fails show in inf_olivier's runs. Passed to inf_olivier.

Found, not fixed here: in co-op, reading two journal pages within 0.6 s on one PC frees the first page's layer
before its close is wired (screens.gd:814-816), so a SCRIPT ERROR shows and that page's close never runs. Solo
can't hit it (the game pauses).

## Round 4: floor labels never sit on each other (c3ca7839, efd6d838)

The 4-6 still showed loot names drawn over each other. The drops weren't squeezed: Olivier's ring code is
the same as on circle-four, and its closest pair depends only on how many drops there are (6: 1.77 m,
7: 1.54 m, 8: 1.37 m, 9: 1.23 m; the olivier_floor runs measured exactly these on both lines). At the game's
zoom a metre is about 30 px while a name is 100-200 px wide, so two drops about a metre apart in depth
land on the same screen row.

The fix is in the shared label code (WorldLabels):
- Item names, the cursed altar's name and their F prompts are floor labels.
- Where two would overlap on the screen, the later one moves up or down by the least that clears it.
  Names are placed first, lowest on the screen first; prompts go last, so a prompt appearing never moves a name.
- A label moved more than 12 px gets a thin line down to its own item.
- Labels are laid out again only when a floor label comes, goes, shows, hides, resizes, comes onto or leaves the
  screen, or its item moves, or when the zoom or view changes. The follow camera is orthographic and only slides
  the picture, so walking around lays nothing out again.
- Each PC, co-op guests included, lays out its own labels.

Round 4 files (round4/):
- way_on_1080_seed3_before.png / _after.png: the same drops (--loot-seed=3) at 1920x1080. Before: labels where each
  would stand alone (--no-stack=1), 8 on screen, 6 pairs overlap. After: 0 overlap, the furthest moved 45 px,
  4 lines to their items. labels_close_seed3_*.png are the label areas at full size.
- way_on_1080_random_roll.png: a take with other drops (no overlaps to fix there).
- p9_labels_run1/2 (fourth_circle_labels + perf_ui): 40/0, then 43/0 with the Behemoth walk-on check added.
- p10_portal_run1: 27/1. The fail was a death-drop potion of the cursed Olivier, beaten on the way on, moved out
  to 3.6 m by the keep-clear (as designed). The test had wanted 4 m for everything; it now wants 4 m for his ring
  and 3.3 m for everything else. p10_portal_run2: 28/0.

Note: floor items and labels never take the mouse in this game (items are taken by walking onto them, or F for
the nearest), so the "picks its own item" check walks onto the item whose label moved the most, and checks that
very item is taken and its label goes with it.

## Round 4, v2: a faint dark plate under every floor label (f6d6c7ae)

The red "Cursed Wand" was hard to read over Olivier's red robe, even with its 3 px black outline. Every floor
label (item names, their F prompts, the cursed altar's) now sits on one shared plate: near-black at 60%,
3 px corners, 5 px on each side. Rarity colours are unchanged.
- way_on_1080_s3_after_v2.png: seed 3 at 1920x1080 with the plate, taken through the hidden desktop (hiddesk).
  8 labels, 0 overlap, the furthest moved 52 px, 4 lines. The before is way_on_1080_s3_before.png.
- p15 (fourth_circle_labels + perf_ui): 47/0. Walking onto an item takes it within the helper's 3 physics
  frames (56 ms with them; 4-6 Two-Handed Sword, Behemoth Chest Plate). The test now fails if a take comes later
  than 0.5 s plus any of the item's drop delay still left. p14 run 1 (46/2) checked the label a frame too soon:
  a label goes one frame after its item.
- Hiddesk gives the same frames as a visible window (seed 3, --no-stack=1, round4/diff_*.png):
  - windowed vs hiddesk: mean 2.69/255. Hiddesk vs hiddesk: mean 1.41. Most of both is the floor's blood
    splats and cracks, which land somewhere new every run, plus flicker.
  - On the pixels that stay put between runs: windowed vs hiddesk mean 0.49, max 14; hiddesk vs hiddesk mean
    0.16, max 8. No shift between the takes.

## Round 4, v3: leader lines under every plate, and the frame-time proof (d594f2a4)

- Leader lines no longer cross any label's text. Each moved label's line is cut where it runs behind a floor
  label's plate and carries on past it; that includes its own plate, for a label moved down onto its own item.
  The dot at the item's end shows only when no label covers it. When the item itself lies under another label,
  as Air Push Gem's does under Speed Booster Gem in the seed-3 scene, its line is hidden entirely.
- way_on_1080_s3_after_v3.png: seed 3 at 1920x1080 through hiddesk, taken with d594f2a4. 8 labels, 0 overlap,
  4 lines, none over text. round4/way_on_1080_s3_after_v3_p20.png is the same scene from the FPS batch,
  before the size-dust fix; the labels sit in the same places.
- fps_table.md: the frame-time proof. Frame time is identical with and without stacking and plates
  (30.4 ms mean, about 31.2 p99). Stacking costs 0.02-0.09 ms a frame and plates nothing measurable.
- It also found the labels laid out again on 2 frames in 3. The cause was float dust in label sizes; sizes are
  now compared to the half pixel. The scene has 13 lay-outs in 10 s, all from the zoom easing home, and none
  while the camera drifts.
- Tests (fourth_circle_labels + perf_ui): p25 53/0. New checks:
  - no stretch of a line over any label (unit case, 4-6, Behemoth);
  - the cut maths;
  - 0.00003 px of size dust lays nothing out, while a 4 px change does;
  - on 4-6, standing still, no lay-out comes from a size change.
- Earlier runs:
  - p19 run 1 (50/1) caught a line over its own label.
  - p23 (51/1) had a cap on all lay-outs; that was the wrong check, because the altar was still rising.
- Walk-ons take their item in 2 physics ticks.

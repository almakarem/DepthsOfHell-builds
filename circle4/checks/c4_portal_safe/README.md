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

# Circle 4: co-op guests see the host's story tally (c4_guest_tally, 2026-12-23)

Branch `c4-guest-tally` (from circle-four 282008ff), not merged.

The story tally (Humanity / Blood: Beggar Souls killed or left be, Olivier's No Mercy beggars) has no HUD by design;
on screen it is only the dev console's `tally` line. So this pack is test output, not stills: the test compares the
guest's (Bob's) `tally` line, counts and reasons with the host's after each tally event.

- fourth_circle_coop_run2.txt: the fourth_circle_coop group alone, all checks pass (27 ok, 0 fail, 0 SCRIPT ERROR).
  New checks: host tally from its own save; a host change reaches Bob; a guest just in gets the tally so far;
  Bob's own PC can't add to it; Bob kills a Beggar Soul (Blood +1 on both screens, counted once); one left be
  (Humanity +1 on both); a guest's own tally comes back after the game.
- fourth_circle_coop_run1.txt: the first run stopped at the old "Bob's hero stands on the host's floor" check (known
  co-op flake on circle-four, before any tally check); run 2 alone passed. The check now prints the peers/seats if it
  fails again.

## Reruns on the branch head (ea6523b6)

The fourth_circle_coop group was run alone twice more on ea6523b6, the head with the peers/seats print. Both passed,
with no "Bob's hero stands on the host's floor" failure:

| run | when | result | log |
|---|---|---|---|
| g1 (the earlier rerun) | 2026-12-23 11:38 | 27 ok, 0 FAIL, 0 SCRIPT ERROR / Parse Error, peak commit 89.2% | fourth_circle_coop_run3_g1_20261223.txt |
| h1 | 2026-12-25 05:10 | 27 ok, 0 FAIL, 0 SCRIPT ERROR / Parse Error, 99 s, peak commit 78.8% | fourth_circle_coop_run4_h1_20261225.txt |

h1 ran under the exclusive lock (the fixed co-op port) through c4guard, with the host at BelowNormal.

Both logs also hold 2 "ERROR: Couldn't open directory" lines. They come from Bob's copy's first start, when its
empty xdg folder has no saves yet. They are not from this branch: b4baa301's guard on the release line fixes them, and
this branch (from circle-four) doesn't have it.

## The whole change, and a trial merge onto next-build (2026-12-25)

`c4_guest_tally_282008ff..ea6523b6.diff` holds the branch's whole change from circle-four 282008ff to the head
ea6523b6. That is 2 commits (e1c20244 and ea6523b6) across 5 files:
- scripts/main.gd;
- scripts/meta/story_tally.gd;
- scripts/net/coop_world.gd;
- scripts/net/net_probe.gd;
- tests/fourth_circle_tests.gd.

**Trial merge** of ea6523b6 onto origin/next-build at 80dbfd11db2c8852adbad9994a64dfb060c3a08d, read-only (no branch or
worktree touched): `git merge-tree --write-tree --name-only origin/next-build ea6523b6`.
- rc 0, no conflicted paths.
- The merged tree is 2869b8a5f4dd243ab007e1fac146ad74998ccaa9.
- Not run: this only says the merge applies cleanly.


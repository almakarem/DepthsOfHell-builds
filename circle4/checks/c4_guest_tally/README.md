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

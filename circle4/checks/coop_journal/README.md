# Co-op: journal pages wait their turn (coop_journal, 2026-12-24)

Branch `coop-journal` (from release-dec22 0e771c88), at 5b41bdfa, pushed and not merged. It merges only when AMSA taps.
`coop_journal_0e771c88..5b41bdfa.diff` holds the whole change: scripts/ui/screens.gd, scripts/net/net_probe.gd (test report
fields only) and tests/run_tests.gd.

## What was wrong

`show_journal` waited 0.6 s and then hooked the page's screen up for the close press without checking it. In co-op a
second page could land in that 0.6 s, or the screen could change. Two pages picked up together, or a page and Journal I,
are enough. The first page's screen was then freed under it. That gave a SCRIPT ERROR, and the first page's close never ran.
For Journal I, that close is what opens the portal to the Second Circle, so on that PC the portal stayed shut.

## What a player sees now

- Co-op: when pages come together, the first one opens and the next waits its turn. Closing the first opens the next.
  Each page is copied into the Codex in order. Journal I's close runs to its end (the hero's lines, then the portal)
  before the waiting page opens. This works the same on the host's PC and the guest's. Nothing pauses.
- A page whose screen is taken by another screen after it opens (the party goes down while it is up) counts as read.
  Its close runs then, and the next page opens without waiting for a press.
- Solo: nothing changes. A page pauses the game and closes as it always did.

## The j6 coop_bosses FAIL ("the portal to the Second Circle opens for both")

j6 failed once, on 377080bb: `logs/j6_coop_bosses_46-1_race_on_377080bb.log`. The bug is in the test and was there
before the fix:

- **Cause.** Bob's page opens a moment after the host's, because his pick-up goes through the host. The test turned
  Bob's page as soon as the host's could be turned. A page can't be turned in its first 0.6 s, so when the test's turn
  landed in Bob's first 0.6 s it was dropped. His page stayed up, its close never ran, and his portal never opened.
- **Evidence it predates the fix.** The same FAIL happened on 2026-12-21 in usury_b's full run on tripo-rigs-usury
  248f22f7, which has no queue: `logs/2026-12-21_usury_b_coop_bosses_section.log`. Its journal path matches 0e771c88's.
  show_journal is identical, screens.gd differs only in banner(), and the journal-found handler differs only by a page
  sound. The coop_bosses test itself is unchanged since 11-17. I did not rerun 0e771c88 itself.
- **Why real players weren't stuck.** A real guest's page stays up until he presses. A press in the first 0.6 s is
  ignored, the page stays up, and his next press closes it, which opens his portal. Only the test's single, early turn
  could be lost.
- **Fix (test only).** The test now waits until Bob's PC reports his page open and turnable, then turns it
  ("and on Bob's PC"). It passed in j11 and j12.

## Runs (Godot 4.7.2, headless, through c4guard; 0 SCRIPT ERROR / Parse Error in every log)

| Run | Commit | Result | Logs |
|---|---|---|---|
| j9 journal_queue (solo) | 5b41bdfa | 25 ok / 0 fail | logs/j9_journal_queue_25-0.log |
| j10 coop_journal | 5b41bdfa | 31 / 0 | logs/j10_coop_journal_31-0_host.log, logs/j10_coop_journal_bob.log |
| j11 coop_bosses | 5b41bdfa | 48 / 0 | logs/j11_coop_bosses_48-0_host.log, logs/j11_coop_bosses_bob.log |
| j12 coop_bosses | 5b41bdfa | 48 / 0 | logs/j12_coop_bosses_48-0_host.log, logs/j12_coop_bosses_bob.log |
| j8 coop_play (3 PCs) | 5b41bdfa | 84 / 0 | logs/j8_coop_play_84-0_host.log, logs/j8_coop_play_bob_1.log, logs/j8_coop_play_bob_2.log, logs/j8_coop_play_cid.log |
| j4 sanity_a | 377080bb | 162 / 0 | logs/j4_sanity_a_162-0.log |
| j5 sanity_b | 377080bb | 100 / 0 | logs/j5_sanity_b_100-0.log |

Notes on the logs:

- **Guest logs.** Bob's and Cid's own godot.log files hold only the engine banner, because the copies print nothing
  else. Error lines are flushed to the file as they are written, so a SCRIPT ERROR would show there. Each co-op test
  also checks its own count on both PCs, e.g. "no script errors on either PC (host 0, Bob 0)" in j10.
- **Sanity commit.** sanity_a and sanity_b ran on 377080bb, before 5b41bdfa. 5b41bdfa changes show_journal only for a
  page that comes while another is up, which is co-op only; journal_queue covers it.
- **Engine error in coop_bosses.** The host's coop_bosses logs repeat an engine `ERROR: Invalid polygon data,
  triangulation failed` from ui_draw.gd ring() via bar_back (876 times in j11 and in j12). It is not a script error and
  it predates this change: j6 has it 867 times, and the 12-21 full run has it too. It is left for a separate look.

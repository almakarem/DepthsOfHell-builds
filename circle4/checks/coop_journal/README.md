# Co-op: journal pages wait their turn (coop_journal, 2026-12-24, updated for 28447470)

Branch `coop-journal` (from release-dec22 0e771c88), now at 28447470, pushed and not merged into release-dec22: the
next-build thread takes it into next-build itself (its 299e597d has the same code; next-build 761bbff7 is the build).
`coop_journal_0e771c88..28447470.diff` holds the whole change at the branch head:
- scripts/ui/screens.gd and scripts/main.gd;
- scripts/net/net.gd, remote_hero.gd and coop_world.gd (the ENet fix, co-op only);
- scripts/net/net_probe.gd (test probes and report fields only);
- tests/run_tests.gd.

The older diffs (..5b41bdfa, ..4687e52c, ..e9b1b521) are kept as they were. The fixes since 5b41bdfa are under "Later fixes",
"The final check's four points" and "The host's route labels" below.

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

## Later fixes (395ff573, 6ee716f3; tests 564e5bde, d514031b, 4687e52c, 0bcc6df5)

**The wait can't latch (395ff573).** While a page is up or closing, the pages behind it wait (`_journal_up`). That latch
is now released whatever happens:

- **Dropped with the floor.** `reset_journal` drops the page that is up or closing and every page behind it on a new
  floor, on entering the Hall, on the hero's death, when the co-op session ends, and when the screens go. The next
  page then opens at once.
- **Safety timeout.** A page's close that has run `JOURNAL_CLOSE_MAX` = 5 s with nothing of it on screen is cut off,
  with one warning, and the next page opens. Its own end, if it comes later, changes nothing.
  - The clock only runs while neither its screen nor its story lines are up, because the reader or co-op's page timer
    ends those.
  - The 5 s is measured, not guessed. A torn page's close takes 1.3 ms. Journal I's takes 0.3 ms once its lines
    end. journal_queue prints both.

**A late close touches nothing (395ff573).**

- The close captures its page's screen by instance id and checks it before use. This fixes j9's three
  `ERROR: Lambda capture at index 1 was freed`.
- journal_queue and coop_journal now fail on any engine `ERROR:` line in the log, not only on SCRIPT ERROR. No line
  is on the allowed list.

**What reading a page does survives a drop (6ee716f3).** A page's close is now split in two:

- **How it ends** (`on_close`): the lines after it, and the game running again.
- **What reading it does** (`effects`):
  - Journal I: the read flag, the portal (only on the floor it was read on) and the objective.
  - A torn page: "copied into the Codex".

The effects run exactly once per page:

- after a full close;
- at the cut-off, for a close that hangs, and not again when it ends late;
- on a drop for the hero's death or the session's end, for the page that is up and then for each one waiting, in turn
  (the lines are skipped);
- never on a drop for a new floor or the Hall, because that floor is gone.

Without this, 395ff573 alone had a hole. A hero dying, or the session ending, with Journal I up or queued would have
lost its portal and left the floor stuck. That hole existed only on this branch between those two commits;
release-dec22 never drops pages.

**Solo death on Behemoth's floor (564e5bde).** This is the same before and after the fix.

- A solo death always wakes you in the Hall. Going back down rebuilds Behemoth's floor: `_setup_boss_floor` spawns
  him again whatever `bosses_beaten` says, and his fall drops Journal I again.
- The read flag is kept for the session. The portal belongs to the floor you died on.
- journal_queue walks this three ways, with Behemoth falling for real each time:
  1. Journal I is read as anyone reads it, then the hero dies.
  2. The hero dies with Journal I waiting behind a torn page.
  3. The hero dies with Journal I up.
- Each time he rises in the Hall and goes back down by the circle. The rebuilt floor must be the same all three
  times; the log prints it.

**Co-op deaths and drops (coop_journal).** Each case below starts with Journal I up on the host and a torn page
waiting behind it.

- **The host's hero dies.** He becomes a spirit on the party's floor. The portal opens and the page is copied, once
  each. The portal is still open once he is back on his feet.
- **A guest's game closes** (0bcc6df5; Bob's copy is killed). On the host this is a teammate leaving, not the session
  ending, so nothing is dropped. Once the link drops and his seat goes, both pages are still there and close as usual:
  the lines, the portal, the copy, effects once each.
- **The session ends under the host** (`Net.leave`). This is the same `Net.ended` a guest's own PC gets when its link
  drops. The effects run once each (still once 2 s later), and then Main goes back to the title.

## The final check's four points (3f51148e, 3a22b55b; tests 226220a8, 99238f9e, 60b351c7, e9b1b521)

1. **A teammate's death.** Main hears only its own hero's death: `_on_player_died` is connected to this PC's
   `player.died` alone (main.gd:283). A teammate's hero here is a puppet, and a puppet's `_die()` hands off to its owner
   and returns before `died` (player.gd:2509). So no reset happens on the host when Bob dies. Test (coop_journal): Bob
   dies with Journal I up and a page behind it on both PCs. On the host both stay up and close as usual, effects once
   each.
2. **A guest's Journal I.** A guest's own play of the hero's lines doesn't wait on the host: DialogBox.play's client
   branch finishes at once (dialog_box.gd:209), and the host's lines show through play_remote. So a guest's close ends
   within a frame and the cut-off can't come into it. No code change was needed. Test: Bob closes Journal I, then the
   host keeps its page up JOURNAL_CLOSE_MAX + 1 s. Bob's portal opens at his own close, once; nothing is cut off on
   either PC (no warning in either log). This is the same timing as release-dec22.
3. **Pause (3f51148e).** A page that paused the game (solo: Main pauses as it opens) and is dropped never runs its
   close, which would have unpaused. So `reset_journal` unpauses itself, except on teardown, where the pause belongs to
   whoever tears down. This uses the same rule `_journal_done` uses to re-pause a waiting page: paused when it came.
   - Mouse: no page sets `Input.mouse_mode` (only Pad does, by device). The page's only hold on the mouse is its
     screen, which the drop closes.
   - journal_queue drops a paused page with and without its effects. The game runs again, its close never ran, the
     screen is freed and the mouse mode is unchanged. Solo can't reach this today; it's a guard.
4. **Net.ended and a guest's own death (tests).**
   - **Bob's hero dies** with both pages up on his PC. His PC runs their effects once each with no lines: his portal
     opens and the page is copied.
   - **Bob's link drops.** The probe calls `Net._on_server_disconnected()`, which is what a lost link runs. On his PC
     Net.ended runs both pages' effects once each before the reload to the title. On the host his seat goes, nothing is
     dropped, and both close as usual.
   - **Bob's game is killed** (`--journal-drop=kill`, j18's case). On the host the same is checked: nothing is dropped
     and both close as usual.
   - `Screens.journal_effects_run` is static so the count survives the reload. NetProbe reports it as `journal_fx`,
     together with `codex_copies`.

**ENet's `!peers.has(p_id)` (3a22b55b).** When a guest's link goes, ENet forgets the peer and the seat is cleared.
CoopWorld then frees the RemoteHero, but its `_process` still ran for the rest of that frame. There `_lead` asked
`Net.one_way` about the gone peer, and `get_peer` threw (twice in j18). The fix:
- `Net.linked(peer)`: this PC, a client still connected, or the host. `one_way`, `_route_of` and `kick` ask it before
  `get_peer` or `rpc_id`. `send` and `_state_down` already went only to connected peers.
- CoopWorld calls `RemoteHero.unlink()` as the seat goes, so nothing of it runs in that last frame.
- `JOURNAL_LOG_ALLOWED` is empty again.

**Test fixes on the way.**
- j19: a Parse Error (`ran` declared twice).
- j21: the pause case's lambda held the freed screen.
- j22: `codex_copies` was missing from a report taken on the title.
- j23: the floor's mobs killed the host during the 23 s wait for a killed guest's seat. His own death then dropped his
  pages, which is correct, so he now has iframes after his revive.
- j24: coop_play's host logged 2 `Lambda capture at index 0 was freed` lines, as j8 did on 5b41bdfa. Both came from
  the test's own `_until` lambdas holding the reached-for pickup and the vote card as they were freed (backtrace
  `_until`, run_tests.gd). e9b1b521 waits on them by instance id. coop_play has no ERROR-line check of its own;
  these counts are taken from its logs.

## The host's route labels (05b688d2; test b0301390, 28447470)

- **The fault (from 3a22b55b).** `Net._route_of` runs only from `_on_auth`, SceneMultiplayer's auth callback, before
  the host's `complete_auth`: the peer isn't admitted yet, so it isn't in `get_peers()`, and the `linked()` check
  3a22b55b put there labelled every guest "lan", relayed and punched-through ones too. Only the host's lobby read it
  (the "relayed" tag) and the roster. net_relay's real-relay asserts need a noray checkout, so no run here caught it.
- **The fix (05b688d2).** `_route_of` reads ENet's peer again without `linked()`: the callback only runs for a peer
  SceneMultiplayer still lists as authenticating, and one ENet drops leaves that list at once. `one_way`, `kick` and
  `RemoteHero._lead` keep `linked()`.
- **The test (b0301390; 28447470 renames its flag).** net_relay now starts with `_net_route_labels`, which needs no
  relay server: two LAN guests, and as each hello arrives the test marks its ENet address as a relay port (Rue) or a
  punched-through PC (Pip). The host must seat them "relay" and "direct", the lobby shows "relayed", and the host's log
  gains no ERROR line. b0301390 didn't parse (its test relay's `open` flag clashed with `RelayClient.open()`);
  28447470 names it `forced_open`.
- **Runs.** The PC reruns (j29 net_relay, j30 coop_journal, j28 coop_play) were dropped before they started: the
  next-build thread runs the whole rerun list in the cloud on its 299e597d, the same code, where it parsed and passed.

## Runs (Godot 4.7.2, headless, through c4guard; 0 SCRIPT ERROR / Parse Error in every log unless the row says so)

| Run | Commit | Result | Logs |
|---|---|---|---|
| j25 journal_queue (solo) | 60b351c7 | 75 / 0, 0 ERROR lines | logs/j25_journal_queue_75-0.log |
| j26 coop_journal | 60b351c7 | 65 / 0, 0 ERROR lines on both PCs; Bob's link drops, his seat goes 0.6 s later | logs/j26_coop_journal_65-0_host.log, logs/j26_coop_journal_bob.log, logs/j26_c_bob_last_report.json |
| j27 coop_journal --journal-drop=kill | 60b351c7 | 62 / 0, 0 ERROR lines on both PCs; Bob's game killed, his seat goes 18.2 s later | logs/j27_coop_journal_kill_62-0_host.log, logs/j27_coop_journal_kill_bob.log |
| j28 coop_play, j29 net_relay, j30 coop_journal | 28447470 | dropped here: run in the cloud by the next-build thread (see "The host's route labels") | - |
| j24 coop_play (3 PCs) | 60b351c7 | 84 / 0; Bob 0 and Cid 0 ERROR lines, the host 2: the coop_play test's own lambdas (see the notes) | logs/j24_coop_play_84-0_host.log, logs/j24_coop_play_bob.log, logs/j24_coop_play_cid.log |
| *Failed on the way, each fixed (see "Test fixes on the way"):* | | | |
| j23 coop_journal --journal-drop=kill | 3a22b55b | 53 / 1, 1 SCRIPT ERROR (the host killed by mobs while waiting) | logs/j23_coop_journal_kill_53-1_host.log |
| j22 coop_journal | 3a22b55b | 64 / 1, 0 ERROR lines on both PCs (a report field missing on the title) | logs/j22_coop_journal_64-1_host.log, logs/j22_coop_journal_bob.log |
| j21 journal_queue | 3a22b55b | 74 / 1 (2 lambda lines from the new pause case) | logs/j21_journal_queue_74-1.log |
| j19 journal_queue | 3f51148e | Parse Error (`ran` declared twice), no tests ran | - |
| j18 coop_journal | 0bcc6df5 | 43 / 2: 721 SCRIPT ERRORs from a test typo (`titles.page_1_4`), and ENet's `peers.has` line twice (fixed in 3a22b55b) | logs/j18_coop_journal_43-2_host.log, logs/j18_coop_journal_bob.log |
| *Before the final check:* | | | |
| j13 journal_queue (solo) | 4687e52c | 69 ok / 0 fail, 0 ERROR lines | logs/j13_journal_queue_69-0.log |
| j14 coop_journal | 4687e52c | 38 / 0, 0 ERROR lines on both PCs | logs/j14_coop_journal_38-0_host.log, logs/j14_coop_journal_bob.log |
| j15 coop_bosses | 4687e52c | 48 / 0 (876 engine polygon lines, see the notes) | logs/j15_coop_bosses_48-0_host.log, logs/j15_coop_bosses_bob.log |
| j16 sanity_a | 4687e52c | 162 / 0 | logs/j16_sanity_a_162-0.log |
| j17 sanity_b | 0bcc6df5 (see the notes) | 100 / 0 (2 pre-existing lambda lines, see the notes) | logs/j17_sanity_b_100-0.log |
| j18 coop_journal | 0bcc6df5 | pending (queued for the heavy slot; added when it is in) | - |
| *First pack, earlier commits:* | | | |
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
- **Sanity commits.** j16 ran on 4687e52c and j17 on 0bcc6df5. The two differ only in `_test_coop_journal`, which
  neither sanity group runs. The first pack's j4 and j5 ran on 377080bb.
- **The prologue's lambda lines (j17, j5).** Right after story_hollow, sanity_b logs `ERROR: Lambda capture at index 0
  was freed` twice, as j5 did on 377080bb. These come from story_hollow's leftovers firing in the next test, and they
  predate this branch. Other workers' full runs on other branches log the same lines at the same point, three at the
  start of story_endings, which follows story_hollow there:
  - wk_pit g_t2_tests
  - wk_sound fin2 and stt1
  - storyvoices tests
  - wk_oath t4_test

  sanity_b has no rule on ERROR lines; only the two journal tests fail on them.
- **Test-only commits.** 564e5bde, d514031b, 4687e52c, 0bcc6df5, 226220a8, 60b351c7, e9b1b521, b0301390 and 28447470
  change tests/run_tests.gd only (99238f9e: net_probe.gd's report only). The game's scripts changed in 6ee716f3 (j13
  to j18 test that code), 3f51148e (the pause guard), 3a22b55b (the ENet fix) and 05b688d2 (the route labels): j24 to
  j27 test 60b351c7's, before 05b688d2.
- **ERROR lines.** journal_queue and coop_journal fail on any engine `ERROR:` line, and none is on the allowed list
  (3f51148e allowed ENet's `peers.has` line for one commit; 3a22b55b fixed it and emptied the list again).
  The one it would have needed, j3's `Couldn't open directory ... xdg_c_bob/godot`, came from the test's own cleanup;
  395ff573 fixes the test instead.
- **Engine error in coop_bosses.** The host's coop_bosses logs repeat an engine `ERROR: Invalid polygon data,
  triangulation failed` from ui_draw.gd ring() via bar_back: 876 times in j11, j12 and j15. It is not a script error,
  and it predates this change: j6 has it 867 times, and the 12-21 full run has it too. Its cause is Verrier's 4-px
  Edict bars, and it is fixed on its own branch, warmup-props f5e8d512; its pack, circle4/checks/warmup_props/, comes
  later. Apart from j17's two lambda lines above, it is the only ERROR line in the new runs' logs.

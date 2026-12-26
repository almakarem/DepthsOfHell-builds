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


## Review fix: the party's tally is a view apart, never the guest's own (2026-12-25, head 2405e9f3)

The review found that `StoryTally.mirror()` overwrote a guest's live tally with the host's, so the host's tally could
end up in the guest's save. That design is gone. The whole change from circle-four is
`c4_guest_tally_282008ff..2405e9f3.diff`: 8 commits, 10 files. The old ea6523b6 diff is kept for history.

**Design**
- `StoryTally` keeps the PC's own tally (`_humanity`, `_blood`, `_log`) and a separate `coop_view` (the host's, as last
  sent). `_own`, `mirror()`, `unmirror()` and the restore path are removed. Nothing writes the host's tally into a guest's
  own.
- `seen_humanity()` / `seen_blood()` / `seen_events()` give the coop view on a co-op guest (`shows_coop()` =
  `Coop.client()`), otherwise the PC's own.
- Every reader of the tally goes through `seen_*`: `StoryTally.text()`, `Story.lean()` / `band()` / `residents_check` /
  `text()`, the story director's glimpse 2, and Gideon's sickness and `horns_prior`. Writers (`add_*`, `to_dict`, saves)
  only ever touch the own tally.
- CoopWorld: a guest takes a "tally" message only from the host (`from == 1`); from anyone else it is ignored. The host
  forgets a peer's `_tally_told` when it leaves (`Net.teammate_left`). The view is cleared on enter and exit of a co-op
  world.
- `main._begin_coop`: every PC (not only the host) loads its own tally from its own slot.
- A guest's `save_hero` writes back the story_tally it loaded from its slot. `StoryTally.whole_log` makes the log's
  numbers ints again, because Godot's JSON reads every number as a float and would write `2.0` for `2`. So the bytes are
  the same.

**New checks in fourth_circle_coop** (Bob joins with his own tally, H2 B5, from `--net-tally=2,5`)
- Bob's save, in his own copy's folder, holds his own tally before the game.
- A host change reaches Bob's screen while his own tally stays his.
- Bob saves during the game: his story_tally bytes are unchanged.
- The host ignores a "tally" sent by a guest, and Bob ignores a "tally" from peer 7 (not the host).
- The host counts Bob's Beggar kill exactly once (one `beggar_killed` in its log), and so does Bob's screen.
- In three endings (the game over and Bob's game closed, Bob leaves mid-run, Bob's process is really killed):
  - Bob's real save file has a byte-identical `story_tally` section (287 bytes each time).
  - Loaded from his slot, his own tally is exactly what he had (H2 B5, 2 changes).
  - For the leave and kill cases, the host also forgets that it told him (`_tally_told` cleared).
- Unit check: the coop view never touches this PC's own tally.

**Harness fixes found on the way** (all ports of next-build's own fixes, or kept to the test harness)
- 407e0c8b: each probe copy gets its own APPDATA on Windows. Windows ignores XDG_DATA_HOME, so Bob's save had been written
  into the host's user folder. This is the 2bcdd2b7 hunk.
- bb1c114b: the C4_SPAWN_WAIT memory gate before each copy starts (from 0b7c274c).
- 212fe81c: an ENet link drops after 15 s unanswered, not 3-8 s (the 93845ea1 hunk). In h3, Bob's game froze 7.8 s and
  the old timeout dropped him ("Lost the connection to the host").
- 2405e9f3: the 60 s join wait starts once each copy's game is up (180 s to come up). A failed join prints the copy's
  age, state and report.

**Cause of the earlier 4 late-join FAILs** (c3 and c4 full runs, 2026-12-23 03:12-03:38)
- Bob's copy said hello after the test's 60 s join wait had already ended and the host had started. So the host refused
  him: "That game has already started." The three checks after it then failed too.
- Bob's copy was that late because the PC was at 100% CPU: a move job, Defender at about 26%, Blender and python jobs.
  coop15 measured probe copies taking 59-167 s just to start their game.
- So the wait was counted from the spawn, and it was spent on the copy's start, not on the join. Now it counts from the
  copy's first report, and the join then takes the same 60 s as before. In h6 the copies were up in 14-20 s and joined
  about 1 s later.

**Runs on this fix**

| run | head | result | log |
|---|---|---|---|
| p1 parse | 922e758d | 1 compile error ("Cannot infer the type of 'rep'"), fixed | (not kept) |
| p2 parse | 922e758d+fix | 0 SCRIPT ERROR, 0 Parse Error, 0 ERROR | parse_p2.txt |
| h3 fourth_circle_coop | bb1c114b | 5 ok, 2 FAIL: link drop at 7.8 s freeze (fixed by 212fe81c) | fourth_circle_coop_h3_20261223_linkdrop.txt |
| h4 fourth_circle_coop | 2405e9f3 | 6 ok, 1 FAIL: LOAD (Bob's game froze 22.9 s, peak commit 91%), 0 script errors | fourth_circle_coop_h4_20261225_load.txt |
| h6 fourth_circle_coop | 2405e9f3 | **51 ok, 0 FAIL, 0 SCRIPT ERROR / Parse Error**, 613 s, peak commit 67.1% | fourth_circle_coop_run5_h6_20261225.txt |

h6 ran after the PC restart, under the exclusive lock through c4guard.

**ERROR lines.** The h6 and h3 logs each have one: `Condition "!peers.has(p_id)"` from `Net.one_way` via
`remote_hero._lead`, in the frame Bob's link goes. It does not come from this branch: next-build already fixed it in
3a22b55b (`Net.linked()`), and the trial merge below brings that fix in.

**Trial merge** of 2405e9f3 onto origin/next-build c6e0c0fce59c1706b5375ac3067da0947f8aa9eb (fetched 2026-12-25 20:30),
read-only: `git merge-tree --write-tree --name-only origin/next-build 2405e9f3`.
- rc 0, no conflicted paths.
- The merged tree is daf0c9e47d78abe4a4c729c5188bedd36625eade.
- Not run: this only says the merge applies cleanly.

Not merged anywhere.

## On next-build: branch c4-guest-tally-nb (2026-12-26, head 92927e67)

**Branch.** c4-guest-tally-nb is current next-build c6e0c0fc with c4-guest-tally 2405e9f3 merged in for real (d3ee13ba, no
conflicts). One commit on top of the merge, 92927e67, adds a residents guard. Diff from next-build:
`c4_guest_tally_nb_next-build_c6e0c0fc..92927e67.diff` (9 files). It was tested in a fresh worktree on E: with a clean import.

**Tally readers in the merged tree** (next-build brings story-systems in: endings, the Hall, keepers, Talitha, journals).
A grep for `StoryTally.humanity/.blood/events()/_log/to_dict()` and for every `Story.lean/band/mood` caller gives these
rulings:

| where | what | ruling |
|---|---|---|
| story_tally.gd `text()` | dev console line | reader, uses `seen_*` |
| story.gd `lean()` / `band()` / `mood()` / `text()` | the bands, the Hall mood, the story console line | reader, uses `seen_*` |
| story.gd `ending_choices()` (Endings.reach/play, from the story console only) | endings | reader, via `band()` |
| story.gd `residents_check()` | residents leave on very high Blood | **writer of Story.state from the tally: now a no-op while `StoryTally.shows_coop()`** (also unreachable in co-op: hall_wings / hub_entered return on `Coop.live()`) |
| story_director.gd glimpse 2 | Talitha's voice on high Humanity | reader, via `Story.lean()`; can't run in co-op (`story_floor` is false when `Coop.live()`) |
| talitha.gd `choose()` | Circle 9 choice, by band | reader, via `Story.band()`; her floor is a story floor, off in co-op |
| death_talk.gd `story_context()` | death lines pick on band | reader, via `Story.band()` |
| hall_wings.gd (Story.mood) | Hall light | reader, via `Story.mood()`; off in co-op |
| gideon.gd sickness / `horns_prior()` | Gideon fight | reader, uses `seen_humanity` / `seen_events` |
| main.gd `_run_data` `StoryTally.to_dict()` | save | own tally (writer/save), correct |
| coop_world.gd `share_tally` `to_dict()` | the host sends the party's | host's own = the party's, correct |
| coop_world.gd guest `save_hero` | guest save | writes back his own tally from his slot (whole numbers), correct |
| net_probe.gd `own_tally` / `--net-tally` | tests | own, by design |
| every `add_humanity/add_blood` (beggars, merchant quests, seals, Talitha, Gideon door, chapel, director, console) | writers | no-op on a co-op guest (`Coop.client()`); they write the PC's own tally |

Codex, journal pages, keepers and wk_story_gate don't read the tally; no other reader exists.

**Guest story state.** `Story.residents_check` returns "" while `StoryTally.shows_coop()`, so a guest's own Hall is never
emptied by the party's Blood. The glimpses, Talitha's choice and the endings can't run on a co-op guest: they live on story
floors, which are off in co-op. New fourth_circle_coop checks:
- the party's Blood is very high, on Bob's screen too;
- no resident leaves Bob's Hall (probe "residents", which restores his story state after);
- on the host's own story, the same Blood sends Madeleine away.

**Runs on c4-guest-tally-nb 92927e67** (headless; co-op groups excl, never slot 3)

| run | groups | result | log |
|---|---|---|---|
| i1 import | clean import, fresh tree | rc 0, 1455 s (188 first-scan "Unrecognized UID" / f.is_null lines) | - |
| p1 parse | none (compile only) | 0 SCRIPT ERROR, 0 ERROR | nb_parse_p1_20261225.txt |
| s1 | story_* (not co-op) + wk_story_gate | 400 ok, 9 FAIL, 0 SCRIPT ERROR, 0 ERROR; peak commit 83.1% (see below) | nb_story_s1_20261226.txt |
| h5 | fourth_circle_coop | **54 ok, 0 FAIL, 0 SCRIPT ERROR, 0 ERROR**, 432 s, peak commit 81.9% | nb_fourth_circle_coop_h5_20261226.txt |

The s1 FAILs are all wait/timing checks:
- story_seal_tasks: escort, 2 checks;
- story_memories: the flashback didn't finish in 40 s, and 4 checks follow from it;
- story_talitha: 3 hide/hunt rate checks.

They are being rerun alone (r1). If they fail again, the same groups run on plain next-build c6e0c0fc to tell a
pre-existing failure from this branch.

The one_way ERROR that the circle-four runs showed is gone here: next-build's 3a22b55b fixes it.

**Trial merges onto origin/morning-round** (read-only; nothing pushed there): see trial_merge_morning_round.txt.
- 562a24be: clean (tree c3b57af4).
- 6c98a8e8, the current head at 05:31: clean (tree 4d799f23).

_The later runs are on head b510cfd5 (and its test-only follow-up): see the next sections._

## Pre-existing next-build bug (for the build thread): the host's co-op end save took the guest branch

**Where:** next-build c6e0c0fc, scripts/net/coop_world.gd:374-404 `save_hero()`. It is called by `_on_ended` (:407) on
`Net.ended`.

**What:** `save_hero` picks the save to make with `if Net.is_host():` (c6e0c0fc coop_world.gd:382). Both ways a game ends
reset Net's role *before* `ended` is emitted:
- `Net.leave()` (net.gd:701-708): `_reset()` at :706, then `ended.emit("")` at :708.
- `Net._end()` (net.gd:752-759): `_reset()` at :757, then `ended.emit(message)` at :759.

`_reset` (net.gd:734) sets `role = ""`, so `is_host()` is false in every end save. **So the host's end save always took the
guest branch:** its last slot on disk, with its hero (`SaveGame.capture_player`: gear, bag, level, XP, crystals, sins,
potions) merged on top.

**What the host lost:** everything since its last checkpoint save that `Main._run_data()` (main.gd:747-755) holds beyond the
hero (the checkpoint saves themselves, `_save_checkpoint` -> `save_hero` while the game is live, were right). That is:
- the floor or Hall reached (`floor`, `hub`);
- its story progress (`story`, `story_tally`);
- the stash;
- `deaths`, `boss_deaths`, `time`, `rifts`, `vaults`, `deepest`, `bosses_beaten` and `rematch_wins`.

A host with no save yet got the fresh-hero defaults instead (floor 0, Hall, easy). `kills` was kept (base + co-op).

**Fix (c4-guest-tally-nb b510cfd5):**
- CoopWorld keeps the role it began with: `_hosted = Net.is_host()` in `_ready` (coop_world.gd:61, :105).
- `save_hero` branches on `_hosted` (:434). The host's end save is `Main._run_data()` again, as at every checkpoint.
- This fixes the host's whole end save on next-build, not only the tally.

**Checks (fourth_circle_coop):**
- After Blood +1 in co-op the game ends. The host's slot on disk loads back with that tally, the last change being
  `test_host_save`.
- The host's slot keeps its hero exactly as `capture_player` had it just before the end: gear, bag, level, XP, attributes,
  potions, sins and the 7 crystals gained in the game. Its floor is the one `_run_data` reports, so the old merge path
  hasn't regressed.

## Final review fixes (2026-12-26, head b510cfd5)

The review's points, with file:line on c4-guest-tally-nb.

1. **Host save.** The host's tally reaches its slot through `Main._run_data()` (main.gd:753, `"story_tally":
   StoryTally.to_dict()`). The guest branch of `save_hero` (coop_world.gd:439-440) writes back the guest's own tally from his
   slot. At the game's end this was *not* clear: see the bug above. It's fixed (`_hosted`, coop_world.gd:434) and checked
   (host Blood +1, the game ends, the slot on disk holds and reloads it).
2. **Coop.client() and the guest flag.**
   - `Coop.live()` = `world != null and is_instance_valid(world) and Net.in_game()` (coop.gd:27-28), and `in_game()` =
     `phase == "playing"` (net.gd:192). `Coop.client()` = `live() and not Net.is_host()` (coop.gd:38-39).
   - In solo, `Coop.world` is null, so it's false. After a guest's game ends it's false too: `_reset` clears `phase` and
     `role` before `ended` (net.gd:706/757), and `CoopWorld._exit_tree` sets `Coop.world = null`.
   - **Hardened anyway:**
     - `static var guest` (story_tally.gd:38) is set in `CoopWorld._ready` to `not _hosted` (coop_world.gd:106).
     - It's cleared in `_on_ended` (:465, with `clear_coop_view`, even while the world is still in the tree for the
       reload) and in `_exit_tree` (:117, when this world is `Coop.world` or there is none).
     - While it's set, `add_humanity`/`add_blood` (:42, :49) are no-ops, as on `Coop.client()` before; so are `reset()` (:69)
       and `from_dict()` (:84). `shows_coop()` (:123) returns it.
   - **reset/from_dict callers:**
     - `main._begin_run` (main.gd:620): a new run, reached from the title only (no game live). Guarded anyway.
     - `main._continue_run` (main.gd:728): Continue from the title. Guarded anyway.
     - `main._begin_coop` (main.gd:651): loads the PC's own slot before `CoopWorld.attach` (:661), so the flag isn't set yet.
       This is the intended load.
     - `Story.new_game_plus` (story.gd:135): after Circle 9, on a story floor, which is off in co-op.
     - `story_console.gd` (:43, :203): dev console.
     - main.gd:4935: the `--mood` screenshot flag.
     - A co-op death revives or ends the game (`flow.fell`, main.gd:3448). Hall returns and floor changes go through
       `CoopWorld.floor_changed` (main.gd:864, :1953), which doesn't touch the tally.
     - None of these ran on a guest, and now none can.
   - **Checks:**
     - Unit check: with `guest` set, a late add, a reset and a load write nothing. Cleared, nothing leaks into solo.
     - Bob dies in co-op. A save after it (`Main._run_data`, probe "save") still holds his own tally, byte for byte.
     - The game's end clears `guest` and the party's view.
3. **A guest's world made again mid-game.**
   - CoopWorld is made only by `CoopWorld.attach`, which has two callers: `main._begin_coop` (main.gd:661) and
     coop_infinite.gd:86, each once per game start. A floor change or the Hall doesn't make it again.
   - Still, a guest now sends `"tally?"` in `_ready` (coop_world.gd:108), and the host answers that peer
     (`share_tally(from)`, :360-364).
   - Check: after a floor change with no tally change, Bob still shows the party's tally, in the same world (probe
     `world_id`).

**s1 story FAILs:** r1 reruns them alone on this branch; b1 runs the same groups on plain c6e0c0fc. Results are in the table
below.

**Runs on b510cfd5** (headless; co-op groups excl, never slot 3; the host-hero check is a test-only follow-up, noted per run)

| run | groups | result | log |
|---|---|---|---|
| p2 parse | none (compile only) | 0 SCRIPT ERROR, 0 ERROR, 59 s | nb_parse_p2_20261226.txt |
| h6 | fourth_circle_coop | **LOAD**: 4 ok, 3 FAIL, 0 SCRIPT ERROR, 0 ERROR. Bob's game and the host froze 38.6 s / 39.3 s with no frame drawn, in floor 1-3's mob load, before any co-op code ran (a Blender job was up). Bob never reached "playing", so the test stopped there. Rerun as h7 | nb_fourth_circle_coop_h6_LOAD_20261226.txt |
| h7 | fourth_circle_coop on **07d6d9b7** (b510cfd5 + the host-hero check, test only) | **63 ok, 0 FAIL, 0 SCRIPT ERROR, 0 ERROR**, 409 s, peak commit 48.9%. Every new check passes: StoryTally.guest set on Bob; a floor change keeps the party's tally in the same world; after Bob's death his save holds his own tally byte for byte; the game's end clears guest and the view; the host's slot keeps its hero exactly (level 40, crystals 19 with the 7 gained here, floor 20 of 20, differs: []); the host's slot reloads its tally with the last Blood +1 (H4 B48) | nb_fourth_circle_coop_h7_20261226.txt |
| c2 | coop_play, coop_sync, coop_bosses on 07d6d9b7 | **LOAD (launcher), stopped**. The host froze 171.8 s in the lobby, Bob's join gave up ("Couldn't reach that game"), and everything after cascaded (SCRIPT ERRORs at run_tests.gd:17993 on Bob's empty report). Cause below. Rerun as c4 | nb_coop_play_sync_bosses_c2_LOAD_20261226.txt |

**Why h7 had ~80 s gaps and c2 failed (my launcher, not the game).**
- run_tests.gd:17093-17098 runs the C4_SPAWN_WAIT memory gate with a blocking `OS.execute` on the host's main thread before each copy spawns.
- My launcher (prun7w) pointed it at E:/doh_work/coop_journal/spawn_wait.sh. That script reads coop_journal/stable.txt, which has been stale since 12-24 16:18, so every spawn fell back to a full own `c4_wait_stable` (60 s plus).
- memguard.log shows "spawn gate passed (own 60 s wait)":
  - h7: 06:54:26, 06:56:47, 06:58:39. These are h7's three spawns and its three ~80 s freezes; harmless there, since each came before its joiner connected.
  - c2: 07:10:38 (Bob) and 07:12:01 (Cid). Cid's gate held the host while Bob was connecting, so Bob's connect timed out.
- Fix (launcher only, nothing in the repo): prun7v.sh / spawn_wait_c4.sh read this launcher's own fresh stable.txt, which its stable_track writes during the run. c3 was stopped as soon as it started, before any copy spawned. c4 runs on the fix.
| c4 | coop_play, coop_sync, coop_bosses on 07d6d9b7 (fixed spawn gate: Bob's waited 39 s, Cid's 0 s; both in at 10.4 s) | 153 ok, **2 FAIL**, 1 SCRIPT ERROR (a cascade), 330 s. coop_play and coop_sync pass. coop_bosses: after Behemoth, "he says yes: through the portal to the Summoning Hall" and "both of them" fail, then run_tests.gd:18382 reads `main.hub.gate` on a nil hub. The host trail shows no stall (only stutters, max 2.76 s, after "Beat Behemoth") and no "Going to the Summoning Hall": the portal vote never ended OK on the host. None of our changes is on that path ("tally?" is sent once in a guest's `_ready`; StoryTally.guest is false on the host; residents_check is off in co-op; `_hosted` only decides the end save). Base comparison q1 (the same groups on plain c6e0c0fc) and a rerun c5 are queued | nb_coop_play_sync_bosses_c4_20261226.txt |
| k6 | story_coop, story_coop_pieces on 07d6d9b7 | **22 ok, 0 FAIL, 0 SCRIPT ERROR, 0 ERROR**, 139 s, peak commit 48.0% | nb_story_coop_k6_20261226.txt |

**Known follow-ups (low severity; final review of 07d6d9b7: SHIP)**
1. `CoopWorld._ready` sets `StoryTally.guest = not _hosted` (coop_world.gd:105-106). If Net were already reset during `_begin_coop` (link lost mid-start), a host or solo PC would be marked a guest until the scene reloads. Possible later fix: `Net.in_game() and not Net.is_host()`.
2. `_exit_tree`'s `StoryTally.clear_coop_view()` (coop_world.gd:115) runs unconditionally. That only matters if a co-op world were ever made again mid-game, which doesn't happen today (only `CoopWorld.attach`, main.gd:661 / coop_infinite.gd:86, once per game).

| run | groups | result | log |
|---|---|---|---|
| q1 base | coop_play, coop_sync, coop_bosses on **plain next-build c6e0c0fc** (base tree, fixed spawn gate) | 174 ok, 0 FAIL; the portal to the Hall checks pass. 303 SCRIPT ERROR / 619 ERROR lines, all missing resources from the base tree's copied .godot (null `instantiate` at floor_pieces.gd:37, spike_trap.gd:31, character_model.gd:100/604): a stale import there, not code | base_c6e0c0fc_coop_play_sync_bosses_q1_20261226.txt |
| c5 | coop_play, coop_sync, coop_bosses on 07d6d9b7 | **LOAD, stopped**. Both joined, then each copy's floor 1-3 load froze 21.7 s (the host's 23.8 s, at 11-39 fps), past the 15 s link timeout, and both fell back to the title, so "Bob/Cid is playing" failed and the rest cascaded. It never reached the portal | nb_coop_play_sync_bosses_c5_LOAD_20261226.txt |
| c6 | coop_play, coop_sync, coop_bosses on **07d6d9b7** (fixed spawn gate; Blender-idle wait: 15.5% at 08:45; Circle 5 started no new Blender during our excl) | **174 ok, 0 FAIL, 0 SCRIPT ERROR, 0 ERROR**, 300 s, peak commit 55.5%. "he says yes: through the portal to the Summoning Hall" and "both of them" pass, as on base q1 (174/0). The c4 portal FAIL was a one-off (likely the vote's 20 s clock against stutters, coop_flow.gd:144-147; a test-hardening follow-up) | nb_coop_play_sync_bosses_c6_20261226.txt, nb_c6_procs_20261226.txt |
| r1 | story_seal_tasks, story_memories, story_talitha alone on **07d6d9b7** (slot, GL_NONET) | 102 ok, **2 FAIL**, 0 SCRIPT ERROR, 0 ERROR, 77 s. story_memories and story_talitha pass alone, so s1's 7 FAILs there were load or timing. story_seal_tasks fails on a different task this time: "unwept: done, the door opens (0/1)" and "unwept: the floor remembers it", while escort (s1's 2 FAILs) passes. The failing task moves between runs: a flaky seal-task check, not a fixed fault. b1 (the same groups on plain c6e0c0fc) didn't run this morning | nb_story_rerun_r1_20261226.txt |

_Not run this morning (no new slot job after 06:45Z, for the build thread's export): f7 fourth_circle full, b1 the base story rerun, d1 codex+hub_death._

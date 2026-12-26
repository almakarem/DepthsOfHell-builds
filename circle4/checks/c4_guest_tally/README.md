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

_Still running: k story_coop + story_coop_pieces, r1, the full fourth_circle, coop_play/sync/bosses, codex+hub_death.
This table is updated as each lands._

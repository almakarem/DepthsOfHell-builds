# warmup-fu: the 30 "Lambda capture" errors opening 1-1, on next-build (warmup_props, 2026-12-26)

Branch `warmup-fu` is cut from next-build df93ae41. It is at a293a7f1 (`a293a7f1b51d8d24fd5b8a75c08453805cd42edc`), pushed and not merged.

| commit | what |
|---|---|
| 35a20208 | HUD: the column refits when the bar's bottom moves, not only its edge (was b421bbec) |
| af09ce4b | CharacterModel: clips but no rig plays them instead of freezing (was b28a3af3) |
| a293a7f1 | Boss skills' releases: drawn in the warm-up, no freed hero after it |

The whole change is `warmup_fu_df93ae41..a293a7f1.diff`, in 6 files:
- scripts/combat/boss_gems.gd and scripts/world/warmup.gd;
- scripts/ui/hud.gd and scripts/world/character_model.gd;
- tests/run_tests.gd and tests/boss_gems_tests.gd.

The old line, warmup-followups on 6d704d51, is kept locally as `warmup-followups-on-nb` (b28a3af3). It is not pushed.

## 1. The 30 errors (build 1876)

Each was `ERROR: Lambda capture at index 0 was freed. Passed "null" instead.`, logged on a windowed start into 1-1.

**What showed it.** A windowed `--warmup=1 --skip-intro --floor=0` start on af09ce4b, through hiddesk on D3D12 12_0 Forward+, with a temporary
print in BossGems._later (since removed). Log: `runs/fu_repro.log`.
- `_later` was called 30 times, all while the warm-up drew under the paused loading screen (ms 104971 to 108180). There were 6 calls each from
  `_fork_throw` (t 0.42), `_great_seal` (0.50), `_false_halo` (0.36), `_ascension` (0.42) and `_eclipse` (0.40). That is the five skills cast
  at 3 zones and 2 levels.
- All 30 fired together about 28 s later (ms 136623 to 136769), once the game ran, and each found its stand-in hero already freed.
  Those are the 30 errors. They were the run's only ERROR lines (0 SCRIPT ERRORs, 16 props drawn as models).

**Cause.** `_later` used `create_timer(t, false)`, a pausable timer, with the caster `p` held in a lambda. In the warm-up the tree is paused,
so those timers stood still. Two things followed:
- the releases (the thrown fork and halo, the seal's slam, the eclipse field, the lift) were never drawn there, so their shaders were built
  on first use in play;
- the stand-in was freed with the stage before the timers fired.

## 2. The fix (a293a7f1)

- `Warmup.drawing(p)` is true only while the warm-up is drawing and `p` is its own stand-in. `_begin_draw()` in `_boot` turns it on.
  `end_draw()` turns it off in four places:
  - at the end of `_boot`;
  - in `_close_view()`, so it stops whatever path closes the stage;
  - in the warm-up node's `_exit_tree()`;
  - in the warm-up tests' teardowns.
- `BossGems._release(id, p, t, f)`: for that stand-in, the release comes on the next frame instead, with no timer. It is drawn with the rest
  and goes with the stage. The warm-up counts these releases (`Warmup.releases`, a "Warmup: boss skills released while it drew" line, and a
  trail step).
- Every other caster keeps `create_timer(t, false)` exactly as before, even while the warm-up draws: the hero in play, a teammate's puppet.
  Gameplay timing is unchanged. The timer now holds the hero by his instance id, so a hero freed within a release no longer logs the
  error, and the release is skipped as it was before.
- Forced Ascension, honestly: the stand-in has no enemies round it, so in the warm-up its release lifts nothing and its slam hits nothing.
  Its lift and slam effects per enemy aren't drawn there; only the cast, the release and the push are.

## 3. Checks (headless)

All headless runs of `tests/run_tests.tscn`, through prun (c4guard, the c4 heavy slot, glock). The logs are in `logs/` here.

**t2 full on a293a7f1** (`--only=title_clear,warmup,ui_frames,boss_gems`; `warmup` takes in warmup, warmup_props, warmup_mobs and
warmup_casts): ALL TESTS PASSED, 202 ok, 0 FAIL, 0 SCRIPT/Parse errors, 0 ERROR lines, 198 s.
Log: `logs/fu_t2full.1798254413.run.log`.

| group | ok | FAIL |
|---|---|---|
| warmup | 34 | 0 |
| warmup_props | 12 | 0 |
| warmup_mobs | 18 | 0 |
| warmup_casts | 9 | 0 |
| ui_frames | 6 | 0 |
| title_clear | 15 | 0 |
| boss_gems | 108 | 0 |

This run is also the commit's parse check: the runner's "every game script compiles" check passed on a293a7f1.

The warm-up's own checks for this change (`warmup_casts`):
- ok the five boss skills with a later release are gems the warm-up casts (butchers_fork, great_seal, false_halo, forced_ascension, eclipse)
- ok in the paused warm-up each of the five releases comes for each of its six casts (3 zones, 2 levels): { "butchers_fork": 6, "great_seal": 6, "false_halo": 6, "forced_as...
- ok ...drawn in its stage: the fork and the halo thrown, the eclipse field, the seal slammed (ForkShot, CourtSeal, HaloShot, EclipseField)
- ok ...for its stand-in hero only: not the hero in play, not a caster that isn't there ([true, false, false])
- ok while it draws, the hero in play's release keeps its timer: it waits for the paused game, then comes (0, then 1)
- ok the warm-up stops drawing when its stage closes, or it leaves the tree (true, false, false)
- ok ...gone with the stage, nothing left to fire when the game runs again, no error line (0)
- ok outside the warm-up a release waits for the paused game, and with its hero freed first it finds no one: 0 capture lines, 0 error lines (build 1876: 30)
- ok in play a release comes on its timer (not at 0.1 s, by 0.6 s) while its hero is there, and not after he is freed, with no error ([1, 0])

Earlier runs on this line:
- t1 on af09ce4b (`--only=title_clear,warmup,ui_frames`): 87 ok, 0 FAIL.
- The boss_gems runs alone (bgF1, bgB1, bgF2) are in 3b.

## 3b. For the boss-gems test owner: a timing flake under load (not fixed here)

Two checks in `tests/boss_gems_tests.gd` wait on wall-clock time, but the release they wait for runs on game-time timers:
- The Ascension checks (`_ascension`) give the lift 2.0 s of wall-clock time (`r._until(..., 2.0)`), through a 0.42 s
  `create_timer(t, false)`.
- The Edict checks (`_edict`) look 2 frames after the hit.

On a heavily loaded PC both can miss their window. This branch doesn't touch either check; that is for the test owner. Every
`--only=boss_gems` run, headless:

| Run | Tree | Result | Time | Log (`logs/`) |
|---|---|---|---|---|
| bgF1 | fix a293a7f1 | 102 ok, 6 FAIL: Edict x2, Ascension x4 | 197 s, another Godot job running beside it | fu_bgF1.1798232750.run.log |
| bgB1 | base df93ae41 | 107 ok, 0 FAIL | 59 s | fu_bgB1.1798243531.run.log |
| bgF2 | fix a293a7f1 + temporary prints | 108 ok, 0 FAIL | 84 s | fu_bgF2.1798246722.run.log |
| t2 full | fix a293a7f1, after title_clear, warmup* and ui_frames | 108 ok, 0 FAIL | 198 s (whole run) | fu_t2full.1798254413.run.log |

The second base run (bgB2) and the bisect run on af09ce4b (bgM1) were queued, then dropped for queue time once bgF2 passed,
as agreed with the coordinator. bgB1 is the base reference.

bgF2's temporary prints were never committed. They showed that all 10 of the test's `_release` calls resolved, at fire time, to
the caster itself at the same position. `_around` found both mobs (2.00 m and 2.50 m, r 4.61), and the Edict zone found its 3
mobs on its first tick. The release path therefore finds the right hero and the right mobs; bgF1's 6 FAILs were wall-clock windows
missed under load. The same Edict pair also failed in warden_fx's wfx11 run on a tree without this change.

## 4. Windowed proofs and the hitch check (rendering cleared 12-26 ~05:30 local)

**Proofs:** windowed `--warmup=1 --skip-intro --floor=0` starts into 1-1 on a293a7f1, through hiddesk, Forward+ D3D12, GL_NONET=1.
The end mark, "Floor mobs loaded", is a step in the game's crash trail (`crash/trail.log`), not a stdout line. So each run's trail
is here beside its stdout log: `logs/fu_proofN.log` (stdout) and `logs/fu_proofN.trail.log` (trail).

| run | result | Lambda capture lines | released while it drew | props | renderer | end mark (trail) | time, reaped |
|---|---|---|---|---|---|---|---|
| proof1 | PASS | 0 | butchers_fork 6, eclipse 6, false_halo 6, forced_ascension 6, great_seal 6 | 16 | D3D12 12_0 - Forward+ | Floor mobs loaded: { "ids": 4, "files": 11, "loaded": 3, "cl | 421 s, reaped 0 |
| proof2 | PASS | 0 | butchers_fork 6, eclipse 6, false_halo 6, forced_ascension 6, great_seal 6 | 16 | D3D12 12_0 - Forward+ | Floor mobs loaded: { "ids": 4, "files": 11, "loaded": 3, "cl | 362 s, reaped 0 |

**First-use hitch check:** queued. B = df93ae41 and F = a293a7f1, 3 runs each, alternating. Added here when done.

What each one is:

- proof 1 and 2: two windowed `--warmup=1` starts into 1-1 (hiddesk, D3D12), each needing 0 "Lambda capture" lines and all 5 skills at 6 in
  the "released while it drew" line.
- The first-use hitch check: `hitch_casts.gd` (here) after a normal warm-up, the worst frame of each skill's first cast, df93ae41 vs
  warmup-fu, 3 runs each. Each run starts with the game's shader cache moved aside. The GPU driver's own cache on C: is not touched, so the
  base numbers may come out lower than a first start on a fresh PC.

## 5. Trial merges (read-only, `git merge-tree --write-tree`)

- read-only trial: git merge-tree --write-tree --name-only origin/morning-round (49363716) a293a7f1   2026-12-26 02:34:51Z: rc=0, tree 47ded041, clean (no conflicts). File: `trial_merge_morning-round_49363716_a293a7f1.txt`.
- read-only trial: git merge-tree --write-tree --name-only origin/next-build (c6e0c0fc) a293a7f1   2026-12-26 02:34:51Z: rc=0, tree fb44735e, clean (no conflicts). File: `trial_merge_next-build_c6e0c0fc_a293a7f1.txt`.
- Both have merge base df93ae41. Nothing was pushed to morning-round or next-build.

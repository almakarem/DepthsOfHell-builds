# Warm-up props, thin bars, the Hollow's footsteps and the floor's title (warmup_props, 2026-12-25)

Branch `warmup-props` was cut from release-dec22 0e771c88. It is now at 0b498be0, pushed and not merged.
The same fixes on next-build 80dbfd11 are branch `warmup-props-nb` at 6d704d51: see its section at the end.
`warmup_props_0e771c88..0b498be0.diff` holds the whole change; `warmup_props_0e771c88..8a1a466c.diff` is the first
four commits. They touch 8 files:
- scripts/world/warmup.gd and character_model.gd;
- scripts/ui/ui_draw.gd;
- scripts/story/hollow.gd;
- scripts/ui/hud.gd (0b498be0);
- scripts/main.gd (the court scenario's `--boss_hp` and the `boss_bar` scenario, stills only);
- tests/run_tests.gd and tests/story_tests.gd.

| commit | what |
|---|---|
| c287340c | Warm-up: mob props in the characters' folders are models, not bodies |
| f5e8d512 | UI bars: no "triangulation failed" from a bar too thin for its groove |
| 56549819 | Court scenario: `--boss_hp=0,0.5,1` saves a still at each share of Verrier's health in one start |
| 8a1a466c | The Hollow's footsteps hold Main by its id |
| 0b498be0 | HUD: the floor's title keeps clear of the boss bar (two lines, or a step smaller; the bar stays put) |

## 1. The 66 SCRIPT ERRORs at every windowed start (c287340c)

**Cause.** The warm-up set up every glb under res://assets/characters as a CharacterModel. That folder also holds 16 mob
props kept beside their bodies (axes, helms, a hook...). The props have no rig and no clips, so every windowed start
logged 66 SCRIPT ERRORs: `has_animation` on null, then the hit-flash overlay.

**Fix.** `Warmup.is_body` reads a scene's node list:
- a Skeleton3D or an AnimationPlayer makes a body;
- anything else in those folders is drawn as a model, so its shaders are still built before play.

The props are listed in the trail and in the log. `CharacterModel.setup` on a scene with no rig or no clips now warns
once and shows a still model, instead of a chain of errors.

## 2. "Invalid polygon data, triangulation failed" from Verrier's Edict bars (f5e8d512)

**Cause.** Verrier's Edict bars (the "AT THE BELL" and "EDICT" timers under the hero's bar) are 320x4 px. `bar_back` drew
its dark well 2 px in (`r.grow(-2)`), which leaves it 0 px tall:
- the well's chamfered outline came out inside out;
- two quads of the bronze band around it, its left and right ends, crossed over themselves.

The canvas can't fill a quad like that. It logged "triangulation failed" twice at every redraw of every Edict bar, from
Verrier's court on: 876 lines in one coop_bosses run.

**Fix.**
- `bar_back` keeps what fits: under 5 px the bronze band fills the inside, under 3 px only the dark edge is drawn, and at
  0 px nothing.
- `ring()` triangulates each quad itself, the same way `canvas_item_add_polygon` does. It quietly leaves out a quad with
  no inside, and `ring_dropped` counts those for the tests.

**What a player sees.** Nothing changes on screen: the dropped quads were never drawn. Only the error lines are gone.

## 3. The Hollow's footsteps (8a1a466c), game code

`Hollow.arrive` plays three footsteps behind the hero on the tree's timers, 0.4 to 1.3 s after the Hollow comes. The
timers ran a lambda that held Main itself. If one fired after Main was freed, it logged "Lambda capture at index 0 was
freed" before the lambda's own `is_instance_valid` could check. Main is freed when:
- a player quits to the title;
- a co-op session ends;
- a test closes its floor.

The lambda now holds Main's instance id and looks Main up when it fires. For a player, the only effect was one engine
error line and no footstep. In the tests it showed twice in sanity_b at the prologue, and three times at story_endings.

## Checks

**Cloud (build thread, on 8a1a466c).**
- The import is clean.
- warmup, ui_frames and coop_bosses: 87 ok / 0 FAIL, 0 "triangulation failed" lines.
- story_hollow, story_endings and story_prologue: 25 ok / 0 FAIL, 0 ERROR lines. Each of these three tests now checks that
  the run's log gained no ERROR line of any kind while it ran.
- 2 "Couldn't open directory" lines came from the co-op copy's first run. They are not from this branch; b4baa301's guard
  fixes them.

**On the PC (2026-12-25, windowed through hiddesk, the game's own window at 1920x1080).** The counts are in `logs/counts.txt`.

| run | what | SCRIPT ERROR | Parse Error | ERROR lines | triangulation |
|---|---|---|---|---|---|
| w6_after | a start with `--warmup=1` on 8a1a466c, to "Warmed up" and on to the 5-min timeout | 0 | 0 | 0 | 0 |
| s_before | the court stills with 0e771c88's ui_draw.gd (put back after) | 0 | 0 | 570 | 570 |
| s_after | the same court stills on 8a1a466c | 0 | 0 | 0 | 0 |

- **w6_after** (`logs/w6_after_warmup_on.log`, `logs/w6_after_trail.log`) logs "Warmup: 16 props among the characters
  drawn as models". The 16 are mb1_axe, mb1_blade, mb1_c2_collar, mb1_c4_axe, mb1_c4_helm, mb1_c4_pauldron, mb1_c4_shield,
  mb1_dagger, mb1_hood, mb1_pauldron, mb1_helm, mb1_shield, mb2_c2_scroll, mb6_c3_hood, mb8_c4_collar and om1_c4_hook.
  The trail ends "Warmed up: 1770 files, 4566 materials in 124.6 s". The game's own godot.log has 0 ERROR lines too.
- **The step list** and each run's rc are in `logs/steps_windowed.txt`. rc 124 is hiddesk's timeout, the planned end of
  the warm-up start.

## Stills

`stills/court_<before|after>_hp<0|0.5|1>.png` come from `--scenario=court --boss_hp=0,0.5,1`: Verrier's court with his
bar held empty, at half and full, each taken before and after the bar fix.

- **Bars.** Verrier's bar reads empty, half and full in both sets. The Edict bars look the same before and after, even
  at 10x. The before/after differences inside the bars alone are in `stills/bar_region_diff.txt`:
  - Boss bar region: at most 4 px differ in any pair.
  - Edict bars: 21 to 28 px differ, all in a 3 to 5 px column at the fill's leading edge. The timer had run a slightly
    different time. At hp 1, 0 px differ.
- **Whole frame.** `stills/still_diff.txt` shows 1.5 to 4.5% of the pixels changed. That comes from the scene, not the
  bars: Verrier's place, the hero's pose and the FPS counter.
- **The deed toast.** court_before_hp0 has a "DEED DONE · Deep in Sin" toast (Blood Fountain unlocked) over the speech
  line. The before run unlocked that deed in the test save, so the after run didn't show it again. It is not from the fix.

## 4. The floor's title ran into the boss's name (0b498be0)

The court stills above show it: at 1920x1080 the floor title ("FLOOR 2-6 · THE COURT OF EDICTS") runs into the boss
name above Verrier's bar, with "EDICTS" drawn over "Verrier". It happens in every set, before and after the bar fix.

**Cause.** It is not the Olivier work. 926d3b72 (12-22, his death's banner riding high) only moves the death banner and
the message lines; `git log -S` and blame show it never touches the title or the bar. There are two layers:
- **The layout** (8d99c807 and 7891201c, 10-16/17).
  - Every 16:9 size draws the same 1280x720 view (canvas_items stretch, 1280x720 base).
  - The boss bar's box is 660 px wide and centred, so it starts at x 310. The top-left column starts at x 16. That
    leaves 278 px for the title.
  - Nothing checked that the title fits, and none of the floor titles does.
  - Only big text had a fix (7891201c), and it moves the bar right of the column.
- **The font** (13c97e3a, 11-18, "HUD on a forged plate").
  - This set the title in Cinzel Bold with a 6-px outline, about a quarter wider than the Fira Sans it had.
  - The Court's title went from about 314 to about 400 px. That took it past the box's edge and into the centred boss
    name's letters.
- At 3440x1440 the view is 1720x720 and there is room.

**Fix.** `hud.gd _fit_top_left` runs while the boss bar or the trial banner is up, if the title would reach it. The
bar stays where it is.
1. The title breaks at its " · " onto a second line: "Floor 2-6" / "The Court of Edicts".
2. If a piece still won't fit, it goes one step smaller (x0.85).
3. If a word still won't fit, it wraps between words.
4. With no room at all (the HUD at 150% on a 16:9 screen), the column drops under the bar instead.

The objective wraps to the same room. The column is a VBox, so the objective and the Curse panel move down with a
two-line title. When the bar goes, the title is whole on one line again. `hud.floor_text()` keeps the whole title.

**Tests** (t1 on 0b498be0, the headless runner: title_clear, accessibility, story_talitha). 111 ok, 0 FAIL,
0 SCRIPT ERROR / Parse Error / ERROR lines, and "every game script compiles". The log is
`logs/t1_title_clear_on_0b498be0.log`.

title_clear resizes the real window and checks the view at 1280x720, 1920x1080, 2560x1440, 3440x1440 and 5120x1440.
At each size:
- on the four boss floors (1-6, 2-6, 3-6, 4-6), each with its own boss's bar, the title and the column under it never
  meet the bar, and the bar never moves;
- the same holds for all 54 titles the bar can sit beside: every floor's (each floor's Guardian shows the same bar),
  Talitha's, and the Infinite's depths, hall and four lairs. They are checked beside the boss bar and beside the
  trial banner, and with the HUD at 75% and 150%;
- the Court at 1920x1080 breaks at its dot, is one line at 3440x1440, and is whole again once the bar goes.

The accessibility group's big-text checks still pass ("the boss bar keeps clear of the floor's name and the
minimap").

**Stills.** These are added when they land: the four boss floors at 1920x1080 through hiddesk (the `boss_bar
--floors=5,11,17,23` scenario), before (8a1a466c's hud.gd) and after.

## The whole change at 0b498be0, and a trial merge onto next-build (2026-12-25)

`warmup_props_0e771c88..0b498be0.diff` holds the branch's whole change from release-dec22 0e771c88 to the head
0b498be0: 5 commits, 8 files. The 4th fix, 0b498be0 (the floor's title and the boss bar), adds scripts/ui/hud.gd's
title fitting, scripts/main.gd's `boss_bar` scenario and the `title_clear` test group. Its section is above. The
older `..8a1a466c.diff` is kept as it was.

**Trial merge** of 0b498be0 onto origin/next-build at 80dbfd11db2c8852adbad9994a64dfb060c3a08d, read-only (no branch or
worktree touched): `git merge-tree --write-tree --name-only origin/next-build 0b498be0`.
- **rc 1.** The merged tree with markers is d0099ad6fb77cc161abe99a890986e21161bcd9e.
- **One conflicted path:** scripts/ui/hud.gd, one hunk. Both sides add new code at the same place, right after
  `_fit_top_center`:
  - next-build has a56e4835 (12-23, "a long objective wraps short of the boss bar at 100% text"). It adds
    `_wrap_objective(room)`, called from `_fit_top_center`.
  - 0b498be0 adds `_fit_top_left` and its helpers. They fit the floor's title, and they also wrap the objective to the
    same room.
  - The objective half is the same fix made twice. The title half exists only on this branch: next-build's title
    still runs into the boss name.
  - To resolve: keep both functions, and drop 0b498be0's own objective lines in favour of `_wrap_objective`. It is one
    hand-made hunk, and title_clear should be run again on the result.
- scripts/main.gd, tests/run_tests.gd and tests/story_tests.gd merge on their own.

## warmup-props-nb: the five fixes on next-build (2026-12-25)

Branch **`warmup-props-nb`** is next-build 80dbfd11 plus warmup-props' five commits, cherry-picked (no merge commit), and
two commits made on it. It is pushed as its own branch at **6d704d51** (approved by AMSA 12-25 11:57Z), nothing merged.
`warmup-props-nb-unverified` (the same 6d704d51, pushed first while the PC's memory kept the local co-op run from
starting) is left as it is. warmup-props (0b498be0) and next-build (80dbfd11) are where they were. Worktree:
E:\DoH_Projects\DoH_warmup_nb.

| nb commit | from | what |
|---|---|---|
| b363466d | c287340c | Warm-up: mob props are models, not bodies. Without its own `_log_errors` / `_own_log`: next-build's tests already have both (coop-journal 377080bb), same bodies, and a second copy is a parse error |
| 53c53d5d | f5e8d512 | UI bars: no "triangulation failed". One context conflict (those helpers), resolved the same way |
| addd037b | 56549819 | Court scenario `--boss_hp` (stills only) |
| 79bf11a5 | 8a1a466c | The Hollow's footsteps hold Main by its id |
| 3ad1fa44 | 0b498be0 | The floor's title keeps clear of the boss bar, with hud.gd resolved (below) |
| 0ef79100 | new | title_clear: the Whole Knight's Pit and 200% text; `boss_bar --floors=...,pit` |
| 6d704d51 | new | HUD: a title wrapped word by word keeps to its room (found by the Pit's title) |

`warmup_props_nb_80dbfd11..6d704d51.diff` is the whole change: 8 files, +548 / -10.

**hud.gd (3ad1fa44).** next-build's a56e4835 had already added `_wrap_objective(room)`, called from `_fit_top_center`, at
the spot where 0b498be0 adds `_fit_top_left`. Both are kept:
- `_fit_top_left` calls `_wrap_objective` for the objective instead of its own lines, and is its one caller beside a bar
  at 100% text. `_fit_top_center`'s call moved into it (it runs right after, each frame, with the same room), so the
  column that drops under the bar at 150% HUD keeps a one-line objective. hide_boss's `_wrap_objective(INF)` stays.
- At big text the objective now keeps `_apply_text_size`'s own 420 px wrap. 0b498be0 put it back on one line there (the
  bar then moved further right, so no test saw it). A text size change also refits the column.

**0ef79100.** next-build has the Whole Knight's Pit, an arena with a boss bar of its own: title "THE PIT", the tagline
as its objective. title_clear enters it and checks his bar against the title and the tagline at the five sizes; "THE
PIT" joins the titles (55). It also checks 200% text.

**6d704d51.** With the HUD at 150% on 16:9 there is ~64 px beside the bar. Every other title has a word wider than that
and the column drops under the bar, but "THE PIT" fits word by word. The label filled the column, which the Curse row
makes wider than the room, so it wrapped at that width and went back to one line across the bar. The title now keeps
its own width (shrink, not fill). warmup-props has the same code, but no title on its base is short enough to hit it.

### Checks (all through the c4 queue: c4guard, the heavy slot, glock; logs in `logs/`)

| run | on | result |
|---|---|---|
| clean `--import` | the nb worktree | 732 s, 0 ERROR lines (`nb_import_clean_0752.log`, progress lines left out) |
| t1: title_clear, wk_twilight, warmup*, ui_frames | f39ee06d (first build) | parse error, duplicate `_log_errors`: the picks were redone (`nb_t1_on_f39ee06d_parse_error.log`) |
| t1 | 0ef79100 | 99 ok / 1 FAIL: "THE PIT" at 150% HUD (`nb_t1_on_0ef79100_1fail.log`), fixed in 6d704d51 |
| t1 | 6d704d51 | **100 ok / 0 FAIL, ALL TESTS PASSED, every game script compiles**, 0 SCRIPT ERROR / ERROR lines (`nb_t1_on_6d704d51_green.log`) |
| coop_bosses, and warmup + ui_frames | 6d704d51 | **coop_bosses 48/0 and warmup + ui_frames 42/0, 0 ERROR lines, run in the cloud by the build thread after a clean import** |

wk_twilight is next-build's a56e4835 check: the Pit's tagline is whole and clear of the bar (2 lines, ends at 294 px,
the bar from 310 px). The only WARNING in t1 is the expected one (mb1_axe.glb shown as a still model, as c287340c means).

The local coop_bosses could not get a start for three hours (commit at 85-90% each time the slot came, or the
excl lock busy); it was stopped once the cloud run was green. Two earlier local runs do not count, kept for the record:
- The first coop_bosses (06:20) ran on an imported cache copied from DoH_warmup. Godot kept some of it as current
  although next-build changed the models: 156 SCRIPT ERRORs from spikes.glb (its cached scene wanted the old
  `spikes_spikes_spike.png`) and the merchant's unextracted textures. The cache was moved aside and imported clean.
- The second (09:26) was cut after 101 s by run_job (rc 125, "SCRIPT ERROR / Parse Error in log, then quiet 60s"): its
  error watch read the job log from byte 0, where the first run's errors still were. This run's own section has no
  error (`nb_coop_bosses_cut_by_run_job_0926.log`). run_job.py now scans from its own try's output.

### Stills: the four boss floors and the Pit, before and after (1920x1080, Forward+ D3D12)

`boss_bar --floors=5,11,17,23,pit`: one start, each floor's bar shown for its Guardian (held still), one still each.
"After" is warmup-props-nb 6d704d51. "Before" is the same tree with next-build 80dbfd11's hud.gd for that start (put back
after, checked clean). Both logs say "D3D12 12_0 - Forward+"; the corner label reads "DirectX 12".

| floor | before | after |
|---|---|---|
| 1-6 Behemoth | `stills/nb_before_f5.png` | `stills/nb_after_f5.png` |
| 2-6 Verrier | `stills/nb_before_f11.png` | `stills/nb_after_f11.png` |
| 3-6 Sister Madeleine | `stills/nb_before_f17.png` | `stills/nb_after_f17.png` |
| 4-6 Olivier | `stills/nb_before_f23.png` | `stills/nb_after_f23.png` |
| the Pit, the Whole Knight | `stills/nb_before_fpit.png` | `stills/nb_after_fpit.png` |

`stills/nb_before_after_top.png`: the top 1500x300 of each, before left, after right.
- Before: every numbered floor's title is one line into the bar's span. 1-6 runs into "Behemoth", 2-6 into "Verrier";
  3-6 and 4-6 cross the bar's left edge (466 px) short of the centred name.
- After: all four on two lines, broken at the dot, the objective and the Curse panel moved down, the bar where it was.
  **3-6's title is at the one-step-smaller size** (Cinzel 22 -> 19): "The Chapel of Louviers" alone is wider than the
  room at 22.
- The Pit is the same in both: "THE PIT" fits on one line beside the bar.

Seen in the stills, outside this change:
- The boss bar and name are faint in every still: show_boss fades the bar in over 0.5 s and the scenario shoots 40
  drawn frames after it (0.2-0.4 s at these frame rates). Same timing before and after.
- The big floor-entry banner is still fading at shot time and crosses the bar's row on 2-6, 3-6 and 4-6 (the same on
  next-build).
- Under D3D12 the 2-6 start area is nearly black, and the Pit shows large pale ellipses on the floor (around 1170,400
  and 1300,190 in the still): passed to the D3D12 recheck.

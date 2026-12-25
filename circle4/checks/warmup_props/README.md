# Warm-up props, thin bars, the Hollow's footsteps and the floor's title (warmup_props, 2026-12-25)

Branch `warmup-props` was cut from release-dec22 0e771c88. It is now at 0b498be0, pushed and not merged.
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


# Warm-up props, thin bars and the Hollow's footsteps (warmup_props, 2026-12-25)

Branch `warmup-props` was cut from release-dec22 0e771c88. It is now at 8a1a466c, pushed and not merged.
`warmup_props_0e771c88..8a1a466c.diff` holds the whole change. It touches 7 files:
- scripts/world/warmup.gd and character_model.gd;
- scripts/ui/ui_draw.gd;
- scripts/story/hollow.gd;
- scripts/main.gd (the court scenario's `--boss_hp`, stills only);
- tests/run_tests.gd and tests/story_tests.gd.

| commit | what |
|---|---|
| c287340c | Warm-up: mob props in the characters' folders are models, not bodies |
| f5e8d512 | UI bars: no "triangulation failed" from a bar too thin for its groove |
| 56549819 | Court scenario: `--boss_hp=0,0.5,1` saves a still at each share of Verrier's health in one start |
| 8a1a466c | The Hollow's footsteps hold Main by its id |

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

## A separate bug, unrelated to this branch: the floor title runs into Verrier's name

In all six stills, before and after alike, the floor title at the top left ("FLOOR 2-6 · THE COURT OF EDICTS") runs into
the boss name above his bar ("Verrier · Prince of Principalities and Demon of Disobedience") at 1920x1080. "EDICTS" and
"Verrier" are drawn over each other. This branch doesn't touch either label or the HUD's layout, so it is left for its
own fix.

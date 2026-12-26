# gideon-fight-nb smoke takes

- Branch sha: **40782dc8** (gideon-fight-nb = next-build c6e0c0fc + gideon-fight-int ea5ae0c8).
- Renderer: Godot 4.7.2, **D3D12 Forward+** (`--rendering-method forward_plus --rendering-driver d3d12`), 1280x720, 60 fps, on a hidden desktop.
- Takes: seed 52, zoom 8, field arena.
  - f1a: Gideon fight 1. Oath, Dawn Arc, Consecrate, Judgement, death. 1260 frames, end shot present, 0 errors.
  - f2a: Hand of Heaven. Rain, Ground the Storm, Rapture, death. 1137 frames, end shot present, 0 errors.
- Files: `gf_nb_smoke_<take>.mp4`, `<take>/<take>_grid_every30.jpg` (one tile every 30 frames), `<take>/<take>_fNNNN_<moment>.png` (full-res stills), and two zooms.
- Grid tile f0 of each take is the pre-fight loading frame, not part of the fight.

## Test totals on 40782dc8 (headless, one ogodot hold each)
| hold | groups | ok / FAIL |
|---|---|---|
| import (x2) | full import, then incremental after ea5ae0c8 | 0 script errors, 0 failed loads, 0 blend-shape errors |
| parse (x2) | --check-only on every conflicted .gd | 0 parse errors |
| e1 | vfx_effects, damage_types, break_meter | 66 / 0 |
| g1 | vfx_gideon, gideon_kit, gideon_r2_attacks, gideon_handoff, gideon_r2_looks, gideon_transition | 191 / 1 (FJ rays 3 of 8 lit; load, passed in g2) |
| w | gideon_hoh_wipes, gideon_hoh_thrown_props | 172 / 6 (thrown_props; load, ~12 fps) |
| g2 | gideon_field, gideon_hoh_jav, gideon_hoh_loco, gideon_drops, gideon_r2_looks | 206 / 0 |
| s1 | story_tally ... story_talitha (17 groups) | 272 / 2 (story_talitha; load) |
| s2 | story_prologue ... wk_story_gate (13 groups, incl. story_gideon_*) | 267 / 2 (story_gideon_spare; load) |
| rerun | gideon_hoh_thrown_props alone | **31 / 0** |
| rerun | story_talitha + story_gideon_spare alone | **91 / 0** |

Every FAIL in the full pass passed on rerun on an unchanged tree, so they were load timing (the PC ran headless Godot at about 12 fps).

## Look (full size)
- No brown veil: the field reads grey-brown in fight 1 and grey-green in the rain. W1's field fix is in.
- Effects not crushed: the HoH orange-gold rings and sparks stay saturated.
- **Pale-ring flag: pre-existing shared telegraph colours, not from this merge.**
  - Fight 1 warning rims: pale warm gold, peak (234,211,162). This is next-build's shared scorched warning in Gideon's gold (WARN_GOLD #c8892e through telegraph.gdshader). See `f1a_rim_zoom.png`.
  - HoH groundstorm/rapture inner ring: a soft pale salmon edge, peak (208,161,126). See `f2a_inner_ring_zoom.png`.
  - Neither is white.
- **New flag:** at the HoH death (`f2a/f2a_f1080_kneel_death.png`, about 18.0 s) a flat hot-pink ring appears round the hero. Its source is unknown and not looked into yet. Worth a check.

## Merge note
MERGE_NOTE: gideon-fight-nb = next-build df93ae41 + gideon-fight-int 0fa116ca (base 183fd1c7)

Rules used: keep both sides' features. next-build wins the shared systems (fx_gain, soft
shadows, DX12 shader fixes, effects branches, drops-dx12). Gideon's own fight, story, arena
and wipes code comes from int. Most of int's Gideon drops/Sun Sigil work was already on
next-build as cherry-picks, so in most hunks next-build's side already held int's lines.
"ours" = next-build, "theirs" = gideon-fight-int.

JSON (each one parses with python json; a semantic 3-way merge check finds no true conflicts)
- data/codex.json (1 hunk): ours. It already has int's sun_sigil line next to its own
  compound_interest and eclipse lines.
- data/gems.json (1 hunk): ours. It has the real Eclipse (the Whole Knight, next-build), where
  int had the placeholder. sun_sigil is byte-identical on both sides.
- data/items.json (1 hunk): ours. It has olivier_balance, the real Twilight Oath (int only had
  the placeholder, magic_damage 3->0, which ours also has) and Dawnbreaker, identical on both.
- data/voice_lines.json (1 hunk): union. Ours (next-build 7620f5ca, the rebuilt voice script)
  had dropped the "Halt, wanderer" / "Kneel. Heaven..." lines. mobs.json still uses them as
  Gideon's bark, and the mp3s are in the tree. Kept them with int's six gideon_hoh storm/answer
  shouts. This deliberately departs from the semantic merge, which would have dropped the two
  bark lines that ours deleted.
- data/mobs.json (2 hunks, both were "both sides add a block after the same entry"): union.
  The next-build block (Olivier and the Circle 4 Guardians; their abilities) comes first, then
  the int block (gideon, gideon_hoh; their abilities). The parsed result equals the semantic
  3-way merge exactly.

Gideon story / fight (int wins)
- scripts/story/gideon_door.gd (1 hunk): theirs. Gideon's door now returns the GideonFight and
  hands over to GideonFight.enter; int's rewrite drops the seal_room path. Ours' one new line,
  Sfx.play("story_sun_door"), is kept just before the fade (both sides' lines, no new code).
- scripts/main.gd (1 hunk): both. Ours' scenario cases (wk_pit, eclipse_gem, oath_take,
  oath_pack, label_crowd), then int's (gideon_story, field_arena).
- scripts/world/gideon_drops.gd (add/add, 5 hunks): theirs, the whole file. Both sides carry
  the same cherry-picked drops/DX12 commits (incl. the drops-dx12 tip 5bb76d0a == 05954e47).
  Only int has cc01d2c1 ("drops lie clear of him"), cd752236 and d87f35e0 on top. next-build
  has no gideon_drops.gd change that int lacks.
- tests/gideon_drops_tests.gd (add/add, 8 hunks): theirs, with next-build's 80dbfd11 test fix
  re-applied (the reach band is a two-row crescent now, 216 vertices, not 108). That is the
  only next-build-only change to the file.

Shared systems (next-build wins; int's lines were already in it)
- scripts/combat/boss_gems.gd (9 hunks), scripts/combat/boss_gem_fx.gd (4), tests/boss_gems_tests.gd (1),
  tools/boss_gems/boss_capture.gd (4), scripts/player/boss_gem_clips.gd (3): ours in every hunk.
  Each holds int's Sun Sigil lines plus next-build's Eclipse/Compound Interest. boss_gem_fx
  hunk 1: ours' draw guard already includes int's `reach * dist < 0.02` test, plus the soft
  (DX12) strip. These files now equal next-build byte for byte.
- scripts/combat/combat.gd (1): ours (GreedRelics + Story.hunted_bonus + riposte; int only added riposte).
- scripts/autoload/game_data.gd (2): ours. The weapon-moveset doc and the heavies lookup are a
  superset of int's (own entry by id, then the variant case).
- scripts/player/swing_pose.gd (3): ours in all three (superset: dip_by_clip, the Twilight
  Oath grip and the EclipsePose hold; int's one_handed_now is in ours too). The doubled
  "## place for the other hand..." comment line is next-build's own text, left as is.
- scripts/infinite/infinite_run.gd (1) and scripts/infinite/infinite_mode.gd (1): both, combined
  into one line: int's GameData.guardian_pool() (no secret Guardian, so Gideon never spawns
  at random), filtered by ours' rule (no circle_boss, no partner_of). infinite_mode keeps
  int's named-Guardian rule. This joins the two sides' expressions in one line (these files
  are not on the off-limits list).
- tests/run_tests.gd (3): ours' group list, plus int's 8 groups missing from it
  (story_gideon_talk/spare/finish/death, gideon_hoh_wipes, gideon_hoh_thrown_props,
  gideon_field_arena, gideon_hoh_jav), each placed after its int neighbour. Dispatch: ours'
  fourth_circle/wk_pit/wk_gem cases. int's `elif t == "gideon_drops"` is dropped, because ours
  already dispatches gideon_drops a few lines below. Then ours' oath_ case and int's
  gideon_field case.

Off-limits files
- scripts/player/player.gd (2 hunks): FLAGGED. Ours in both. Each next-build hunk already holds
  int's Dawnbreaker lines (the charge_glint path, charge_flash false) and adds the Twilight
  Oath guard. The merged player.gd is byte-identical to next-build. Every line int added is in
  it, except two reworded comment lines and int's `if` that ours spells `elif` after
  guard_charge(). No new code.
- scripts/combat/effects.gd, scripts/items/pickup.gd, shaders/telegraph.gdshader: not
  conflicted, unchanged on int since the base, so they equal next-build.

Checks: no conflict markers left (git grep), no stray files staged (.godot is ignored, no
.import or *_Color.jpg changes beyond the merge's own).

Second merge (a7fbaf7e): gideon-fight-int 19c9db22 (W1 field fix, gideon-fight-arena 2a40dbe9), no conflicts; main.gd auto-merged. Files: see git diff --stat a7fbaf7e^1 a7fbaf7e.
Third merge: next-build moved to c6e0c0fc (Forward+ sRGB effects, Dawn Arc/Sun Sigil glints, puddles, Door of the Sun, crit clouds); merged in with no conflicts.
Fourth merge: gideon-fight-int bb1fb066 (test-only, run_tests.gd _test_gideon_kit holy-ground disc), no conflicts.
Fifth merge (40782dc8): gideon-fight-int ea5ae0c8 (W2 wipes, gideon-fight-wipes f9a2ace3: HoH cape k10 glb, shafts/motes sRGB, spawn ring fix, guardian_fight scenario skip, steady wipes tests), no conflicts; main.gd and run_tests.gd auto-merged.

STATUS (2026-12-26 ~01:50 local): pushed 40782dc8. NOT GREEN.
- gideon_hoh_thrown_props: 6 FAIL. The first is the hammer's flyer, still out after 5 s wall clock with only 59 frames run.
- g1, gideon_r2_looks: 1 FAIL, Final Judgement rays light the floor, 3 of 8 lit (needs 4).
- Both are suspected load timing: headless ran at about 12 fps. Recheck: thrown_props alone on this tree (queued), gideon_r2_looks in g2.
- Clean: import, parse, vfx_effects/damage_types/break_meter 66/0, gideon_hoh_wipes 147/0.
- Not run: the D3D12 smoke takes (no rendering while AMSA is at the PC).
- UPDATE ~03:53 local: the reruns passed.
  - gideon_hoh_thrown_props alone on this tree, no import: 31 ok, 0 FAIL. So its 6 FAILs were load.
  - gideon_r2_looks in g2: passed (g2 206/0). So the rays FAIL was load too.
- Still open, both suspected load (frame-sampling checks that got almost no frames); no rerun asked for:
  - story_talitha: 2 FAIL in s1 (272/2).
  - story_gideon_spare: 2 FAIL in s2 (267/2).
- Smoke takes: not run (no rendering).
- UPDATE ~05:58 local:
  - story_talitha + story_gideon_spare alone: 91 ok, 0 FAIL. So all 4 story FAILs were load.
  - D3D12 Forward+ smoke takes (hiddesk):
    - f1a: OK, 1260 frames (min 980), end.png, 0 errors.
    - f2a: OK, 1137 frames (min 880), end.png, 0 errors.
  - Full-size check: no brown veil and no crushed effects. Notes: the fight-1 warning rims are a pale warm gold (peak 234,211,162). The HoH groundstorm/rapture inner ring has a soft pale salmon edge (peak 208,161,126). Neither is white.
  - 40782dc8: every test group green on rerun; smoke takes pass.

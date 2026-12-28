# warden-nb (pushed): the Warden on next-build

- Branch `warden-nb`, built in `E:/DoH_work/warden_fight/int`, pushed 2026-12-25; on next-build **c6d1d793** (next-build fast-forwarded to effects-origin-nb's tip on 12-28; warden-nb 579de88f already contains it, checked with merge-base --is-ancestor, so no new merge) and the warm Moon since 2026-12-28 (tip 579de88f; the pre-READY review fixes on top, then main's review_* list; tip ca9ba59a, pushed 2026-12-29).
- **SHARED change for the build thread:** `shaders/particle_mix.gdshader`, a GL/Mobile-only floor fade for every mixed puff in the game. Forward+ is identical. See the section "SHARED change" below.
- **SHARED changes 3 and 4 (12-28, the pre-READY review), for the build thread:** one line in `scripts/combat/combat.gd` (Duskbinder's extra Break, on warden-fx 5e7b5863) and one case in `scripts/combat/boss_gem_fx.gd` (his drops' colour, warden-nb 9666db73). The GL floor fade (SHARED change) is narrowed to the quad's own size (warden-nb 1d25da98). See those sections.
- **SHARED change 2, for the effects thread (review) and then the build thread:** branch `effects-origin-nb` e4293a39 + follow-up c6d1d793, on next-build 1b80bde0 alone, so it can be taken by itself. Every shared particle effect is placed before it enters the tree; before, each left a stray particle at its parent's origin (a room's middle). See "SHARED change 2" below.
- Base: `wk-pit-fwdplus-nb` cd2364c2 (next-build c6e0c0fc + wk-pit-fwdplus 741e099a + the fx_gain commit), so the Pit goes first and shared files like pit_look.gd resolve once.
- Then, in order: warden-body b586131f, warden-fight 6375bcc6, warden-fx 60d7bddb, warden-audio 0403ab80.
- The shared fixes (fx-colour 8526da67, warn-fwdplus f64aeb63, dx12-swing 0cde79b6) are already in next-build c6e0c0fc, so warden-nb carries them and needs nothing more for its takes. The take tree is warden-nb itself.
- The WK Split's Warden half is `warden_split` (data/test_mobs/warden_pit.json), whose `look_of` is warden_pit: the real body.
- Patches: `merge_notes/nb_<merge>_remerge.patch` (`git show --remerge-diff`).

| Merge | Merged in | Conflicts and resolution (same as the take tree's merges 5-6 unless said) |
|---|---|---|
| 7c3995fe | warden-body b586131f | data/mob_models.json: union, warden_pit entry first, then next-build's madame_usury and on. tools/character_fit/guardian_events.py: union, SPEC["warden_pit"] closed, then next-build's waster block (parses). |
| 00ae935e | warden-fight 6375bcc6 | tests/run_tests.gd: next-build's group list plus one row of the fight's warden_* groups; dispatch WardenFightTests before FourthCircleTests. |
| 00f870fe | warden-fx 60d7bddb | data/attacks.json: next-build's weapon_feel table + duskbinder with **kick 0.34** (the merge 6 call). codex/gems/items.json: union, iron_gate after eclipse (gems order compound_interest, eclipse, iron_gate, sun_sigil), duskbinder after twilight_oath. boss_gems.gd: both header paragraphs (Warden first), SKILLS/BUFFS/ICONS with iron_gate and sun_sigil and compound_interest, ONE_FIGHT with warden_pit, BOSS_NAMES, UNPARRIABLE; reset() keeps end_iron_gate and adds sigil_fx; cast() both. coop_world.gd: knock_down and pay_hp both forwarded. player.gd: shock check has is_down() and BossGems.parrying(self). boss_gems_tests.gd: merge 6's three blocks. run_tests.gd: the fx and Duskbinder rows and dispatch. |
| 687d1bdd | warden-audio 0403ab80 | guardian_sounds.json: union by text (warden_pit after next-build's last guardian; the file is not in json.dumps layout, so no rewrite). tools/voice/efforts.json: three-way JSON merge (json.dumps layout, round-trips). sounds.json: merge 6's two blocks. voice_cast.json: union, the duplicate whole_knight kept once, warden_fight and warden_hall after it. voice_lines.json: union, the duplicate "Half of me kept your house..." kept once, the Warden's lines after it. run_tests.gd: "warden_sound" at the end of the list, its dispatch after Duskbinder's. |
| 10827c91 | warden-fight af5dcb71 (the WK Pit's dark-half lights, take --wk) | none |
| a01b06f8 | warden-fight bc24e499 (uplight 0.35 on Forward+, the WK dark-half lights out; with ffccb3c0 the Hall fade fix, d494cd1a review fixes) | none |
| f3028eaf | wk-pit-fwdplus-nb f637be39 (the Pit's Forward+ floor fills in pit_look.gd, off until tuned) | none |
| cca03b6b | warden-fx fe1aa16b (review fixes: Player.knock_down ends a cut dash through _end_dash_movement; Duskbinder's new head follower reads the bone till it moves; carry test on drawn frames; take-only flags) | none |
| 367492fc | wk-pit-fwdplus-nb 8c2e97b3 (dx12-c4light afadedea's per-room cinematic keys cine_haze/cine_falloff/cine_lift + WkFight.env_pit() from wk-pit-fwdplus f247ebae) | none |
| fd3704ec | warden-nb's own commit: warden_fight.gd:182 `m._apply_env(WkFight.ENV_PIT)` -> `m._apply_env(WkFight.env_pit())`. Only possible where env_pit() exists, so it is not on warden-fight. env_pit() returns ENV_PIT unchanged unless `--pit-env=` is on the command line: if warden-fight and wk-pit-fwdplus are merged separately and this line stays ENV_PIT, the game is the same (only the sweep flag is lost) | n/a |
| 7662d6de | warden-fight a360eb2f (warden_body test: the Sinking Step's rise check widened by slow frames, as its blows' check) | none |
| 28a721e6 | wk-pit-fwdplus-nb 81013fb1 (the Pit's light values: ENV_PIT cine_haze 0.3 / cine_falloff 0.4; ground.json pit.fp_fill hell 1.0, holy 0) | none |
| 76a88fc3 | warden-fight 4c94f6cc (Warden tests: waits on game time, _until_game; checks unchanged) | none |
| 32173884 | wk-pit-fwdplus-nb d560a40c (the floor fill's own lone energy when no Twilight is up: 0 in the Warden's all-dark Pit; WK waves and gap marks' Forward+ alpha and gain) | none |
| 92eef17e | wk-pit-fwdplus-nb bfee893a (the floor fill on Cinematic only, hell 0.25; Standard and GL none) | none |
| bd1e6d4c | wk-pit-fwdplus-nb 2d559016 (WkFight.env_pit(all_dark): the Warden's Pit its own brazier falloff 0.8) | none |
| 977ba082 | warden-nb's own commit: warden_fight.gd:182 `WkFight.env_pit()` -> `WkFight.env_pit(true)` (needs the Pit's env_pit(all_dark); not on warden-fight, which has no env_pit). If the branches are merged separately: line 182 must become `m._apply_env(WkFight.env_pit(true))` once both are in | n/a |
| d74ee64e | warden-fx be3dd15d (boss_gems/duskbinder tests on game time, _until_game; Duskbinder head_pos from a paused follower; take-only --handoff) | none |
| 263b5eb2 | wk-pit-fwdplus-nb 0babfb60 (env_pit(true): the all-dark Pit's falloff 1.0, picked from the Warden stand-still bracket against GL) | none |
| 9406d6ef | wk-pit-fwdplus-nb 26d9f589 (env_pit(true) on Cinematic: a warm ambient for the all-dark Pit; --pit-amb sweep flag) | none |
| 07b04480 | warden-fx 2d02216a (the Duskbinder head's own finish: metallic head surface, rust tips by vertex colour, no emission; weapons.json duskbinder pair[0] "head"; item_looks pair_part "head"; take-only --still_only) | none |
| 55d8e120 | wk-pit-fwdplus-nb 3765aee3 (env_pit(true) on Cinematic: moon 0 in the all-dark Pit, the violet Moon was the stone's purple cast; --pit-moon sweep flag) | none |
| 0ea60c97 | warden-fight deb57df8 (tests only: warden_body rise check counts the rendered frame that ran its ticks; held wind-up check guarded when the Warden is gone; fresh review #3 on d494cd1a..4c94f6cc + 977ba082: no HIGH/MED) | none |
| 421eebd2 | warden-fx 0ecdfd6f (data: Duskbinder head scale 1.071, 7% bigger) | none |
| a6c4006b | wk-pit-fwdplus-nb 6871f9be (env_pit(true) on Cinematic: moon 0.05, never 0; steps aside when ENV has cine_moon) | none |
| 63d92746 | wk-pit-fwdplus-nb 512fae4f (PitLook: a warm Moon (0.8,0.6,0.45) with no Twilight on Cinematic, put back after; env_pit(true) moon 0.08; --pit-moon-col flag) | none |
| abf76d83 | wk-pit-fwdplus-nb 46cfc1ed (forward revert of the warm Moon: back to the plain Cinematic moon 0.05; warm Moon parked on wk-pit-warm-moon d2486121 until a Moon-restore test exists). **The shipping tree.** pit_look.gd / wk_fight.gd as at a6c4006b | none |
| e573789f | warden-fx f90235ee (take-only: --handoff_only) | none |
| b3c08e14 | wk-pit-fwdplus-nb 9fb31e45 (test-only: twilight_oath_tests reads the crescent's colour uniform as a Color) | none |
| 0cd437e5 | warden-audio 7de96fea (tests only, by warden_fight for main: warden_sound waits on game time and never under the clock (_until_game); _clear_duck before each duck check) | none |
| db94ecf3 | wk-pit-fwdplus-nb 4c59a226 (wk_fx.gd: the WK hellfire wave/gap marks keep their alpha on Forward+; pit_ground.gdshader: holy gleam x fp_gleam 0.25 on Forward+) | none |
| 776b4caa | warden-fight da8dc8c3 (take-only --nohud in warden_fight_take.gd: the joint sets shoot with no HUD or subtitles) | none |
| 280f48bf | warden-fight 5b1ae97a (take-only then.dodge in warden_fight_take.gd: the Sinking Step rise clear of the hero; compiled in j_b2's run) | none |
| 91e7f8e5 | next-build ef955360 (the Pit's merge acdba8fa; dx12-court's shared Moon keys cine_moon / moon_haze in main.gd, ENV_COURT cine_moon 3.0) | none |
| 7f88ae88 | wk-pit-warm-moon-nb 3a286895 (PitLook._tend_moon: the warm Moon (0.8,0.6,0.45) with no Twilight on Cinematic, put back on every way out; wk_pit_moon test; wmt4 272 ok) | tests/run_tests.gd group list: ours, with "wk_pit_moon" added after "wk_pit_d3d_lint" (the only change against our side). |
| 37540c93 | warden-nb's own commit: warden_fight.gd's Pit env through the shared keys on Cinematic: ENV_PIT moon 0.1 x cine_moon PIT_MOON_LIFT 0.8 = 0.08, moon_haze 0.8 (env_pit(true) steps aside when cine_moon is set). Same energy as the warm Moon's 0.08; the colour stays the warm Moon's. Needs next-build's keys, so not on warden-fight. | - |
| 3e06367c | warden-nb's own commit: WardenFight.pit_env() (the env above, one place); wk_pit_moon puts the Warden's Pit up through it and checks main.env_now() carries moon 0.1 / cine_moon 0.8 / moon_haze 0.8 | - |
| 7640f445 | warden-nb's own commit: wk_pit_moon runs its full warm/restore set on WardenFight.pit_env() and a warm-then-restore pair on the Whole Knight's own WkFight.env_pit(true) (0.08, lift back to 1), one dark_env helper | - |
| d41b6c8f | warden-fight fce1ac54 (take-only --fxdump / --fxhide in warden_fight_take.gd: the drawn effects near the hero, and a still with named ones hidden) | none |
| aaa6a331 | warden-fight 5e2a2eeb (take-only then.puff: a Behemoth slam's shared Effects.dust beside the hero). **Pushed 2026-12-28** after tnb (warden,wk_,eclipse,oath_ on the take tree): 692 ok, 0 FAIL, no SCRIPT ERROR or Parse Error; wk_pit_moon on both envs ok; D3D12 lint 0 hits | none |
| 7ed4608b | warden-fight f1e61a2c (Iron Rain's cage shatter and a thrown trophy's end bound to their own nodes: `timeout.connect(Callable(node, "shatter"))`, `timeout.connect(n3.queue_free)`; a lambda holding a freed node printed "Lambda capture at index 0 was freed") | none |
| 9a0b970e | next-build 7b3546f3 (the Gideon HoH reveal crash fix, hoh-reveal-crash) | none |
| bfe955f9 | warden-fight d3b111e5 (the Warden stand-in's ember trail, crater dust and shadow creep timers hold the world by weakref) | none |
| caf1d0d6 | warden-fx f7133b6a (33 commits: the SwingPose hand-read fix 75b4ef15, Duskbinder's 0.22 s draw ease, the shared HeroSprings change a607e1a4/86af3792, Hollow Hunger as ember pulses, the boss_gems [0] guards). **Pushed 2026-12-28** after tnb2 (warden,wk_,eclipse,oath_ on the take tree): 694 ok, 0 FAIL, no SCRIPT ERROR or Parse Error, Godot rc 0 with no crash line; one "Lambda capture" line is left (gideon_hoh_fx:884, a late Gideon HoH timer, the Polish thread's gideon-lambda), down from 13. The other 12 were traced by a debug copy with site prints (tools/py/dbginst.py, never committed) to warden_pit:1475 and warden_fight_standin:1133. | none |
| 990e9982 | warden-fight 5c786c6e (take tool only: --fxdump/--fxhide walk into the 3D world under View, a SubViewportContainer; only the HUD's CanvasLayer is skipped). No conflicts. **Pushed 2026-12-28** with 085754d5. |
| ece1a473, 68935283 | (commits on warden-nb, **shared shader for next-build**) shaders/particle_mix.gdshader: on Compatibility and Mobile a mixed puff fades out over 0.25 m of world height above the floor plane (y 0), passed from the vertex, so a puff centred at the floor no longer shows a hard straight cut where the floor hides its lower half (the GL dark disc at the Warden's unbind: his crater dust, WardenPool_crater, 0.5 m puffs at y 0.2). Only for a particle whose own centre (MODEL_MATRIX[3].y, per particle) is above -0.3 m; below -0.5 m full alpha (eased between), so dust or ash falling past the Pit's rim doesn't vanish at floor level. Forward+ keeps its soft-particle path, unchanged. Proof (builds warden/final/fx_glfade_*): GL before fx_gl2 / after fx_gl3, the abyss puff fx_ab (floor hidden), D3D12 fx_dx3; no SHADER ERROR on GL or D3D12. Headless combat_fx,vfx_,particle,dust,effects: 450 ok, 2 FAIL, both not from this change: vfx_ravus's hidden-mark check passes alone on base and tip; vfx_abbess's trail check (farthest <= 0.65 m) is timing-flaky, failing on the base 990e9982 too (0.80, 0.84 m; one base pass at 0.63). |
| 085754d5 | warden-fight bd3839d7 (take tool only: then.abyss, the slam dust with its centre 2 m under the floor). No conflicts. **Pushed 2026-12-28.** |
| 8992e118 | warden-fx e612e622 (floor_drop's falling grit and dust ring under named nodes, WardenDropFall / WardenDropDust, for the take's --fxhide) | none |
| 3923610e | warden-fight 0c70898f (take tool only: --fxhide takes several hide sets, A,B+C+D: __hid0, __hid1...) | none |
| 057a58c0 | warden-fx 3a8fbd28 (floor_drop: each emitter made on a holder already standing at its spot, so no stray first puff at the Pit's middle: the GL black blob at the unbind) | none |
| b57a570d | warden-fx 71528df5 (link_burst placed before it enters the tree) | none |
| db3680cd | **effects-origin-nb e4293a39** (next-build 1b80bde0 + SHARED change 2) | tests/run_tests.gd, 2 blocks, see SHARED change 2 |
| f3937f71 | warden-fight d18e8095 (take tool only: then.far, shared dust and a burst made on the world 6 m off the hero) | none |
| 2c5c64f0 | warden-fx 0686a812 (BurdenWeight's falling ash passes Vector3.ZERO; floor_drop's note) | none |
| 579de88f | **effects-origin-nb c6d1d793** (the ZERO callers: motion.gd x4, dawn_arc.gd, pickup.gd, player.gd, effects.gd doc). **Pushed 2026-12-28** after t55 (effects_origin, props, olivier_kit_fx, stamina_casting, gideon_drops, clarity, vfx_olivier, vfx_inquisitor, warden_fx_*, warden_hooks, warden_bar2, warden_win): ALL TESTS PASSED, 567 ok, 0 script errors | none (player.gd auto-merged) |
| 40454ec0 | warden-fight e3d44364 (pre-READY review fixes: spoils claimed before the Hall, Duskbinder given on claim; no second torch per Dark; creeps cut; one set of Swallows islands; one Pit Charge furrow and its drag stopped; the Balance levels off and goes; scheduled blows called off by end_moves or a set piece; lethal bursts held under the Swallows and Tithe lines; a failed Tithe ends Fallen Oath; co-op: Face the Warden and console warden off, remote copies idle; tests warden_review) | tests/run_tests.gd group list: ours, with "warden_review" added after "warden_keepers" |
| dbc9171f | warden-fx 5e7b5863 (review fixes: the bitten Binding Chain reeled home; the thrown Balance tips, no second model; emitters placed before they enter; BurdenWeight's ash amount at steps; weakrefs in Cage and hook_back; DarkOfPit scan every 0.5 s; his Gideon cracks in his group; Duskbinder floor_foe on valid states only; **SHARED change 3** in combat.gd) | none |
| 1d25da98 | warden-nb's own commit: particle_mix's GL fade over min(0.25, the quad's half-height) (SHARED change, narrowed) | - |
| 9666db73 | warden-nb's own commit: **SHARED change 4**, BossGemFx.boss_color warden_pit | - |
| 18dae5f1 | warden-fight f6cd83e7 (spoils with no room in the bag or the stash come along and lie beside him in the Hall; never held in the Pit) | none |
| 0b7af19b | warden-fight cc766217 (warden_review: a bitten Binding Chain is his chain plus the Bound's floor tether, 2 each cast). **Pushed 2026-12-28.** Results:<br>- t58a on 18dae5f1 (warden, duskbinder): 1 FAIL, in the test's count only (fixed by cc766217), 0 script errors.<br>- t58b on 18dae5f1 (wk_, boss, break_meter, slams, stagger, miniboss, effects_origin, combat_fx, coop_rules): ALL TESTS PASSED, 0 script errors, Godot exited with no crash line.<br>- t59a on 0b7af19b (warden_review, warden_drops, warden_win): ALL TESTS PASSED.<br>- Stills (builds d0dda553, warden/final/review_*): GL and D3D12 crater puff and abyss, GL before at dbc9171f (fx_gl6b, fx_ab6b), the D3D12 bar-2 game-camera set (Dark, Snuff, Tithe, win); no SHADER/SCRIPT ERROR.<br>- rj_* joint sets reviewed full size (39 sheets): no faults. | none |
| b4939c2a, ff8cee88, 799a6825 | warden-fight 041b4dbf + 8ec7c2da + 0e5bd6cd (main's review_* list: the Blood Tithe's posts, ~12 m out and off the screen at zoom 8, get ember chevrons at the play area's edge pointing to each unbroken one (scripts/world/warden_post_marks.gd, preloaded, no class_name; its .uid); at the win he turns side-on to the camera as he kneels, so his folded legs read; "The Warden kneels. He lives." moves into the objective (it sat on his drops' floor labels); take-only then.post, --gem, --fxhide by shader file) | none |
| 35e2482a, ca9ba59a | warden-fx 82087580 + c6ef0bfc (duskbinder_carry reads the swinging head over 0.75 s: one instant caught it mid-swing, 0.31 m ahead, -0.01 m right, a FAIL in t61b; 0.53 and 0.66 m right in the runs before; c6ef0bfc renames its new local, a parse error). **Pushed 2026-12-29** after t63a on ca9ba59a (warden, duskbinder): ALL TESTS PASSED, 0 script errors. Earlier this round: t60a/t61a warden_review (the chevrons, the kneel side-on, the win line) passed; t60b passed. Watch: the carry check's window mean read 0.20 m to his right against its 0.2 m line, so it may still flake; if it does, judge the farthest right over the window, or lower the line to 0.1 | none |

## SHARED change: shaders/particle_mix.gdshader (warden-nb ece1a473 + 68935283), for the build thread

- **What:** every mixed (blend_mix) particle puff in the game, on **OpenGL / Compatibility and Mobile only**, fades out over 0.25 m of world height above the floor plane y 0. The height is passed from the vertex as a varying.
  - A puff that sits on the floor no longer shows a hard straight cut where the floor hides its lower half. The cut used to show as a dark half-disc at the Warden's unbind, and as the bottom of any floor dust.
- **Forward+ is identical:** its soft-particle path is untouched, byte for byte.
- **Scope: all of particle_mix's users,** not only the Warden. That covers Effects.dust, dust_ring and every mixed puff that the shared Effects code and the bosses' fx make.
- **Abyss gate:** the fade applies only while the particle's own centre (MODEL_MATRIX[3].y, per particle) is above -0.3 m.
  - Below -0.5 m a particle keeps full alpha, eased in between.
  - So dust or ash falling past the Pit's rim, into the dark, doesn't vanish at floor level.
- **Limit: y 0 only.** Puffs on raised floors (stairs, platforms, bridges) still get the hard cut on GL.
  - A per-room floor height would cover them: a global uniform, or a per-material floor_y.
- **Proof** (builds **d05105c7**, warden/final/fx_glfade_*):
  - GL before fx_gl2 / after fx_gl3;
  - the abyss puff with the floor hidden, fx_ab;
  - D3D12 fx_dx3 (unchanged);
  - no SHADER ERROR on GL or D3D12;
  - headless effects groups: no new failures (see the ece1a473, 68935283 row).
- **Narrowed 12-28 (warden-nb 1d25da98, the pre-READY review):** the fade runs over the smaller of 0.25 m and the quad's own half-height (`floor_fs = clamp(abs(VERTEX.y) * length(MODEL_MATRIX[1].xyz), 0.005, FLOOR_SOFT)`, a varying; `soft = smoothstep(0.0, floor_fs, floor_h)`). A small spark or ember near the floor (a few cm across) had kept only a sliver of its alpha over the full 0.25 m; a big puff fades as before. GL only, like the rest. Proof: GL and D3D12 crater (fx_gl6, fx_dx6) and abyss (fx_ab6, fx_abd6) stills, and the same GL stills before it at dbc9171f (fx_gl6b, fx_ab6b).
- **Warden-only, corrected 12-28:** the near-black blob beside the hero at the unbind on GL was **not** the crater dust and not this shader. It was the floor drop's ten Effects.dust, each leaving its first puff at the Pit's middle (see SHARED change 2). The crater-dust change once noted here was dropped and never pushed. warden-fx 3a8fbd28 makes the floor drop's emitters on holders that already stand at their spots.

## SHARED change 2: Effects placed before they enter the tree (effects-origin-nb e4293a39), for the effects and build threads

- **Branch:** `effects-origin-nb`, on next-build 1b80bde0. Merged into warden-nb as db3680cd and 579de88f.
  - e4293a39: the fix and the test.
  - **c6d1d793, a follow-up:** callers that place the node on its parent themselves pass Vector3.ZERO (see below).
- **In next-build:** next-build is c6d1d793 (both commits; 289 ok, 0 FAIL on the build thread's side).
- **Review:** e4293a39 was reviewed and passed by the effects thread (add_at and the ZERO carrier path both OK; 193 ok on its own tree), and handed to the build thread by them. **warden-nb carries it until next-build has it.**
  - The follow-up c6d1d793 came after their pass, from a fresh review here. It needs the same path: the effects thread, then the build thread.
- **Cause:** a CPUParticles3D that enters the tree emitting fires its first particles at once (its NOTIFICATION_ENTER_TREE runs `_update_internal()` when time is 0), wherever it stands then.
  - The shared Effects called `parent.add_child(p)` and only then set `p.global_position`.
  - So every burst, dust, sparks, debris, flame and embers made on the world left a stray particle at the world's origin, a room's middle.
  - It showed at the Warden's floor drop: ten dark Effects.dust puffs, drawn squared on GL, stacked into a near-black blob beside the hero (a dark haze on D3D12).
- **Fix:** `Effects.add_at(parent, node, pos)` sets the node's position before `add_child`.
  - For an in-tree Node3D parent, the position is `to_local(pos)`.
  - Otherwise it is pos as given: local to a parent not in the tree yet (projectile trails), or world space under a plain Node.
  - Emitting still starts on. Nothing switches to `emitting = false`.
  - The final transform is identical to before (`global_position = pos` after add_child gave the same local origin).
- **Vector3.ZERO keeps the old path.** Many callers pass ZERO and place the node on its parent themselves right after: Effects.trail, hand flames, orbs, ElementFx's pulls and rings, BuffAuras, SwingPose, FlameBody, MadeleineLook, and Effects.embers/flame on a hand.
  - Placed at the world's origin first, those would have **gained** a stray there.
  - So `_particles` with pos == ZERO adds the node first, as before, and it enters on its parent's origin.
- **c6d1d793:** seven callers passed a spot in the parent's own space and then set `p.position` to it: Motion.splash (drops and mist), wax_beads, wax_drops, DawnArc.charge_glint, Pickup's cursed falling embers, and the player's charge embers (player.gd:1227).
  - With add_at that spot is read as world space, so the node entered near the world's origin and its first particle was born there.
  - wax_drops was the bad case: its only drop, lasting 4 s, landed in the room's middle.
  - They pass Vector3.ZERO now, which is the old path. `_particles` documents the rule.
  - Found with a scan for any `Effects._particles/embers/flame/debris/trail` result that is re-placed within 15 lines with a non-ZERO spot.
  - The rest of the scan's hits pass a true world spot (luvart_look.gd:550, sins.gd:789/797, player.gd:2577), so they are fine.
  - On warden-fx, BurdenWeight's ash (warden_fx.gd:1741) is fixed the same way (0686a812).
- **Follow-ups, open:**
  - **Make the Warden fight co-op aware (warden-fight, next round).** For now "Face the Warden" (WardenFight.can_challenge) and the console's `warden` are off while co-op is live, and a guest's copy of him (WardenPit.remote) runs none of his fight, only its clip events to the looks. Still to do: the party into the Pit together, the set pieces' checks over every hero (most already loop Coop.heroes), his reset on a co-op wipe, his drops through CoopLoot.
  - **Co-op guests' Duskbinder "down" (warden-fx + shared net).** A guest's down blow throws only the guest's own copy of the mob; the host's mob is not floored and gets no extra Break. Forwarding it needs a new field in CoopEnemies.hit_react's "r" row (the down time and the boss_break share), a handler in `_on_react` on the host, and the flag in Combat.hit's info for the guest's blow: three files, two of them shared, so it is not in this round.
  - **WardenSound.stop_events can't cancel a line already handed to Sfx.say** (warden-audio + shared Sfx). Its own delayed lines are cancelled (`_epoch`), but Sfx.say waits up to 4 s for another voice to finish and then speaks regardless. A cancel in Sfx.say (an epoch it checks after its waits) would fix it for everyone; warden_sound's tests lean on Sfx._said, so it is left to the audio thread. The stand-in has the same limit.
  - **The review_* frame 08 flat beige ellipse under the Iron Gate gem = stock, not Warden/Pit.** It is the painted floor pool of `PaintedFx.ray` (the LIGHT_RAYS picture, fx_sprite.gdshader, 2.5 s), drawn by the stock `BossGemFx.drop_glory` under **every** boss gem drop. Proof: builds 1c14adcb, warden/final/review2_04 (rv_r3: `--gem --fxhide=fx_sprite` hides that one node and the ellipse goes, nothing else changes). For the effects thread: Gideon's own drop already leaves that pool out (`BossGemFx.sun_column`: the rays fade out above the floor); drop_glory could use the same column for every boss.
  - **The review_21 flat red hero = stock hurt flash, on AMSA's later list, not Warden/Pit.** (Player.hurt's `model.flash(Color(1, 0.15, 0.1), 0.15)`: CharacterModel's hit_flash overlay, game-wide.)
  - **Console `kill` on the Warden now steps through his set pieces:** The Pit Swallows, then the Unbound, then the Blood Tithe, then the kneel (each lethal burst is held under the next set piece's line until it has begun). Main accepted this.
  - **The first particle has default settings.** At ENTER_TREE it is born before the caller sets one_shot, shape and velocities, so it uses the defaults. It is in the right spot now. A central guard is offered to the effects and build threads, their call: `speed_scale = 0` before add_child, restored on `tree_entered` (one-shot). The first particles then come one frame later, with the caller's final position and settings, whatever the caller's convention.
  - **Warden-only (warden-fx floor_drop):** its spot holders and the WardenDropDust ring are not in WardenFx.GROUP. A stop_all (restart) within about 1.2 s of the unbind leaves the ring's dust visible for at most about 1 s; the holders free themselves by 2.3 s. Left as is: adding them to the group changes the `_live` counts the warden_fx tests read.
- **Sites fixed (all with the add-then-place order):**
  - effects.gd: `_particles`, `debris`;
  - aria_fx.gd:350;
  - element_fx.gd:920 (`shatter`) and :1948 (the glitch blocks);
  - element_hit.gd:180 (`_burst`);
  - hit_fx.gd:138 (`_solid_burst`);
  - painted_fx.gd:323 (`_emitter`);
  - olivier.gd:218 (the ink);
  - weapon_coat.gd:308 (the shards).
  - On warden-fx (not in this branch): warden_fx.gd `link_burst` (71528df5), and `floor_drop` on holders (3a8fbd28).
- **Not fixed here:**
  - **gideon_hoh_reads.gd:248** has the same order (its rain particle, `world.add_child(p)` then `p.global_position = ...`). It is left for the Polish thread, which is working in the Gideon files (gideon-lambda). The fix is one line: `Effects.add_at(world, p, Vector3(at.x, RAIN_TOP, at.z))` in place of the two.
  - olivier_pusher.gd:49 and infinite_portal.gd:32 are not particle nodes (an enemy and a portal). Nothing to fix; the portal's own Effects.burst/ring are covered by `_particles`.
  - Particle scenes that are instanced and then placed after add_child were not scanned. The scan covered only `CPUParticles3D.new()`/`GPUParticles3D.new()` in scripts/.
- **Test:** `effects_origin`, in run_tests.gd: the group-list entry after "vfx_orphans" and `_test_effects_origin` just before `_test_vfx_orphans`. Headless it reads the spot each node stands on as it enters, from the parent's `child_entered_tree`, which is sent after the node's own ENTER_TREE. The parent is offset and turned. Checks:
  - a control in the old order enters on the parent's origin;
  - Effects.dust, burst, sparks, debris, flame and embers, ElementFx.shatter, HitFx._solid_burst, ElementHit._burst and PaintedFx._emitter each enter on their own far spot and stay there;
  - Effects.trail and a ZERO flame on a far carrier enter on the carrier;
  - a parent not yet in the tree keeps the spot as local.
  - (CPUParticles3D.capture_aabb reads the multimesh AABB from the RenderingServer, which is empty headless, so particles are not read one by one.)
- **Merge into warden-nb (db3680cd):** one conflict, tests/run_tests.gd, from next-build's ScriptErrorLog against warden-nb's frame stat. Kept both: `_errlog`/`_only` and `_frame_stat`/`_note_frame`, and `_ready` adds the logger and then connects `_note_frame`. The group list is ours (it has "wk_pit_moon") plus `_errlog.test = t`.
- **Proof** (builds **38a29934**, warden/final/fx_origin_*):
  - **01, the Warden's unbind, same frame:**
    - GL before (fx_gl4): the near-black blob beside the hero.
    - GL after (fx_gl5, floor_drop on holders): gone. The luminance column at the world origin goes from 0 to 23–26.
    - D3D12: before (fx_dx4) a dark haze; after (fx_dx5) gone.
  - **02, then.far** (four Effects.dust and a burst made on the world 6 m off):
    - GL before (fx_far0, take at a throwaway warden-nb b57a570d + the take tool, not pushed): dark strays at the world origin, right of the hero. Column 3–8.
    - GL after (fx_far1): clean, 16–24.
    - D3D12 after: fx_farx.
  - 10–15 are the full stills.
  - No SCRIPT/SHADER ERROR in any of these runs.
- **Tests on warden-nb f3937f71** (the take tree, imported first):
  - **teo** (effects_origin, combat_fx, vfx_, particle, dust, effects, fire, skill_looks, slams, remains, weapon_coats, wall_debris, olivier_kit_fx, third_circle_rain): 575 ok. effects_origin passed 4/4.
    - 1 FAIL: vfx_abbess's crozier trail timing (farthest 0.88 m). It is not touched here: AbbessFx's CrookTrail is its own ribbon. It also failed on the base 990e9982 (0.80, 0.84) and passes there at 0.63: a timing flake.
    - 0 script errors. Godot exited with no crash line.
    - Exit leak warnings "2 ObjectDB instances / 1 resource": the same in the earlier tfx run.
  - **twfx3** (warden_fx_*, warden_hooks, warden_bar2, warden_win): ALL TESTS PASSED, 128 ok, 0 errors.
- **Not run:** effects-origin-nb on its own tree. Taking the take tree off warden-nb would mean two full imports. Its 9 files are byte-identical in warden-nb, except run_tests.gd's merge resolution above.

## SHARED change 3: scripts/combat/combat.gd, Duskbinder's extra Break (warden-fx 5e7b5863), for the build thread

- **The one line** (Combat.hit, the hook warden-fx added for Duskbinder):
  - was `Duskbinder.on_hit(player, w, enemy, opts)`
  - now `Duskbinder.on_hit(player, w, enemy, opts.merged({"stagger": points}, true))`
- **Effect:** a Duskbinder "down" blow on a Guardian or boss (which is never thrown down) fills its Break meter by `boss_break - 1` (0.5) times the points Combat.hit just added: those include the crit multiplier and the forge's Sundering bonus. Before, the extra was a share of the move's bare points, so a crit or a forged Duskbinder gave less extra Break than its own blow. Nothing else reads the merged dictionary; `opts` itself is unchanged.
- **Scope:** only Duskbinder's blows (the line sits under `if w.def.has("duskbinder")`). No other weapon, no other path.
- **Test:** duskbinder_moves checks the extra on a Break meter (`StaggerMeter` on the dummy: value == 10 x (boss_break - 1)) and that combat.gd hands on `points`. Run with the boss/break groups (t58b: boss, break_meter, slams, stagger, miniboss).

## SHARED change 4: scripts/combat/boss_gem_fx.gd, the Warden's drops in his own colour (warden-nb 9666db73)

- `BossGemFx.boss_color` gains `"warden_pit": return EMBER.darkened(0.35)`. His gem drop's glory (the ray, the ring, the sparks: BossGems.spawn_drops) was the holy gold every boss without a case falls back to (HOLY). No other boss changes.
- On warden-nb, not warden-fx: boss_gem_fx.gd is next-build's file and warden-fx's copy of it is older.

## Lights to re-check when the shared Cinematic ambient fix lands (graphics thread)

- **The Warden fight's lava uplight** (`WardenFight.UPLIGHT`, scripts/world/warden_fight.gd) is 0.35 on every renderer. energy_fplus = energy, so 01ec8837's 1.5 is replaced by bc24e499.
  - The 2026-12-25 same-moment sweep (0 to 1.5, D3D12 Cinematic and Standard vs OpenGL; builds warden/final/light_sweep/) showed that no under-floor value brings Cinematic to OpenGL's look.
  - The light sits under the floor, so it lights only the cracks (hot spots past 0.6) and no face of a fighter that looks up.
- **The WK Pit's dark-half lights** (pit_dark_light.gd, af5dcb71) were taken out in bc24e499 for the same reason.
- **The real gap is the floor's base light round the fighters on Forward+ Cinematic:** OpenGL draws a warm pool there, Cinematic crushes it.
  - It is being fixed in the Pit itself (pit_look.gd brazier reach and soft fills, wk_pit_fwdplus).
  - When that or the shared ambient fix lands, re-shoot the bar-1 and WK Split frames against OpenGL. Raise the uplight only if a fighter then still reads as a black cutout where OpenGL shows him.

---

# Warden take tree: merge notes

The takes AMSA sees are filmed from a local take-only tree. Nothing in it is pushed.
These notes list every conflict in that tree and how it was resolved, so the real merge into story-systems comes out the same.

- Tree: `E:/DoH_work/warden_fight/take`, local branch `wf-take`.
- Patches: `E:/DoH_work/warden_fight/merge_notes/` (copied here under `warden/merge_notes/`).
  - `<merge>_remerge.patch` is `git show --remerge-diff <merge>`. It shows the conflict markers git wrote and the exact lines that replaced them, so it is the resolution only.
  - `<merge>_resolved_vs_ours.patch` is `git diff <merge>^1 <merge> -- <conflicted files>`. It shows the whole result of each conflicted file against the side it was merged into.
- To reproduce a merge: run the same merge, then make each conflicted file match the `+` lines of its remerge patch.

## The merge chain (first parent first)

| # | Merge commit | Merged in | Tip | Conflicts |
|---|---|---|---|---|
| 0 | 39aeffcb | warden-fight (start of int) | 39aeffcb | |
| 1 | 9046d0ea | origin/warden-body | 599efa23 | none |
| 2 | fe29104e | warden-fight | 1b957390 | none |
| 3 | ead70ad1 | origin/warden-fx | 7fc5a139 | 1 file |
| 4 | 83834f6b | origin/warden-audio | 0403ab80 | 1 file |
| 5 | 768b543f | origin/wk-pit-fwdplus | 7db601b4 | 6 files |
| 6 | deda571d | origin/next-build | 80dbfd11 | 12 files |
| 7 | 2a68bf91 | origin/wk-pit-fwdplus | 6e7b2378 (the D3D12 audit; replaces a6c2b51e) | 1 file |
| 8 | deb1b643 | origin/warden-body | b586131f (READY: mob_models warden_pit "ground" walk 0.90, run 2.6) | none |
| 9 | 9947408d | warden-fight | 628a8d2f (fist throw, take --joints / event.unbind / event.win, test warden_keepers) | 1 file |
| 10 | 4e2ab214 | warden-fight | 2687c535 (his clips steered onto their hits) | none |
| 11 | 681199b7 | warden-fight | 72401dda (review fixes) | none |
| 12 | 785f918b | wk-pit-fwdplus | 30455c9f (Pit light shafts on Forward+ back to the OpenGL look; shaders/pit_shaft.gdshader only) | none |
| 13 | a31a077f | wk-pit-fwdplus | f818668b (Forward+: shafts toned down further, the Oath burst disc alpha fixed; pit_shaft.gdshader, twilight_oath.gd, wk_fight_take.gd) | none |
| 14 | fb0b4293 | warden-fight | 247f405c (warden_body test: the hero untouchable through the split part) | none |
| 15 | ccab5b36 | wk-pit-fwdplus | cbc9e8fa (vertex_color_is_srgb on the WK waves, gap marks, Twilight halves, Eclipse wisps; lint rules; wk_fight_take --still --fx) | none |
| 16 | 7568e3cd | warden-fx | 747c9c0b (vertex colours as sRGB on both renderers, _vc_mat) | none |
| 17 | 93d862f2 | warden-fight | e8ea0f1c (tests on the merged build: Shackles after a knock-down, the hum as a loop, the hit check on slow frames) | none |
| 26 | bead7a1a | warden-fight | 01ec8837 (the Warden's Pit uplight on Forward+, value pending the sweep) + 6375bcc6 (take: --uplight=sweep) | none |
| 25 | e92917cf | warden-fight | 19afd3d8 (Sinking Step: the rise clip steered onto its hit, waiting there on a long frame) | none |
| 24 | 40508397 | dx12-swing (shared fixes, waiting on AMSA) | 0cde79b6 (swing arc, weapon trail and painted floor marks: sRGB on Forward+; 64 files, scripts, shaders, one tscn) | none |
| 23 | 65b79072 | warn-fwdplus (shared fixes, waiting on AMSA) | f64aeb63 (floor warnings: exposure taken back on Forward+; telegraph.gdshader) | none |
| 22 | efe74cbe | fx-colour (shared fixes, waiting on AMSA) | 8526da67 (floor marks: exposure taken back on Forward+; enemy.gd, ground_mark, particle_add, particle_mix) | none |
| 21 | c82f0fbb | warden-fight | 53df30c9 (test runner: the run's slowest frame printed at the end) | none |
| 20 | 1c1f62c2 | warden-fight | 5447e50e (a wind-up clip at its hit before the blow waits there, never played on into his walk) | none |
| 19 | 7f86a49f | wk-pit-fwdplus | 741e099a (wk_pit_d3d_lint lets through pit_glow's noise_tex and warden_fx's drop_more: data, not colours; tests/wk_pit_tests.gd only) | none |
| 18 | 63c7f1d3 | warden-fx | 60d7bddb (warden_fx_tests.gd:427 typed: the parse error that stopped run_tests compiling) | none |

Rows 1 and 2 are the int tree (`E:/DoH_work/warden_fight/int`, branch `wf-int`), where the fight is tested on the real body. The take tree branches off it at fe29104e.

The int tree gets merges 8 and 9 too (after its running test chain); there they merge without conflicts (int has no next-build).

All the warden branches fork from story-systems 62fac421. wk-pit-fwdplus and next-build fork from story-systems cbf8497e. That is why merges 5 and 6 bring in story-systems' newer work: Sun Sigil and Gideon's drops in merge 5; Circle 4, Compound Interest and the impact pass in merge 6.

---

## Merge 3: warden-fx into the fight (ead70ad1)

### tests/run_tests.gd
- **Conflict:** warden-fight vs warden-fx. Both appended to the group list and added a dispatch branch at the same spot.
- **Resolution:** keep both.
  - The list keeps the fight's warden_* row, ending `"warden_console", "warden_body",`, then warden-fx's two rows, ending `"duskbinder_carry"]:`.
  - The dispatch has `WardenFightTests.GROUPS` first, then `WardenFxTests.GROUPS`, then `DuskbinderTests.GROUPS`.
- **Patch:** `ead70ad1_remerge.patch`

## Merge 4: warden-audio (83834f6b)

### tests/run_tests.gd
- **Conflict:** the result of merge 3 vs warden-audio. warden-audio appended `"warden_sound"` to the wk_gem row and added its own dispatch branch.
- **Resolution:** keep both.
  - `"warden_sound"` goes at the very end of the list: `..., "duskbinder_carry", "warden_sound"]:`.
  - `elif t == "warden_sound": await WardenSoundTests.run(self, t)` goes after the Duskbinder branch.
- **Patch:** `83834f6b_remerge.patch`

## Merge 5: wk-pit-fwdplus 7db601b4 (768b543f)

Every conflict here is the Warden's Iron Gate (warden-fx, warden-fight) against Gideon's Sun Sigil (story-systems cbf8497e, through the pit branch). Both are kept everywhere.

### data/codex.json
- **Resolution:** union. `"iron_gate": "He kept the Pit's gate..."` comes first, with a comma added, then `"sun_sigil": "Two weeks on that field..."`.

### data/gems.json
- **Resolution:** union. The `"iron_gate"` entry comes first, then the `"sun_sigil"` entry.
- **Order matters:** `BossGems.all_ids()` follows gems.json key order. After merge 6 the order is compound_interest, eclipse, iron_gate, sun_sigil.

### data/items.json
- **Resolution:** union. `"duskbinder"` comes first, then `"dawnbreaker"`.

### scripts/combat/boss_gems.gd (4 blocks)
1. **Header doc:** both paragraphs kept. The Warden's iron_gate paragraph comes first, then Gideon's sun_sigil paragraph.
2. **Constants:** the fight's version, with Sun Sigil added and the pit side's new constant appended:
   ```gdscript
   const SKILLS := ["butchers_fork", "horn_rush", "great_seal", "false_halo", "forced_ascension", "eclipse", "iron_gate", "sun_sigil"]
   ICONS := {... "eclipse": "eclipse", "iron_gate": "iron_gate", "sun_sigil": "sun_sigil"}
   const ONE_FIGHT := ["whole_knight", "warden_pit"]
   const BOSS_NAMES := {"warden_pit": "the Warden of the Pit"}
   const UNPARRIABLE := 1.0e7
   ```
   `ONE_FIGHT` and `BOSS_NAMES` are the fight's. `UNPARRIABLE` and its comment come from the pit side.
3. **reset():** the fight's `end_iron_gate(p)` and `iron_gate_cast` lines are kept, and the fx list gains the pit side's key:
   `for k in ["fx_berserk", "fx_edict", "fx_defiance", "vigil_fx", "sigil_fx"]:`
4. **cast() and the section bodies:** keep both.
   - The match gets both `"iron_gate": _iron_gate(p, gem)` and `"sun_sigil": raise_sigil(p, gem)`.
   - The Sun Sigil section (pit side) comes first, then the Iron Gate section (fight side).

### scripts/player/player.gd
- **Resolution:** both conditions on the shock check:
  `if state == State.DEAD or is_invulnerable() or _shock_immune > 0.0 or time <= 0.0 or is_down() or BossGems.parrying(self):`

### tests/boss_gems_tests.gd
- **Resolution:** the id check becomes `BossGems.all_ids() == ["luvarts_tether"] + ALL + ["sun_sigil"]`. Merge 6 rewrote this line again, so use merge 6's version.

**Patch:** `768b543f_remerge.patch`

## Merge 6: next-build 80dbfd11 (deda571d)

### data/attacks.json (weapon feel)
- **Conflict:** the fight-side Duskbinder row vs next-build's impact pass, which raised every weapon's kick.
- **Resolution:** next-build's whole table, plus the Duskbinder row with its kick raised:
  ```json
      "twilight_oath": { "weight": 0.75, "whoosh": "swing_axe", "db": -2.0, "hitstop": 1.25, "shake": 1.3, "kick": 0.24 },
      "duskbinder": { "weight": 1.0, "whoosh": "swing_duskbinder", "db": -1.0, "hitstop": 1.45, "shake": 1.55, "kick": 0.34 }
  ```
- **JUDGEMENT CALL (take tree only, the coordinator agreed):** Duskbinder's kick goes from **0.16 to 0.34**.
  - Before, it sat just above the greatsword's 0.14. next-build raised the greatsword to 0.3, so Duskbinder (weight 1.0, the heaviest) stays just above it.
  - In the real merge, use 0.34 unless the Duskbinder owner says otherwise.

### data/guardian_sounds.json
- **Conflict:** warden-audio added `"warden_pit"` at the end of the guardians dict. next-build added the Circle 4 guardians (gilded_calf, avarice_waster, madame_usury, ...) at the same spot.
- **Resolution:** union.
  - Done as a three-way merge of the parsed JSON, written back with `json.dumps(indent=1, ensure_ascii=False)`, which is the file's own format.
  - Key order is next-build's, with `warden_pit` placed after the key it followed on the fight side.
  - No key was changed by both sides.

### data/mob_models.json
- **Resolution:** union. The whole `"warden_pit"` entry (warden-body) is closed with `}` and `},`, then next-build's `"madame_usury"` entry and the ones after it.

### data/sounds.json (2 blocks)
1. **Voice limit counts:** next-build's two lines, with a comma added, then the Warden's line:
   ```json
       "gd_step": 3, "gd_cloth": 2, "gd_whoosh": 2, "vox_": 2,
       "tal_step": 2, "status_": 2, "c4_coins_spill": 2, "c4_coin_hound_growl": 2, "c4_ledger_imp_giggle": 2, "story_whisper": 1, "wk_trophy_hum": 2,
       "wd_mace_whoosh": 2, "wd_mace_impact": 3, "wd_ember_burst": 4, "wd_cage_land": 3, "wd_cage_fall": 3, "wd_step": 2, "wd_keys": 1, "wd_torch_": 3, "wd_tithe_break": 3
   ```
   The fight side had `"wk_trophy_hum": 2` on line 1; next-build moved it to the end of its line 2.
2. **Ranges:**
   ```json
       "story_whisper": 9.0, "c4_": 24.0, "status_": 18.0, "vox_whole_knight_": 60.0, "wk_flood_": 60.0,
       "vox_warden_": 60.0, "wd_": 45.0, "wd_swallow_": 70.0, "wd_floor_drop": 70.0, "wd_dark_fall": 70.0, "wd_torch_": 60.0, "wd_tithe_": 60.0, "wd_shadow_creep": 50.0
   ```

### data/voice_cast.json
- **Resolution:** union. The fight's `"warden_fight"` and `"warden_hall"` lines, then next-build's new voices.
- **DUPLICATE DROPPED:** both sides had `"whole_knight": "=gideon_hoh"` with the same value. The second copy, from next-build's block, was removed.

### data/voice_lines.json
- **Resolution:** union. The Warden's lines first, then next-build's new lines (the journals, the chatter).
- **DUPLICATE DROPPED:** both sides had `"Half of me kept your house. Half of me kept the Pit. Both of me remember you.": "voice_whole_knight_bark"`. The second copy, at the very end of the file, was removed, and the comma on the line before it was taken off.

### scripts/combat/boss_gems.gd
- **Resolution:** next-build's lists, with Iron Gate added:
  ```gdscript
  const SKILLS := ["butchers_fork", "horn_rush", "great_seal", "false_halo", "forced_ascension", "eclipse", "iron_gate", "sun_sigil"]
  const BUFFS := ["behemoths_gluttony", "verriers_edict", "non_serviam", "vessels_vigil", "compound_interest"]
  const ICONS := {... "forced_ascension": "air", "compound_interest": "crit",
  	"eclipse": "eclipse", "iron_gate": "iron_gate", "sun_sigil": "sun_sigil"}
  ```

### scripts/net/coop_world.gd
- **Resolution:** both new forwarded calls:
  `if not m in ["take_damage", "take_fire", "shock", "root", "slow", "drag", "wind", "knock_down", "pay_hp"]:`

### tests/boss_gems_tests.gd (3 blocks)
1. **Constants:** next-build's lists with Iron Gate added, and the fight's `OWN_CHANCE` (with its comment) kept after them:
   ```gdscript
   	"false_halo", "vessels_vigil", "forced_ascension", "compound_interest", "eclipse", "iron_gate"]
   const BOSS := {... "compound_interest": "olivier", "eclipse": "whole_knight", "iron_gate": "warden_pit"}
   const OWN_CHANCE := {"iron_gate": 0.5}
   ```
2. **The id check:**
   `_check(BossGems.all_ids() == ["luvarts_tether"] + ALL + ["sun_sigil"], "the boss gems: three for each of the first three bosses, Olivier's Compound Interest, the Whole Knight's Eclipse and the Warden's Iron Gate, beside Luvart's Tether (and Gideon's Sun Sigil: GideonDropsTests) (%s)" % [BossGems.all_ids()])`
3. **The bosses loop:** `for boss in ["behemoth", "verrier", "luvart", "olivier", "whole_knight", "warden_pit"]:`

### tests/run_tests.gd (2 blocks)
1. **Group list:** next-build's new layout (its status_bar and fourth_circle row, the story rows, gideon_hoh_loco and the rest moved), plus one row at the end with every group only the warden side had:
   ```gdscript
   			"warden_hooks", "warden_kit", "warden_always", "warden_quake", "warden_binding", "warden_p1", "warden_p2", "warden_trophy", "warden_p3", "warden_bar2", "warden_win", "warden_death", "warden_gate", "warden_drops", "warden_console", "warden_body", "warden_fx_parts", "warden_fx_moves", "warden_fx_rules", "warden_fx_dark", "warden_fx_swallow", "warden_knockdown", "warden_iron_gate", "duskbinder_stats", "duskbinder_moves", "duskbinder_views", "duskbinder_carry", "warden_sound"]:
   ```
   next-build's last row now ends `"wk_gem_end",` instead of `]:`.
2. **Dispatch:** the warden branches (WardenFightTests, WardenFxTests, DuskbinderTests, WardenSoundTests) come first, then next-build's `elif t.begins_with("fourth_circle") or t == "olivier_floor": await FourthCircleTests.run(self, t)`.

### tools/character_fit/guardian_events.py
- **Conflict:** warden-body's `_WP`, `_WF` and `SPEC["warden_pit"]` vs next-build's `SPEC["avarice_waster"]` and the Circle 4 specs. Both were added after the same spec.
- **Resolution:** keep both. `SPEC["warden_pit"] = {...}` is closed with `}` and two blank lines, then next-build's block, then the shared closing `}`. The file parses.

### tools/voice/efforts.json (2 blocks)
- **Resolution:** union. Done as a three-way JSON merge in next-build's key order, written with `json.dumps(indent=1)`.
  - warden-audio's `"stagger"` and `"kneel"` go before next-build's `"heavy"` and `"flick"`.
  - No key was changed by both sides.

**Patches:** `deda571d_remerge.patch` (the resolution only) and `deda571d_resolved_vs_ours.patch` (the whole result of the 12 files).

## Merge 7: wk-pit-fwdplus 6e7b2378, the D3D12 audit (2a68bf91)

### tests/run_tests.gd
- **Conflict:** next-build's reorganised list (after merge 6) vs the pit branch adding `"wk_pit_d3d_lint"` to its old list.
- **Resolution:** keep next-build's list as it stands after merge 6, and add `"wk_pit_d3d_lint"` right after `"wk_pit_judgement"`. This is what the pit worker asked for.
  `..., "wk_pit_judgement", "wk_pit_d3d_lint", "wk_gem_drop", ...`
- **Check:** no group of the pit side's list is missing from the result.
- **Patch:** `2a68bf91_remerge.patch`

The rest of 6e7b2378 merged cleanly: wk_fx colours as Color, pit_look's fire colour, fog_disabled on the added cards, and the lint test in tests/wk_pit_tests.gd.

## Merge 8: warden-body b586131f (deb1b643)
No conflicts. It adds only `"ground": {"walk": 0.90, "run": 2.6}` to mob_models `warden_pit`'s tripo entry.

## Merge 9: warden-fight 628a8d2f (9947408d)

### tests/run_tests.gd
- **Conflict:** the result of merge 7 vs warden-fight. warden-fight added `"warden_keepers"` after `"warden_body"` on its own (old-layout) list.
- **Resolution:** keep the list as it stood after merge 7, and add `"warden_keepers"` right after `"warden_body"`:
  `..., "warden_console", "warden_body", "warden_keepers", "warden_fx_parts", ...`
- **Check:** no group of warden-fight's list is missing from the result.
- **Patch:** `9947408d_remerge.patch`

The rest merged cleanly: warden_pit.gd (the fist throw), warden_fight_take.gd, tests/warden_fight_tests.gd.

---

## Checks after the merges
- **JSON:** every data/*.json and tools/voice/efforts.json parses.
- **Duplicates:** a duplicate-key check found the two dropped above and no others.
- **No markers:** no conflict markers anywhere.
- **Python:** guardian_events.py parses.

## Changelog
- 2026-12-28: the pre-READY review fixes. warden-fight e3d44364 + f6cd83e7, warden-fx 5e7b5863, merged as 40454ec0 / dbc9171f / 18dae5f1 (one conflict: run_tests.gd's group list, ours kept and "warden_review" added after "warden_keepers"); warden-nb's own 1d25da98 (particle_mix narrowed) and 9666db73 (SHARED change 4). SHARED change 3 rides in with warden-fx. Follow-ups above: co-op aware fight, guests' Duskbinder down, WardenSound and Sfx.say, console kill.
- 2026-12-25: merges 1-7 (this file's first version).
- 2026-12-25: merges 8 (warden-body READY b586131f) and 9 (warden-fight 628a8d2f).
- 2026-12-25: merges 10-11 (warden-fight 2687c535, 72401dda), no conflicts.
- 2026-12-25: merge 12 (wk-pit-fwdplus 30455c9f, the shaft fix), no conflicts.
- 2026-12-25: merge 13 (wk-pit-fwdplus f818668b, softer shafts and the Oath disc alpha), no conflicts. Merged before the take import.
- 2026-12-25: merge 26 (warden-fight 01ec8837 + 6375bcc6), no conflicts.
  - Brings the take's uplight sweep and WardenFight.uplight_energy(): Forward+ gets UPLIGHT.energy_fplus, OpenGL stays at 0.35.
  - The value is set by the sweep (the lowest that brings D3D12 Cinematic to GL's look) before any film.
  - Only in the Warden fight: same 6 lights, no shadows, top faces unlit, Dark of the Pit dims it to 35%.
  - RE-CHECK LATER: the graphics thread's shared darkness fix (Cinematic ambient) may lift everything. When it lands on next-build, re-check energy_fplus against GL at the same moment (tools: --uplight=sweep, py/sweepmetrics.py) and lower it if it then reads too bright.
- 2026-12-25: merge 25 (warden-fight 19afd3d8), no conflicts. After wf31, before the films.
- 2026-12-25: merges 22-24, shared fixes, waiting on AMSA: fx-colour 8526da67, warn-fwdplus f64aeb63, dx12-swing 0cde79b6. No conflicts, no re-import (scripts, shaders, one tscn).
  - Merged local-only, so the D3D12 films show what ships, not the shared bugs (the hero's cream swing fans, pale painted element marks). warden_fx's colour self-switch covers all three.
  - They are not warden branches. In the real merge, take them from wherever AMSA lands them.
- 2026-12-25: merge 21 (warden-fight 53df30c9), no conflicts. tests/run_tests.gd gains `_frame_stat`, `_note_frame()` and one print before the result line. The real merge may meet other branches' run_tests edits: keep these lines as they are.
- 2026-12-25: merge 20 (warden-fight 5447e50e), no conflicts. After wf29, before the D3D12 takes.
- 2026-12-25: merge 19 (wk-pit-fwdplus 741e099a), no conflicts. Before wf29.
- 2026-12-25: merge 18 (warden-fx 60d7bddb), no conflicts. Before wf29.
- 2026-12-25: merge 17 (warden-fight e8ea0f1c), no conflicts. Found by wf25 on take, test-side only:
  - Shackles: next-build's Player.knock_down makes the Chain Hook overhead really knock the hero down, and his guard after it lets Shackles pass him by. The test now waits it out.
  - The trophy hum: warden_audio keeps loops (warden_loops) apart from cues (warden_cues), so the hum's id is looked up as a loop.
- 2026-12-25: merges 15-16 (wk-pit-fwdplus cbc9e8fa, warden-fx 747c9c0b), no conflicts; scripts and tests only, no re-import. Merged after the take import and wf24/wf26, before wf25 and every D3D12 take.
- 2026-12-25: merge 14 (warden-fight 247f405c), no conflicts. Found by wf24: with next-build's harder hits the hero fell in the split part of warden_body; the wipe restarted the split and freed the Warden half, so the test function stopped before its last check. Test-side only.

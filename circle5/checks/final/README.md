# Circle 5 FINAL CHECK: stills

Stills shot on 1633ef63 (code = e700a207); hand-off tip 1633ef63 (MERGE_NOTES only since e700a207).
They were shot in DoH_c5 itself, with no new import, on main's option (c) of 12-29. The take tree of e700a207 was not used: its import crashed (rc 139).
- The tip already carries next-build's Lighting keys (cine_lift etc.), so none were merged in for the takes.
- `git status` of DoH_c5 was the same before and after every run: only Godot's own .import/_Color.jpg rewrites and untracked files.

Run setup:
- Forward+ D3D12, 1920x1080, on a hidden desktop.
- c5 APPDATA (never AMSA's), c5 gate (c5_slot_ready), memcap 5.
- Every run rc 0 with 0 SCRIPT ERROR.
- Game camera: yaw 45, pitch 38.

## The stills
| file | what | made by |
|---|---|---|
| 01_5-1_start, 03_5-2_start, 05_5-3_start, 07_5-4_start, 09_5-5_start | each floor's start room, hero on the entry rune | Main `--scenario=fifth --floor=24/25/26/27/28 --quiet_ui=1` |
| 02_5-1_mud | 5-1, hero wading in the mud, Stained | Main `--scenario=fifth --floor=24 --what=mud --quiet_ui=1` |
| 04_5-2_soul | 5-2, hero beside a Drowning Soul ("Hold F, pull it out") | Main `--scenario=fifth --floor=25 --what=soul --quiet_ui=1` |
| 06_5-3_signal_tower | 5-3 Signal Tower: hero at the tower jetty, the signal fire lit | tools/c5_light_shots.tscn `--no-warmup --floors=tower,crossing` (tower_after.png) |
| 08_5-4_fouled | 5-4, hero at a fouled pool | Main `--scenario=fifth --floor=27 --what=fouled --quiet_ui=1` |
| 10_5-5_water | 5-5, the water half up | Main `--scenario=fifth --floor=28 --what=water --quiet_ui=1` |
| 11_5-6_mire | 5-6, the dark way into the Mire, as on this tip (x1, x2, h1 and 12 show the arena with the hero); floor r5 restyles the Mire in the follow-up | Main `--scenario=fifth --floor=29 --quiet_ui=1` |
| 12_5-6_mud_hand_hud | 5-6, hero in the Mire's mud, Stained, a Hand holding (HUD on) | tools/c5hand_take.tscn `--no-warmup` (hand_6_leg_yaw45_hud.png) |
| g1_washer | the Washer mid-fight: hero at the centre; the Washer is the hooded figure at his right, half behind him, under "WASHED"; a brute in front | Main `--scenario=miniboss --floor=24 --delay=1.5 --telegraph --quiet_ui=1` |
| g2_ragnar | Ragnar (RAGE bar) and the hero swinging | Main `--scenario=miniboss --floor=25 --delay=1.5 --telegraph --quiet_ui=1` |
| g3_phlegyas | Phlegyas with his pole and the hero swinging | Main `--scenario=miniboss --floor=26 --delay=1.5 --telegraph --quiet_ui=1` |
| g3b_crossing_phlegyas | the Crossing: hero mid-skiff, Phlegyas poling | tools/c5_light_shots.tscn (crossing_after.png) |
| g4_cantor | the Cantor and the hero swinging among the singers' rings | Main `--scenario=miniboss --floor=27 --delay=3 --telegraph --quiet_ui=1` |
| g5_furies_alecto | Alecto (torch) and the hero swinging; her sisters' bars at the top | Main `--scenario=miniboss --floor=28 --delay=1.5 --telegraph --quiet_ui=1` |
| g5b_furies_three | Alecto, Megaera and Tisiphone round the hero as the islands flood; the hero is at the bottom edge | tools/c5gub_shots.tscn `--no-warmup --guardian=furies --floor=28` (furies_010_flood_3.png) |
| h1_sullen_hand_hold_game, h1b_..._close | the Sullen Hand's hold on the hero's leg: at the game camera (yaw 45) the Hand cannot be seen (the hero just stands in mud); the hold reads in h1b, close | tools/c5hand_take.tscn `--no-warmup` (hand_6_leg_yaw45_game / _close) |
| x1_gressil_phase1 | Gressil phase 1: his swing's wind-up cone over the hero | tools/gressil_takes.tscn `--no-warmup --only=moves,phases,death` (swing_02_strike.png) |
| x2_gressil_phase2 | Gressil phase 2: the mud risen, Gressil and the hero | same run (phase2_79_mud_risen.png) |
| x3_gressil_death, x3b_..._cleared | Gressil's death at 1.4 s, then FIFTH CIRCLE CLEARED with his drops | tools/gressil_takes.tscn `--no-warmup --only=death` (death_t1.4 / t4.4) |
| c1_crossing_argenti | the Crossing with Filippo Argenti climbing the skiff | tools/c5_cross_shots.tscn `--no-warmup --take=spared` (spared_4_argenti.png) |
| e1_end_back_room | the end of Circle 5: the Merchant's back room, which plays first, before the card (see below) | Main `--scenario=end --floor=29 --quiet_ui=1` |
| z1/z2/z3_*_hero_zoom8 | the hero close, at zoom 8, on 5-1, 5-4 and 5-6 | Main `--scenario=fifth --floor=24/27/29 --zoom=8 --quiet_ui=1` |

To reshoot any still, from E:/doh_work/c5/c5flow2:
- Main stills: `bash jobs/flow2finalcq.sh <out>` reads final/s1_mainq.txt and final/s1_tools.txt.
- Retakes: `bash jobs/flow2finalr.sh <out>` reads final/r1_main.txt and final/r1_tools.txt.
- A single still: `$G --path E:/DoH_Projects/DoH_c5 --rendering-method forward_plus --rendering-driver d3d12 --resolution 1920x1080 -- --shot=<out.png> <args above>`. For a take tool: `$G ... <scene> -- <args> --out=<dir>`. Each run goes on the c5 APPDATA and through the c5 gate.

## Retakes, one each, after looking at every still at full size
- 01 to 03, first takes: the level-up and gem toasts covered the hero. All the main stills were then shot with `--quiet_ui=1`, which hides the toasts and banner and leaves gameplay unchanged.
- g1 Washer, one extra retake granted by main: take 3 (--delay=2.2 --quiet_ui=1) has the hero's gear-spin burst, a big white flash, over both of them, so the pack keeps take 2 (--delay=1.5): the hero at the centre, the hooded Washer half behind him at his right. Take 1 showed no Washer in sight. g2 Ragnar: smoke over both of them. g3 Phlegyas: a fire flash over him. g5 Furies: the hero behind a pillar. All four were retaken at --delay=1.5.
- Gressil death: in the full run (moves, phases, death), every death frame showed YOU DIED. The hero was already dead from the phase-3 "hero in the mud" take before the death take began. Taken alone (`--only=death`), it is clean. This is the take tool's order, not a game fault.
- 12_5-6_mud: both the take and the retake put the hero behind the wall corner. 5-6 is a fixed arena and the mud cell nearest the start sits just behind the corner, so only his horns show. This still is replaced by the Hand tool's 5-6 mud still (12_5-6_mud_hand_hud).

## Follow-up list (seen here, not fixed now)
- (a) 5-6: a hero in the first mud cell is hidden behind the wall corner at the game camera (the game has no wall fade). Goes to floor r5.
- (b) x3b: "FIFTH CIRCLE CLEARED" is drawn over the key-pickup line ("Pulled up the ... Key. The way down is open.").

## Notes
- The end card: `--scenario=end` sets its own delay of 3.5 s, and `before_end_card` plays the back room first, so e1 shows the back room, not the card. Main's ruling: the card is shot on the hand-off tip after the next-build 618d9623 merge (StoryFilm changes the back-room and ending path). If no take option reaches it, a tools-only option is added in that merge. It comes as e2_end_card in a follow-up commit to this pack.
- Megaera and Tisiphone are not shot one by one, and main ruled that is not needed: the miniboss scenario always fights the floor's Guardian (Alecto), and g5b shows all three sisters round the hero.

## StoryFilm
These stills are on 1633ef63, which has neither next-build's StoryFilm nor ours. The back room plays its in-engine scenes; the 3 C5 .ogv are in the tree but not played.
- next-build 618d9623 brings StoryFilm (main 17:16Z), so the film playback check moves into the hand-off merge, not a follow-up.

## Totals on circle-five
- b17: 8209/28/1 (the SE is serial_gate's).
- Co-op b17c: 481/1 (boss_gems).
- e2e: 46, 17 bodies.
- Warmup b17w: 100/0.
- Films: 157.
- Furies: 467, plus co-op 15.

Open labelled FAILs:
- serial_gate x10 + SE (next-build's own).
- Full-run-only: updates x7, olivier_kit_fx, olivier_vaults, olivier_break, olivier_bankrupt, gideon_r2 Sun Brand, story_talitha x2.
- gideon_transition x2 (next-build timing).
- boss_gems: the 'defile' entry to add at merge (tests/run_tests.gd boss_gems expected list), Gressil's approved gem.

## HAND-OFF SUMMARY (copied from MERGE_NOTES.md at 1633ef63)
## HAND-OFF SUMMARY for the build thread (c5flow2, 2026-12-29): circle-five ready to merge into next-build
- Code tip: 9ff80f15 (the commit with this summary changes only MERGE_NOTES.md). Base: next-build a9326d8d (the Warden fight; merged b127cd86, after 1bc7db42 at 1112f0c1) + c5-films 2712cc4c (9851a1fe) + Furies r2 c5gub-r2 79366fca (9ff80f15). Between them: dbaef073 (C5 tests: film preconditions, Boil Over trace).
- Test totals on circle-five (memcap 5 unless noted, every run on its own APPDATA, nothing saved):
  - b17, full non-co-op on b127cd86 (402 groups, warmup* and runner_errors apart): ok 8209, FAIL 28, SCRIPT ERROR 1 (serial_gate's). No C5 FAIL; every FAIL labelled below.
  - b17w, warmup* at memcap 7: ok 100, 0 FAIL, 0 SE (peak 5.5 GB).
  - b17c, co-op (COOP_DEATH=coop_play): ok 481, FAIL 1 (boss_gems, below), 0 SE; every C5 co-op group green, coop_play ok 82, coop_bosses ok 46, coop_infinite ok 197.
  - b17e, fifth_circle_e2e: ok 46, 5-1 to the end card FIFTH CIRCLE CLEARED, met 17 Circle 5 bodies, all own with checked clips.
  - c5-films (9851a1fe + dbaef073): fresh import rc 0, PARSE CLEAN; fifth_circle_story ok 157, 0 SE; fifth_circle_e2e ok 46.
  - C5 films present; StoryFilm not on next-build yet; film playback check = follow-up merge (the back room plays its scenes; the 3 .ogv are in but not played; their .ogv.uid files stay uncommitted until StoryFilm's convention is known).
  - Furies r2 (9ff80f15): import rc 0, PARSE CLEAN; c5_gub_* + own_clips_only + guardian_tripo + fifth_circle_e2e + fifth_circle_bodies ok 467, 0 FAIL, 0 SE; c5_gub_coop ok 15, 0 SE.
  - Boil Over: c5_gua-only 6 of 6 green (above), green in b17.
- SHARED FILES changed by C5 (each entry above has the detail; the coordinator's OK where marked):
  - scripts/main.gd: ENV_FIFTH data line only (c5-light); Main.beaten_from_save old-save rule counts bosses only up to Olivier, never Gressil (OK 12-29). ENV_FOURTH and _on_player_died are next-build's exactly. The rest of main.gd's diff is C5 wiring (ENV_MIRE, the Fifth Circle floors).
  - scripts/ui/hud.gd: _fit_top_left refits once more the next frame (_top_refit), a latent next-build stale-width bug C5's two-line 5-6 title exposed (OK 12-29).
  - scripts/world/brazier.gd: ignite(quiet := false), additive; only MireFight passes true (OK 12-29).
  - scripts/world/dungeon_builder.gd: _build_boss_room skips the stew cauldron only when the layout sets no_cauldron (only DungeonGenerator.mire_arena sets it).
  - scripts/player/player.gd: _die = next-build's body + one _unstone() call (a no-op unless petrified); C5's stone block after next-build's knockdown block; shake_off's stone end after next-build's release_pose line.
  - scripts/player/player_stats.gd: stain_mult after next-build's dash_scale/stamina_mult/curse_boost.
  - scripts/combat/combat.gd: C5's Filth Aspergillum line after next-build's Duskbinder line. scripts/combat/boss_gems.gd: "defile" in BUFFS + its on-hit puddle (GressilLink.defile_hit).
  - scripts/net/coop_enemies.gd ("lk" projectile key beside next-build's "sk"/"ly"), coop_world.gd (C5's unroot, stain_add, stain_wash, petrify beside next-build's knock_down), net_probe.gd (next-build's read whole + C5's c5_* commands).
  - scripts/infinite/infinite_mode.gd / infinite_run.gd: the gressil arena and lair_pool guard (InfiniteMode.c5_holds_back); other bosses untouched.
  - scripts/world/hero_springs.gd: opt-in per model (furies; the Washer's shroud after next-build's tabard/keys).
  - tests/run_tests.gd: next-build's list in its order + FifthCircleTests.all_groups(); C5's FifthStoryTests dispatch line after next-build's Warden/Duskbinder ones; the Infinite looks check expects 5-1..5-5 (24-28).
  - tools/character_fit/rig_a.py: C5's C5_MODULES loop after next-build's rig_warden register.
  - Test-run cap, not a file: warmup* runs at memcap 7 (next-build alone peaks near 5 GB, above the usual 5 GB cap); everything else at 5.
  - Others touched with small additive C5 hooks: sfx.gd, enemy.gd, first_guardian.gd, miniboss.gd, codex.gd, coop_flow/coop_story.gd, story/*.gd, dev_console.gd, character_model.gd, dungeon_generator.gd, floor_mobs.gd, liquids.gd, mob_models.gd (`git diff a9326d8d 9ff80f15 -- scripts`).
- AT MERGE: tests/run_tests.gd boss_gems expected list: add 'defile' (Gressil's approved gem). Until then boss_gems FAILs on circle-five by design (b17 and b17c).
- Balance: Defile drop_chance 0.06 (data/gems.json), matched to Compound Interest's 0.06 (c5g-boss e767474d), so Compound Interest stays the rarest boss gem.
- Open FAILs in b17, every one labelled (C5: none open). The neighbour runs: each failing group + the 3 before it in the full order, on circle-five b127cd86 and on next-build a9326d8d itself (nbbase, imported fresh), 29 groups:
  - next-build's own: serial_gate x10 + its SCRIPT ERROR (on next-build too, every run).
  - next-build full-run-only (pass with the 3 groups before them on both trees): updates x7 (damaged / unsigned / wrong-size download, Try again, the exe copy, set aside, not offered again), olivier_kit_fx (the Sweep's wake), olivier_vaults, olivier_break, olivier_bankrupt, gideon_r2_attacks (Sun Brand), story_talitha x2.
  - next-build timing: gideon_transition x2 ("its arcs crawl..." and "the arcs are 3D tubes"): failed in b17's full run and in the neighbour run on circle-five only; alone it passes 2 of 2 on circle-five and 2 of 2 on next-build a9326d8d (ok 42 each). Its checks read the hammer charge's arc mesh at one moment; no C5 file touches GideonArcs/GideonHammerCharge.
  - boss_gems: the 'defile' entry (above).
  - Not failing in b17 (labelled earlier as next-build full-run-only): shop, olivier_garnish, behemoth_moves pounce, olivier_worth, fourth_circle_guardians Waster shelter; vfx_abbess (next-build timing, routed) passed too.
  - death_talk: CLOSED by story D2b + its voice (f64abe5b, 235f67ef).

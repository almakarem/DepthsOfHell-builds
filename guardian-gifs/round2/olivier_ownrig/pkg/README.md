# Olivier (the ledger-keeper Guardian): package

Game: branch `tripo-rigs-olivier`, **d0125eb7** (package commits: a4919caf foley/events/test spawn, ab3b6e8d, 98c2e7c8 voice,
7957d78d, 1d26d20d tint + landing pieces from the pan, 37cf9843 slam patch at the pan, 3ba61c62/8b8d018e/d0125eb7 ink + teardown fix). Clips untouched: gate B bake k33 (c405ccc9). Not merged, and his real fight wiring
is NOT here (see "Test spawn").

## What is in this folder
- `clips/olivier_<move>_z8.mp4`: AFTER-only (he has no "before"), one per attack, game camera zoom 8, floor 12 seed 52, the
  refectory room, with sound (final take f6).
- `olivier_phone.mp4`: every attack in one phone cut.
- `olivier_showcase.mp4` + `olivier_showcase_contact.jpg`: hero hidden, camera on him, all attacks then his death (take s5).
- `sheets/<move>.jpg`: six frames per attack from the move start, plus death (take f6).
- `crops/olivier_<move>_h<n>.jpg`: full 1280x720 game frames (1:1) at each hit of the final take: hit-0.15 s, hit, hit+0.12 s.
  `crops/olivier_judgement_weight_from_pan.jpg`, `crops/olivier_compound_interest_coins_from_pan.jpg`: the landing pieces in flight from his pan.
- `tint/`: the robe/wing tint story against the concept (see "Tint").

## Voice (Joseph)
- Request: builds `claude/project-thread-mccams` ee5b5947, `audio_req/olivier_voice/olivier_voice.json` (44 takes). Takes came back
  as builds a5dc65e; imported by `vox_olivier.py` (measured, not by ear): the pick per line is the take whose sounding length fits
  the words, with the shortest trailing silence, no clipping, loudest clean RMS.
- Cast: **Joseph** `Zlb1dXrM653N07WRdFW3` (data/voice_cast.json olivier); unused by every other game/builds branch.
- Picks: bark t0, death lines t0 / t1, efforts breath c2/c1, death c0, grunt c2/c2/c1, hurt c0/c1, roar c0, stagger c0/c2.
  Shouts: 3 per move (sweep, slam, hook, coins, interest, ledger, tithe, judgement), 3 aggro, 3 phase: live in the test def.
- voice_fx olivier: pitch 0.97 (formant shifted), highpass 90 / lowpass 9500, short hall echo 60/140 ms. voice_lines bark,
  efforts.json olivier. guardian_sounds kits light + voice (stagger -> grunt vox_olivier_stagger, death breath vox_olivier_breath).
  Olivier._die says death_olivier(_2).

## Foley (library only, no downloads)
tools/derive_guardian_foley.py `gd_olivier_*` (30 wavs, mixed from assets/audio): step (soft steps under a long robe), swing
(the Balance's whoosh plus chains), pans (brass pans clinking), chain, coins (Coin Spray, Compound Interest), slam (pan on stone,
chains, spilled coins), page, shut (ledger slammed: Tithe snap, phase stamp), quill (scratch at the flicks), wing (four wings).
Timed by data/guardian_events/olivier.json (guardian_events.py SPEC olivier, from the k33 clips).

## VFX (scripts/combat/olivier_fx.gd, GDScript 3D pieces, no Effekseer)
Palette: GOLD (0.60,0.44,0.16), BRASS, DARK, INK only: tarnished gold/brass and dark ink. No white, no pale rings, no cyan,
no lights, no emission (test: "his effects add no light, and he never glows"). Nothing rises past TOP 2.8 m (under the wall tops);
floor patches and strokes are cut at walls by rays.
| move | look | starts at |
|---|---|---|
| gather (wind-up of coins, interest, judgement, slam) | coins circling the casting pan (interest doubles 2-4-8) | the pan |
| Sweep | low dark brass trail through the blow | the Balance |
| Weighing Slam | brass patch where the pan meets the stone, ink fan and coins from it, dark cone from his feet | the pan's floor point (fixed this round: it was moved ahead of him when he slammed to his side) |
| Hook | brass dust/coins on the hero | the pan (the hook lands it) |
| Coin Spray | a fan of tarnished coins over the cone | the pan nearest the foe |
| Compound Interest | coins flung from his pan to each circle, dark patch + dust | the pan (fixed this round; was a rain from the sky) |
| Ledger flick x3 | a short ink line thrown at the foe, ink blots along it, drips from the quill | his quill hand |
| Tithe + snap | ink dripped from the quill and laid down the line as a thin translucent stroke with irregular blots (was one opaque 0.55 m band that read as a standing black slab), coins drawn back, brass dust as the ledger snaps shut (closed/open ledger swap at 0.66) | his quill hand, then the ledger |
| Judgement | dark patch ruled with 4 ink lines, a shaded tarnished-brass weight thrown from his pan | the pan (fixed this round) |
| on-hit (lands) | a few coins and brass dust on the hero instead of the white flash | the hero (impact) |
| phase | ink + brass patches round his feet, coins from the ledger hand | the ledger hand |

## Tint (the robe and wings)
His Tripo texture is an ivory/cream robe and pale wings; untinted, they read white and self-lit at the game camera. The tint is a
multiply on the body material (mob_models.json `tint`), shaded, no emission. Floor 12's refectory is lit red-orange by lamps with a
violet ambient, so the hex has to be judged there at z8:
- a2 `#b8a890` (neutral cream): lavender-grey (the violet ambient on a pale low-saturation albedo).
- f1 `#acbb75` (green over red to cancel the violet): khaki-green.
- f2 `#b8af75` (blue cut, red over green): taupe-grey and too dark: the multiply took value off the cream (and its trim).
- **f3 `#d4c482` (final)**: same hue balance as f2 with value and warmth lifted: reads aged cream/parchment, wings cream-tan.
Cause in one line: the multiply both darkens and the violet ambient desaturates, so the fix was value + warmth, not more hue shift.
`tint/concept_vs_a2_f1_f2_f3.jpg` (same frame of the Weighing Slam, 1:1 crops), `tint/final_d4c482_1to1.jpg` (1:1, slam and judgement).
Tries used: one (f3) after the brief's f2; accepted.
Limit (reviewer MED, kept): the multiply also tints his gold trim, so at z8 he reads as one aged-cream mass with gold-brown trim, not cream plus
bright gold panels, and in shadow the robe goes grey-olive. A per-texel mask (Gideon's next_pass way) would spare the trim.

## Test spawn hook
He is not in data/mobs.json. TEST SPAWN ONLY: data/test_mobs/olivier.json (8 abilities, enrage = Judgement, shouts live) loaded by
`GameData.load_test_mob(id)` (game_data.gd), called from main.gd guardian_fight (`--mob=olivier`) and run_tests clip_events; every
line is marked "TEST SPAWN HOOK (olivier package)". Delete the file and the hook when his real fight wiring lands.

## Tests (final code, game d0125eb7)
His 10 gate-B groups (guardian_tripo, joint_lock, held_stow, pan_springs, skinning, mob_models, guardian_death_props,
own_clips_only, clip_events, spring_jumps) + vfx_olivier, run_job --retries 0: **ALL TESTS PASSED, 446 ok, 0 FAIL**,
0 SCRIPT/Parse errors, 0 "Lambda capture was freed" (gather coins now hold a typed weak ref to him). Import clean (0 errors).
Takes f6 and s5: 0 script errors. Log: `godot_tests_final.log`.

## Independent review
A reviewer agent saw only the crops, the contact sheet and the tint comparison with the checklist (tint, starts at pan/ledger/hand,
gold/brass + ink only, no glow, nothing over walls, reads at z8). Round 1: HIGH the Tithe's ink read as a standing black slab;
MED flick ink invisible under the telegraph; MED trim not separable in the tint; LOW sweep small, LOW ledger pages pale.
Fixed: the ink (blots, drips, thinner translucent line). Round 2 on the final take: tithe PASS (HIGH cleared: a flat streak from his
feet under the quill hand), flick PASS but weak (LOW: thin, near a cast shadow at z8), no white/cyan/pale rings, nothing over walls,
no glow on him. Its MED on the death frames (a violet crystal with a pink glow by his body) is the game's standard loot drop
(Enemy._drop_loot), not his. Remaining LOWs: telegraph covers the tithe streak at the hit frame; ledger pages render pale.
Not his: the red translucent cones/circles are the game's standard danger telegraphs; the red flash is the hero being hit.

## Limits
- Strut on the final clips (k33 strut4): 0 plank fails in every set (hair, robe, both wing sets); tip "fails" are only the
  primary feather tips of his wings at side views, which his rest pose already exceeds (accepted in gate B).
- Peaks (true peak, lim.py ceiling -1.6): every file <= -1.6 dBTP (phone -1.6, showcase -2.4, clips -1.6 to -2.6), `peaks.txt`.
- Numbers in the test def are Gideon's (for scale); his real tuning comes with his fight wiring.

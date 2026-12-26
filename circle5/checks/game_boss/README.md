# Circle 5 game: Gressil, Third Prince of Thrones (5-6, the Mire)

Branch `c5g-boss` (worktree E:/DoH_Projects/DoH_c5g_boss), worker c5boss. Built on circle-five (merged up to 613a8c37). Tested and pushed head: eb1e396c (origin/c5g-boss).

## What it adds
- **Gressil** (`scripts/enemies/gressil.gd`, class Gressil extends FirstGuardian, Olivier's pattern). Def `data/mobs.json` minibosses.gressil (hp 1180 / dmg 36 vs Olivier 1020 / 34; tougher kit), 11 abilities `gressil_*`.
  - Kit table (`kit`): 3 phases (The Stain 100%, Wrath 66%, Nothing Is Clean 33%) x 2 modes (normal = 5-6, cursed = the altar rematch). Every attack and mechanic is a row with `on` and the phases it runs in per mode; `GRESSIL_KIT=0` and `GRESSIL_MECH_OFF=a,b` for takes and tests.
  - P1: aspergillum swing (2-hit), Filth Spray (cone, Stain puddles), Mire Tide (a travelling wave: slow + Stain).
  - P2: + Wrath's rush (drives the wrathful brawlers at the hero; calls more out of the mud when too few), the Drown grab (drags the hero in, holds him under; strike him hard to break it), the mud rises (3 steps).
  - P3: the mask shatters, the whole Mire turns to mud (the middle too), every spring but the farthest is fouled one by one (the last one's water hits for 15%), islands of dry ground stand out of the mud (WalkHeight decks ride it), and at the last step only the last island and the springs are left; deep mud hurts and Stains.
  - The six extras (own rows): Sprinkle Combo (3 swings, the last a filth fan leaving Stain puddles), Baptism of Filth (rain on marked circles, puddles), Tar Wings (a ring of tar feathers that stick and slow), Fouling (he wades to a clean spring and plunges the aspergillum in; hit him hard meanwhile and it stays clean and he reels), Unclean Touch (a palm strike that doubles your Stain), Sink and Foul (P3: he sinks, bubbles run to the clean spring nearest you, he bursts up under it and fouls it; with none left, under you).
  - Mechanics on the circle's own systems (c5flow's): Stain (his blows, the mud, the puddles), CleanPools (the springs), Hands (the Sullen: bubbles, then hands root you), FifthRules (mud, rise_to, dry_disc), DrowningSoul (2 in the black water).
  - Wash or be washed: at a clean spring, cup the water (interact); thrown on his porcelain mask (14 m) it hits for 7% (15% from the last spring in P3), cracks the mask (2 cracks, then the shatter at P3) and opens him; poured for a drowning soul it pulls him out (+1 Humanity). A clean spring also washes your Stain off; a fouled one doesn't. Water does nothing while he is under the mud.
  - The wrathful brawl in the mud (4 at the start, max 6) and hit him too when he is close: lure them into him.
- **Drops** (MireFight.drop): the Sixth Circle key, his journal page (journal_gressil, when c5story's lands), the **Filth Aspergillum** (unique wand; its shots splash the enemy beside and Stain both), **Defile** (boss gem, drop-only, 5%; never in Solomon's shop: your hits leave filth puddles that slow enemies and Stain them; Stained mobs heal less), crystals and the usual boss loot. The cursed rematch always pays the Aspergillum.
- **Unwashed** (seat gift, princes.gressil): Ajvar can never be Stained, and whoever hits him is Stained.
- **His death, in order** (MireFight._on_defeated): last words "Scrub all you like. The child saw the horns." -> FIFTH CIRCLE CLEARED -> drops (key, journal) -> the curse line -> his cursed altar -> the prince kneels (story.prince_fell("gressil"), c5story's: the journal, then Talitha). The key opens the way to the end card.
- **Audio**: music_gressil_1..3; 63 voice lines (bark, intro, again, rematch, last words, 56 shouts) + Ajvar's 2 intro lines, levelled with process_voices (-19 LUFS); 4 SFX (mask crack/shatter, sink, feathers).
- **Co-op**: the host runs him; guests ask (gr_cup / gr_throw / gr_pour), the host answers (gr_water), and tells them the tide (gr_tide: their islands) and the mask (gr_mask). His blows, roots, Stain reach guests through the puppets (Stain.add forwards; Unclean Touch doubles the guest's own number).
- **Hooks** in shared files (one line each): combat.gd (filth splash), boss_gems.gd (Defile), player.gd (Unwashed x2, Touch doubling), enemy.gd _mend and first_guardian.gd heal (x Stain.heal_mult).

## Tests
`tests/c5_gressil_tests.gd`: groups gressil_floor, _kit, _stain, _springs, _wrathful, _sullen, _mask, _phase1, _phase2, _phase3, _extras, _drops, _relics, _unwashed, _rematch, _death, _coop (co-op host authority). Plus c5flow's fifth_circle_mire (whole flow to the end card and back to the Hall).
RESULTS (f9, 2026-12-26 06:21Z, head eb1e396c, c5 APPDATA, headless): import 0 errors; whole-project parse PARSE_ALL 472 scripts, 0 failed; the 17 Gressil groups + fifth_circle_mire: 163 ok, 0 FAIL, 0 SCRIPT ERROR, ALL TESTS PASSED. Among them: no second, older Gressil body in the game; a test run before his files land wears the Gorger stand-in; a body without his own clips never spawns on a player's run; from the data, the 5.42 m/s chase plays his run at 0.999 and the 2.44 m/s strafe his walk at 1.192 (scale 1.45, ground walk 1.41 / run 3.74); the Drown hold loops; standing goes back to his idle or his rest; a Break mid-Fouling ends the hold; leaving the Mire clears islands, springs, tide.
gressil_coop (co-op host authority, needs a net slot) is queued behind the c5 Godot queue; c5flow's batch run covers it too.
Earlier: f8 (d2928c98) 161 ok / 5 FAIL, every cause fixed (see notes). Two engine prints "Lambda capture at index 0 was freed" at the start of two groups (floor teardown between tests), no script error follows.

## Reviews
- First independent review (Opus, read-only) at 50588b96: 13 findings + brief gaps, all fixed (22dda467).
- Second independent review of the post-review diff (50588b96..2374fabb): 2 serious + 1 medium + minors, fixed in 3e195dfa / 6b18323d / 1fcb5064 (the stock Break now ends any hold and never breaks him under the mud; a hero out of the Drown's reach is let go; delayed water/fouling timers stop with the pause and die with his floor; leaving the Mire clears islands, springs, tide and water).

- Third independent review of the body guard and own-clips work (1fcb5064..08fdb091): 1 serious (stand-in scale 0.83 put his run at rate 1.2; now the rig worker's entry shape, tripo scale 1.0, ground in tripo), 2 medium (own idle never started once clips land; tests replaced real clips), minors; fixed in d2928c98.

## What I looked at
- Code, data and the headless test logs myself (f2: 134 ok / 13 fail; f8: 161 ok / 5 fail; f9: 163 ok / 0 fail).
- NOT yet: his game-camera takes and body close-ups. The render window is closed while AMSA is at the PC (resume command in handoff/c5_status.md, "Waiting for the render window").

## Open faults
- His body is data/mob_models.json "gressil" only: c5gressil5's gressil_tripo.glb (aspergillum on handslot.r, "ground" walk 1.41 / run 3.74) with his own clips gressil_clips.glb, both committed by c5gressil5 after gate B. Neither is in the game yet. The old round-1 gate-A glb and the mobs.json standin_body were dropped (932635a8), so no older body can ship.
- Until they land: on a player's run he does not spawn (no body + clips: MireFight.spawn returns null, the Sixth Circle Key waits in the Mire); a dev or test run wears the wrath.json stand-in (the Gorger, its rig at rest under his own-clips rule). No KayKit fallback, ever. His brawlers and drowning souls spawn only on their own bodies on a player's run (GressilLink.may_spawn).
- Once they land: own clips only (own_prefix gressil_); with no clip for a move his bones hold their rest (runtime gressil_rest), never a stock clip; the chase plays gressil_run at ground.run (rate 1.0 at 5.42 m/s), the strafe gressil_walk at ground.walk (1.19, never past 1.2).
- A guest stays rooted up to 0.5 s after a Drown hold breaks (no unroot in the shared Coop forward list).
- Voice lines are levelled but not yet heard in game (defeat_0 "horns" especially).

## NEEDs
- c5gressil5 (c5-rig-gressil-clips): his own clips in assets/characters/guardians/gressil/gressil_clips.glb: gressil_idle, _walk (strafe, at ground.walk), _run (the chase at 5.42 m/s, at ground.run, never the walk stretched), _death, _roar, _hit (0.6 s), _phase, _rise, _drown_hold (looped by gressil.gd) and per move _swing, _spray, _tide, _rush, _drown, _sprinkle, _baptism, _wings, _fouling, _touch, _sink. Plus "ground": {walk, run} (m/s at rate 1) in his mob_models entry.
- c5-rig-gressil: the final body (mob_models gressil "tripo"); until then his gate-A stand-in body by data (standin_body).
- c5story: journal_gressil text and the Talitha meeting after it (the hook order is in c5_contracts.md).

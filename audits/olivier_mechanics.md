# Olivier: which story-bible mechanics are live in the game code

Read-only audit, 2026-12-14, on the merged `tripo-rigs` (9faeb944, "Merge Olivier Guardian").
Paths are relative to the game repo (DepthsOfHell). Nothing in the game was changed for this audit.

## Summary

Olivier is a **reskinned FirstGuardian with 8 damage moves and a GDScript-only look**. None of his
story-bible systems (debt, weights, scales, item seizure, collectors, beggar souls, worth split) exist in
code. The names are there (Ledger, Tithe, Interest, Judgement) but each one is a plain damage shape
(cone, line or circles) with coins and ink drawn on top.

He is also **not in the game yet**. He only spawns from a test def:
- `data/test_mobs/olivier.json:2` says "TEST SPAWN ONLY ... Olivier is not wired into the game yet".
- `scripts/autoload/game_data.gd:143` `load_test_mob()` loads that file. Only two places call it:
  `scripts/main.gd:4920` (`guardian_fight --mob=olivier`, the filmed takes) and `tests/run_tests.gd`.
- He is not in `data/mobs.json` and is on no floor, lair, trial or altar list. His numbers (hp 1020,
  damage 34) are Gideon's, used only for scale (`data/test_mobs/olivier.json:15-16`).

| Bible mechanic | Status | Where (path:line) | What the code actually does |
|---|---|---|---|
| Ledger debt (hits become debt with interest) | **MISSING** | `scripts/enemies/olivier.gd:153-154`, `scripts/combat/olivier_fx.gd:973` `flick()` | "Ledger" (`olivier_ledger`) is a 3-hit, 24-degree cone (`data/test_mobs/olivier.json:188-210`, mult 0.6, `combo_fracs` 0.36/0.56/0.76). Each hit draws an ink lash. Nothing records hits, builds debt or charges interest. No debt variable exists anywhere in `scripts/`. |
| Interest (part of P2) | **PARTIAL, looks only** | `data/test_mobs/olivier.json:170-187`; `olivier_fx.gd:741` `gather()`, `:800` `land()` | `olivier_interest` is 4 scattered circles (radius 1.4, mult 1.1). The only "compounding" is cosmetic: 2, then 4, then 8 coins circle his pan during the wind-up (`gather`, `counts := [2, 4, 8]`, `:748`). His damage never grows. It is in his starting move list, not a P2 unlock. |
| Weights (misers vs wasters roll weights, steered into him) | **MISSING** | none | There are no miser or waster mobs in `data/` and no rolling-weight object or steering code. The only weights are the brass cylinders that `olivier_fx.gd:829` `weight()` drops on Interest and Judgement circles, which are for looks only. |
| Scales (crystals carried vs his hoard; throw crystals to tip and stagger) | **MISSING** | none for him. Closest engine piece: `scripts/enemies/first_guardian.gd:438-444` / `:783-795` (`"scales"` shape) | No crystal count is compared, the player can't throw crystals, and there is no tip or stagger hook. His Balance is a held prop whose pans sway on springs (`scripts/world/hero_springs.gd` `"pan"` kind). The FirstGuardian `"scales"` shape is Evelyn Judged's: two circles, the gold one safe and the red one struck at random. Olivier doesn't use it. |
| Tithe (seizes gem, potion or crystals into breakable vaults at the arena edge) | **PARTIAL, looks only** | `olivier.gd:155-163`; `olivier_fx.gd:886` `tithe()`, `:928` `crystal()`, `:963` `snap()` | `olivier_tithe` is a 9.5 m line (width 1.4, mult 1.2, knock 9: `data/test_mobs/olivier.json:211-228`). On the hit an ink lash reaches the hero, and 10 coins and a ruby "crystal" mesh fly from the hero to his pan. **Nothing is taken from the inventory.** No gem, potion or crystal is removed, and no vault object is spawned. (The `Vault` class in `scripts/infinite/` is the timed loot vault of infinite mode and is unrelated.) The ledger snaps shut at `SNAP_FRAC` 0.6759 (`olivier.gd:16`), which is cosmetic dust only. |
| Debt Collectors (steal an item, run to the exit) | **MISSING** | only a Tripo art prompt: `handoff/mob_base_prompts_11.md:141` ("M11: Debt Collector (goblin, Olivier's add O-M1)") | No mob def, script, model or summon. `olivier_a_20261211.md:8` says "Debt Collector sack later". |
| No Mercy (beggar souls: kill = crystals + Blood, avoid = Humanity) | **MISSING** | none | No beggar-soul mob and no kill or avoid reward. No "Humanity" resource exists anywhere in `scripts/`, and no "Blood" currency was found ("blood" only appears as floor decals). Crystals do exist (`Inventory.crystals`, used e.g. at `scripts/player/respec.gd:37`). |
| Judgement of Worth (gold/dark half safe by Scales) | **MISSING** (a move with the name exists) | `data/test_mobs/olivier.json:229-246`; `olivier.gd:116-119`, `:185-191`; `olivier_fx.gd:800` `land()`, `:829` `weight()` | `olivier_judgement` is 3 scattered circles (radius 1.8, mult 1.3, cooldown 12), kept at least 2 m from him (`LAND_MIN`). A brass weight drops on each one. The arena is not split into gold and dark halves, and the safe side doesn't depend on Scales. The `"scales"` shape (`first_guardian.gd:438`) is the nearest reusable piece. |
| Phase plan (P1 Ledger; P2 Weights + Interest + Collectors + Scales; P3 No Mercy + Judgement) | **PARTIAL** (2 phases, not 3) | `data/test_mobs/olivier.json:28-39`; `scripts/enemies/miniboss.gd:167-170`; `first_guardian.gd:133-144`; `olivier.gd:218-232` | **P1** (from spawn) has 7 moves at once: sweep, slam, hook, coins, interest, ledger, tithe. **Enrage** at 50 % HP (`miniboss.gd:169`) adds only `olivier_judgement`, speed x1.2 and recover x0.6. His own `olivier_phase` clip stamps the ledger (`OlivierFx.phase`) and shoves for 0.3x damage within 4 m. There is no third phase and no per-phase gating of Weights, Collectors, Scales or No Mercy (none of them exist). |

Totals: 0 LIVE, 3 PARTIAL (Interest, Tithe and the phase plan; the first two are visual only),
6 MISSING (Ledger debt, Weights, Scales, Debt Collectors, No Mercy, Judgement of Worth as designed).

## His attacks and their current VFX

**Effekseer: none.** `scripts/combat/olivier_fx.gd` and `scripts/enemies/olivier.gd` make no `Vfx.` or
Effekseer calls (0 hits), and neither `vfx_manifest.json` nor `vfx/vfx_manifest.json` has an Olivier
entry. All of his VFX is GDScript (`class_name OlivierFx`, `scripts/combat/olivier_fx.gd`): primitive
meshes (CylinderMesh coins, SphereMesh dust, BoxMesh sparks, SurfaceTool or ImmediateMesh tubes and floor
fans) moved by tweens. Two own shaders do the shading:
- `scripts/combat/olivier_brass.gdshader`: fake-lit tarnished brass, a ramp from dark `#301105` through mid
  `#70330e` to gold `#9e611c`, with no emission.
- `scripts/combat/olivier_trail.gdshader`: the Sweep's fading streak.

Palette (`olivier_fx.gd:41-54`):

| Name | Hex |
|---|---|
| GOLD | `#b8731f` |
| BRASS | `#9e5c1a` |
| DARK | `#572b0d` |
| INK | `#0d090b` |
| CRACK_LIP | `#5c2e0d` |
| FLASH (sparks) | `#c76614` |
| STONE | `#120a08` / `#4d2e1a` / `#80522b` |

Lash ink is `(0.07, 0.05, 0.09)` at alpha 0.42 (`LASH_ALPHA`, `:71`). Floor ink fades within 0.3 s
(`INK_LIFE`).

The rules written into the file: no Light3D, no emission, nothing on his body, never white, pale or
cyan, every floor piece cut at walls, nothing above 2.8 m (`TOP`). Telegraphs are the stock
`Telegraph` shapes in `"color": "#4a2c1466"` (dark brown at about 40 % alpha), cut at walls
(`olivier.gd:120-122`).

| Attack (id) | Phase | Damage shape (test def) | VFX call (path:line) | What it looks like |
|---|---|---|---|---|
| Sweep `olivier_sweep` | P1 | cone 4.4 m / 140 deg, 2 hits, mult 0.9 | `olivier.gd:173-174` -> `OlivierFx.sweep` `olivier_fx.gd:999` | A thin brass tube along the swing arc at pan height (0.55-0.9 m), thicker at the leading edge, in the trail shader (dark `#301105` to gold `#7a4513`). It fades over 0.3 s and is gone by 0.42 s. 4 coins flick off the tip, and brass dust puffs at the pan. |
| Weighing Slam `olivier_slam` | P1 | cone 4.6 m / 70 deg, mult 1.3, knock 13 | `olivier.gd:149-150` -> `OlivierFx.slam` `:868` -> `impact(size 1.3, 12 coins, 8 cracks)` `:595`; wind-up `gather` `:741` (3 coins circle the pan) | Where the pan meets the floor: 3 brass-stone dust puffs and 7 orange spark sticks (`flash` `:477`, `sparks` `:501`), 8 ink cracks with a dark-brass lip that fade within 0.45 s (`cracks` `:520`), a wet ink dent, umber stone chips that jump (`rubble` `:575`), 12 coins flung out and 16 dust motes. |
| Hook `olivier_hook` | P1 | line 6.5 m x 1.4, mult 1.0 | `olivier.gd:151-152` -> `OlivierFx.hook` `:1073` | Something only appears if the hero is within 2.6 m of the pan: 9 orange sparks, 5 dust motes and 4 coins at the hero's chest. There is no chain, hook or pull visual. A miss draws nothing. |
| Coin Spray `olivier_coins` | P1 | cone 7.5 m / 55 deg, mult 1.0 | `olivier.gd:147-148` -> `OlivierFx.coins` `:780`; wind-up `gather` (3 coins) | 14 tarnished-brass coins (r 0.12 m) flung in arcs from the pan over the cone. They spin, skid, lie 0.3 s and shrink away. There is a dust puff at the pan. |
| Compound Interest `olivier_interest` | P1 | 4 circles r 1.4, mult 1.1 | `olivier.gd:185-190` / `:198-207` -> `OlivierFx.land` `:800`; wind-up `gather` 2 -> 4 -> 8 coins | Per circle: 12 coins poured from the pan into a heap and a small brass weight (r 0.3) that drops in 0.06 s, then the same `impact` as the slam (cracks, rubble, coins, dust). The stock screen shake, `ground_slam` sound and haptics stay. |
| Ledger Lines `olivier_ledger` | P1 | cone 8.5 m / 24 deg, 3 hits, mult 0.6 | `olivier.gd:153-154` -> `OlivierFx.flick` `:973` (`lash` `:649`, `drip` `:723`, `blots` `:712`) | Per flick: a short translucent blue-black ink tube (alpha 0.42) that snakes out from the quill to his right at chest height and pulls back within about 0.3 s. 3 ink drops fall from the hand and 3 wet ink blots appear on the floor (gone in 0.3 s). |
| Tithe `olivier_tithe` | P1 | line 9.5 m x 1.4, mult 1.2, knock 9 | `olivier.gd:155-163` -> `OlivierFx.tithe` `:886`, `crystal` `:928`, later `snap` `:963` | An ink lash whips from the quill nib to the hero in 0.04 s, holds 0.3 s and pulls back. 18 glossy ink drops splash off the hero with a wet floor patch. 10 coins and a ruby bipyramid "crystal" fly from the hero to his pan, which is **cosmetic only**. At 0.6759 of the clip there is a dust puff at the closing ledger. |
| Judgement `olivier_judgement` | enrage (50 % HP) | 3 circles r 1.8, mult 1.3, knock 10 | `olivier.gd:185-190` -> `OlivierFx.land` -> `weight` `:829`; wind-up `gather` (3 coins) | Per circle: a solid tarnished-gold weight (a truncated cone r 0.38-0.55 m with a dark brass ring handle) thrown from the pan. It drops in 0.06 s, then the full `impact` (cracks, dent, rubble, 9 coins, dust, sparks), stands 0.6 s and shrinks away. |
| Phase stamp (`olivier_phase` clip) | enrage moment | 0.3x damage shove within 4 m | `olivier.gd:218-232` -> `OlivierFx.phase` `:1108` | At 0.44 of the clip: `impact` size 1.6 at his feet (10 cracks), 14 coins flung from the ledger hand in a ring 1.8-3.2 m out, and dust. Screen shake 0.35. The stock red flush, flash and "ENRAGED" text are replaced. |
| Any hit on the hero | all | - | `olivier.gd:180-181` -> `OlivierFx.lands` `:1094` | 5 coins and 6 brass dust motes off the hero, in place of the stock white flash. |

Clips in `data/guardian_events/olivier.json` that have no attack: idle, walk, glide, turn, hit, stagger
and death.

## Why the VFX "doesn't look the part"

These are observations from the code above, not a verdict:

- Every impact is the same recipe. Slam, Interest, Judgement and the phase all call `impact()`, so the
  moves look alike.
- Pieces are small, short-lived primitives. Ink lasts 0.3 s, cracks at most 0.45 s, the sweep trail
  0.42 s, coins are 0.12 m. Much of this was deliberate: earlier rounds removed opaque floor ink because
  it "read as holes".
- The signature props barely take part. There is no chain or pan visual on the Hook. The Tithe's "seized
  goods" are generic coins and a red gem. The ledger has no writing, seals or ruled lines.
- Nothing ties the look to the bible mechanics, because those mechanics don't exist. There are no debt
  marks on the hero, no scales tipping, no vaults and no worth split on the floor.
- No Effekseer effects are used, while other Guardians (Inquisitor, Abbess and others) ship manifest
  effects.

The round 2 plan in `handoff/olivier_r2_plan.md` (VFX overhaul plus 8 new attacks) should also "fill any
missing bible mechanics found by the audit". This audit finds that this means **all** of them: Ledger
debt, Weights, Scales, Tithe item seizure with vaults, Debt Collectors, No Mercy with the Humanity
resource, Judgement of Worth, and a 3-phase plan. He also needs real wiring into `data/mobs.json`
before any of it is reachable in play.

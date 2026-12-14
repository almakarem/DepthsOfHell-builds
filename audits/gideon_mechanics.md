# Gideon (fight 1): which story-bible mechanics are live in the game code

Read-only audit, 2026-12-14, on `tripo-rigs-gideon-motion` @ ea0c46b8 (k28c: clips k28f, mesh fix12d 808bed79).
Paths are relative to the game repo. Nothing in the game was changed for this audit.

Source of the mechanic list: no story-bible text for Gideon exists in the game repo, the handoff folder or the builds
branches (searched for "Hand of Heaven", "Sickness", "Consecration", "Final Judgement", "prayer"). The list below is the
coordinator's relay of the AMSA-approved bible in `handoff/gideon_r2_plan.md` §1. The only design text in the repo is
`data/test_mobs/gideon.json` (names, shouts, the bark) and the doc comments of `scripts/combat/gideon_fx.gd:1-36`.

## Summary

Gideon is a **FirstGuardian with 8 damage moves, his own clips, his own gold VFX and a single 50 % enrage**.
His look and motion are far along (k28c), but almost none of the bible's fight systems exist: no Sickness aura, no
lasting holy ground, no passive shield front, one enrage instead of three phases, no Final Judgement wipe or shelter,
no prayer cutscene, no fight 2 handoff and no hidden second bar. The names are there (Consecrate, Judgement, the
"phase" shouts) but each is a plain damage shape with his light on top.

He is also **not in the game yet**. He only spawns from a test def:
- `data/test_mobs/gideon.json:2` says "TEST SPAWN ONLY ... Gideon is not wired into the game yet".
- `scripts/autoload/game_data.gd:143` `load_test_mob()` loads it; callers are `scripts/main.gd:4922`
  (`guardian_fight --mob=gideon`, the filmed takes) and `tests/run_tests.gd`. `data/mobs.json` has 0 mentions of gideon:
  he is on no floor, lair, trial or altar list. His numbers (hp 1020, damage 34) are Evelyn's, for scale (`gideon.json:15-16`).

| Bible mechanic | Status | Where (path:line) | What the code actually does |
|---|---|---|---|
| Sickness aura | **MISSING** | none | No aura, no damage-over-time, no debuff near him. "aura" / "sickness" occur nowhere in `gideon.gd`, `gideon_fx.gd`, `first_guardian.gd`, `second_guardian.gd` or `miniboss.gd`. The only "around him" pieces in the engine are Isaac's fire `halo` (`first_guardian.gd:62`, `_light_halo`) and Vespers' heal; neither is wired to Gideon. |
| Holy ground | **PARTIAL, looks only** | `scripts/enemies/gideon.gd:318-325` `_own_fx`; `scripts/combat/gideon_fx.gd:389` `consecrate()`; `scripts/combat/gideon_ground.gd:99` `make()` | Consecrate (`gideon.json:142-158`) is an instant `circle` at self, radius 4.2, mult 1.1, one hit at hit_frac 0.42. On landing it plays `VFX_Gideon_Consecrate` at the sword point and draws a `GideonGround` circle (cracked amber, `crack 1.0`) that spreads over 0.35 s and fades after 2.6 s. `gideon_ground.gd` has no damage, slow or buff code (no `take_damage` in the file): the ground is a decal. AMSA k28 verdict on its look: "Consecrate looks hideous". |
| Parry / riposte | **LIVE** | `data/test_mobs/gideon.json:237-253` `gideon_parry`; `scripts/enemies/first_guardian.gd:1084` `guard()`, `:1107` `_riposte()` | `shape: parry`, hold 1.8 s, arc 150, block 0.9. Struck from the front during the hold, `guard()` blocks 90 % and defers `_riposte()`: a 110-degree, 4.5 m cone for 1.8x damage, playing his own `gideon_riposte` clip at 1.3x. Its look is the stock `Effects.slash_arc` in HOLY plus a "RIPOSTE" floating text (`first_guardian.gd:1121-1124`; the Evelyn branch does not apply to `fx: gideon_parry`). GideonFx only adds the wind-up gather on the shield (`gideon_fx.gd:195` `gather`, `on_shield` list). |
| Shield front block | **PARTIAL** | `scripts/enemies/enemy.gd:1984` `guard()` (reads `def.guard`); `first_guardian.gd:1084` | The engine has a passive front block for any mob with a `"guard"` dict in its def (idle/chase, arc, block share, heavy blows break it). Gideon's def has **no `guard` key** (`gideon.json:4-93`), so outside the parry hold blows from the front land in full. The front is only blocked during `gideon_parry`'s 1.8 s hold. The charge (`gideon_charge`) blocks nothing. |
| 3 phases: Duel / Consecration + horns choice / Judgement | **PARTIAL (one enrage)** | `scripts/enemies/miniboss.gd:168-170` `_on_damaged`, `:175` `_enrage`; `first_guardian.gd:133` `_enrage` | One threshold only: at 50 % HP `_enrage()` (+20 % speed, recover x0.6, the stock red roar/shockwave/"ENRAGED" text) adds `enrage_abilities` = `gideon_judgement` (`gideon.json:37-39`). No phase variable, no 3rd threshold, no phase-entry move. His three "phase" shouts (`gideon.json:86-90`) are never played: no code calls `_shout("phase")` (the enrage plays `_shout("enrage")`, which he has no lines for). The "horns choice" has no code or data anywhere. |
| P3 Judgement light columns | **PARTIAL** | `gideon.json:177-194` `gideon_judgement`; `gideon.gd:282-284` `_make_telegraphs`; `gideon_fx.gd:584` `judgement()`, `:645` `shaft()` | Exists as his one enrage move (from 50 %, not a P3): 5 `circles`, scatter 3.6, radius 1.6, mult 1.2, cooldown 12. Each circle gets a `VFX_Gideon_Column` plus a GDScript gold shaft falling from 3 m, landing with the telegraph; the shield plant plays a small Consecrate burst. It is a normal rotation attack, not a phase-defining pattern. |
| Final Judgement wipe (shelter in the planted shield's shadow, 8 s count) | **MISSING** | none | No room-wide attack, no countdown, no safe zone, no planted-shield prop left on the floor. The nearest engine pieces: Isaac's `ray` with `flash` (a one-flash cone, `first_guardian.gd` "ray"), and `scales` (gold safe circle). The move named "Judgement" above is 5 circles. |
| Very high poise | **LIVE (shared value)** | `gideon.json:20` `"poise": 99`; `scripts/enemies/enemy.gd:293`, `:1942-1960` | Poise 99: knock forces (7-15 in his and the hero's moves) never exceed it, so he is never pushed, launched or interrupted in wind-up by a blow (`force > poise` checks). 16 defs in `data/mobs.json` use 99 (one uses 999), so it is the standard Guardian value, not special to him. The StaggerMeter (`miniboss.gd:46`) still fills and staggers him normally; he has no `stagger` tuning of his own. |
| Death → prayer cutscene → fight 2 (Hand of Heaven), hidden 2nd bar | **PARTIAL (a kneel + a line)** | `gideon.gd:336-338` `_die`; `gideon.json:25` `"death": "gideon_kneel"`; `miniboss.gd:228-230` | On death he plays `gideon_kneel` and one of two prayer voice lines (`death_gideon_prayer`, `_2`). Then the stock miniboss death (slowmo, burst, loot). No cutscene, no camera, no transform, no second health bar. The engine has a `resurrect` def flag with `_fake_death()` (`miniboss.gd:229`) that could carry a hidden 2nd bar, unused by him. Hand of Heaven is a separate rig/voice set (builds mccams `audio_req/gideon_hoh_voice/`), not in this branch's code. |
| Full restart from fight 1 on death | **MISSING (no fight 2 to restart from)** | `scripts/main.gd:2692` `_on_player_died` | Hero death is the run's normal death flow (no Gideon case). With no fight 2 there is nothing to restart: the rule only becomes testable when fight 2 exists. |
| (Mode) normal vs cursed altar rematch | **ENGINE ONLY** | `miniboss.gd` `become_cursed()` (~:290) | The cursed altar form (x2.2 hp, enraged from the start, a curse move) exists for all Guardians via `MiniBoss.cursed`; Gideon has no per-mode move list and is not on the altar list. |

## His current attacks and their VFX

All moves: `fx: gideon_*` so GideonFx draws them (`gideon_fx.gd:110` `mine`, `:114` `kind`); a warm dark warning patch
(`color #8a5a2066`) cut at the walls (`gideon.gd:273-280`, FloorClip); a wind-up gather of light on the sword tip, or the
shield face for charge/lastrites/judgement/parry (`gideon_fx.gd:195` `gather`, `VFX_Gideon_Gather`); his hits land as
`VFX_Gideon_Hit` (`gideon.gd:312-314` → `gideon_fx.gd:735` `lands`). Clip rate: the clip is sped so its hit_frac lands on the
wind-up (`gideon.gd:265-270`); the Oath also has the k28c `rate_holds` (`gideon.json:115-120`, `gideon.gd:115-171`).

| Move (ability id) | Clip | Shape and numbers (`gideon.json`) | VFX (`gideon_fx.gd`) | When |
|---|---|---|---|---|
| Oath `gideon_oath` | gideon_oath (3 blows) | cone 4.6 m / 120°, x0.9, combo 3 @ .30/.52/.80, rate holds | `blade()` :249, a gold-edged trail along the real blade path per blow (GideonTrail, OATH_TRAIL) | rotation, weight 3 |
| Dawn Arc `gideon_dawnarc` | gideon_dawnarc | cone 5.4 m / 170°, x1.2 | `dawnarc()` :266, a filled rising arc following the blade + `wave()` :354, a low gold floor wave to the hero (`VFX_Gideon_Dawn_Arc`) | rotation, weight 2 |
| Consecrate `gideon_consecrate` | gideon_consecrate (crouch, sword dragged) | circle at self r 4.2, x1.1, instant | `consecrate()` :389, `VFX_Gideon_Consecrate` at the point + `GideonGround` cracked amber circle (thin crack lines; REJECTED look) | rotation, weight 2 |
| Lance of Light `gideon_lance` | gideon_lance | line 11 m x 1.4, x1.3, min range 3 | `lance()` :406, GDScript spear of light from the sword point, wall-stopped, `VFX_Gideon_Lance_Impact`, scorch | rotation, weight 2 |
| Shield Charge `gideon_charge` | gideon_block → gideon_charge → gideon_charge_hit | line 12 m x 2.4 dash, x1.3, wall stun 1.6 | `charge_start()` :678 `VFX_Gideon_Charge_Ward` on the shield; on contact `shield_flare()` :706 (gold wedge + `VFX_Gideon_Shield_Flare`) | rotation, weight 2 |
| Last Rites `gideon_lastrites` | gideon_lastrites (bash + thrust) | cone 3.6 m / 90°, x1.0, combo 2 @ .24/.48 | blow 1 `shield_flare()`; blow 2 `thrust()` :718, `VFX_Gideon_Thrust` along the sword to the hero | rotation, weight 2 |
| Parry `gideon_parry` | gideon_parry, riposte gideon_riposte | parry hold 1.8 s, arc 150, block .9, riposte x1.8 cone 4.5 m | gather on the shield only; riposte = stock `Effects.slash_arc` HOLY + "RIPOSTE" text (`first_guardian.gd:1121-1124`) | rotation, weight 1.5 |
| Final Judgement `gideon_judgement` | gideon_judgement (shield planted, kneel) | 5 circles r 1.6 scatter 3.6, x1.2 | `judgement()` :584, `VFX_Gideon_Column` + `shaft()` falling gold columns; small Consecrate at the shield foot | **enrage only (≤ 50 %)** |

Other clips in `gideon_clips.glb`: idle, walk, run, turn, hit, stagger, kneel (death). 8 moves in total, 7 before the enrage.

## What this means for round 2

- Every bible fight system except parry/riposte and the poise number is missing or look-only: Sickness aura, damaging
  holy ground, the passive shield front, 3 phases (+ horns choice), Final Judgement wipe with shield shelter, the
  prayer cutscene / hidden 2nd bar / fight-2 handoff and the restart rule.
- The plan's 8 new attacks (Shield Wall, Riposte Stance, Rising Dawn, Pilgrim's Leap, Penitent Sweep, Martyr's Thrust,
  Sun Brand, Vigil) map onto existing engine shapes where they can: `guard` (Shield Wall), `parry` (Riposte Stance),
  `oath_cross` (Sun Brand), `vespers` (Vigil), leap/spin/line for the rest; each gets its own clip and GideonFx look.
- Humanity/Blood `StoryTally` exists only on `tripo-rigs-olivier-r2` (`scripts/story/story_tally.gd`), not on this branch.
- Plan and progress: `handoff/gideon_r2_20261214.md`.

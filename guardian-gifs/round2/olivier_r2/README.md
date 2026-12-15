# Olivier r2 READY (fix round 2, sessions 13-14)

Olivier round 2 (worker olivier_r2, sessions 1-14, 2026-12-14/15). Game branch `tripo-rigs-olivier-r2` @ 5cb3685a (worktree
DoH_rigs_ol), clips **k59c** (bake k59b, unchanged in sessions 12-14). Design: handoff/olivier_r2_20261214.md (section 9 = the session
log, "Session 13" / "Session 14" = these fix rounds). NOT merged into tripo-rigs (merge on AMSA's yes).

## Session 14 fixes (the three things left "not his" in session 13: they were on screen in his fight, so they are his now)
Takes **p12** (normal, at fabb1d66; 5cb3685a only changes the cursed form's flash) / **p14** (cursed, 5cb3685a), z8, floor 12, seed 52, the refectory; package
re-cut with `pk/cut2.sh p12 p14` (30 clips, peaks <= -1.6 dBTP). The session 13 cut is kept as pkg_s13 in the worker's scratch.
Every still I looked at is in `look/s14_*` (names below).
1. **The hero's red hurt flash** in his fight is now his dark look: `Olivier._hero_no_tint` puts `_hero_flash` on the hero's
   `CharacterModel.own_flash` (the same hook as his own flash; Gideon s11 does the same) = a short shaded darkening plus brass dust
   and ash, no red fill; undone in `_die` / `_exit_tree`. Re-checked: `look/s14_p12_foreclosure_0.9-2.5s.jpg`,
   `look/s14_p12_foreclosure_hero_hit_1.85-2.25s.jpg` (the pikes hit the hero: dark, no red flash).
2. **The pale pink fan** (showcase ~78 s) = the hero's reach arc (`Effects.slash_arc`, drawn ADDITIVE) plus his WeaponTrail
   ribbon (also additive): added over the lit cream/red floor, even the dark old-gold ribbon of s13 read as a pale peach fan.
   Now in a fight that sets `WeaponTrail.fight_steel`: `Effects.slash_arc(..., dark := true)` draws MIXED (alpha 0.4) in the fight
   colour darkened (player.gd `dark_arc`), the ribbon draws mixed at 0.6 with a darker edge (weapon_trail.gd `_dark`), and an
   element gem's colour sinks 60 % into the fight colour (`tint_for`). Re-checked: `look/s14_p12_strikes_0.0-0.7s.jpg`,
   `look/s14_p12_strikes_0.75-1.5s.jpg`, `look/s14_p12_strikes_arc_1.14-1.26s.jpg` (the arc is a faint dark umber fan, its
   pixels ~(118, 46, 22)), `look/s14_sheet_showcase_77.4-79.4s.jpg` (no pale fan).
3. **The magenta at showcase ~133 s was NOT the hero's skill** (session 13's README said so: wrong). It was MiniBoss.become_cursed
   on Olivier himself: the stock cursed look = a lasting purple tint with a magenta EMISSION on every surface plus magenta embers.
   `Olivier.become_cursed` keeps the stock rules (hp, damage, speed, extra circles, quiet enrage) but its look is his: a lit shaded
   multiply `CURSED_TINT` (0.62, 0.50, 0.46) on his body and robe cream, no emission, a slow drift of dark ash (`CursedAsh`), no embers.
   Found by looking at the new cursed take p13: the hero's strikes turned his robe PALE again (each hit flash set the cream to
   HIT_TINT 0.80, lighter than the cursed 0.62): `robe_tint` now multiplies the cream's resting tint (5cb3685a), re-taken as p14.
   Re-checked: `look/s14_p13_cursed_strikes_pale_BEFORE_fix.jpg` (before), `look/s14_p14_cursed_strikes_0.2-1.2s.jpg` (after: dark
   umber through every hit), `look/s14_p14_cursed_form_0.5-2.0s.jpg`, `look/s14_sheet_showcase_132.6-136.0s.jpg` (no magenta, no pale).
4. Tests: olivier_noglow covers all three (the hero's flash in his fight is the dark one and is undone when he leaves; no additive
   slash arc or ribbon while his fight colour is set; the cursed form: no emissive surface, darkened materials, dark ash only, the
   cream darkened for good, and a hit flash never lightens it).

## Session 13 fixes (the final independent check: FIX, 3 HIGH)
Takes p11 (normal) / p10 (cursed), z8, floor 12, seed 52, the refectory. Every still I looked at is in `look/` (names below).
1. **HIGH 1, the cream ring round his torso** (toll clip 3.9-4.2 s, showcase 44.6 s). Source: not the toll. The staged hero blow
   after the toll threw him into the wall and the stock WALL SLAM look drew `Effects.ring` (an additive, emissive cream torus at the
   contact, chest height) plus pale sparks. Now `Enemy._slammed_fx` (a new virtual, the stock look by default) is his own
   `OlivierKitFx.slam_look`: dark dust, dark debris, a few minted coins knocked loose, the stock sound/shake/hit-stop; no ring,
   nothing pale, no light. The same for every add of his fight. The stock stagger/Break ring was already his own (s4); the Edict
   ring skips Guardians. Re-checked in the new cut: `look/sheet_flagged_clips.jpg` (toll clip 3.9 / 4.05 / 4.2 s), `look/sheet_showcase_44.jpg` (showcase 43.6-46.1 s): no ring.
2. **HIGH 2, the white hit look on his adds** (showcase 78.2-78.4 s and audit 0.2-0.45 s: glowing white floor ring, white starburst;
   showcase 133.3-133.5 s: a collector flashing solid white). Every add his fight spawns (beggar souls, debt collectors, Miser/Waster
   pushers) and every hittable object (weights, Tithe Vaults) has `own_hit_look` = `OlivierKitFx.add_hit_look`: ash (beggars) or brass
   dust (the rest) and, on heavy blows and crits, minted coins knocked loose; no light, no starburst, no floor ring. The adds' models
   answer every body flash with `OlivierKitFx.add_flash` (a short shaded darkening, never a fill). olivier_noglow now covers light /
   heavy / crit / killing blows on each add type, the weight and the vault, plus his and an add's wall slam. The "pale fan" was
   the hero's own pale-steel sword ribbon: in his fight a plain blade's ribbon is dark old gold (`WeaponTrail.fight_steel`, set
   by him, cleared when he leaves; element gems keep their colour). Re-checked: `look/sheet_flagged_clips.jpg` + `look/zoom_audit_0.3s.jpg` (audit clip 0.2 / 0.3 / 0.45 s), `look/sheet_showcase_78.jpg` (77.4-78.8 s), `look/sheet_showcase_133.jpg` (132.6-134.3 s): no white ring, no starburst, no white body flash; a dark ribbon and coins.
3. **HIGH 3, Foreclosure** (mustard sticker squares, party-hat cones). The warning plate is four bevelled hammered plates of the
   Bankrupt floor (the same mesh and the lit tarnished-gold metal material: hammered normal, umber tarnish) over a dark old-gold
   underlay, so the seams are dark; no raised border. The spikes are 7-9 FACETED tarnished-brass pikes (five-sided collar, waisted
   shaft, hard point, flat-shaded, darker at the foot and the point), one in three flattened into a quill nib, heights 0.55-1.4 m,
   each leaning 0.08-0.4 rad its own way; the plates heave and the floor round the square cracks (char cracks running out, heaved
   stone chips at the rim). No green, no emission. Re-checked: `look/foreclosure_clip_2.0s.jpg`, `look/foreclosure_clip_3.0s.jpg`, `look/sheet_fixes_clips.jpg`, `look/v13a_foreclosure_crops.jpg`.
4. **MED 4, adds at z8**: beggar souls are a warm mid ash-grey (never pale), kneel after a short walk (the PickUp clip held low, the
   hand out) with a tarnished-brass alms cup in the hand; collectors are dark umber (not black) with a tarnished-brass mask and a
   brass lantern (amber glass, lit, no emission) in the off hand, a warmer sack. Re-checked: `look/sheet_showcase_78.jpg` (grey beggar souls), `look/p9_collectors_crop.jpg` (collectors: see LOWs).
5. **MED 5, Garnishment**: every drain tick three minted brass coins ride each chain up from the clamp into his pan (with the gem). Re-checked: `look/garnishment_clip_2.5s.jpg`, `look/garnishment_clip_4.0s.jpg`, `look/p9_garnish_coins_crop.jpg`.
6. **MED 6, Collateral**: no ink lane (neither the warning lane nor the ruled floor script; the Tithe keeps them). Re-checked: `look/collateral_clip_0.4s.jpg`, `look/collateral_clip_1.2s.jpg`.
7. **MED 7, Bankrupt weight**: the dark tarnished brass of the weight drums (old-gold bands, dark verdigris streaks), and it drops in
   on its chains from 0.9 m above its hang, the chains paying out, and jolts to a stop (no scale pop). Re-checked: `look/v13a_bankrupt_weight_drop.jpg` (the drop, frame by frame, quick take v13a, same code).
8. **Twin Pans warnings** (the stock red translucent wedges on hits 2 and 3): each wedge is his own ledger cone warning
   (`OlivierKitFx.warn_cone`: old-gold rails along the edges and the far arc, a dark umber-ink fan ruled out to the arc). Re-checked: `look/twinpans_clip_0.9s.jpg`, `look/twinpans_clip_1.6s.jpg`.
9. **Stock white/pale scan** of his fight: hero blows on his objects (weights, vaults: done above), adds' deaths (stock blood pool and
   dark red chips, no light), his death (dark brass, s11), slams (done above), pickups (none pale). The hero's swing ribbon: dark old
   gold in his fight (above). Left at s13 (CORRECTED in s14): the hero's red hit flash (now his dark look) and "a magenta status
   tint on him at showcase ~133 s is the hero's skill": WRONG, it was the stock cursed form on Olivier (fixed in s14, above).

## Session 12 fixes (kept)
1. **HIGH, seals** (flat saturated orange-red discs with a gold cross and a ring of dots): every seal (phase change Hp 0.6 / 0.3,
   Foreclosure, Slam, Twin Pans hit 3, Judgement / Interest weights, Wings dive, Bankrupt, Scales, Break) is now a real 3D lump of
   thick DARK OXBLOOD wax: a stamped face, a raised rim, a rounded shoulder, an uneven edge running out in 3-5 drips with beads.
   A tarnished-brass cross pattee is pressed into it in relief. Wax and brass are LIT by the room (StandardMaterial3D, no emission,
   not the fake-lit shader). Each seal cracks as it settles (char cracks over face, rim and shoulder, opening from the middle).
   The dot ring and the bright rim are gone. Looked at: `s12_look/v1_foreclosure_seal_crop.png`, `v1_phase06_seal_crop.png`,
   `v3_phase03_seal_crop.png`, `p7_changed_items_sheet.jpg` (twin pans hit 3, foreclosure, phase seals).
   **Flat-disc audit** of his whole kit: seal (fixed); Wings dive mark (a see-through char disc -> a ragged burnt scorch pool inside
   its 3D old-gold rim, `p7_wings_mark_and_landing.jpg`); Collateral ring's flat scorch disc (-> the ragged scorch pool); wax faces on the
   weight drums / vault / Bankrupt weight (3D, now the same lit dark wax). Kept (not discs): ink splats and spawn puddles (ragged
   multi-ray / multi-blot shapes), ruled lines, the Break splash, minted coins (rimmed 3D), Bankrupt safe circle (3D torus rims).
2. **MED, adds** (Olivier-only, his own adds' meshes; the shared stand-in bodies of other enemies are untouched): beggar souls =
   dark ghost-ash see-through figures (alpha 0.55, depth pre-pass like Ravus, no glow, hats removed, a dark pewter cup); debt
   collectors = dark hooded silhouettes (dark umber hood / cape, near-black mask, tarnished-brass body); Miser = verdigris-black hood
   over tarnished brass; Waster = dark umber over brass, no bear hat. Gameplay unchanged. `v3_beggars_ghost_crop.png`,
   `p7_collectors_collateral.png`. Also: the weight drums read chartreuse/lime in my first take -> tarnished brass with old-gold bands
   and dark verdigris (`v3_toll_stack_and_weights.jpg`, `p8_cursed_weights_and_twinpans.jpg`).
3. **MED, ribbons + toll**: the Sweep and Twin Pans wakes are thick (0.06 -> 0.16 m radius, was 0.03 -> 0.10), tarnished OLD gold
   with a dark umber edge and a dark verdigris tail (the teal tail read green); the arc now keeps its longest open run, so a prop
   near its start no longer drops it (`v4_sweep_wake_crop.png`, `v1_twinpans_wake.jpg`, contact sheet "Sweep"). Compounding Toll:
   coins 0.26 -> 0.36 m, a taller stack, dark tarnished brass (a big face-up bright coin read as a lemon disc:
   `v1_toll_lemon_disc_before_fix.jpg`), each coin tipped so the stack shows its edges (`v3_toll_stack_and_weights.jpg`).
4. **LOW, Twin Pans beat 1 ~ Sweep (IoU 0.948): NOT done** (needs a clip round with full gates). Clips unchanged (k59c), so the
   silhouette page and IoU table are the session-11 ones (still valid).

## What is here
- `clips/olivier_<attack>_z8.mp4`: one clip per attack / mechanic / phase change at z8 (floor 12, seed 52, the refectory; take p11, session 13),
  `clips/olivier_cursed_*_z8.mp4`: the cursed altar rematch form (take p10).
- `olivier_showcase.mp4` (the whole fight P1 -> P3 -> death, then the cursed form), `olivier_showcase_contact.jpg`
  (showcase_contact.py from DoH_rigs_gm, --events this worktree's data/guardian_events), `olivier_phone.mp4` (every segment, 960x540).
- `olivier_silhouettes.jpg` + `olivier_siliou.txt`: every attack clip at its key frame(s); clips unchanged (k59c), still valid.
- `look/`: the stills I viewed for the session 13 fixes (z8, floor 12, seed 52, refectory); `s12_look/`: session 12's.
- `review/`, `bankrupt_look/`: as before.
- `peaks.txt`: true peak of every file (all <= -1.6 dBTP; limiter target -1.6).

## Attacks: switch per phase and mode (data/test_mobs/olivier.json `kit.attacks`; "on": false = off everywhere)
| attack | id | clip | normal | cursed |
|---|---|---|---|---|
| Sweep | olivier_sweep | olivier_sweep | P1-3 | P1-3 |
| Weighing Slam | olivier_slam | olivier_slam | P1-3 | P1-3 |
| Hook (real chain pull) | olivier_hook | olivier_hook | P1-3 | P1-3 |
| Coin Spray | olivier_coins | olivier_coins | P1-3 | P1-3 |
| Ledger Lines | olivier_ledger | olivier_ledger | P1-3 | P1-3 |
| Tithe (+ Tithe Vaults) | olivier_tithe | olivier_tithe | P1-3 | P1-3 |
| Compound Interest | olivier_interest | olivier_interest | P2-3 | P1-3 |
| Judgement of Worth | olivier_judgement | olivier_judgement | P3 | P2-3 |
| N7 Twin Pans | olivier_twinpans | olivier_twinpans (new) | P1-3 | P1-3 |
| N1 Foreclosure | olivier_foreclose | olivier_foreclose (new) | P1-3 | P1-3 |
| N6 Compounding Toll | olivier_toll | olivier_toll (new) | P2-3 | P1-3 |
| N5 Collateral | olivier_collateral | olivier_tithe (shared) | P2-3 | P1-3 |
| N3 Garnishment | olivier_garnish | olivier_garnish (new) | P2-3 | P1-3 |
| N4 Gilded Wings | olivier_wings | olivier_wings (new) | P2-3 | P1-3 |
| N2 Audit | olivier_audit | olivier_audit (new) | P3 | P2-3 |
| N8 Bankrupt (P3 ultimate) | olivier_bankrupt | olivier_bankrupt (new) | P3 (6 s after entry, then every 28 s) | P2-3 (every 20 s) |

## Mechanics (`kit.mechanics`, same per-phase/per-mode switches; OLIVIER_MECH_OFF=a,b turns some off; OLIVIER_KIT=0 = merged r1 behaviour)
- halo (cracked halo phase marker, P1-3), ledger_debt (Debt 0-100, Foreclosure at 100), interest (P2-3 / cursed P1-3), tithe_vaults,
  scales (P2-3: crystal throws stagger him; Bankrupt's balance), debt_collectors (P2-3), weights (P2-3: Miser/Waster push brass weights;
  a weight into him staggers him), judgement_of_worth (P3), no_mercy (P3 normal only: 3 beggar souls).
- **Humanity/Blood StoryTally** (scripts/meta/story_tally.gd): hidden per-slot humanity/blood integers + an event log, saved in the
  slot (main.gd `story_tally`), dev console `tally` / `tally humanity N` / `tally blood N`. No Mercy: killing a beggar soul = +25
  crystals and +1 Blood ("olivier_beggar_killed"); each one alive when he dies or after 40 s = +1 Humanity ("olivier_beggar_spared").
- Phases: P1 Ledger (100-66 %), P2 Weights (66-33 %, "phase" shout, Scales + Weights + 2 collectors), P3 Bankrupt (33-0 %, "phase3").
- Note: the per-attack takes ran with OLIVIER_MECH_OFF=weights (a rolling weight hitting him after a staged regroup staggered him
  and cut the attack); the weights are shown in the cursed take.

## Tests
Final run s12f (a8eb8d8f): **ALL TESTS PASSED, 792 ok, 0 SCRIPT ERROR**: the gate groups (guardian_tripo, joint_lock, held_stow,
pan_springs, skinning, mob_models, guardian_death_props, own_clips_only, clip_events, spring_jumps) + all 21 Olivier groups (vfx_olivier,
olivier_kit, olivier_kit_fx, story_tally, olivier_debt, olivier_vaults, olivier_scales, olivier_worth, olivier_collectors, olivier_mercy,
olivier_weights, olivier_break, olivier_collateral, olivier_toll, olivier_twinpans, olivier_foreclose, olivier_garnish, olivier_audit,
olivier_noglow, olivier_wings, olivier_bankrupt). New in session 12: the seal is a lit dark-oxblood wax lump with a raised rim, a lit
brass cross, no emission, cracked as it settles. The Bankrupt "hero on his half is crushed" check failed once in the full run
(passed alone); the test now holds the hero on the doomed half until the crush.
Known flakes under a parallel Godot take (pass alone): Hook chain links, Judgement gold half, Weights pusher, olivier_worth plate count
(s12d at 61d50ab6: worth plates 0 and the Sweep-coins check once, both passed alone s12e; the Sweep fix followed, passed alone s12e). The takes p7/p8 ran at 61d50ab6; a8eb8d8f only adds the Sweep wake fallback when walls cut
every run of its arc (it hugs him instead of being dropped).

## Gates (clips k59c, unchanged this session)
wrist PASS 0; in-game probe PROBE_MAX 1.62 deg / 2.00 cm; cmp vs k58f 0.00000 m on every old clip; face check 16 yaws (no prop over the
face: wings 0.202 m screen / 0.471 3D, bankrupt 0.351 / 0.547); prop_gate FLOOR_TOTAL 0 (only accepted crossing types); strut other 0;
slide 0 except the wings aloft run (he is lifted in game); pops <= 0.026 m new clips; keys FLAGGED 0; elbow PASS; import 0 errors.
Silhouettes (olivier_siliou.txt): highest pairs sweep beat 1 ~ twin pans beat 1 0.948 (same key pose, see LOWs), bankrupt stamp ~
crush 0.896 (same clip, same move twice by design), hook ~ garnish 0.841; every other pair < 0.84.

## Self-review and review (lessons 13)
- Manager on the Bankrupt sheet k3b (flat stickers, black void, bright orange grid): the tiles sat under the floor top, so the lit floor
  showed in every gap. Now: bevelled tarnished-gold metal plates (metal/roughness map, hammered normal, per-tile tint) and charred cracked
  stone (ash flecks, dark oxblood seams, no emission), on a dark underlay at the floor top. Viewed front (l6) and front-left (l7).
- I found in take p1: when the tiles settle, the underlay sank under the floor top and the grid lit for a second. Fixed: tiles and underlay fade out.
- Fresh reviewer (review/review_round1.md) on p1: FAIL, 2 HIGH, both fixed and re-taken (p5, viewed):
  HIGH 1, death: the stock miniboss death burst (gold sparks + a light flash over him) washed his robe near-white. Fixed:
  Olivier.death_glow() = dark brass sparks only.
  HIGH 2, the Bankrupt grid on settle: fixed as above.
  MED fixed: the floor Scales read chartreuse (brass + teal verdigris base). Now tarnished brass with an old-gold base.
  Other MEDs judged and kept as LOWs (below).
- Answers: each attack reads differently at z8 except sweep/twin pans beat 1 and tithe/ledger lanes. No open sleeve, cut or missing
  forearm (the §21 see-into question). No white glow on him after the fix. No lime. The halo is a non-emissive gold ring.

## Shared files touched (for the merge)
- scripts/world/character_model.gd: `own_flash` (Callable: a Guardian's own hit flash instead of the white overlay) and `hold_at(frac)`.
- scripts/combat/combat.gd: `hit_look` asks `enemy.own_hit_look(world, at, push, crit, heavy)` first (Olivier: coins + brass dust, no light/ring).
- scripts/enemies/enemy.gd: `_break_look` / `_break_embers` split out so a Guardian can own its Break look.
- scripts/enemies/enemy.gd (s13): `_slammed_fx(world, at, n, k, wall)`, the wall/mob slam look as a virtual (stock by default).
- scripts/combat/weapon_trail.gd (s13): `static var fight_steel` (alpha 0 = none): a fight's own colour for a plain blade's ribbon.
  (s14) a hero's ribbon draws MIXED (not additive, 0.6 alpha, darker edge) while `fight_steel` is set; `tint_for` sinks an element
  colour 60 % into it.
- scripts/combat/effects.gd (s14): `slash_arc(..., duration, dark := false)`: `dark` draws the arc mixed at 0.4 alpha (default unchanged).
- scripts/player/player.gd (s14): `_resolve_hit` passes `dark_arc` (the reach arc in `fight_steel` darkened, mixed) while `fight_steel` is set.
- scripts/main.gd: StoryTally reset/save/load; guardian_fight staging moves `hp=`, `ol_weight`, `ol_collateral`, `ol_gem`, `ol_strikes`
  (--strikes, --strike_crit, --strike_dmg, --strike_break), `ol_crystals=N`, `ol_bk_throw` (--throw_at, --throws), `ol_vault`, `ol_cursed`.
- scripts/meta/story_tally.gd (new, class_name StoryTally), scripts/ui/dev_console.gd (`tally`).
- tests/run_tests.gd (Olivier groups; s14: olivier_noglow hero flash / dark arc and ribbon / cursed form checks), tools/character_fit/{gmoves.py, gmoves_c1.py, pan_swing.py, prop_gate.py},
  tools/derive_guardian_foley.py, tools/sound_prompts.json, assets/audio/ol_*.wav, tools/voice/raw/voice_olivier_shout_*.mp3.
- player_stats.gd is NOT touched.
- Gideon (DoH_rigs_gm) has the same white hit flash / crit light / stock Break as Olivier had: the generic hooks above fix it there too.

## Tests
At 5cb3685a (s14d): the gate groups + combat_fx + every Olivier group: ALL TESTS PASSED, 870 ok, 0 SCRIPT ERROR.
Earlier: s13h at 2cb591dd, ALL TESTS PASSED, 852 ok, 0 SCRIPT ERROR.

## Open LOWs
- Sweep beat 1 and Twin Pans beat 1 share a key pose (IoU 0.948); the wakes now differ in colour only slightly. Twin Pans separates
  when its two seals land. Fixing it needs a clip round (not done in session 12).
- Tithe and Ledger Lines both lay a black ink lane with gold glyphs (both round 1). Hook ~ Garnish silhouette 0.841. Collateral reuses the Tithe clip.
- Compounding Toll: the coin stack over his head is the toll counter, so it floats by design; it is still a small read at z8.
- The seal cracks are dark on dark wax: they show in close crops, barely at z8.
- The Collateral ring and coin (a pickup marker) are a bright gold torus and coin face.
- The halo is a bright gold ring (non-emissive, the design's halo).
- Bankrupt: the big hanging pan's tarnish reads as mustard camo at close range. At front-left, the weight / safe circle can be off camera.
- The Wings' shed feathers lie flat like leaves. A few verdigris coins read yellow-green in the Slam / coin spills.
- Judgement's ink lane runs through the dining table (props are not masked).
- Hook 1.2 s: seen edge-on, the halo seems to sit into the crown (close crop only).
- Collectors at z8 still read mostly as dark hooded figures from the default camera (the lantern / mask are small, partly
  hidden by the hood); beggars read as warm grey kneeling figures. The adds are still the stand-in KayKit bodies (re-dressed)
  until AMSA's Tripo models exist.
- Garnishment's riding coins are small at z8 (visible on the chains, not bold).
- The hero's own skill / status tints (other than in his fight's flash) and damage numbers stay stock.
- The per-attack takes ran with the Weights mechanic off (see Mechanics); the weights and pushers are in the cursed take.
  The wings own_forearm prop crossings (322) are the accepted class.

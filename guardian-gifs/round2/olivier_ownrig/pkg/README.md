# Olivier (the ledger-keeper Guardian): package
**Status (2026-12-14 ~05:00): READY (fix round 6, k51-k53).** Coordinator HIGHs (slam wind-up, ledger flick exit), review r8 HIGH (Judgement pan over the face) and the coordinator's flick-exit grip all fixed; final cut f23 + s20 re-taken on the k53h clips (game `tripo-rigs-olivier` 91c15841, clips/balance in 0a81fee7). Tests 475 ok ALL PASSED; peaks <= -1.6 dBTP; fresh review r9 PASS (no HIGH). See "Fix round 6".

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

## Fix round 1 (coordinator, 2026-12-12 afternoon)
Game tripo-rigs-olivier 6bb8caf4. Final take f14 + showcase s11 (floor 12, seed 52, refectory, zoom 8); clips, phone cut, showcase + contact sheet and sheets in this folder are re-cut from them (k33 clips unchanged, nothing re-baked).

**1. Tint: per-texel mask, no whole-body multiply** (the Gideon way). `mob_models` "tint" #d4c482 removed. `Olivier.robe()` keeps his body material exactly (a copy) and adds his own second pass `assets/characters/guardians/olivier/olivier_robe.gdshader` blended by `olivier_robe_mask.png`:
- R = cream: robe and feathers (built from his faces' bone regions + albedo; hands are their own material; face, circlet, leather, the dirty hem out), plus the hair on the top and back of his head (it read lavender-blue; split from the face by face position). The texel's own value picks warm cream (light) or warm umber (folds, feather shadow); blue held down so floor 12's violet lands it on cream.
- G = his gold trim pushed to brass-gold (without the multiply the violet light turned it lavender-grey).
- Face skin: untouched (both channels 0). Shaded, no emission.
- `tint/concept_f3_new_strip.jpg`: concept | f3 (#d4c482) | new, same frame, facing the camera and front-left.
- Known (review MED): face, front hair strands and the hem dirt still read blue-lavender under floor 12's violet light (kept as the stock texture with the face skin).

**2. Floor effects: solid gold, no discs.** Cause of the olive: every landing was a flat translucent disc of DARK/BRASS (dark yellow at alpha 0.35-0.6). Rendered over the red floor it came out dark orange-brown at value ~0.35 (measured: hue 15-33, v 0.33-0.43), which reads khaki/olive next to the red; the warning's own 0.2 s lit fade (#4a3a1a) sat under it too, and the stock landing's grey-khaki dust cloud (Effects.dust 0.4/0.33/0.3) over every circle. Now (`scripts/combat/olivier_fx.gd`, `scripts/combat/olivier_brass.gdshader`):
- no flat translucent piece at all (ink lies opaque and shrinks away); his warnings go the moment his blow lands (`Olivier._strike` / `_own_fx`), warning colour #4a2c14; his circle landings skip the stock khaki dust (`Olivier._impact_fx`);
- metal (coins, weights, rubble) is fake-lit in its own shader: dark umber -> orange-gold -> warm highlight, not lit by the violet room; every colour at an orange-gold hue (<= 42 deg);
- `impact()`: a warm-gold additive flash on contact only (~0.12 s, no light), ink cracks and a dent, stone chips, coins and gold dust kicked up;
- weighing slam: the pan lands -> impact; compound interest: coins poured from his pan + a small brass weight lands on each circle -> impact; judgement: a solid brass weight (0.7 m) thrown from his pan, full size and in the air at the hit, lands 0.06 s later -> impact, stands 0.45 s, shrinks away.
- Rendered hue measured on the final take at every impact (`rhue.txt`): impact pixels gold, murky/olive share low (see the table).

**3. Tithe**: an ink lash from his quill nib snakes out and reaches the hero within 2 frames of the hit (chest height), ink splashes off him (drops + splat), 10 coins and a red crystal fly back off him to his pan.

**4. Low**: ledger flick = a thicker short ink lash from the quill at chest height + drips (the floor band that built into a decal is gone); sweep = a solid fake-lit brass blade along the swing at pan height (thin tail, thick leading edge), wider arc (+30 deg), shrinks away in 0.3 s; his open ledger's pages a warm parchment (PAGES_TINT). Also: Hook now has its own contact (flash, coins, dust off the pan, and a flash + coins on the hero).

Crops: `crops/fix1/hs14_*.jpg` (every hit at -0.15/0/+0.12/+0.35 s, full size), `crops/fix1/impacts/` (each impact and weight at its own landing frame), `crops/fix1/rhue.txt` (rendered hue per impact: 16/16 gold, murky <= 0.08).

Tests (final code): 11 groups incl. vfx_olivier and held_stow, --retries 0: ALL TESTS PASSED, 451 ok, 0 SCRIPT/Parse errors, 0 lambda prints; import clean (`godot_tests_final.log`). New vfx_olivier checks: no flat translucent discs, every effect colour in the gold hue range, judgement weight visible at the hit and landed, tithe lash tip within 0.5 m of the hero's chest (measured 0.00 m), loot (coins + crystal) moves toward his pan, the mask leaves skin and trim texels uncreamed.
Peaks: `peaks.txt` (all <= -1.6 dBTP).
Independent review (`review_fix1/`): r1 FAIL (3 HIGH: interest murky patches, interest no landing piece, flick floor band) -> fixed; r2 FAIL (1 HIGH: sweep band invisible edge-on) -> fixed; r3 on this final: PASS, no HIGH. Open MEDs: metal reads flat lemon-gold rather than polished brass; hook still pops a small star off the pan on the floor besides the one on the hero; ledger-flick ink blots and the tithe splat lie opaque black on the floor ~0.5-0.6 s; face/hair lavender (above).

## Fix round 2 (coordinator, 2026-12-12 evening)
Final take f17 + showcase s14 (floor 12, seed 52, refectory, z8). Clips, phone cut, showcase + contact sheet, sheets re-cut; hit sheets crops/fix2/hs17_*.jpg.
- (a)+(f) Face and hair: the mask's new B channel = his head (face skin, hair, the locks by his face; not the gold circlet); hair moved out of the robe's R. Shader: the texel's value picks a warm dark (eyes, brows), a pale warm skin or a silver-cream for the lightest (hair), blue held down against floor 12's violet. tint/concept_r1_r2_strip.jpg (concept / round 1 / round 2, facing and front-left, head insets 2x); crops/fix2/face_r1_r2_4x.png.
- (b) Brass: olivier_brass.gdshader is a darker tarnished brass (umber shaded sides, muted body, tight warm glint, darker silhouette). Rendered at the Judgement weights (frames +10/+16/+22, changed warm pixels): round 1 hue 33.7, sat 0.87, value median 0.71 (p90 0.99); round 2 hue 30.9, sat 0.87, value median 0.59, p10 0.19 / p90 0.78 (shading contrast), lemon share (hue 45-60, high sat and value) 0.000. Contact flash: opaque deep gold. crops/fix2/brass_judgement_r1.jpg vs brass_judgement_r2_full.png.
- (c) Ink: ledger-flick blots, the tithe splash and (review) the impact cracks and dent are translucent glossy wet ink, soft feathered edge, fading out in 0.3 s (cracks 0.4 s); the splash drops are glossy. No opaque floor ink is left.
- (d) Judgement clip ends 0.06 s before the following death (scripts/common.py, as Gideon's). crops/fix2/judgement_clip_last_frame.png: he is standing.
- (e) Not self-lit: robe and wing cream muted (cream_hi 0.96/0.81/0.50 -> 0.84/0.69/0.43 linear, warmer deeper shadow); the trim's brass less saturated and the orange front stripe now in the brass mask. His body's mean value at z8 (same-frame stills, round 1 -> round 2): facing 0.526 -> 0.435 (-17%), front-left 0.667 -> 0.566 (-15%); room 0.21 / 0.28; body vs its surround 2.95x -> 2.44x and 2.54x -> 2.15x.
- (g) Hook: no floor flash or coins in front of the hero; the contact is gold sparks, dust and a few coins off the hero's body only.
- (h) Slam: the flash is opaque gold (no additive blades summing to white) with a deep-gold core.
- Elbows (added): every frame of all 16 k33 clips measured (elbow flex, elbow-cap roll and forearm roll vs the upper arm): no frame over 110 deg flex (max 109.2, ledger and tithe right arm, roll <= 34 deg there), no inverted elbow, so no re-bake. The slam left-hand 23 deg flip was checked at full size (crops/fix2/slam_left_hand_k33_full.png): no visible pop. Per-clip maxima: elbow_k33_summary.txt.
- Tests: his 11 groups incl. vfx_olivier and held_stow, --retries 0: ALL PASSED, 456 ok, 0 Parse/SCRIPT errors, 0 lambda prints, clean import. New vfx_olivier checks: head mask B warm (skin and hair texels, skin/hair/cream colours red > green > blue, blue held down), brass hue 28-42 with deep shaded side, wet ink translucent and gone within 0.35 s, no Hook floor star (sparks on the hero), slam flash core gold and not additive.
- Independent review (fresh subagent, whole-clip strips every 0.05 s, hit sheets, showcase contact, tint strip; checklist incl. elbows): r1 FAIL (2 HIGH: weights read as olive/yellow bells, black impact crack starbursts ~1 s) -> fixed; r2 PASS (no HIGH). MED left: coins still flat lemon discs, ledger-flick/tithe strand an opaque black ribbon (brief, no floor ink), slam star hard-edged, weights a touch mustard at z8. review_fix2/.
- Peaks: all <= -1.6 dBTP (peaks.txt).

## Fix round 3 (coordinator, 2026-12-13) - NOT READY (r2 review FAIL: wing-as-arm and Compound Interest wind-up still open)
Current take **f21** (k39b clips, game 6882862d) + showcase **s18** (floor 12, seed 52, refectory, z8). Clips, phone cut, showcase + contact sheet and sheets were re-cut from f21/s18 (round-1 cut was f19/s16). Hit sheets for f21: `crops/fix3b/hs21_*.jpg`. Round-1 hit sheets: `crops/fix3/hs19_*.jpg` (review take: hs18_*.jpg); per-hit 2x2 grids are `crops/fix3/*_grid.jpg`.

### Clip fixes k34-k37 (installed before this round; game d0e4d6b8)
Crops are in `gateB/part7/` (k34 at its root, then `k35/`, `k36/`, `k37/`).
- **k34/k34b: the Balance is always held.**
  - Ledger and tithe stow it in the left fist (handslot.l, the right hold mirrored).
  - The right fists are closed. Ledger Lines writes in the air before his right breast, and the wing stays down.
- **k35: the Balance lies flat at death.**
  - DroppedProps `_rigid_verts` plus PropClipSync `_lie_down`. Top 0.145 m, tilt 0.1 deg, pans 0.012-0.081 m.
  - `guardian_death_props` checks top <= 0.2, tilt < 20 and the pans on the floor.
- **k36: the slam is beside him with his face clear.**
  - The fists turn about the grip point. Screen-clear at yaw 0/-45, and at yaw 45 from 0.43 s.
  - 3D clearance: head 25.9 cm, wings 32 cm.
- **k37: the ledger book is clear of the Balance.**
  - The open book is mounted on his outer side.
  - The slam was re-timed: handslot.r pop 0.156 -> 0.118.
- **k37 gates (W/k37.gates.txt, copied to `gateB/part7/k38_tithe/gates_k37_full.txt`):**
  - olgate past-cap 0 in every clip; FLOOR_TOTAL 0.
  - strut4: planks 0 (hair 0, robe 0); wing-tip fails 1584 (the accepted rest-pose wing tips, as k30-k36).
  - limb 2922 (k33 2924); silhouettes: no pair over 0.9 IoU.
  - Pops: tithe hand.l 0.133, slam handslot.r 0.118, ledger 0.103.

### Tithe leftover (this round)
- **Closed-ledger swap 0.78 -> 0.86** (mob_models). SNAP_FRAC and the "book" event moved with it to 0.86 / 1.55 s.
- **Result:** the Balance through the closed ledger went from **994 faces @ f89 to 0** (prop_gate, tithe).
  - The clips and the Balance are byte-identical to k37 (only mob_models changed), so the other gates stand.
  - Diff and numbers: `gateB/part7/k38_tithe/prop_gate_tithe.txt`.
- **Pan damping in tithe was tried and rejected.** x2.0 gave forearm 292, open ledger 757; x3.5 gave forearm 548, open ledger 806.
- **Still in prop_gate, sub-visible:**
  - Balance through arm_l: 56 @ f72.
  - Balance through its own forearm: 416 @ f101.
  - ledger_open through the stowed Balance's pans: 683 @ f52.
  - Crops at clip_shots size 5 (closer than z8) at 0.87 / 1.20 / 1.68 s, yaw 0 and 45: `gateB/part7/k38_tithe/tithe_s5.jpg` (size 8: `tithe_s8.jpg`). No crossing reads, so they are left as accepted minor.

### VFX (scripts/combat/olivier_fx.gd, olivier_brass.gdshader, new olivier_trail.gdshader, olivier.gd)
- **(a) Ledger flick ink.**
  - Starts at the quill's nib and is routed through a point 0.55 m out to his right at hand height (his right is the side his quill hand is on), then on toward the foe.
  - It is never higher than his hand and never crosses his head (test: 0.75 m out, all points >= 0.4 m from the head bone).
- **(b) Impacts.**
  - The flat lemon starburst of floor blades is gone.
  - In its place: ink cracks with a dark-brass lip on both sides, feathered to nothing at the edge (vertex alpha), gone in 0.45 s.
  - Plus a 3D dusty brass-stone puff rising and fading (0.2 s), gold sparks, and 16 dust motes in brass-toward-stone.
- **(c) Judgement.**
  - Every circle (where it hurts and where its weight lands) is pushed out to at least 2.0 m from him (`Olivier._clear_of_me`, turned off walls). This also applies to Compound Interest.
  - Brass shader: a three-stop ramp dark -> copper-brown mid (0.44/0.20/0.055, hue 23) -> gold, so the shade never passes through a low-value yellow.
- **(d) Sweep.** A thin streak (radius 0.012-0.05 m, was 0.025-0.13).
  - New olivier_trail.gdshader: a brass middle with a dark umber edge toward the silhouette, the tail see-through, faded to 0 over 0.3 s.
- **(e) Coins.** The weights' brass shader with a worn radial face: darker to the rim, a tarnished ring and a broad soft glint (shine 0.35, hi 0.78/0.52/0.28). A flat coin no longer fills with one highlight.
- **(f) Ink lashes (flick and tithe).** Translucent wet ink (alpha 0.42, a lit glossy blue-black), not an opaque unshaded black ribbon.
- **(g) Slam contact.** No hard-edged star; the soft puff, sparks and cracks described in (b).
- **(h) Tithe coin-pull test.**
  - Each seized coin is judged along its OWN flight (from where it was torn off to the pan it flies to) once it has flown 0.3 s on its own tween clock. A coin already freed has finished.
  - The check runs 0.58 s after the Tithe. The old check sampled at 0.38 s against one pan point while he moved (6/11 in one full run). Now: 10/10 judged closer.
- **New vfx_olivier checks:**
  - (a) flick from the nib, out to his right, clear of his head;
  - lashes translucent;
  - (b) impact: brass-lipped soft cracks plus dust, no flat spike pieces;
  - (c) 24 judgement circles with the hero at his side, all >= 1.2 m, and the shade warm;
  - (d) sweep: trail shader, thin, darker edge, faded;
  - (e) coins: brass shader, radial, soft glint.
- All pieces are real 3D, depth-tested, wall-cut (FloorClip / reach rays). No Light3D, no emission, nothing on him, no white rings, no cyan.

### Independent review (fresh subagent; review_fix3/: brief, review_r1.md, frame pulls x/; whole-clip strips every 0.05 s for every move plus the showcase death, hs18 hit sheets, showcase contact, tint strip; review_fix3/)
- **r1 (take f18): FAIL, 4 HIGH and 10 MED.**
- **Fixed this round (the VFX MEDs):**
  - ink lashes read opaque black (alpha 0.62 -> 0.42, blue-black wet);
  - sweep flat yellow (darker gold, wider dark edge);
  - slam small lemon flash and weak dust (dusty brass-stone puff, 16 motes);
  - coins bright yellow with lemon glints (darker coin brass, soft glint);
  - weights falling close to his robe (landings >= 2.0 m).
- **Passes:**
  - Death: the Balance and ledger lie flat.
  - Tint warm.
  - Weights land away with warm shaded sides.
  - No lemon starburst; no white, cyan or olive.
  - Elbows: no pop or inversion.
- **No r2 yet**: the open HIGHs are clip-level; a re-review is due after a clip round.
- **OPEN: clip-level HIGHs, not VFX, which need a clip round and a coordinator decision.** Each was checked against the frames (review_fix3/x/):
  1. **Judgement 0.5-2.4 s:** the Balance is in his right hand (mob_models handslot.r), but his raised right arm is hidden behind the spread wings, so at z8 the Balance reads as standing by itself. Hook 1.1-1.4 s is the same (MED).
  2. **Ledger flick, whole clip:**
     - The Balance is stowed in the left fist at the waist (k34b).
     - The open book is mounted 0.45 m outboard of that fist (k37, to clear the pole), so it reads as floating by an open-looking left hand.
     - The pole reads as standing in front of him.
  3. **Compound Interest 1.0-1.6 s (seen from behind):** the crossbar and chains drape across his head and shoulder on screen.
  4. **Third-arm read:** an upper wing seen edge-on rises over his head like a raised arm. Ledger (whole clip), tithe 0.4 / 1.2-1.6 s, coin spray 0.95-1.7 s, sweep 0.85-1.0 s.
  - **MEDs left with them:** open hands on the pole at the hook blow (0.92-1.0 s) and sweep (0.85 / 1.55 s); the quill hand open and the quill not reading at z8 in the flick.

### Tests and peaks (round-1 cut f19)
- Tests: his 11 groups (guardian_tripo, joint_lock, held_stow, pan_springs, skinning, mob_models, guardian_death_props, own_clips_only, clip_events, spring_jumps, vfx_olivier), run_job --retries 0, on the final code: ALL TESTS PASSED, 471 ok, 0 fail, 0 Parse/SCRIPT errors, 0 lambda prints; clean import (0 errors). godot_tests_final.log.
- Peaks: all <= -1.7 dBTP (phone -1.9, showcase -1.8, clips -1.7..-2.5; peaks.txt). Strut on final: clips are k37 byte-identical -> k37 strut4 (planks 0).


### Clip round k38, finished as k39b (2026-12-13; game 6882862d, WIP): the r1 clip HIGHs
Clips re-baked from the generator (olivier_b/gen); only coins, hook, judgement, ledger and tithe changed (track diff vs k38j: the other 11 clips byte-identical). Crops k37 vs final at the game camera (yaw 0/45/-45): gateB/part7/k38/k39_pairs/.
- **Judgement (0.5-2.4 s), Balance arm hidden at yaw 45:** the holding arm raised higher (jw_u/jw_l z +0.2), the right upper wing spread up and back (jw_ro 52 -> 75, jw_rf -22 -> -35), and the Balance no longer spun in the fist (jw_spin 60 -> 0). Fist outline against the floor (point-render measure "fistedge", hand cells next to empty floor): yaw 45 0.56/0.62 -> 0.71/0.88 (f60/f120), yaw 0 0.59/0.67 -> 0.73/0.68. Balance over his head on screen at yaw 45: 71 frames -> 4 (only the last rest frame); head-to-Balance 3D 0.170 -> 0.465 m. Crops: the raised sleeve and fist on the pole read at yaw 0, 45 and -45.
- **Hook (1.1-1.4 s):** the haul holds the Balance further out and back (hh_u (0.8,0.15,-0.55) -> (0.7,0.4,-0.55)), the haul key at 0.65 instead of 0.62 (the hand's pop 0.178 -> 0.136). Crops: at yaw 45 the arm now reaches out to the pole with the fist on it (k37: the pole stood alone). Head-to-Balance 0.137 -> 0.36 m.
- **Ledger flick, quill:** the quill was drawn, but mounted pointing back along his forearm, hidden by the sleeve (probe: 85% along the forearm toward the elbow). New mount (mob_models rot [-49.98,140.35,75.77], scale 1.15 -> 2.0): it stands up and out of the fist (up 0.6-0.8, out 0.55-0.75), tip about 1 m from his head; it reads as a feather in the fist at z5-z8 in the crops. The flick ink still starts at the nib (test: passes, 0.75 m out to his right). Quill fist fully closed (lq_fk 0.85 -> 1.0).
- **Ledger, left arm:** the left fist further out on the planted pole (lh_t (0.56,-0.38,0.06) -> (0.66,-0.45,0.12)): the arm reaches out and down to the pole at yaw 0 and reads straight at yaw 45.
- **Coins (0.95-1.7 s), right upper wing over his head at yaw -45:** the coins wing floor 75 -> 92 (both upper wings spread past level in 0.5-0.95 of the clip): right wing at yaw -45 now 0.4-10 cm BELOW the head silhouette in 0.95-1.65 s (k38j: 1-6 cm above); only the clip's last rest frame is above, as in idle. Balance over head on screen: yaw 0 1155 -> 164 points, yaw 45 3087 -> 2305.
- **Limb gate:** the k38 level-wing floors had raised it (ledger 32 -> 138, tithe 90 -> 185); ledger floor 75 -> 85 and tithe 75 -> 80 bring it back (ledger 31, tithe 163); tithe's Balance-over-head on screen also drops (yaw 0 3211 -> 2355, yaw 45 1831 -> 622) and its wings are no higher over his head.
- **Tests fixed (k38's own new checks were wrong, not the clips):** the flick's tucked-ledger distance is measured in his own units (the test world scales him; 0.62 m in world units); the Hook contact check now poses him at the Hook's own hit (it used whatever pose the moves before left him in).
- **Not done:** Compound Interest's yaw-45 overlap during the wind-up (~0.2 s) left as k38 (minor, 0.2 s).
- **k39b gates (all green):** track diff vs k38j: only coins, hook, judgement, ledger and tithe changed. prop_gate: no new item types. strut4 planks 0 (robe/hair 0; wing tips 1556, as accepted at gate B). Limb 2921 (<= 2924). Floor 0. Pops max 0.145 (sweep), hook 0.136. elbow_gate PASS. Gate files: gateB/part7/k38/k39_gates/.

### Take f21 / showcase s18 (k39b), tests and peaks
- Tests on the final code (his 11 groups, run_job --retries 0): **ALL TESTS PASSED, 472 ok**, 0 fail, 0 Parse/SCRIPT errors, 0 lambda prints; import 0 errors (`godot_tests_final.log`).
- Peaks (`peaks.txt`, all <= -1.5 dBTP): phone -4.0, showcase -1.6, clips -1.6 (compound interest) .. -2.2 dBTP.
- Takes f21 and s18: 2192 frames each, rc 0, no script errors.

### Independent review r2 (fresh subagent, take f21; `review_fix3/r2/`: brief.md, review_r2.md, x/ frame pulls)
- Material: whole-clip strips every 0.05 s (strips4), hs21 hit sheets, showcase contact sheet, the k37-vs-k39 crop pairs. Scope: new or regressed vs k37, plus the four r1 HIGHs.
- **VERDICT: FAIL (3 HIGH).**
- **r1 HIGHs:**
  1. Judgement 0.5-2.4 s, Balance unheld (and hook 1.1-1.4 s): **FIXED.** The raised arm and the fist on the pole read through the cast; in the hook the arm reaches out to the pole near the crossbar.
  2. Ledger flick (Balance at the waist, floating book, no quill): **FIXED** for the flick. The Balance stands at his side under his left hand; the book is put away; a white quill reads in his right fist and the ink starts at its tip and goes outward.
  3. Compound Interest crossbar across his head: **moved, still open.** Clear from about 1.15 s, but in the wind-up (0.4-1.1 s, seen from behind at the game camera) the pan, crossbar and chains lie across his head and neck: about 0.7 s, well over the accepted MED of about 0.2 s.
  4. Third-arm wing read: **still open.** Fixed in the ledger flick and mostly gone in coin spray, but present in sweep and compound interest.
- **HIGH (open):**
  - A. Compound Interest 0.4-1.1 s: the Balance across his head on screen (item 3).
  - B. Sweep 0.0-0.7 s and 1.2-1.7 s: an upper wing seen edge-on rises straight up over his head with a knob tip and reads as a raised arm (`x/sw.jpg`). The r1 window 0.85-1.0 s is clean. Wind-up and recovery are the blends from and to rest, and the k39 probe already noted the rest/idle pose holds an upper wing above the head on screen, so the likely fix is the rest-pose upper-wing fold (idle plus every clip's blend in and out), not one clip.
  - C. Compound Interest 0.0-0.5 s (new to the review): the same edge-on wing rises over his head like a raised arm with a fist; a weaker version stays to about 1.7 s (`x/ci_z8.jpg`).
- **MED:**
  - Tithe 0.3-1.05 s: the open ledger hangs in mid-air at shoulder height behind the Balance, with no hand on it.
  - Ledger flick recovery 2.55-2.75 s: the closed book reappears floating at his hip before he takes it to his chest (about 2.8 s).
  - Ledger flick 0.5-2.5 s: left hand open on the pole top.
  - Ink lashes (flick blows 1.13/1.65/2.18 s, tithe about 1.0-1.1 s): still a dark, mostly opaque ribbon with black droplets (thinner and browner than r1).
  - Hook 0.92-1.0 s: hand open on the Balance at the blow (carried over).
  - Known and accepted: the Compound Interest yaw-45 wind-up overlap (~0.2 s); the ledger left arm slightly foreshortened at yaw 0.
- **LOW:** the red-and-yellow vase-like object in tithe 1.05-1.6 s; in the judgement test clip the raised Balance touches the top edge of the frame.
- **Improved since r1:** sweep arc a thin brass streak with a dark edge; slam a dark ink crack, no lemon starburst; coin and weight highlights brass-orange; weights land away with warm shaded sides; death unchanged (Balance and book flat).
- **Why not fixed here:** B and C come from the rest-pose upper wing (all clips' blends, a gate-B accepted rest pose) and A is a wind-up re-key; that is more than the one targeted clip round this finish allowed, and it needs a coordinator call. Package NOT READY.

## Fix round 4 (k40-k46, 2026-12-13) - READY

Clip, rig and hand rounds after the r2/r3 reviews. Final clips **k45d** (game `tripo-rigs-olivier` **adfa08df**), rig **v5** (hand shells deleted, warm pale skin hands). Final cut: take **f23** + showcase **s20** (floor 12, seed 52, the refectory, zoom 8). Gate history and tools: `gateB/part7/k40` ... `k46` (each has NOTES.txt).

### What changed (k40-k45)
- **k40c - wings and props (coordinator ruling).** Upper wings fold over the crown at rest and through every clip (the "third arm" edge-on read is gone at yaw +-45); Compound Interest has no slam wind-up any more (hold lowered/out); the open tithe ledger lies on his left forearm; the tithe's seized "vase" is now a small ruby gem that flies into his LIVE pan (it follows the pan through its flight; test: he moves 0.6 m mid-flight, the gem ends 0.001 m from the pan); the ledger fist sits 10 cm lower on the pole; the flick's tucked book lingers 0.24 s through the blend-out (no float at his hip).
- **k41-k44 - wrists, grip and hands.** Wrist gate (flex <= 40, radial/ulnar <= 25, roll <= 30, snaps < 15/frame) on every clip: PASS 0 frames (was up to 178 frames per clip at k40c). The two-handed holds (Compound Interest, Weighing Slam) now use a **reversed (underhand) right grip** (coordinator ruling): the right fist turns over between the windows and back, the Balance unchanged. Regrip-window pops fixed (window ends taken after the floor pass). Ledger end: the Balance sits in his left fist before the meet (no longer 26 cm under the floor).
- **k45 - the pole in the palm, fingers round the prop.** See the root causes below. Post-passes on the baked clips: `seat45.py` (the pole moved 3-4.5 cm onto the gripping palm, every clip), `head45.py` (the Balance turned about the palm so it stays >= ~8.8 cm off the skull: ledger f122-143, slam f0-25), `wrap45.py` (per frame per finger, the curls solved against the real prop mesh: fingertips on the far side of the pole; book hands curled round the book).
- **k46 - warm hands.** r4 saw the new flat skin-tone hands as lavender/blue gloves under the game's violet light (his face is warmed by his own robe shader's skin branch, `skin_mid` linear 0.82/0.52/0.20; the separate hand material was a neutral grey-beige (178, 162, 154) and went lavender like his face did before fix round 2). A first try (206, 160, 124) still read lavender in the take; the final hand texture is sRGB **(226, 182, 116)** (rig v5, same `delface.py`, geometry byte-identical). Matched in the RENDERED take, not the texture: face vs hand in the same z8 frame (take f23 7.0 s) mean RGB 153/93/70 vs 148/86/68, hue 16 vs 13 deg, saturation 0.54 vs 0.54, value 0.60 vs 0.58: the same pale skin, neither lavender nor orange (`gateB/part7/k46/crops/face_hand_k46_v5.jpg`).

### Root causes found this round
- **Probe gap (k42-k43):** the in-game vs numpy "11.5 deg hand / 25 deg wing" gap was a units bug in `k42/probe/cmp.py` (it applied `np.degrees` to `forearm_twist.qang`, which already returns degrees) plus a one-seek-stale BoneAttachment for the props. Real gap: max 0.44 deg / 0.38 cm on every clip incl. idle; with every SkeletonModifier3D off the numbers are identical (no game-side layer). The one outlier (death `wing_hand.l` f132, 1.53 deg / 1.05 cm) is sampling time on the fall's fastest frame (the bone moves 8 cm and 4.2 deg per frame there: ~0.13 frame of seek timing), not a pose error.
- **Open / white hands (k43-k44):** the body mesh still carried the Tripo's OLD hands (white, open, skinned 100% to the lower arm) inside the new hands; every "open splayed hand" flag was that shell. k43 collapsed it, k44 deleted its 3887 triangles (+83 leftover shell islands) with every vertex attribute, skin and IBM byte-identical. **Skin decision:** the concept (`concept-art/tripo-input/olivier/front.png`) shows bare pale skin with gold rings, so the hands are skin tone, not a glove.
- **Draped grip (k45):** the fingers DID curl in game (finger bones match numpy), but the grip was one fixed curl not fitted to the prop, and the Balance's mount left the pole **2.4 cm off the palm**, past the finger roots: the fist closed on itself beside the pole and its first phalanges read as straight fingers lying on it. Fixed by the seat / head / wrap post-passes above.

### Gates (k45d clips, all clips every frame)
| gate | result |
|---|---|
| olgate past-cap (joint caps) | 0 frames, all clips |
| olgate Balance-skull | ledger 0.116 m (was 0.013 at k44h), interest 0.222, slam 0.072 @ f40 (1 frame under 8 cm: the swinging pans at the wind-up; 0.086 m by the static mesh) |
| floor | 0 frames (body and every prop) |
| prop_gate | FLOOR 0; types vs k40c see below |
| strut4 (wing/robe/hair planks) | planks 0; wing tips 1519 (k40c 1520, accepted) - see the strut note |
| limb | 4076 (accepted ceiling ~4110: wing contacts from the ruled fold) |
| pops | max 0.138 m/frame (death handslot.r; slam 0.134) < 0.15 |
| keys IoU > 0.9 | none |
| elbow gate | PASS |
| wrist gate | PASS, 0 frame-hands |
| probe (in-game vs numpy) | max 1.53 deg / 1.05 cm (death f132, fastest fall frame); else <= 0.44 deg |
| tests (11 groups + vfx_olivier incl. held_stow, guardian_death_props, gem) | ALL PASSED, 473 ok, import 0 errors |

**Strut note.** k44h/k45d first reported 0 wing-tip strut frames (k40c 1520). That was an artefact: the k44 rig's mesh dumps drop the 3958 deleted hand-shell vertices, so `parts4.npz`'s vertex indices no longer matched (the k45 `strut4b.py` face filter only stopped the crash). Re-indexed parts (`k46/parts4n.py`, nearest vertex on an unchanged pose, all matches < 1 mm): k40c 1520 -> k45d **1519** (wing_low tips 1515, wing_up 4, planks 0). Use `parts4_k44.npz` with the k44+ rig.

**prop_gate types new vs k40c (the seat moved the Balance 3-4.5 cm), judged at z8:** sweep Balance vs the held book/robe/torso @ f47-61 (fast swing; the crossbar passes at the book's lower corner), judgement pans vs wing @ f106 (screen-side overlap), tithe Balance vs left hand/skirt @ f74, ledger quill vs stowed Balance @ f140, ledger pole vs robe hem @ f153 (2.55 s, the pole end passes into the hem at the shin; not visible at yaw 0/+-45 at the game camera: `gateB/part7/k46/skirt_*.jpg`), glide Balance/forearm @ f7. None read at the game camera (r4: "sweep book and ledger robe hem: no clipping visible at z8"). Stagger's Balance/book crossing fell 435 -> 6 faces.

### Reviews
- **r3** (take f22, k40c + gem): no HIGH left after the gem fix (r3 HIGH was the gem's silhouette; re-review MED: it flew to a stale pan point -> fixed in k41). MEDs: flick ink ribbon opaque, flick left hand open, hook hand open 0.90-0.95, magenta glow at death start (= the shared Soul Crystal loot light, out of scope).
- **r4** (fresh subagent, take f23 on k45d, `review_fix4/r4/`): **VERDICT FAIL** on k45d (3 HIGH, 3 MED; `review_fix4/r4/review.md`). Passed: arm/wrist volume, the Compound Interest turn-overs, the slam start clear of his head, the tithe gem into the pan, the ledger end (Balance always in a hand, no float or jump), sweep book and ledger robe hem (no clipping visible at z8).
  - HIGH 1 hands lavender in every move -> **FIXED** in k46 (above; re-take f23/s20 on rig v5, checked in the rendered take).
  - HIGH 2 ledger flick 2.22-2.32 s a pan's rim over his chin from the take camera -> **not changed, MED**: screen overlap only; in 3D the Balance (pans included, swinging) stays >= 0.116 m off his skull (olgate), 0.1 s.
  - HIGH 3 judgement 0.5-2.4 s the raised Balance and chains over his face -> **not changed, MED**: in 3D the Balance never comes nearer than 0.439 m to his skull (olgate), the pose is the k38/k40 raised-overhead pose (the seat moved it 4.5 cm); r3's take saw him from the side, this take's camera sees him from the front-right so the raised Balance projects across his face. A re-key would be new motion (out of this round's scope).

### Accepted / MED (game-camera bar: "really good, not perfect")
- limb 4076 (wing pairs from the ruled fold, worst depth <= 5.7 cm, not visible in crops).
- Slam lower (left) fist ~0.5 s reads draped only at extreme close range (accepted at the game camera); slam left-hand pole drift up to 5.7 cm at f45.
- Slam Balance 7.2 cm off the skull at f40 (one frame, swinging pans).
- r4 MEDs: slam return turn-over 1.45-1.62 s hand open, pole beside the palm ~0.15 s (seated again from 1.65); hook blow 0.88-0.97 s right hand reads as an open pointing hand (better than r3); ledger flick 0.3-2.1 s the left hand on the pole sits in front of his hood from the take camera (pole ~10 cm off his face). Plus r4 HIGH 2/3 as above.
- The white sleeve-lining plane inside the cuff (visible at close range as a blue-white patch at the wrist under the violet light) was not changed.
- Hook test flake: once in five runs "the Hook's contact is on the hero only" reported 0 sparks (fin5 on k45d); the gall run and two reruns passed (9 sparks). Pre-existing test (k39), not changed.

### Tests and peaks (final cut f23 / s20)
- Tests on the final code (rig v5): 11 groups + vfx_olivier (held_stow, guardian_death_props, gem) **ALL PASSED, 473 ok**, import 0 errors (fin5 f23).
- Take f23 2192 frames rc 0; showcase s20 (floor 12, seed 52, the refectory, zoom 8) 2192 frames rc 0.
- Peaks: phone -2.0, showcase -1.6, clips -1.6 .. -2.0 dBTP (all <= -1.5).

## Shared DroppedProps check (k36, 2026-12-12)
k35 changed shared code: `scripts/world/dropped_props.gd` (a skinned prop's shape and floor contact come from its non-`spring_` vertices only) and `scripts/world/mob_models.gd` (PropClipSync `_lie_down` for the dead Balance's pans). This checks that no other Guardian's dropped props moved.

- **Method.** New dev tool `tools/drop_probe.gd` (game 12866bd9). Each Guardian dies as the `guardian_death_props` test plays it: the death clip to its end, frozen, then 30 frames with DroppedProps running. The tool prints every held prop's resting transform and shoots it at the game camera (yaw 0). It ran twice in the same worktree with the same clips: once with both scripts at 55448e66 (before k35), once with the current ones.
- **Result.** All 21 props of the 14 Guardians (Malakar, Lilith, Lazarus, Lazarus chained, Isaac, Evelyn, Evelyn judged, Ravus, Aria (holds nothing), Lucia, Abbess, Gorger, Inquisitor, Bell Ringer) are **identical** to 4 decimals in position, tilt, lowest and top.
  - The before/after pairs are in `gateB/part7/k36/dropped_props_pairs.jpg`. The raw lines are `dropped_props_before_55448e66.txt` and `dropped_props_after_k36.txt`.
  - The images differ by 0 to 349 pixels (over 24/255) in Aria, Ravus, Inquisitor, Abbess, Lucia and the Bell Ringer. These are their running spring/cloth/VFX frames, not the props: the numbers are identical.
- **Why it cannot differ.** `_rigid_verts` returns the full vertex array for an unskinned mesh, and for a skinned mesh whose bones are all `spring_` (Isaac's rosary) or none `spring_`. A scan of every held glb in mob_models shows that only `olivier_balance.glb` mixes spring and rigid bones. `drawn_points(..., only="")` keeps its old path. PropClipSync only attaches to props with `held_*` animations, and `_lie_down` needs the `balance` and `spring_pan_*` bones, so it runs on Olivier's Balance only.

| Guardian | prop | position (x, y, z) m | up-axis tilt deg | lowest m | top m | before vs after |
|---|---|---|---|---|---|---|
| malakar | malakar_axe | -1.9822, 0.1248, 1.2086 | 90.10 | 0.0500 | 0.1939 | identical |
| lilith | lilith_staff | -1.5809, 0.3341, 1.0858 | 90.00 | 0.0500 | 0.6387 | identical |
| lilith | lilith_book | 1.0230, 0.1043, 0.9135 | 89.20 | 0.0517 | 0.1586 | identical |
| lazarus | lazarus_axe | -1.3933, 0.1259, 1.4943 | 90.10 | 0.0500 | 0.1996 | identical |
| lazarus | lazarus_shield | 1.4593, 0.3189, 3.1131 | 90.86 | 0.1394 | 0.6464 | identical |
| lazarus_chained | lazarus_axe | -1.4678, 0.1303, 1.6162 | 90.10 | 0.0500 | 0.2081 | identical |
| lazarus_chained | lazarus_shield | 1.5328, 0.4010, 3.3302 | 90.87 | 0.2081 | 0.7470 | identical |
| isaac | isaac_staff | -2.0757, 0.1239, 1.4492 | 90.00 | 0.0516 | 0.1977 | identical |
| evelyn | evelyn_sword | -1.0968, 0.0928, 0.4352 | 90.10 | 0.0500 | 0.1364 | identical |
| evelyn | evelyn_shield | 1.1907, 0.1116, 0.4369 | 88.71 | 0.0500 | 0.2460 | identical |
| evelyn_judged | evelyn_sword | -1.3237, 0.1017, 0.5252 | 90.10 | 0.0500 | 0.1543 | identical |
| evelyn_judged | evelyn_judged_shield | 1.4611, 0.0777, 0.5920 | 88.12 | 0.0500 | 0.4666 | identical |
| ravus | ravus_sabre | -1.2941, 0.0849, 0.4422 | 89.96 | 0.0517 | 0.1176 | identical |
| lucia | lucia_sword | -1.2762, 0.0988, 0.4287 | 90.06 | 0.0500 | 0.1483 | identical |
| abbess | abbess_crozier | -1.0695, 0.5428, 2.2669 | 170.92 | -1.3361 | 2.0353 | identical |
| abbess | abbess_bell | 1.1034, 0.4796, 2.1841 | 131.32 | 0.4612 | 0.9319 | identical |
| gorger | gorger_cleaver | -1.0927, 0.0955, 0.1019 | 90.00 | 0.0500 | 0.1410 | identical |
| gorger | gorger_meat | 1.1130, 0.2616, -0.2711 | 90.00 | 0.0503 | 0.4831 | identical |
| inquisitor | inquisitor_brand | -0.6735, -0.6601, 1.1834 | 98.76 | -1.0959 | -0.5218 | identical |
| inquisitor | inquisitor_shackle | 0.6735, -0.6601, 1.1834 | 98.76 | -0.6807 | -0.4193 | identical |
| bell_ringer | bell_ringer_bell | 1.3622, 0.5527, 1.2809 | 75.67 | 0.0500 | 0.7179 | identical |

## Fix round 5 (k47-k50, 2026-12-13) - READY

Coordinator's final review: 5 HIGHs (slam book pop, ledger flick grip, tithe book at the face, judgement arm locked, hook
pan over the face) plus the forearm restore. Then r5 (2 HIGH), r6 (1 HIGH) and the coordinator's Compound Interest
book. Final: game `tripo-rigs-olivier` **c7683dfd** (k50; k49 WIP 24752279 before it), take f23 / showcase s20 on the
k50i clips, rig v8. Evidence: `../gateB/part7/k47/` .. `k50/` (NOTES, crops, gates, tools, reviews).

### What changed
- k47: Judgement elbow bend + sway (jw_bend, side lean, ~0.7 Hz sway); Hook thrust forward/lower with an in-between
  that swings the Balance out at his right; Tithe open book lower (bal_t) and the quill pinched; ledger-flick seat cap
  4.5 -> 6.5 cm; rig v6 forearm restore (welded forearm island kept up to the wrist plane).
- k48: Slam / Compound Interest book tucked at his left side (tuck48: the hand slot keyed hand -> chest-socketed tuck and
  back, no HeldStow swap, no hip mount); Tithe open ledger remounted (book48) and the closed ledger clear of the head
  (0.109 m); Judgement shoulder hike removed (jw_clav 0), head clearance 0.087 m; rig v7b (forearm in the skin material).
- k49: Ledger flick fist seated on the pole (seat49 IDEAL_OVR); Hook haul low and out at his right (min screen pan-head
  0.298 -> 0.396 m); rig v8 (restored forearm ends inside the cuff, no flaps; nodes/skins/IBMs identical); slam pans damped.
- k50 (r6 HIGH, Tithe ledger swap): the open book went at 0.62 of the clip and the closed one came at 0.86, his left hand
  empty for ~0.3 s and the closed book popping in full size (the same timing since fix round 3; k45d / round 4 had it too).
  Now both swap at 0.6759 (mob_models, Olivier.SNAP_FRAC, the "book" sound event at 1.217 s), and HeldStow has a "fold":
  the closed book starts exactly where the open book is in his hand, at the open page's size (scale 0.55: the right half
  shut onto the left), and eases into its own mount over 0.25 s of clip time (clip time, so seeks and slowed playback
  agree). A clip-side version (the hand slot keyed for the fold, k50/tools/snap50.py) was tried first and dropped: the game
  imports the clips at 30 fps, so the keyed fold and the swap could not land on the same frame (a one-frame jump to his
  chest, crops/tithe_trial_slotkeyed_30fps_glitch_y-45.jpg).
- k50 (coordinator, Compound Interest book belt -> hand in ~3 frames): the left fist leaves the pole at 0.86-0.90 and
  reaches down to the book tucked at his left hip (gen `ci_take` at 0.94); tuck50 carries the book rigidly in that hand
  from there and seats it in its cradle by the clip end (hand-book centre at the take 12 cm, was 48 cm).
- Before | after: before = crops/before_tithe_r6_1.1-1.6.png, before_sc_tithe_pop_r6.png, before_ci_book_r6.png (r6, k49
  take); after = crops/tithe_after_1.05-1.60.jpg, sc_after_24.75-25.35.jpg, ci_after_1.95-2.45.jpg (this take) and the
  frame-by-frame game shots at yaw 0/45/-45: tithe_k50i_shots_1.17-1.35_y0_45_-45.jpg, interest_k50i_shots_2.05-2.40.jpg
  (open book in the hand to 1.20, the shut book in the same hand at 1.217, at his chest by 1.35; no empty frame).

### Gates (k50i clips, all clips every frame; gates/k50i.gates.txt)
| gate | k50i | k49h |
|---|---|---|
| olgate past-cap / head under 8 cm | 0 / 3 (CORRECTED in round 6: Tithe Balance 0.058 m @ f79, 3 frames, the swinging pans after the swap; the "0 / 0" first written here came from an older gate run. Fixed in k52: 0.194 m) | 0 / 2 (slam) |
| floor (body + props) | 0 | 0 |
| limb pairs | 4131 | 4134 |
| pops (max) | 0.138 (death handslot.r; interest handslot.l 0.129) | 0.138 |
| keys IoU > 0.9 | 0 | 0 |
| elbow | PASS | PASS |
| wrist | PASS 0 | PASS 0 |
| strut4 (parts4_v8) | 1531 | 1528 (k45d 1519 like-for-like index) |
| probe (game vs numpy) | 1.53 deg / 1.05 cm (death f132, fastest fall frame) | same |
| head clearance ledger (min) | tithe 0.089, interest 0.098 m | - |

prop_gate new types: Tithe "balance through ledger 3047@73", "ledger through hand_r 2196@74", "balance through arm_l
121@83" are the CLOSED book at its plain hand mount from f73 - prop_gate does not model the game-side fold, during which
the book is still where the open book was (the game shots and r7 show no clash). Interest "ledger through skirt_legs
2859@138" (was 1906@132) is the book carried up against the robe; head 63@7 (was 273@137) and own_forearm better.

### Tests and take
- 11 groups + vfx_olivier: 475 ok, ALL PASSED (gall k50i, and again in fin5 f23). New check: the Tithe's two ledgers
  swap on the same fraction, at the snap, the closed one folding out of the open one.
- Take f23 / showcase s20 (floor 12, seed 52, the refectory, z8): rc 0, 2192 frames each; rig v8, clips and the hand png
  not reverted by restore_shared (git clean on them). Peaks (peaks.txt): <= -1.7 dBTP (showcase -2.3, phone -2.0).

### Reviews
- r5 (k48): FAIL 2 HIGH (flick pole-hand gap, hook wind-up pan over the head) -> fixed in k49.
- r6 (k49): items 1-8 PASS; 1 HIGH (the Tithe ledger swap) -> fixed in k50.
- r7 (k50 take, fresh subagent; `../gateB/part7/k50/r7/review.md`): PASS, no HIGH. A Tithe swap PASS, B Interest return
  PASS, r6 items 1-8 PASS on the new take.

### Open (MED / LOW, listed honestly, not fixed)
- MED (r7): Tithe, the shut book is hard to make out for ~5 frames after the snap (1.217-1.300) behind the swinging pans
  on the dark red tiles; it reads as a soft "book appears" beat, not a pop.
- MED (r6): Coin Spray, the closed book stands at shoulder height with the hand almost hidden behind it (reads unsupported).
- MED (r6): Judgement upper pan hangs near his ear at 2.0-2.2 s (about 10 px clear) and briefly covers the raised grip.
- MED (r6): Slam recovery, a pan hangs in front of his chest 1.72-1.85 s.
- MED (r6): Tithe crossbar and chains across his waist during the quill phase (0.3-1.13 s).
- LOW (r6): Ledger flick fingertips abut the pole rather than visibly wrapping it (0-3 px, zoomed only).
- LOW (r6): Hook fist on the crown for ~4 frames (1.15-1.21 s), arm hidden behind the head.
- LOW (r7): Compound Interest lift is quick (~0.12 s) and the hand is behind the book for half of it; Hook pan in front
  of the waist 0.4-0.6 s.
- LOW: a small pale lining patch inside the idle cuff at close range.
- strut4 1531 vs 1519 for k45d like-for-like (wing_low tips; not visible at z8).

## Fix round 6 (k51-k53, 2026-12-14) - READY (r9 PASS)

Coordinator's final review of k50: 2 HIGHs. Game 0db07024 (WIP; k52f clips + balance), tools gateB/part7/k52/.
| item | before (k50) | after (k52f) | how |
|---|---|---|---|
| HIGH 1 slam wind-up (showcase 5.25-5.55 = slam 0.10-0.40 s) | a pan 0.4-0.75 m over his head, screen pan-head 0.058 | both fists low at his right hip, pans <= 1.69 m, screen 0.60 m; showcase 5.20-5.60: Balance low across the belt, nothing over the head (frames/sl_5.20-5.60.jpg) | gen sl_side (k51) |
| HIGH 2 ledger flick exit | Balance across his body in ~3 frames, pan at the chin | low two-fist pass ~20 frames; Balance (handslot.l) <= 0.13 m/frame (k52e 0.17); l->r hand-over jump 0.17 m -> ~0.04 (pole carried in the right fist, slides to its mount); showcase 21.45-22.10 and phone 13.95-14.67: no snap, pans low (frames/lg_*, ph_*) | gen lg_low/lg_home (k51) + lx_ta/tb/t0 0.815/0.845/0.868, warp52 (retime f118-140 by grip travel + hand turn), swap52 |
| slam book head clearance | 9.4 cm (k51: 7.2 at f3) | 8.6 cm (f113) | tuck52: the book starts its tuck from its f0 pose carried by the chest, not the turning hand |
| Tithe Balance head clearance | 0.058 m @ f79, 3 frames (the round-5 "0 / 0" was stale) | 0.194 m | pan_swing PS_CLIP_DAMP tithe 1.8 (the swinging pans after the swap) |
| ledger book f152 | 0.031 (k51c) | 0.145 m | lg_home |

Bake diff vs k50i: only slam and ledger clips (tithe only in the Balance pan bake).
Gates k52f (gates/k52f.gates.txt): olgate past-cap 0, head < 8 cm 0; floor 0; limb 4132; pops max 0.140 (ledger handslot.l f147, empty slot after the swap; death 0.138); elbow PASS; wrist PASS 0; prop_gate: no new types (slam/ledger/tithe subsets of k50i); strut4 1538 (k50i 1531, wing_low tips); probe 1.62 deg / 2.00 cm (same as k51c).
Tests: gall 475 ok ALL PASSED; fin5 474 + the known hook-spark flake, rerun 475 ok ALL PASSED. Take f23 / showcase s20 (floor 12, seed 52, refectory, z8): rc 0, peaks <= -1.6 dBTP; rig v8, clips, balance and hand png not reverted.
Review r8 (fresh, r8/review.md): A slam wind-up PASS, B flick exit PASS (MED: pole free of both hands ~4 frames at 2.15-2.22 in close shots; pans before belly/lower chest ~4 frames 2.20-2.27), C flick fist PASS (LOW: knuckles set back at x5), Tithe/slam book/Interest/Hook PASS. FAIL: HIGH-1 Judgement 0.57-1.45 s, a pan and the crossbar over his face at z8 (r8/S3_judg_head_*.jpg). Judgement is unchanged since k50 (r7 PASS); olgate Balance-head 0.232 m, i.e. the raised Balance overlaps his head from the high camera. Not re-keyed this round (budget): needs a coordinator call (accept as MED like r4, or re-key jw_pose lower / out to his right).

### k53 (r8 HIGH Judgement + coordinator: flick-exit grip REQUIRED)
Game 91c15841 (clips + balance k53h in 0a81fee7), tools/evidence gateB/part7/k53/.
| item | before (k52f) | after (k53h) | how |
|---|---|---|---|
| r8 HIGH Judgement 0.57-1.45 s: pan + crossbar over his face at z8 | screen pan/chain/crossbar to head centre, 0.4-2.4 s: 0.006 m (yaw -90), 0.056 (-67.5), 0.241 (-45) | >= 0.333 m at every yaw -90..45 (0.378 / 0.333 / 0.376 / 0.491 / 0.710 / 0.898 / 0.979); rear yaws >= 0.30; olgate head-Balance 0.232 -> 0.439 m | jw_pose: arm out to his right and FORWARD at head height, pole tilted out (jw_u (0.8,-0.6,-0.4), jw_l (0.8,-0.6,-0.05), jw_aim (-0.35,-0.15,1.0)); elbow bend 16.6-21.1 deg, sway/lean/pan lag kept, shoulder_raise.r 139 -> 99 (cap 140) |
| flick exit: pole touching neither hand (r8 MED, coordinator REQUIRED) | palm-to-pole, nearest fist, f110-156: worst 44.1 cm (24 frames > 4 cm, f123-149) | worst 1.7 cm, 0 frames > 4 cm (pole_k53h.txt) | grip53: the Balance rides rigid in the left fist from the flick, twists about its own axis to the swap pose, turns about the left palm onto the right palm (both fists on it f138-143), then swap52 carries it in the right fist |
| r7 MED upper pan by his ear 2.0-2.4 | - | cleared (same screen numbers) | the re-key |
Bake diff vs k52f: only judgement and ledger. Gates k53h: olgate past-cap 0, head < 8 cm 0; floor 0 (prop_gate FLOOR_TOTAL 0); limb 4132; pops max 0.140 (unchanged); elbow PASS; wrist 0; prop_gate no new types (ledger adds a 36-face balance x own_forearm contact at the regrip, judgement own_forearm 944 -> 18); strut4 1533 (k52f 1538); probe 1.62 deg / 2.00 cm. Tests 475 ok ALL PASSED (gall and fin5). Take f23 / showcase s20 (floor 12, seed 52, refectory, z8): rc 0, peaks <= -1.6 dBTP; rig, clips, balance and hand png checked unchanged after restore_shared.
Review r9 (fresh, gateB/part7/k53/r9/review.md): PASS, no HIGH. MED: ledger exit pan crosses his lower chest/belly ~5 frames (showcase 21.65-21.73), never the face; Judgement at the z8 facing angle reads as the Balance held forward at chest height more than "raised". LOW: judgement arm near straight at showcase 28.5; flick fist mostly behind the cuff; Tithe pan rim touches the back of his head ~3 frames (1.37-1.42).


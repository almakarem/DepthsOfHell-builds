# Inquisitor package (step 0, voice, foley, wiring, VFX) - round2/inquisitor_ownrig/pkg

Branch `tripo-rigs-inquisitor` (on the gate-B rig 4b592ca). Everything below was checked in the game at the game camera
(zoom 8), real game lighting (no dev light), seed 52 floor 12 (the refectory room).

## Files here
- `step0/`: the confess fix (stills and gate numbers, below).
- `ba/inquisitor_<move>_z8.mp4`: before | after per move. Before = take b1 (`INQUISITOR_FX=0`, his clip events moved aside:
  the stock look and sounds); after = take n4 (this package, final bake k3u), and n5 / n7 for shackle, pyre / splash
  after the follow-up (below). Sound is the new take's.
- `inquisitor_phone.mp4`: phone cut, every move before then after, each with its own sound.
- `inquisitor_showcase.mp4` + `inquisitor_showcase_contact.jpg`: the after fight, hero hidden, death in full.
- `sheets/<move>.jpg`: before | after frame strips (z8) of the final take, the ones the self-review saw.
- `voice_vs_gorger_spectrum.png`: his voice against the Gorger's (same cast voice).

Code: `tripo-rigs-inquisitor` 6f3684b (on 4b592ca): bake k3u, voice, foley, InquisitorFx + 9 effects, tests; follow-up 643c6e3; follow-up 2 580d191; follow-up 5 9d41c03 (bake k3x); follow-up 6 7301dd1 (bake k4a); follow-up 7 3a0395f (effects and trims; ba/phone/showcase from n19, heat ba n18, sc17).

## Follow-up 7 (polish: effects and trims only, no clip changes)
Bake k4a unchanged; take n19 (floor 12 seed 52 refectory, z8); showcase sc17 (sc14's flags: hero hidden, zoom 10,
focus_weight 0.75, clear 1, after 3.4). Game commit 3a0395f.
1. **Brand, the iron to its mark** (`InquisitorFx.iron_glow`, `_brand_streak`): from the wind-up (the cone warning's
   time) to the hit the iron's head glows red-hot: a soft halo (0.42 m) and a hot face (0.17 m), ember orange-amber,
   never white, drawn as a child of the iron's own mesh at its head (pulled 0.24 m toward the camera, in front of the
   head's block: in n18 the block hid the glow's heart). Additive, unshaded, depth-tested; no light, nothing on his
   body. It cools over 0.3 s at the hit. At the hit a short fire streak (grows 0.07 s, holds 0.08, burns out 0.2)
   runs from the iron's head to the branded hero's body, with a dozen embers riding it and scattering at the mark
   (on a miss: along the thrust to the floor, at most 3 m). `fu7/brand_iron_glow_n19.jpg` (ba 0.4-0.95 s),
   `fu7/brand_streak_n19.jpg` (ba 1.0-1.2 s).
2. **Brand hairlines**: the thin near-white streaks rising off the hero over his hat (ba 1.03-1.15 s) were the sparks'
   hot tier (spark_burst's white streak tips, warmed only to #ffe2aa). That tier is dropped from VFX_Inquisitor_Brand;
   the rest of the sparks are ember orange, fly 0.6-1.6 m (was 1.6-4.4) and fall harder. Depth-tested as before.
   The heat's drips take ember tips too.
3. **Heat embers past the walls**: the Effekseer ember swirl is gone from VFX_Inquisitor_Heat (no per-particle clip
   there); `InquisitorFx.heat_embers` lays 36 embers off the iron's head, each killed when a wall stands between it
   and the iron, or when, as the camera sees it, it draws neither over a wall nor over floor on his side of the walls
   (the dark beyond the wall cap). Soot rises less. `fu7/heat_embers_n19.jpg`, `fu7/heat_embers_n18.jpg`.
4. **ba tails**: every window now ends 0.2 s before the next move's log line (was 0.05), and ba.py reads each side
   only to its OWN end before holding its last frame (it read both for the longer side's length, so the shorter side
   ran into its regroup: confess's 3 frames). Proof: `fu7/reframe_margins_n19.txt` finds the re-frame (frame jump)
   after every window in n19 and b1: all 8 moves end 0.133 s before it (>= 0.1). The LAST frame of every ba file
   and of the phone cut (and of each of its 16 parts): `fu7/last_frame_every_ba.jpg`, `fu7/last_frame_phone.jpg`,
   `fu7/last_frame_every_phone_part.jpg`, `fu7/last_frame_check.txt`: each is still the move's own framing.
   The heat ba clip comes from n18 (same heat code; n19's heat had no voice line, peak -9 dB); every other from n19.
5. Refreshed: all 8 `ba/` clips (b1 | n19), the phone cut (b1 / n19), the showcase + contact sheet (sc17; death frames
   by death_pick mid 1.5 / ground 2.5 s, land 1.9 s, take end 3.42 s). True peaks (`fu7/peaks.txt`): ba brand -1.7,
   shackle -2.0, chains -2.0, heat -1.9, confess -1.6, splash -1.7, verdict -1.8, pyre -3.2; phone -1.7; showcase -1.7 dBTP.
6. Godot import 0 errors; md5 effects/ = vfx/effects = imported source for all 9; parse check inquisitor_fx.gd and
   inquisitor.gd 0 Parse Error; vfx_inquisitor ok 15 fail 0 (new: iron glow on the iron at its head, streak from the
   head to the mark, embers, glow cooled at the hit, no spark streaks, own heat embers, ember over the void killed),
   --retries 0; 0 SCRIPT ERROR (tests, n19, sc17).

## Follow-up 6 (verdict only: a deliberate two-handed strike into the floor)
Bake k4a; take n16 (floor 12 seed 52 refectory, z8); showcase sc14 (sc13's flags). Game commit 7301dd1.
`fu6/cmp_vs_k3x.txt`: verdict 1.011 m, every other clip (brand and shackle included) 0.00000 against k3x.
1. **Verdict** (2.6 s, 60 fps clip frames, hit f66 = the hit event 1.10 s): wind-up f8-58, the gavel raised high in both
   hands (shackle fist on the haft below the iron's), the torso rising and leaning back; a held top key at f58 smooths
   the swing so the haft never runs through his left fist; the drive f58-66, both fists on the haft, knees bent
   (hips dropped, bowed 30 deg), the iron's head struck into the floor IN FRONT of him (0.76 m ahead, slightly to his
   left; its lowest 0.086 m at f69, the head block resting on the stone) with the chain flung out taut forward-left;
   a short hold f66-81; at f87 the shackle hand comes off the haft up before his chest, then the k3x recovery: the iron
   up before his knee (f94) and to his chest (f105), the shackle arm out at the condemned, back to ready by f156.
   `fu6/verdict_sequence_k4a.jpg` (side + front, f20-f130), `fu6/verdict_ingame_n16.jpg` (in game).
2. **Effect timing**: unchanged. The hit event stays at 1.10 s (the new impact; a `floor` event now lands there too);
   the cross goes over the sinner and the gavel's knock plays at the iron's head (`InquisitorFx.verdict` uses
   `iron_head`), so it now lands in front of him where the head strikes. Events re-derived (verdict only).
3. **Gates (k4a vs k3x)**: CAPWARN 0. prop_gate 0 crossings in every clip; verdict brand->head 0.421 m, shackle->head
   0.433 m (HAT_BANDS 8 cm met); floor 0 frames under; the iron's head nears the floor only at the impact (f66-81).
   Slide 0. Pops verdict l 0.025 / r 0.014 m (k3x 0.024 / 0.014). Limb worst unchanged (rest-pose 2.1/2.4 cm at f0;
   verdict 212 frame pairs vs 223). Strut 13 (death belt) + 0, same as k3x. Every other clip's rows identical.
4. **Silhouettes**: `fu6/silhouettes_hit_k4a.jpg` (all 8 + idle at the hit, 5 views), IoU in `fu6/sil_iou.txt`.
   Verdict vs brand 0.39-0.51, vs confess 0.42-0.49 (k3x's limb-hang read close to idle); its closest are splash
   0.60-0.68 and chains 0.63-0.67.
5. Refreshed: `ba/inquisitor_verdict_z8.mp4` (b1 vs n16, tail trimmed), the phone cut, the showcase + contact (death
   frames by death_pick 1.5 / 2.5 s), `sheets/inquisitor_verdict.jpg`. True peaks: verdict -2.2, phone -1.9,
   showcase -2.2 dBTP.
6. Godot import 0 errors; vfx_inquisitor ok 14; the 16 groups + vfx_inquisitor ok 625 fail 0, retries 0; 0 SCRIPT ERROR (tests, n16, sc14).

## Follow-up 5 (final check FIX: brand blocking, shackle should-fix)
Bake k3x; take n15 (floor 12 seed 52 refectory, z8); showcase sc13 (sc12's flags: focus_weight 0.75, zoom 10, hero hidden,
clear 1, after 3.4). Game commit 9d41c03. `fu5/cmp_vs_k3u.txt`: brand 1.083 m, shackle 0.767 m, every other clip 0.00000.
1. **Brand** (60 fps clip frames, hit f45): wind-up f11-32, the iron raised to shoulder/head height (fist 1.89 m, haft
   up ~50 deg, the hat clear); lean-in step into the press f36-43; press hit f45, held f54-65,
   recover f84-108. The press lays the haft ACROSS in front of him with the head out at his front-left at hip height
   (head ~1.3 m forward, 0.99 m lowest, never pointing down his leg); the free arm is out to his side, chain hanging.
   Why across: in a first n15 take (bake k3w, discarded) a forward or out-right press ran along the game camera's line and read as the iron hanging
   to the floor by his leg; across the body it reads in every yaw (sheet below).
2. **Shackle**: sideways wind-up f11-32 with the torso turned 38 deg, chain laid out taut behind him; throw f38-45, the
   arm extended at the hero at the release (hit f45), held taut to f78; hard reel-back f82-93 (lean back 14, weight
   shifted back), recover to f108. Effect unchanged; `inquisitor_fx.gd` CHAIN_HOLD 0.55 -> 0.28, CHAIN_BACK 0.3 -> 0.22,
   so the reel starts with the clip's pull (in game the clip runs x1.4 after its hit). Events: chain 0.683, hit 0.75,
   chain (pull) 1.417 s. In n15 the chain leaves his fist at the hit and reels as he pulls (`sheets/inquisitor_shackle.jpg`).
3. **Gates (k3x vs k3u)**: CAPWARN 0. prop_gate 0 crossings; brand->head 0.537 m, shackle->head 0.452 m (HAT_BANDS
   8 cm met); floor 0 frames under; iron lowest brand 0.988 m, shackle 0.969 m (held up, never tips). Slide 0. Pops brand
   l 0.031 r 0.059 m (k3u 0.024/0.062), shackle 0.059/0.057 (same). Limb worst unchanged (the rest-pose arm>trunk
   2.1/2.4 cm at f0, present in every clip; frame counts brand 95 vs 131, shackle 140 vs 107). Strut 13 (death belt) +
   0, same as k3u.
4. **Silhouette sheet**: `fu5/silhouettes_hit_k3x.jpg` (all 8 attacks + idle at the hit frame, game camera z8, yaw 0,
   +20, -20, +45 front-left, -45 front-right; silhouette and textured), IoU in `fu5/sil_iou.txt`. Brand vs idle
   0.35-0.42; closest pairs brand~confess 0.69-0.72, shackle~heat 0.67-0.70, chains~splash 0.70-0.71 (heat vs idle
   0.79 at -45 and splash vs idle 0.73-0.74 are untouched clips).
5. **Light burst** (gold sparks + brightening at ba pyre ~3.3 s, splash ~2.95 s, showcase ~30.5 s): stock, not his.
   It is `MiniBoss._die` (scripts/enemies/miniboss.gd: `Effects.burst` gold death sparks + `Effects.light_flash`),
   fired by the take's forced kill; identical in b1 (`fu5/burst_b1.jpg` vs `burst_n5.jpg`). Trimmed out of the ba tails;
   the showcase keeps the death in full.
6. **ba tails**: every ba clip now ends 0.05 s before the next cut (was +0.3/+0.4 s into the regroup re-frame), all 8
   remade from b1 vs n15 (same for the phone cut).
7. **Chains disc**: `mobs.json` iron_chains color `#d8b070` -> `#9a402066` (ember red-brown, alpha 0.4), data only.
8. Peaks (true peak): ba -1.8 to -2.7, phone -2.2, showcase -2.1 dBTP (all under -1.5).
9. Godot import 0 errors; vfx_inquisitor ok 42; the 16 groups + vfx_inquisitor ok 625 fail 0, retries 0,
   0 SCRIPT ERROR (tests, n15, sc13).

## Follow-up 4 (coordinator: the stream read as a solid dark-blue rod; dim the warnings)
The coordinator passed the crown and its drops. Take n14 (floor 12 seed 52 refectory, z8); showcase sc12.
1. **Stream** (`inquisitor_fx.gd`): the long overlapping tube read as a solid opaque rod, like a shepherd's crook over
   the hero. It is now a broken, see-through throw:
   - 4-5 irregular clumps of water strung along the arc. Each has a teardrop head and a short tapered tail
     (0.35-0.6 m long), with a 0.12-0.3 m gap between each tail and the next head.
   - Each clump is at most 10 cm across (head radius 5 cm, the followers 65-95% of that) and a little flatter one way
     than the other.
   - Alpha is 0.6 at the head, fading to 0.05 at the tail. The material is a lighter mid-tone (0.22/0.29/0.31,
     specular 0.35, a soft rim), so the lit side takes a soft highlight and never goes white.
   - 44 fine drops (1.2-2.4 cm) shed off the clumps in flight. They fly off along the throw, fall and shrink over
     0.2-0.35 s.
   - In n13 the clumps were 1.5-2.6x stretched and read as specks at z8. n14 stretches them 2.4-3.8x, with a denser
     spray.
2. **Discs:** the warning call (`inquisitor.gd`, `Telegraph.create`) takes the attack's colour from mobs.json, and the
   shared telegraph shader multiplies its alpha by `color.a`. So only `inquisitor_splash` was changed, from
   `#56748a` to `#56748a73` (alpha 0.45). No shared code was touched.
   - The stock telegraph still brightens for 0.2 s as the blow lands; that is shared behaviour.
   - The pale tone over the light tiles is mostly the #56748a murk blended over pale stone.
- Refreshed: `ba/inquisitor_splash_z8.mp4` (b1 | n14) and `sheets/inquisitor_splash.jpg` (b1 | n14). The phone cut's
  splash is now from n14. The showcase was re-shot as sc12 with sc10's flags (the splash tiles changed); death frames from death_pick: mid-fall +1.50, lands +1.90, on the ground +2.50; the take ends at +3.42.
- Tests: `vfx_inquisitor` (`--retries 0`): 14 ok, 0 failed, 0 SCRIPT ERROR.
  - The streaks-not-beads check is kept.
  - New, "not one solid mesh": at least 3 separate clumps, each at most 10 cm across, with a gap between each tail
    and the next head.
  - New: the spray is drawn, and the splash warning's alpha is at most 0.6.
- Parse: 0 errors. Takes n13, n14, sc12: 0 SCRIPT ERROR.
- Peaks in dBTP: `ba/inquisitor_splash_z8.mp4` -1.7, `inquisitor_phone.mp4` -1.6, `inquisitor_showcase.mp4` -1.7.

## Follow-up 3 (coordinator's three splash tunes; one pass, no scoring)
All in `scripts/combat/inquisitor_fx.gd` (take n12, floor 12 seed 52 refectory, z8; showcase sc11).
1. **Disc rims.** The 0.22 m pale rim (0.42/0.53/0.6 at 0.78 alpha) was the brightest thing on screen, a UI reticle.
   The rim is now the disc's own murk, #54707f (0.33/0.44/0.5), 0.12 m wide, alpha 0.4 against the fill's 0.3
   (#56748a), with a soft inner edge. The disc reads as a wet patch, not a ring.
2. **Crown.** The smooth open cylinder (a translucent bowl with dark holes at +1.6 s) is replaced by a flared sheet
   whose lip is 14 jagged spikes (tip heights +-20%). Its walls thin out toward the top: vertex alpha is 0.7 at the foot,
   0.55, then 0.32 at the valleys and 0.1 at the tips. The column is a spout thinning to nothing. There is a drop on
   every spike tip; as the crown falls, the drops are thrown out and down to the floor (0.34-0.44 s). The whole crown
   is gone 0.77 s after the hit. The water is drawn after the floor warnings (render_priority 1). In n11 the warning
   disc sorted over the crown and washed it out.
3. **Thrown gouts.** The six round gouts read as a string of beads. They are now one teardrop-headed streak followed
   by eight tubes of the stream's body (no heads), stretched along the flight and 0.022 s apart. Each tail runs back
   over the next one, and the alpha fades toward the tail, so they read as one stream from the iron to the circle.
   The tails draw out as they leave the iron and gather in as they land.
- Everything stays murky teal-grey (sheet albedo 0.16/0.22/0.23, never white): lit, depth-tested meshes, no lights.
- Tunes on the way: n10 had the crown walls at 0.42 alpha (invisible over the disc) and the gouts as 7 teardrops
  0.03 s apart (still beaded). n11 raised the crown alpha and turned the trailing gouts into tubes. n12 is final.
- Refreshed: `ba/inquisitor_splash_z8.mp4` (b1 | n12), `sheets/inquisitor_splash.jpg` (b1 | n12; +0.85 stream,
  +1.05-1.3 hit and crown, +1.6 drops and wet patch). In the phone cut, the splash part comes from n12 (it plays
  last); the other moves are still b1 | n5. The showcase was re-shot as sc11 with the same flags as sc10
  (`--zoom=10 --focus_weight=0.75`, hero hidden, `--clear=1`, `--after=3.4`). Death frames from
  `contact_sheet.death_pick`: mid-fall +1.48, lands +1.88, on the ground +2.48; the take ends at +3.42.

Checks:
- `inquisitor_fx.gd` parse: 0 Parse Error.
- `vfx_inquisitor` (`--retries 0`): 14 ok, 0 failed, 0 SCRIPT ERROR. New checks: the disc rim is <= 0.15 m, its alpha
  within 0.15 of the fill's, and its colour the fill's murk; the crown has a drop per spike and its wall's alpha falls
  toward the top; the thrown water is elongated streaks.
- Takes n12 and sc11: 0 SCRIPT ERROR.
- Peaks in dBTP (lim.py): `ba/inquisitor_splash_z8.mp4` -1.6, `inquisitor_phone.mp4` -2.3,
  `inquisitor_showcase.mp4` -2.6.

## Follow-up 2 (coordinator: splash still unread at z8; showcase framing)
1. **Splash, by shape** (`inquisitor_fx.gd`, game 580d191; take n9):
   - **(a) The throw.** The holy water leaves the iron's head in an arc to each splash circle and lands when the circle
     does (0.42 s flight). It is a gout of murky teal-grey water (albedo 0.15/0.23/0.24, a mid-tone rim, never white)
     and five smaller gouts trailing after it. The water is lit 3D meshes, depth-tested.
   - **(b) The hit.** A raised open crown of water (0.9 m across the top, 0.85 m tall) and a 0.95 m column in its
     middle. Both are thrown up in 0.13-0.16 s, held 0.18 s, then fall back and spread over 0.4 s. Same water
     material; it reads by its silhouette on the red floor. The Effekseer splash (drops, wet splatter, ripples, wisps)
     still plays under it.
   - **(c) The warnings.** Each splash circle gets a filled disc of #56748a at 0.3 alpha with a 0.22 m rim (0.42/0.53/0.6,
     0.78 alpha). It is drawn on the warning's own FloorClipped mesh, so it stops at the walls as the warning does.
   - The first try (n8) read as light-blue balloons under the lamps. One tuning followed: darker water, a softer rim,
     a taller crown held longer. Strip: `sheets/inquisitor_splash.jpg`; clip: `ba/inquisitor_splash_z8.mp4` (b1 | n9).
     The phone cut's splash part is from n9.
2. **Showcase framing** (take sc10): `--focus_weight` is the share of the way from the hero to him (1 = on him).
   - A lower weight moves the view toward the hero, so 0.35 (take sc9) pushed him off the top edge.
   - The fix is to bias toward him and widen the view: `--focus_weight=0.75 --zoom=10`.
   - Everything else is the same build.

Checks:
- `inquisitor_fx.gd` parse: 0 errors.
- `vfx_inquisitor` (`--retries 0`): 13 ok, 0 failed. New checks: the water disc on every splash warning, the crown
  drawn and then gone.
- Takes n8, n9, sc9, sc10: 0 SCRIPT ERROR.
- Peaks in dBTP: `ba/inquisitor_splash_z8.mp4` -1.6, `inquisitor_phone.mp4` -1.8, `inquisitor_showcase.mp4` -1.6.

## Follow-up round (coordinator's z8 check; no scoring, one fix each)
The coordinator's check passed step 0, brand, chains, heat, confess, verdict, the pyre fire wall, death, voice and tests,
and asked for four fixes:

1. **Showcase framing.** He sat at the top of the frame and his blows landed at the bottom edge. New flag in the
   `guardian_fight` scenario (`scripts/main.gd`, additive): `--focus_weight=W` puts the view W of the way from the hero to
   the Guardian (default 1 = on him, unchanged). The showcase is now take sc7 with `--focus_weight=0.6` (same room,
   seed 52 refectory, same build), so he and the spot each blow lands on are both in frame. The pyre's first wave is
   still its 10-11.8 m ring, so it fills the lower edge.
2. **Shackle.** The chain is thicker (link 0.11 -> 0.2 m: about 34 links over 10 m). Its links alternate dull red and darker
   red so each one reads, and it flies from his left fist to the hero it caught, not on to the wall. A heavy iron cuff
   (a thick flat ring of hot iron and a hinge block) appears round the hero's ankles when the chain arrives, snaps shut
   (scale 1.9 -> 1 in 0.1 s), holds, and is dragged back with the chain. The effect `VFX_Inquisitor_Shackle` is now the
   clamp, at the cuff: a short burst of iron sparks and embers, a dull ember tick, a hot ring flaring out, and a small
   scorch and dented crack in the stone (it no longer strings sparks along the line). Test: the cuff and the clamp effect
   are at the same spot and both are gone after the reel-back.
3. **Splash.** Nothing is near white now. The body is murky grey-blue (112/140/158, was 150/196/228), with a darker wet
   splatter soaked into the stone under it (`T_AmsaSplash`, 50/66/80) and the ripple and rim in the same murk. The steam
   is wisps (22, 0.7-1.1 m, grey 142/152/158), not a pale haze over the circle, and the drops are grey-blue. His splash
   warning circles were the pale ovals (`#8fb8d8`); they are now `#56748a` (only `inquisitor_splash` in mobs.json). The
   first try (82/108/126 body, 30/42/52 wet mark: takes n5/n6) all but vanished on the dark red floor. The final values
   sit between the two (take n7).
4. **Pyre warnings in the void.** These were the hellring's wave 2-3 warnings, which the shared code lays without
   FloorClip. His own `_special_strike_own` now runs the same waves (same timing, damage and rings), with every warning
   FloorClipped (`inquisitor.gd`; `first_guardian.gd` untouched). New test: the pyre's later waves warn with a FloorClip.
   The shared fix (for isaac_ring, abbess_bellall and this pyre) is appended to `handoff/followups.md`. Pyre pieces: a
   piece now needs all five rays across it (was three) to reach the full flame depth, so fewer pieces land through gaps
   onto floor past a block.

Checks:
- Import: 0 errors.
- Effect md5: 9/9 match.
- Parse: `inquisitor_fx.gd`, `inquisitor.gd`, `main.gd` all 0.
- `vfx_inquisitor`: passed.
- Takes: n5, n7, sc7, 0 SCRIPT ERROR.
- Before/after (b1 | new): `ba/inquisitor_shackle_z8.mp4` and `ba/inquisitor_pyre_z8.mp4` from n5,
  `ba/inquisitor_splash_z8.mp4` from n7. The sheets for shackle, splash and pyre are redone the same way. The other
  sheets and clips stay on n4, whose effects are unchanged.
- Phone cut: b1 vs n5 for every move, except splash, which comes from n7 (it plays last).
- The showcase (sc7) ends with a loot drop's violet glow beside the body; that is the game's drop, not an effect of his.
- Peaks (same limiter), in dBTP:
  - `ba/inquisitor_shackle_z8.mp4` -1.8
  - `ba/inquisitor_splash_z8.mp4` -2.8
  - `ba/inquisitor_pyre_z8.mp4` -1.9
  - `inquisitor_phone.mp4` -2.3
  - `inquisitor_showcase.mp4` -1.6
- Tests (job r8_tests, final build, the 16 groups + vfx_inquisitor, `--retries 0`): ALL TESTS PASSED, 624 ok, 0 failed, 0 SCRIPT ERROR (round 6 run on n5's build: 624 ok too).
- Self-check of the strips: the shackle reads as a thick linked chain fist-to-hero with the red-hot cuff round his ankles
  and sparks. The pyre shows no arcs in the void. The splash is murky now but quiet: drops, a grey-blue film and wisps;
  the dark wet splatter barely shows on this dark red floor (both darker tries faded out). Listed below.

## Step 0: the confess thrust
Confess was the one move whose thrust did not read as a thrust. Two bakes, both installed in turn, the last is final:

1. **k3t** (first worker): the in-between (f58-62) is kept FORWARD (the fist halfway from the draw to the thrust, the haft
   already pointing ahead, never out wide past the hat at yaw 45: `cf_mid_fwd`, `cf_m_i (-0.34,-0.28,-0.10)`), and the haft
   raised from 10/9 deg to 19/18 deg at the hit/hold (`cf_d` z 0.25 -> 0.45). In-between head x -1.16..-1.37 (was -1.58..-1.81).
2. **k3u = final** (coordinator's decision): the haft raised to **25 deg at the hit and the hold** (`cf_d` z 0.45 -> 0.595,
   z = 1.275 x tan 25). Measured on the bake (meas.py, haft elevation): f58 -19, f60 2, f62 14 (k3t 12), f65 hit 24, f70 25,
   f88 hold 25, f110 23 (k3t: 19 / 19 / 19 / 17). The f58-62 in-between is unchanged.

| gate (k3u vs k3t) | k3u | k3t |
|---|---|---|
| CAPWARN (bake log) | none | none |
| prop_gate confess: iron->head (head + hat) | 0.541 m @f73 | 0.504 m @f107 |
| prop_gate: any prop through the body | 0 | 0 |
| floor (body or prop under) | 0 frames | 0 frames |
| slide / foot pops (slide.py, fpop.py) | identical | |
| limb gate confess | 167 pairs (= k3r) | 167 |
| strut a-h / i-z | 13 / 0 fails (the death-belt ones, = k3r) | 13 / 0 |
| cmpclips vs k3t | confess 0.006 m bone heads (the iron turns, the arm barely moves); every other clip 0.00000 | |
| cmpclips vs k3r (before the package) | confess 0.373 m; every other clip 0.00000 | |

The 8 cm head/hat room (HAT_BANDS) is checked again by the Godot test group own_clips_only (below).
Events regenerated from k3u: identical to k3t (confess 12 events). Godot import 0 errors; every still 0 SCRIPT ERROR.

In game (`step0/confess_ingame_before_after.jpg`: `--turns` 0, -45, +20, -20; `step0/confess_ingame_side.jpg`: -90 and +90;
each pair = k3r before | k3u after; rows: in-between f60, hit f65, hold f98; guardian_look, floor 7, zoom 8):
- Side views: at +90 (facing right) the thrust reads level and forward at chest height. At -90 (facing left, the iron on
  the far side) and -45 the iron runs up-left on screen, but k3r at 10 deg runs up-left at the same slope: that slope is the
  camera's pitch on an iron held forward and a little away from the camera, not the 25 deg. It still reads as a thrust
  ahead of him, not at the sky, so 25 deg is kept (the 22 deg fallback was not needed).
- At `--turns=0` (facing the camera) the iron still points down-left on screen: forward is toward the camera, so a
  forward thrust always draws downward at this pitch. The 25 deg makes it a little shorter on screen, not level.
- The in-between is forward (no wide swing past the hat at -45).
- `step0/attack_page.jpg` is the first worker's attack page (chains re-shot at y45, ahead=-3, off the altar); its confess
  tile is k3t (19 deg). `cmpclips_k3r_vs_k3u.txt`, `cmpclips_k3t_vs_k3u.txt`: the clip comparisons.

## Voice (TTS by the coordinator; nothing called from here)
- Request: builds `claude/project-thread-mccams` 5c0abd19: 27 shouts (9 moves incl. enrage x 3 different short lines) and 14
  efforts on the cast voice `guardian_male` (the Gorger's voice). Takes c1738da imported (`tools/voice/raw/inquisitor_shout_*`,
  `vox_inquisitor_*`), shouts in `data/mobs.json` (brand, shackle, iron_chains, heat, confess, splash, verdict, pyre, enrage),
  `data/voice_script.json`, efforts in `tools/voice/efforts.json` guardians.inquisitor. His two old lines (bark, death_back)
  were re-run through his new voice_fx.
- **His own voice_fx** (`data/voice_fx.json` inquisitor): pitch 1.04 (formant kept), highpass 170 Hz, -4 dB at 320 Hz (the boom),
  +3 dB at 3.2 kHz (a hard edge), and a stone court: `aecho=0.85:0.5:61|97|149|223:0.16|0.12|0.08|0.05` (four sparse early
  reflections). The Gorger is the same cast voice pitched down to 0.8 with a shifted formant, flanged, low-passed at 4.5 kHz,
  with a slap echo.
- **Gorger vs Inquisitor** (same lines through each voice_fx; `voice_vs_gorger_spectrum.png`):

| measure | Gorger | Inquisitor |
|---|---|---|
| spectral centroid | 915 Hz | 1827 Hz |
| 85% roll-off | 1820 Hz | 3219 Hz |
| energy under 300 Hz | 0.269 | 0.123 |
| energy over 3 kHz | 0.039 | 0.193 |
| tail to -30 dB | 1.12 s | 1.09 s |
| median f0 | 147 Hz | 173 Hz |

  He reads as a thinner, colder, harder-edged old man in a stone room; the Gorger as a dark, muffled, wet bulk.
- Effort picks (look-and-measure check, `vox_qa` sheets: inside the kind's length window, one clean event, no stray tail;
  not auditioned by ear):

| effort | picked | sounding length in game |
|---|---|---|
| grunt_1 | c0 | 0.48 s |
| grunt_2 | c1 | 0.74 s (c0 0.96 s, over the window) |
| grunt_3 | c0 | 0.62 s (c2 has two bursts) |
| grunt_4 | c1 | 0.62 s |
| hurt_1 | c1 | 0.74 s (c0/c2 over 1.1 s) |
| hurt_2 | c2 | 0.58 s |
| hurt_3 | c0 | 0.72 s |
| roar_1 | c2 | 1.14 s |
| roar_2 | c0 | 1.72 s |
| breath_1 | c0 | 0.98 s |
| breath_2 | c0 | 1.02 s (one breath; c1/c2 two bursts) |
| death_1 | c1 | 2.36 s (c0 3.8 s, four bursts) |
| death_2 | c1 | 2.06 s |
| last_breath | c0 | 1.30 s |

## Foley (library only)
Built by `tools/derive_guardian_foley.py` (10 `gd_inquisitor_*` recipes), layered, varispeed-pitched and filtered from files
already in `assets/audio`, levelled to RMS. 24 new wavs, peaks -1.0 to -10.7 dBFS. Wired in `data/guardian_sounds.json`
(kits light + voice).

| sound (files) | where it plays | built from (source x speed) |
|---|---|---|
| `gd_inquisitor_step_1..4` | every step | gd_step_boot x0.92, step_stone x0.8 (low-passed), gd_cloth x1.0 (the robe brushing after) |
| `gd_inquisitor_robe_1..2` | confess/splash/roar whoosh, robe moments | gd_cloth x0.85, gd_coat_swish x0.8 |
| `gd_inquisitor_iron_hiss_1..3` | heat:hit (three pulses) | fire_douse x1.3-1.5, fire_crackle_loop x1.1, aura_smolder x0.9, cast_fire x1.2 |
| `gd_inquisitor_brand_press_1..2` | brand:hit, confess:hit | hit_metal x0.8, impact_fire x0.85, fire_douse x1.15 (sizzle), hit_flesh x0.9 |
| `gd_inquisitor_chain_rattle_1..3` | chain moments, shackle whoosh, the death's shackle drop | chain_rattle x0.85, gear_jingle x0.7, gd_chain_swing x1.0 |
| `gd_inquisitor_chain_whirl_1..2` | chains:whoosh, pyre:whoosh | gd_chain_swing x0.9, swing_whip x0.75-0.8 (two), chain_rattle x1.1 |
| `gd_inquisitor_shackle_clank_1..2` | shackle:hit, chains:hit | hit_metal x0.7, break_metal x1.2, chain_rattle x0.9, hit_stone x0.8 |
| `gd_inquisitor_gavel_1..2` | verdict:hit | ground_slam x0.85, hit_stone x0.6, hit_metal x0.55, break_stone x0.9, impact_earth x0.9 |
| `gd_inquisitor_pyre_1..2` | pyre:hit | fire_breath x0.75-0.8, fire_explode x0.85, travel_fire x0.7, boss_charge x0.8 |
| `gd_inquisitor_holy_hiss_1..2` | splash:hit | impact_water x0.9, fire_douse x1.05-1.15, cast_holy x1.0, cast_water x0.9 |

## Wiring
- `scripts/combat/inquisitor_fx.gd` (new, `InquisitorFx`): draws his moves, called only from `scripts/enemies/inquisitor.gd`
  (`_make_telegraphs`, `_special_strike_own`, `_own_pool`, `_fire_ring`). Effekseer, 3D world space, depth-tested, parented to
  the level. No Light3D, no light flash: nothing lights or tints his body. Every warning goes through `FloorClip`.
  `INQUISITOR_FX=0` (or the Classic look) gives the stock look back.
- Effects (`vfx/src/VFX_Inquisitor_*.py`, helper `_inquisitor.py`; hellfire iron: amber hairline, ember orange, iron red,
  charred black; holy: seared gold seal, pale-blue holy water and steam):
  - `Brand`: the hot iron's sear streak out along the thrust from the iron's head (origin moved to his feet in round 2),
    hellfire licks, embers, a seared mark at its end; `Sigil`: the holy brand under the caught sinner.
  - `Shackle`: sparks scraped along the 3D chain (real links from his left fist to the cuff), a drag mark, the cuff's clank
    (sparks, dust, dented crack). The links are dull iron with a dull red heat (emission 0.62,0.11,0.03 x0.9; they read gold
    in round 2).
  - `Chains`: hellfire cracks where each circle's 3D chains (`Chains.burst`) burst up.
  - `Heat`: the iron's head flares in three pulses, embers swirl off it (at the iron, never on his body).
  - `Confess`: the seal of confession burnt under the sinner.
  - `Splash`: holy water on hot stone: a crown of pale-blue drops, a filled pale-blue water body (added after round 2: the
    pool was too faint), a dark wet pool drying ragged, thick steam, gold glints.
  - `Verdict`: a burning cross split into the stone (continuous arms since round 2).
  - `Pyre`: each ring of the pyre rolls out as 2 m pieces of hellfire laid round the circle, only where the floor reaches
    (no fire past walls). **The first wave is the ability's own 10-11.8 m hellring** (data: inner 10 m, step -2.6, 3 waves):
    that is gameplay size, and the stock look is as big.
- Tests: new group `vfx_inquisitor` in `tests/run_tests.gd` (built and listed; all eight moves have his look; no pure white;
  no cold colours but the holy water; the iron found in his right hand; warnings stop at walls; each move draws, with chain
  links; each starts where it is cast (< 0.1 m; the brand from his feet); no Light3D; the chain reeled back and gone;
  `INQUISITOR_FX=0` old look).

## VFX review (vfx-review rubric, /27; 2 fresh scorers per round, never the author)
Takes: round 1 = n1, round 2 = n2 (both seed 52 floor 12, z8; before = b1). Two scored rounds were allowed and used.
Moves that shipped in round 1 (confess, chains) were frozen and not scored again; brand was frozen after round 2.

| move | r1 A / B | r1 avg | r2 A / B | r2 avg | r2 verdicts |
|---|---|---|---|---|---|
| confess | 23 / 22 | 22.5 | frozen | | ship / ship (r1) |
| chains | 19 / 19 | 19.0 | frozen | | ship / ship (r1) |
| brand | 17 / 17 | 17.0 | 17 / 19 | 18.0 | iterate / ship |
| heat | 16 / 18 | 17.0 | 19 / 18 | 18.5 | ship / ship |
| verdict | 17 / 17 | 17.0 | 18 / 17 | 17.5 | ship / iterate |
| splash | 11 / 13 | 12.0 | 17 / 16 | 16.5 | iterate / iterate |
| shackle | 15 / 14 | 14.5 | 11 / 12 | 11.5 | iterate / iterate |
| pyre | 13 / 14 | 13.5 | 14 / 14 | 14.0 | iterate / iterate |

- Round 1 -> 2 fixes: pyre = 2 m pieces round the circle, skipping walls (was one huge ring); splash lost its caustics
  square, gained a ripple and thicker steam; verdict arms continuous; brand starts from his feet (the warning cone's
  origin; started at the iron's head it ran on past the sinner); heat x2; shackle hot emissive links + cuff glow.
- After round 2 (unscored, the cap): shackle links toned to dull iron red (they read as a flat gold zigzag); splash given a
  filled pale-blue water body (the pool was only faint rings).
- Final check on take n3 (by eye, one targeted fix each allowed): shackle now reads as dull red 3D links from his fist
  to the sinner: frozen. Splash's body still read faint over the checker floor: the water body made near-opaque and paler
  (150,196,228, alpha 240) and kept whole until it dries (cutoff from 0). Pyre: pieces laid up against a wall licked over
  the wall tops (n3 +2.30): each piece now needs clear floor at both ends and 0.8 m past its middle, and a down-ray must
  find no wall standing on its spot (`InquisitorFx._pyre_clear`). Then frozen. Final take: n4.
- Scorers kept asking for a smaller pyre ring. **The pyre's first wave is the ability's own 10-11.8 m hellring**
  (data: inner 10 m, step -2.6, 3 waves): that is gameplay size, and the stock look is as big. Not changed by the look.

## Self-review (guardian_lessons section 13)
One fresh reviewer (subagent, given only the sheets, the showcase contact sheet, the step-0 stills, the videos and a
checklist: reads at z8, nothing on his body, floor effects on the floor and never over walls or the void, no white blobs,
moves differ, death in full, confess forward, nothing broken). Each flag checked against the frames:

| flag | verdict | what was done |
|---|---|---|
| pyre: dark red arcs in the void above the top-left wall while he winds up (showcase ~28.5-29.5 s; also in the BEFORE take) | real, not fixed | these are the pyre's warning rings, not the effect. Waves 2-3's rings are made by the shared `first_guardian.gd` hellring code (`Telegraph.create`) without FloorClip, and the stock look shows the same arcs. Listed below |
| brand +0.85/+0.97: no sear from the iron; thin pale streaks falling in front of his robe | minor, not changed | the streaks are the brand's forward sparks (it starts at his feet, see round 2) seen end-on; they are in front of him, not on him. The fire streak runs from his feet to the target and the gold seal reads. Brand was frozen after round 2 (17 / 19 ship) |
| pyre +2.30: fire on the floor of the next room past a pillar | minor, known | after the final fix (no more flames along the wall tops) a few pieces still reach floor beyond that block; listed below |
| splash: pool only faint pale rings at +1.00/+1.12 | minor | the final fix made the body near-opaque; in n4 it reads as a pale-blue pool from about +1.15 (showcase splash +1.15/+1.35). Frozen |
| death strip: the fall is behind a wall | not a fault | the strip's camera follows the hero; the showcase frames the whole fall (lands +1.90, held 1.5 s) |
| confess at --turns=-90: iron up-left past the brim, shaft steeper than the floor | known, as decided | the up-left slope is the same at k3r's 10 deg (camera pitch on an iron held forward and a little away); 25 deg was the coordinator's call. +90 reads level |
| heat flare left of him by the wall | not a fault | it is at the iron's head (test: each effect starts where it is cast, < 0.1 m) |

Passes per the reviewer: shackle 3D chain fist-to-target, chains, heat, confess, verdict, pyre ring all read; nothing glows
on him; no white blobs in the after row; all eight moves differ and none looks stock; the death plays in full and holds ~2 s.

## Known weak spots
- **Pyre warnings in the void**: fixed for him (follow-up); the shared hellring code still lays them unclipped for the
  other Guardians (followups.md).
- **Pyre pieces** (14 / 14 in round 2): a few 2 m pieces still land on floor seen beyond a wall block (n4 +2.30). The
  first wave is the ability's own 10-11.8 m hellring (gameplay size; the stock look is as big).
- **Shackle** (11.5 in round 2, then reworked unscored in the follow-up): thick linked chain, cuff and clamp burst; the
  chain and cuff are reeled back by shrinking toward his fist, not link by link.
- **Splash** (16.5 before the follow-up): murky now, but quieter than the pale version: the dark wet splatter and the
  grey-blue body barely show on the dark red refectory floor; the drops, ripples and wisps carry it.
- **Brand** (18.0): no sear running from the iron's head itself (it runs from his feet along the warning cone).
- **Confess at yaw 0** still draws down-left on screen (forward = toward the camera), and at -90 a little raised.

## Tests
Godot 4.7.2, `--retries 0`, one run on the final build (bake k3u, final effects; job r5_tests): guardian_tripo, joint_lock,
held_stow, own_clips_only (incl. the 8 cm HAT_BANDS head room), skinning, mob_models, guardian_clips, clip_events,
guardian_death_props, spring_jumps, third_circle_floors, third_circle_mobs, third_circle_guardians, third_circle_rain,
third_circle_movesets, third_circle_way and vfx_inquisitor: **ALL TESTS PASSED, 623 checks ok, 0 failed, 0 SCRIPT ERROR.**
vfx_inquisitor was also re-run alone after each import (r4, r5: 12 ok, passed), including the updated check that the brand
starts from his feet. inquisitor_fx.gd parse check: 0 Parse Error. Every import (s0b x2, r4, r5): 0 errors. Effect md5:
effects/ = vfx/effects = Godot's imported source_md5 for all 9 (r4 and r5). Takes n3, sc3, n4, sc4 and every still: 0
SCRIPT ERROR.

**Audio peaks** (4x-oversampled limiter, measured after AAC, ceiling -1.5 dBTP; the Bell Ringer's lim.py copied unchanged):
`ba/` brand -1.6, shackle -1.6, chains -1.6, heat -2.8, confess -1.8, splash -1.9, verdict -2.1, pyre -2.8 dBTP;
`inquisitor_phone.mp4` -2.0 dBTP; `inquisitor_showcase.mp4` -1.6 dBTP.

**Showcase** (take sc4, `--after=3.4`, `--clear=1` regroups, hero hidden): death frames from the shared
`handoff/tools/contact_sheet.py` death_pick: mid-fall +1.50, lands +1.90 (the clip's body floor event at 1.85), on the
ground +2.50; the take ends at +3.42, so the cut holds 1.5 s on the body. No washes cut.

## Shared files touched
Only additive or Inquisitor-keyed entries, plus his own files:
- `data/guardian_sounds.json` (inquisitor kits and moments), `data/mobs.json` (inquisitor shouts), `data/voice_fx.json`
  (inquisitor), `data/voice_script.json` (his lines), `tools/voice/efforts.json` (guardians.inquisitor),
  `tools/derive_guardian_foley.py` (gd_inquisitor_* recipes), `tests/run_tests.gd` (new group vfx_inquisitor),
  `vfx_manifest.json` + `vfx/vfx_manifest.json` (VFX_Inquisitor_* entries), `tools/character_fit/gmoves_c1.py` (inquisitor
  confess only: cf_d, cf_mid_fwd / cf_m_i / cf_m_d).
- His files: `scripts/enemies/inquisitor.gd`, `scripts/combat/inquisitor_fx.gd` (new), `assets/characters/guardians/inquisitor/
  inquisitor_clips.glb`, `assets/audio/` (gd_inquisitor_*, vox_inquisitor_*, voice_inquisitor_shout_*, his bark and death_back
  re-run through his voice_fx), `tools/voice/raw/` (his takes), `vfx/src/VFX_Inquisitor_*.py` + `_inquisitor.py`,
  `vfx/recipes`, `vfx/exports`, `vfx/effects`, `effects/VFX_Inquisitor_*.efkefc` (+ .import, new).
- Follow-up: `scripts/main.gd` (guardian_fight: the additive `--focus_weight` flag, default unchanged) and
  `data/mobs.json` (inquisitor_splash warning colour).
- Not touched: hero_springs.gd, dropped_props.gd, first_guardian.gd, floor_clip.gd. Rewritten shared .import and texture
  files were restored, not committed.

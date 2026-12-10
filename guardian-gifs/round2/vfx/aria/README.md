# Aria Nightshade, the Beguiling: her own look, voice and sound (Guardian package)

Code: tripo-rigs-aria @ 8d3afbe (corpse rework and her wine gore; Fable fixes 9d9b1b7; round 6 386d57b; round 5 790225a, round 4 93ab2c4 on 191bc6e) (on her clips B3, 6fcc610). Effects: scripts/combat/aria_fx.gd (class AriaFx), hooks in
scripts/enemies/aria.gd, effect sources vfx/src/_aria.py + VFX_Aria_*.py (8), data/mobs.json "fx" on her 8 moves.
ARIA_FX=0 (or the Classic look) draws her old look: every BEFORE take below is that.

## Her colour: nightshade rose

A seductive rose-magenta, hue about 330-335 degrees: a soft rose at its brightest (never white: max channel 219 in
the effects, CORE 0.86/0.58/0.74 in the meshes), magenta-rose in its body (ROSE 0.67/0.24/0.46), a deep wine at
its edge and in its smoke (WINE 0.24/0.035/0.14; RIM 58/9/34 in the effects). Round 4: every effect has a light-rose
core over a deep-wine edge so it stands off the pink-lit floor at zoom 8 (tested: no channel over 0.86, green lowest).

Why: it is the colour of a kiss and of a lure, the rose her kisses always flew in (aria.gd ROSE), deepened. It is apart
from every other Guardian's: Lilith's green, Lazarus's soul-blue and lazarus_chained's chain-teal are on the far side
of the wheel; Evelyn's violet is a cooler, bluer purple (about 275 degrees); Malakar's crimson is a dark blood red
(about 355-0 degrees) and reads as a wound where hers is pinker and lighter; Ravus is colourless ash, Isaac gold,
Evelyn Judged bronze. Her green channel is always her lowest, so it never turns olive or grey on the warm floors.
No light anywhere: every effect is blended or dim, nothing lights her body, no Light3D is added (test).

## Per move

| move | effect (her look) | casting part | sounds (from her clips) |
|---|---|---|---|
| kiss (aria_kiss) | rose Charge on her right hand in the wind-up; 5 rose kiss wisps (VFX_Aria_Kiss) leave her right hand and slide onto their homing paths within 0.15 s; each kiss that lands leaves a real extruded rose heart hanging over the hero (up to 6, for heartbreak's memory) | right hand (lips) | kiss:cast gd_aria_kiss (soft kiss + shimmer), her kiss shout |
| charm (charm) | Charge on both hands; rose torus rings drawn in to her chest; VFX_Aria_Whirl at her feet (soft rose ring, rose wind swirl, motes drawn in) | both hands | charm:cast / charm:hit gd_aria_charm (low sweet chime) |
| mirror (mirror) | rose Veil off both wing hands; VFX_Aria_Bloom where she was, where she steps out and under each illusion; each illusion is her own body and clips washed rose, a rose torus ring at its feet; broken at one blow or when its time runs out: round 6, it dissolves over 0.42 s (its body eaten from the feet up with a light-rose/wine edge, rose smoke at hips, chest and head, two rose sparkle bursts) | both wings | cloth gd_wing_flap, mirror:hit gd_aria_mirror (glassy shimmer) |
| tail lash (aria_tail) | Charge on the tail's spade; rose trail on the spade; a rose crescent along the lash; VFX_Aria_Hit (rose star, sparks) on the hero's chest | tail spade | tail:whoosh gd_whoosh_tail, tail:hit tail crack, grunt |
| wing gust (aria_gust) | Veil off both wing hands; round 6: 7 thin wind blades (AriaFx.Streak, pointed at both ends, bright at the head fading to a soft tail, lifted a little off the floor) plus 3 thinner ones, over a soft see-through rose cone body (AriaFx.GustCone, cut at the walls) that sweeps out with them, all gone by about +1.3 s; rose dust and sparks (VFX_Aria_Gust) blown before them; Hit on the hero | both wings | cloth gd_wing_flap, gust:hit gd_aria_gust (rush of air), grunt |
| claw rakes (aria_claws) | Charge on her right hand; rose trails on both claws; each rake leaves 3 rose claw-rake marks (own shader) and a Hit on the hero | right hand, then left hand | whoosh gd_whoosh_claw before EACH rake (the left rake's is new: set by time, 0.817 s), claws:hit gd_claw_rake x2, grunts |
| masquerade (aria_masquerade) | a large rose Charge and wine-rose smoke on her masking (left) hand through the wind-up, two rose flashes on it, then smoke off both hands; blooms and illusions as mirror | left hand, then both hands | masquerade:cast gd_wing_flap, masquerade:hit gd_aria_mirror |
| heartbreak (aria_heartbreak) | Charge on her right hand; every heart over the hero cracks into two halves that fall; the hearts burst into 6-14 rose shards flung out and falling; VFX_Aria_Impact (wine ring under a rose ring, both growing, star, sparks) at the circle, Hit at the hero's chest if any hearts broke; her own fading wine-rose scorch (~3 s) | right hand | heartbreak:hit gd_aria_heartbreak (heartbeat cut off by a crack) |
| death | dense wine-rose Veil smoke off her hips, chest, head, arms and wings for 1.5 s; dim rose death sparks and a dim wine-rose flash (0.3/0.1/0.21: tints, never washes the floor pale) | hips, chest, wings | voice death / last breath, death:floor/knee_r gd_wing_fold, the light kit's fall |

All telegraphs opt into FloorClip (they stop at walls). No Light3D anywhere (tested); her body is opaque and never self-lit; her stock hit flash stays (she is opaque: no x-ray).

## Sound

Voice: her recorded takes (builds_mccams 640d274, audio_req/aria_voice_out) through voice_fx "aria" (pitch 1.04, chorus, echo): 27 shouts (3 per move and her enrage, data/mobs.json "shouts") and 14 efforts. Picks (rule: length inside its seconds, not clipped, loudest; no candidate clipped): grunt_1 c2, grunt_2 c2, grunt_3 c0, grunt_4 c2 (all three over 0.9 s: shortest kept, cut to 0.72 s), hurt_1 c0, hurt_2 c0, hurt_3 c2, roar_1 c1, roar_2 c1, breath_1 c2, breath_2 c2, death_1 c2, death_2 c1, last_breath c2.

Foley (stand-ins from tools/derive_guardian_foley.py, 27 wavs): light quick boots, claw swipe and flesh rake, tail whip-crack, leathery wing beat and fold, kiss, charm chime, mirror shimmer, gust rush, heartbreak. Kits: light + voice. A bare "hit" and "cast" are silent (their move's own entry carries the sound).

Illusions: they play her own clips, so they also fired her clip foley and voice (doubled steps and grunts). Now an illusion sounds her clips' foley 14 dB quieter and never in her voice (ClipEvents.gain_db / no_voice, tested).

## Rounds

- Round 1 (previous worker): her effects recoloured from Ravus's Fable-fixed set; illusions made her own body.
- Round 2: at zoom 8 her effects read near-black (Ravus's ash backing): Hit/Impact dark backing 210 -> 90 alpha and wine, bloom glow raised to rose, Bloom/Impact rings and dust rose, Veil wine smoke lifted, Whirl's black ring and dark swirl made rose, gust streaks brightened (Blend, never Add), death light dimmed to wine-rose (it washed the floor cream), left-rake whoosh added, illusion foley quietened.
- Round 3 (final takes): gust streaks widened (7 m) so the wind reads along the cone.
- Round 4 (contrast): every effect re-layered as a light-rose core over a deep-wine edge (Blend layers, never Add-white):
  - kiss: a deep-wine trail and wine edge under each bolt, a light-rose core at the head;
  - Hit / Impact: they read as a small dot in game; now about 1.7x larger and held longer, with a wine backing, the rings growing by size_curve (wine ring under a rose ring);
  - Bloom (mirror, masquerade): its rings and star 1.5x larger, wine petals under rose petals; masquerade blooms 1.45x mirror's plus an Impact at each copy; illusions get a soft fading rose rim;
  - tail: three rose bursts along the crescent edge; claws: a wine gouge under each light rake line;
  - gust: 7 streaks (was 3) fanned across the cone, wine under light rose, held to about +1.3 s (about 0.5 s longer), wing smoke at 0.9;
  - masquerade: the masking (left) hand gets a large Charge (5.5x), wine-rose smoke and two rose flashes through the wind-up;
  - heartbreak: hearts bigger, with a wine outline, turning to and fro (never edge-on); they burst into rose shards; Impact 1.3-2.0x;
  - death: the smoke off her body is fuller (head and both arms added, sizes ~1.7x, fed 1.5 s);
  - charm Whirl and Charge: wine ring and glow under rose.
- Round 5 (the coordinator's round-4 check, plus two gameplay fixes):
  - gust: the wind is the game's own travelling streaks (AriaFx.Streak): each a slightly curved ribbon run out along the cone, its head running out fast then slowing, its body thinning and fading behind it (light-rose core over a deep-wine edge, torn along its length, stopped at the first wall); 7 streaks plus 3 thinner ones a beat later, all gone by about +1.35 s, with short tight curls flung off her wings to both sides at the beat. The effect (VFX_Aria_Gust) keeps only the blown dust and sparks: its static stretched streak sprites read as rays;
  - charm: the Whirl's deep-wine ring and swirl (a black pit with a thick black rim at zoom 8) lifted to a wine-rose; from +1.4 s the disc is drawn in, small and up to her chest, over 0.4 s and let go;
  - mirror (and masquerade, and a copy breaking: they share the bloom): a rose sparkle burst rises off each bloom as she or a copy steps out, thrown up fast then slowing, fading by about 1 s (light-rose sparkles over a few wine motes, blended); the mirror's wind-up gathers rose sparkles at her feet, and two rose streaks run from where she stood to each copy and to where she steps out;
  - walls: her heartbreak ring, its scorch and every bloom are kept on the floor: moved up to 1.2 m off a wall and made no larger than the floor there (AriaFx.fit_floor). The heartbreak warning was already cut at the walls (FloorClip); the disc past the wall at +1.10 s was the Impact's ring. The yellow and magenta rings at a Guardian's death are the hero's level-up and curse-up rings (player.gd): they are now no wider than the room round him (Effects.floor_room), for every Guardian and every kill.
  - kiss bolts (gameplay, shared code): the "pages" bolts flew at 2.4 m (first_guardian.gd added +1.2 and Projectile.create adds +1.2 again); first_guardian.gd no longer adds it, so the kiss, Lilith's and every other "pages" bolt fly at 1.2 m (his chest). Hit rates below;
  - heartbreak memory (gameplay): her hearts are timed in game seconds (her own clock, advanced in _physics_process), so a pause no longer eats them and slow motion stretches them; tested. The takes no longer need `--memory=120` (the round-5 takes ran without it and the hearts hang and crack).
- Round 6 (the coordinator's round-5 check):
  - gust: round 5's streaks read as thick "pink sausages". Each is now a blade a third as thick (GUST_W 0.18, was 0.55), its half-width running to a point at both the head and the tail (no round cap), bright at the head and fading to a soft tail, lifted up to 0.22 m along its run. Under them a soft, see-through rose cone body (AriaFx.GustCone: wine-rose torn by noise, a lighter band at its front, blended, alpha about 0.3-0.8 at most), each of its rays cut at the first wall (FloorClip), sweeps out with the blades. Everything is gone 0.56 s after the beat (about +1.3 s); the streak ease is slower (1-(1-t)^1.6) and they fade from 70% of their life. VFX_Aria_Gust keeps short dust (life 20-26) and fewer sparks; the Wing Veil rides 0.35 s;
  - mirror and masquerade copies: when struck or when their time runs out, a copy no longer just vanishes. It dissolves over 0.42 s (AriaFx.dissolve): its body is eaten from the feet up by noise with a light-rose/wine-rose edge (blended, never added), rose Veil smoke at its hips, chest and head and two rose sparkle bursts; its own sounds and flash stop. The Bloom's wine ring (a thick dark outline at zoom 8) is lifted to a wine-rose;
  - seal-break (shared code, first_guardian.gd "sealbreak", only lazarus_chained uses it): its bolts flew at 2.2 m (an extra +1.0 m on top of Projectile's +1.2); they now fly at 1.2 m, chest height. Hit rates below.
- Staging (takes only, no gameplay change): `--ill_life=S` (guardian_fight only) makes her copies last S s, so round 6's takes (0.4 s) show them break; the `--clear` cut between moves now breaks her copies (they dissolve) instead of deleting them. STAGE=1 runs two kiss casts from 8 m at a standing hero right before heartbreak, (round 4 also passed `--memory=120`: her hearts were kept by the wall clock, which a --write-movie take outruns; round 5's game-time memory makes that unnecessary). Now the hung hearts and their crack are on screen.

## Fable fixes (2026-12-10, the independent Fable check of round 6 returned FIX)

Times are the round-6 showcase's.

1. **Her corpse went through the wall (blocker, 30.6-33.1 s).** She died against a wall; her body sank into it and a pale hand stuck out of its far face; red gore cubes fell into the dark outside. Fixed in game, for **every mob** (shared code; reworked the same day, see "Corpse rework" below: the first fix slid bodies 1.8-4.2 m along the wall in 0.3 s, Malakar's legs into a bookshelf, his pool left behind). The showcase is recut with her death mid-room, the hero hidden.
2. **Tail crescent read as a scythe blade (9.70-10.30 s).** The still, hard-edged crescent ~2 m out is gone. The tail's sweep rides the spade: its own trail (AriaFx.TailTrail, a band 0.62 m down the tail, 0.25 s, fading from its tail to the spade, feathered) and, since her wings hide most of that, a soft see-through rose crescent at the spade's own reach whose head follows the spade's bearing (AriaFx.TailSweep) and is gone 0.22 s after the lash; rose sparks fly off the spade; the bite (a smaller Impact and scorch) lands where the spade's reach ends, not round her body.
3. **Hit and Impact discs had a thick dark rim.** Their deep-wine backing and ring (RIM 58/9/34 at alpha 200-225) are lifted to wine-rose (132/40/88 and 112/30/72 at 115-120), smaller and fainter, as Whirl and Bloom were in round 6; their wine sparks likewise.
4. **Kiss trails were beaded dark dots that lingered ~0.4 s.** VFX_Aria_Kiss drops its wine-smoke and spark trails (its wine haze lifted too); the game draws one smooth tapered ribbon behind each kiss (AriaFx.KissRibbon: rose middle, lighter wine sides, feathered, blended), 0.2 s long.
5. **Scorch did not read (alpha at most 0.34).** Now about 0.68 at its middle with a wider, darker wine-black core and a darker rim, held to 1.8 s and gone at 3 s.
6. **Death flash was a light (pale lilac floor patch, 29.15-29.75 s).** Her death_glow gives only the sparks' colour; Miniboss._die skips the light flash when a look gives no light colour (shared code, no change for any other Guardian). Her rose smoke and sparks stay; three rose sparkle bursts rise off her as she falls (0.1, 0.6, 1.2 s) and her sparks are a touch lighter.
7. **Claw rakes hung ~0.6 s and stacked (16.0-16.7 s).** Gone 0.22 s after drawn (a rose core, lighter only while fresh, not near-cream), fading along the stroke (MalakarMarks.Sweep has per-instance hold/fade now; Malakar's own keep HOLD/FADE).

Minor: the tail crack is 7 dB (whoosh) and 6 dB (hit) louder and the masquerade's cast 6 dB louder; heartbreak shards are her rose, not near-cream, and fly out, keep drifting and fall to the floor (they hung still at +1.1-1.5 s); the kiss/heartbreak takes stand the hero at 5 m (was 8 m: behind the bookshelf at floor 1); the showcase cuts out the stock pale washes (whole-frame brightness spikes that come and go, found by `wash.py`); her tail's pale rod at the hip in the heartbreak cast pose is left (a pose fault, not cheap here). The stock red telegraph cones are untouched (shared).

Tests (tests/run_tests.gd vfx_aria): a mob killed by a wall at the facing that lays it deepest turns into the room, slides at most 0.8 m, lies with every bone in the room (or only its feet a little in the wall), its pool under it and its gore thrown off the wall, her gore and pool in her wine; a mob killed facing a crate in the open turns off it (a solid prop is a wall); another mob's gore stays the stock red; her death adds no light; the tail draws no still crescent, its trail lives TAIL_LIFE; the rakes go in RAKE_SECS; the kiss ribbon is blended and no older than 0.2 s, and her kiss effect has no smoke trail.

### Corpse rework (2026-12-10, coordinator: the slide read as a glitch)

The first fix slid a body up to 4.2 m along the wall in 0.3 s (6-14 m/s): Malakar ended with his legs by a bookshelf and his pool where he died. Now (enemy.gd `_plan_fall` / `turn_corpse` / `_spill`, hit_react.gd):

1. **Turn before you slide.** At death (and again when the killing blow lands: HitReact.fall turns it away from the blow), the body's outline lying as its own death clip ends (every bone, from the clip's tracks; fingers thinned to one per 0.2 m) is felt with level rays from its feet, past each bone by 0.2 m and to either side of it (its flesh, 0.18 m x scale). If its own facing fits, nothing changes (the blow still carries it, as before). Otherwise it tries facings 15 degrees apart, nearest its own first, out to 180 degrees either way (toward or away from the blow): first the nearest with 0.5 m to spare (so it reads in the room, not hugging a wall), then the nearest that only just fits. The turn plays over the first 0.15-0.4 s of the fall (0.1 s plus 0.3 s per 180 degrees, easing out), as the fall's own turn always did.
2. **Slide only what's left.** If no facing fits standing still, each facing gets the short push off the faces it touches (along the walls' normals, never along them), at most **0.8 m**; the one leaving least in a wall wins, then the shortest slide, then the smallest turn. The slide is eased (smoothstep) over **0.5 s** (peak about 2.4 m/s) through move_and_slide, and the killing blow no longer carries a body the plan turned or slid.
3. **Solid props are walls.** The probe's mask is `Enemy.CORPSE_MASK` = layer 1: the dungeon's walls and every solid prop are StaticBodies on layer 1 (dungeon_builder's "solid" props: shelves, tables, pillars, cell bars; Breakable crates, barrels and kegs; Chests; SetPiece solids; the proud wall shelves and buttresses). Not lava (layer 8, a floor), the living (2) or heroes (4).
4. **Pool and gore where it rests.** Both are laid a moment later (deferred to the end of the frame, after the blow's turn is planned), at its resting spot: the pool at its feet as always, moved off any wall its splash would run under (at most 0.6 m, so it lies under the body); the gore thrown off the walls round it (`Effects.wall_away`). Their colours are read as it dies (`death_chips()`, a Guardian's own look may give its own).
5. **If nothing fits** (a big Guardian in a tight corner), its feet may reach up to 0.35 m into the wall rather than a long slide.

`CORPSE_CLEAR=0` keeps the old fall (386d57b's: no turn, no slide, pool and gore at once where it died) for BEFORE stills.

**Her gore (Aria only, her look).** Her death's gore cubes and blood pool were the stock red (the reviewer's death note). Now her deep wine: pool `AriaFx.GORE_POOL` 0.24/0.035/0.14 at 0.85 (her WINE, 61/9/36: as dark as the stock pool), cubes `AriaFx.GORE_CHIPS` 0.38/0.07/0.22 (a darker wine with a hint of her rose; lit, and each 0-35% darker again). Per Guardian, the Ravus way: Aria._die stands her colour in for "blood" for the stock call (as Ravus._die does his), and Aria.death_chips gives her cubes'; ARIA_FX=0 or the Classic look keeps the stock red; every other mob is unchanged (test). Ravus.death_chips now gives his slate ash directly (his gore used to be recoloured once spawned; it now spawns a moment later).

**Other Guardians (shared code).** What changed for Isaac, Evelyn (and Judged), Lilith, Malakar, Lazarus (and Chained), Ravus and every other mob:
- enemy.gd: by a wall or a solid prop a dying body turns to the nearest facing that lies in the room, slides at most 0.8 m over 0.5 s, its pool and gore where it comes to rest (above). In the open nothing changes (`final_stills/shared_<guardian>_natural_before_after.jpg`).
- hit_react.gd: the killing blow's turn goes through `Enemy.turn_corpse` (0.1 s as before in the open).
- ravus.gd: `death_chips` (his ash gore, unchanged look).
- effects.gd: `Effects.wall_away` (used only by the above).
- miniboss.gd: the death light flash is skipped only when a look gives no light colour; every other Guardian gives one, so no change for them.
- malakar_marks.gd: Sweep's hold and fade became per-instance, defaulting to HOLD and FADE: Malakar's marks are unchanged.
- main.gd: a staging scenario only (`--scenario=corpse_wall`, `--case=worst|natural`, `--along=M`), never run in play.

Per Guardian, at the worst facing (floor 1's largest room, by its front wall between two crates; from the CORPSESHOT log):

("Left in the wall" is the probe's depth, which counts the 0.2 m it keeps past each bone and the flesh either side; at the game camera nothing of Lazarus or Lazarus (Chained) shows past the wall.)

| Guardian | turned | slid | left in the wall |
|---|---|---|---|
| Isaac | -150 deg | 0.78 m | nothing |
| Evelyn | -120 deg | 0.49 m | feet 0.19 m |
| Evelyn (Judged) | -120 deg | 0.79 m | nothing |
| Lilith | -105 deg | 0.00 m | nothing |
| Malakar | 165 deg | 0.00 m | feet 0.14 m |
| Lazarus | -150 deg | 0.80 m | feet 0.46 m, body 0.07 m |
| Lazarus (Chained) | 180 deg | 0.80 m | feet 0.56 m, body 0.14 m |
| Ravus | 165 deg | 0.00 m | nothing |
| Aria | 150 deg | 0.00 m | nothing |

`final_stills/shared_<guardian>_before_after.jpg` (9, Aria too): each Guardian killed by that wall at zoom 8, turned the way its death clip lies deepest into it; BEFORE the old fall (`CORPSE_CLEAR=0`), AFTER the rework. `shared_<guardian>_natural_before_after.jpg` (9): a usual death mid-room, identical before and after. `shared_malakar_bookshelf_spot_before_after.jpg`: the old stills' spot by the bookshelf (an earlier build of this rework, before the 0.5 m spare room): the planner keeps the bodies off the shelf's collider (Aria's checked bone by bone there: her nearest bone 1.3 m from it), but with the 2.5 m shelf between body and camera they read as half behind it, so the stills moved 7 m along the same wall, between two crates.

Independent review (review_scores.json, a fresh vfx-review subagent each pass, floor 1 zoom 8, out of 27, 18 to ship): three passes, the code changed between them (pass 1 before the spade crescent and death sparkles; pass 2 before the smaller bite, longer scorch, falling shards and quicker rakes).

| effect | pass 1 | pass 2 | final | its worst note (final) |
|---|---|---|---|---|
| tail | 17 | 14 | **17** | the sweep covers a patch at her hip, smaller than the 110-degree warning |
| claws | 18 | 16 | **18** | rake strokes near white at their first frame |
| kiss | 18 | 15 | **15** | the hung hearts read as a tuft on the hero's head (gameplay hearts, unchanged); trails hard to see |
| heartbreak | 20 | 16 | **18** | the scorch could not be confirmed after 1.35 s (the camera moved) |
| death | 14 | 16 | **14** | the stock red gore cubes and blood pool clash with her rose |

Not reached: tail, kiss and death stay under 18. Their remaining notes are mostly stock or gameplay pieces (the shared gore cubes and blood pool, the hung hearts), which the Fable check did not ask to change.

Tests: the 26 Guardian groups with `--retries 0` pass (799 checks, no SCRIPT ERROR or Parse Error); after the corpse rework, 801 checks, none failed, no SCRIPT ERROR or Parse Error.

## Independent review (information only; the final judge is by eye at zoom 8)

Round 6: a fresh vfx-review subagent with no authoring context scored gust and mirror from floor 1 zoom 8 frames of the
round-6 code (review_scores.json; round 5's is review_scores_r5.json), out of 27, same rubric and camera.

| effect | r5 | r6 | verdict | its note (r6) |
|---|---|---|---|---|
| gust | 17 | **22** | ship | read: at +0.85 s, its first lit frame, the straight tapered blades read briefly as thorns before they open into wind at +0.95 s; gone by +1.30 s |
| mirror | 15 | **20** | ship | coherence: at +1.40 s one copy breaks into blue-violet angular shards (unlike the rose petals elsewhere); the leftover petals hang as upright columns at +1.6-1.8 s |

Round 5: a fresh vfx-review subagent with no authoring context scored gust, charm and mirror from the final floor 1 zoom 8
frames (review_scores_r5.json; round 4's is review_scores_r4.json, round 3's review_scores_r3.json), out of 27, same rubric and camera.

| effect | r3 | r4 | r5 | verdict | its note (r5) |
|---|---|---|---|---|---|
| gust | 11 | 14 | 17 | revise | layering: the streaks travel and curve but read as separate rose rods with bare floor between; wants a soft translucent cone body under them |
| charm | 19 | 18 | 19 | ship | anticipation before +1.15 s is faint; the closing inner ring rides at her hip |
| mirror | 13 | 18 | 15 | revise | the copy holds solid at +1.4 s and leaves with no dissolve; one copy in frame; dark outline on the floor discs |

The other six (kiss 18, tail 19, claws 21, masquerade 19, heartbreak 19, death 19) stand from round 4; this round did not
change their looks beyond the shared bloom and the floor fit. An earlier r5 pass (before the gust curls and the mirror's
wind-up shimmer and split streaks) scored gust 16, charm 18, mirror 16. The mirror's copies are real enemies that last
until struck (their count and lifetime are gameplay, not the effect), which the reviewer reads as a missing dissolve.

## Hit rates (real game, kiss_hits scenario: 15 casts per cell at the real hero moving at his speed)

`--scenario=kiss_hits --mob=<aria|lilith|isaac> --ability=<id>`: before = bolts at 2.4 m, after = 1.2 m.
Aria kiss (5 bolts, 75 per cell) **451/900 (50%) -> 578/900 (64%)**; Lilith pages (6 bolts, 90 per cell) **582/1080 (54%) -> 627/1080 (58%)**.

| range | still | strafe | toward | away |
|---|---|---|---|---|
| Aria 5 m | 15 -> 45 | 0 -> 0 | 45 -> 75 | 75 -> 75 |
| Aria 8 m | 45 -> 45 | 0 -> 7 | 15 -> 45 | 75 -> 75 |
| Aria 11 m | 45 -> 45 | 46 -> 46 | 15 -> 45 | 75 -> 75 |
| Lilith 5 m | 30 -> 30 | 53 -> 53 | 29 -> 30 | 60 -> 60 |
| Lilith 8 m | 60 -> 90 | 32 -> 46 | 30 -> 30 | 60 -> 60 |
| Lilith 11 m | 90 -> 90 | 48 -> 48 | 30 -> 30 | 60 -> 60 |

Isaac's pages are a different shape ("circles": pages falling on 5 scattered circles, not bolts), so the fix does not touch
them: before = after, 94 blows over 900 circles; casts landing at least one blow: still 14/15, 15/15, 15/15; strafe 0, 0, 1;
toward 5, 0, 0; away 0, 0, 2 (5 / 8 / 11 m). Strafing at 5 m still dodges the kiss entirely (the homing turn rate).
At 1.2 m a bolt can now meet waist-high room props (layer 1) that it used to fly over.

Round 6, seal-break (lazarus_chained's lazarus_chained_sealbreak, the same kiss_hits scenario, 15 casts x 14 bolts = 210 per
cell): before = bolts at 2.2 m, after = 1.2 m. **75/2520 (3%) -> 90/2520 (4%)**.

| range | still | strafe | toward | away |
|---|---|---|---|---|
| 5 m | 15 -> 15 | 0 -> 0 | 30 -> 30 | 0 -> 0 |
| 8 m | 0 -> 0 | 0 -> 0 | 15 -> 30 | 0 -> 0 |
| 11 m | 0 -> 0 | 0 -> 0 | 15 -> 15 | 0 -> 0 |

The ring is 14 shots along fixed world axes (not aimed at the hero), so the geometry, not the height, decides most misses
(closest pass about 0.8-0.9 m at 8 m).

## Accepted minor

- Gust and mirror now ship (22, 20); the reviewer's notes (gust's first lit frame reads briefly as thorns; one copy's
  break shards read blue-violet; petal remains hang upright) are left as minor.
- Illusion foley: kept, 14 dB under hers and with no voice; judged by design and test, not by a listening pass.
- Her foley is derived stand-ins until her own is recorded (audio_req/aria_voice.json "gaps").

Her run (clips B3): the trailing wing finger that read as a pole is fixed; before/after still at the game camera:
[../../aria_ownrig/clipsB3/ingame/ingame_run_B2_vs_B3_zoom8.jpg](../../aria_ownrig/clipsB3/ingame/ingame_run_B2_vs_B3_zoom8.jpg)

## Files

Recorded 2026-12-10 at seed 11 (Fable fixes); BEFORE = ARIA_FX=0 (her old look, bolts at 2.4 m), AFTER = her Fable-fix look, staged (STAGE=1: two kisses from 5 m land before heartbreak; `--ill_life=0.4`; her death mid-room after a regroup).

- `aria_before_after_phone.mp4` (13.6 MB, with sound): each move before then after, floor 1 then floor 7, zoom 8.
- `aria_showcase.mp4` (10.0 MB, with sound; recut after the corpse rework for her wine gore and pool): floor 7 zoom 8, hero hidden except for kiss and heartbreak, opening on her alone, every move, her death mid-room; the stock pale washes cut out; `aria_showcase_contact.jpg` its contact sheet. The phone cut has no death in it and is unchanged.
- `clips/aria_<move>_<floor>_<zoom>.mp4`: per-move before|after side by side (the after take's sound), floor1_zoom8, floor7_zoom12, floor7_zoom8 (24 clips, all recut).
- `final_stills/`: `run_strut_before_after.jpg`, `bolt_height_before_after.jpg`, `gust_before_after.jpg` (at the game camera), and the corpse rework's `shared_<guardian>_before_after.jpg` (9, worst wall facing), `shared_<guardian>_natural_before_after.jpg` (9, a usual death, unchanged) and `shared_malakar_bookshelf_spot_before_after.jpg`.
- `aria_heartbreak_hearts_hung_z5.jpg`: in game, zoom 5 mid close-up, heartbreak +0.3 s with the hearts hung over the hero (round 4).
- `aria_<gust|charm|mirror|heartbreak>_sheet_r4_r5_f1z8.jpg`, `aria_<gust|mirror>_sheet_r5_r6_f1z8.jpg`: earlier rounds' sheets at the game camera.
- `review_scores.json` (Fable fixes, with the earlier passes), `review_scores_r6.json`, `review_scores_r5.json`, `review_scores_r4.json`, `review_scores_r3.json`: the independent reviews.

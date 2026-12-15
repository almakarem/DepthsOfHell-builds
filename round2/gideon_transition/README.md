# Gideon transition READY

Branch `tripo-rigs-gideon-transition` (from Gideon r2 s14 b3cf2b2a), game commit a8f9f155.
AMSA: "the transition of him from normal to hands of heaven should be a lot more grand more lights more electricity ...
The hammer will spawn it will be covered in electricity all the time, and it should have an aura of electricity.
He should also have some sort of holy aura around him."

All takes: z8, floor 12, seed 52 (the refectory), HUD on, gold bar (`--bar=1 --hud`). Clip times below are from the kneel.

## Files
- `gideon_transition_BEFORE_s14.mp4`: the old s14 beat (`GIDEON_TRANSITION=0`): kneel, one strike, a beat of darkness.
- `gideon_transition_AFTER.mp4`: the new grand transition (about 7 s), then the first seconds of fight 2.
- `gideon_transition_AFTER_full.mp4`: the same take, 16 s (transition + idle + walk + first blow).
- `hoh_idle_hammer.mp4`, `hoh_walk_hammer.mp4`: Hand of Heaven idle, then walking, with the charged hammer (staged: he holds his idle 3.2 s, then walks 3.6 s at the hero without striking).
- `contact_sheet.jpg`: BEFORE (top) and AFTER (bottom) at matching moments.
- `stills/`: full frames of the after take (+2.2 storm, +4.42 big bolt, +4.55 shockwave, +6.6 hammer bolt, +8.5 idle, +11.0 walk), `hoh_idle_walk_zoom.jpg` (crops), both tile sheets.

## The transition (s after the kneel)
| t | what |
|---|---|
| 0.0 | he kneels; the room darkens; rain falls over the room |
| 0.7 | his prayer: "Not for me. For them. Let me finish it." |
| 1.2-4.1 | the storm builds: ~9 gold-white bolts strike round the arena (never near the hero), each a flash of world light, a floor light, thunder, a scorch; electricity crawls over the floor toward him and up the far walls, more and more |
| 4.4 | the big bolt into him; the room flashes; wide crack |
| 4.5 | shockwave: dust, arcs racing out over the floor, the hero knocked back (no damage); the Hand of Heaven knelt in the flash |
| 4.9-6.4 | a long beat of flashes, thunder and camera shake |
| 5.1-6.9 | he rises (his prayer clip's rise); the GOLD bar "Gideon, Hand of Heaven" fills as he rises |
| 6.55 | a bolt into his right hand: the hammer is there, charged |
| 6.9 | the fight starts; the light comes back; the rain stops |

The hero is safe all through (no damage). Lightning is fight 2's motif: fight 1 has none before this (tested).

## The lightning hammer
Real 3D crawling tube arcs (gold-white core, gold, amber rim, soft amber shell; re-jagged ~18x/s) over the head and down the haft,
ALL the time it shows: in his hand, thrown, and held stuck at the end of its line; gold sparks spitting off the head; short arcs
leaping from the head to the floor; a flickering floor light under it. Nothing while it is stowed for the sword/spear moves.

## The holy aura
Around him, never on him: slow rising gold motes, four soft turning light shafts, a faint filled gold glow on the floor with a
low warm light, a cracked glow round his halo behind his head (with embers), and a short arc crackling beside him now and then.
No emission, tint or light on his body (our lights leave the characters out of their cull mask; tested).

## Tests
`--only=gideon` on a8f9f155: 0 script/compile errors, ALL TESTS PASSED (178 ok). New group `gideon_transition`: fight 1 lightning-free before it; the order
kneel/dark -> prayer -> strikes -> big bolt -> shockwave -> reveal -> rise -> hammer -> up inside 5-7.5 s; strikes and
floor/wall crawl counts; rain; darkening and world flashes; lights capped (<= 6) and arc sets pooled; hero safe (hp, invulnerable)
and knocked back; gold bar fills during the rise; no emission/light/arcs on any character; body out of our lights' layer;
hammer arcs in hand, crawling, jumping to the floor, tubes not cards, on it thrown and stuck; aura pieces and the halo glow;
arcs round him; the room's light restored. `gideon_handoff` now runs on either beat's timings.

## LOWs
- The hammer head's core reads near-white-hot at z8 (small, gold-white; lightning is allowed a bright core) .
- The light shafts of the aura are subtle at z8 (they read best on the dark floor side).
- Floor-light pools of the strikes read pale-gold on the light tiles for a frame or two.
- The hammer's jump arcs: the package take was made with a lower height limit (fewer jumps from the raised hammer); the
  committed code lets them leap from where the hammer rides (tested: jumps happen in idle).
- The halo glow is built from the halo prop's bounds: a thin glowing broken ring, not a disc (by design: no pale discs).
- The idle/walk part is staged (`GIDEON_STAGE=hwalk`, takes only); in the game he fights at once at 6.9 s.
- The Sun Brand "hero struck 140 -> 140" check failed once in a non-final run (the known s12/s14 position flake).

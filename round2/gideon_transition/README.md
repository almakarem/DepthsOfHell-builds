# Gideon transition READY (session 3)

Branch `tripo-rigs-gideon-transition` (from Gideon r2 s14 b3cf2b2a; tripo-rigs 41f3f6f8 (Olivier r2 + Gideon r2) merged in at 19da28c1),
game commit 7e41a688 (session 3: the hammer spawns covered in electricity), on b56cf5a1 (session 2) and a8f9f155 (session 1).
AMSA: "the transition of him from normal to hands of heaven should be a lot more grand more lights more electricity ...
The hammer will spawn it will be covered in electricity all the time, and it should have an aura of electricity.
He should also have some sort of holy aura around him."

All takes: z8, floor 12, seed 52 (the refectory), HUD on, gold bar (`--bar=1 --hud`). Clip times below are from the kneel.

## Session 3 fixes (final check, MED: the hammer showed bare)
1. **The hammer SPAWNS covered in electricity** (AMSA: "The hammer will spawn it will be covered in electricity").
   Before: from the reveal at +4.45 s he held the hammer up BARE, lit by the big bolt's flash, then it vanished for
   ~1.5 s in the rise and came back charged at the +6.55 hand bolt. Now the hammer prop is hidden every frame from the
   start of the transition until the hand bolt (whatever his prayer clip does to its slot), and it shows only in that
   bolt, with its arcs on it from the first frame. Checked: every frame +4.3..+6.8 (`stills/hammer_spawn_frames_*.jpg`,
   150 frames) and the 12-frame strip `stills/hammer_spawn_strip.jpg`: no bare hammer. Test: sampled every 0.05 s
   through the transition, the hammer never shows before the bolt, and after it only with its charge (the test fails
   with the fix taken out: bare at 4.55..6.5 s).
2. **The hand bolt** that spawns it is a beat now: core r 0.10 m (was 0.06), 2 extra channels and 5 forks (was 1/3),
   0.5 s (was 0.4), in a deeper, brighter gold (core (1.0, 0.84, 0.48), gold (1.0, 0.64, 0.18), glow gain 0.62); no white.
3. **The aura's front column** (the one between the camera and him) no longer reads as a grey haze strip: it dims to
   0.07 (was 0.18) and its colour goes to deep amber (1.0, 0.5, 0.08) as it dims, so what is left stays warm gold.
4. Test fix (no game change): `vfx_gideon`'s "shield flare starts at his shield's face" / "thrust starts at his sword's
   point" failed whenever any group ran first. Cause: the check compared each effect's spawn point with his shield/sword
   read one physics tick LATER, while he was still turning to the hero (~0.1 rad a tick). Alone, no idle frame had posed
   him yet (sword low, short lever: 0.1-0.25 m off, a pass by luck); after any earlier group the walk pose is on him
   (sword raised ~1.9 m out: 0.36-0.40 m off). The effects themselves start exactly at the anchor (0.00 m). The check
   now reads the anchors at the spawn instant (same 0.3 m threshold).

## Session 2 fixes (coordinator verdict on session 1: "the storm sells"; fix the hammer, the aura, the big flash)
1. **The hammer** no longer reads as a white-hot block. Cause: its own floor spot sat 0.35 m over the head and lit the
   pale-steel head like a lantern (props were not on the layer our lights leave out), plus thin gold-white arc cores.
   Now: the hammer's meshes are on CHAR_LAYER (no light of ours touches it, thrown copy too), no emission, its paint
   darkened ("albedo" 0.72 in mob_models.json), so it stays dark gold-trimmed steel lit only by the room. It is COVERED:
   8 thick arcs wrapping the head (core r 4.6 cm, was 2.2) each with a branch, 4 arcs spiralling the haft, a crackling
   SHELL of 7 arcs round the head (0.42-0.6 out) with 4 tendrils out to it (~31 arcs at once, was 7), gold-white cores,
   gold body, a pale blue-gold fringe; 48 sparks; arcs jumping to the floor every 0.1-0.3 s with a fork, all in ONE pooled
   set. Still: one shadowless floor spot (characters and the hammer out of its mask).
2. **The holy aura** reads at z8: 6 soft gold columns of light falling from above (6 m, wider at the top, leaning in on
   him), they follow him every frame, a column passing between the camera and him fades to 0.18 so nothing glows over
   him; 140 motes (was 50); the floor halo r 2.4 m alpha 0.8 (was 1.9 / 0.42) with a 2.6 warm lamp (was 1.4) that leaves
   him out; the cracked halo ring kept. Still nothing on his body.
3. **The big bolt's flash** (4.42-4.55 s): exposure x1.3 for ~0.2 s (was x1.6 over 0.54 s) and its light warm amber
   (1.0, 0.58, 0.18) x3.6 gone in 0.22 s (was pale gold-white x7.0): the floor near him stays amber, never pale.

## Files
- `gideon_transition_BEFORE_s14.mp4`: the old s14 beat (`GIDEON_TRANSITION=0`): kneel, one strike, a beat of darkness.
- `gideon_transition_AFTER.mp4`: the new grand transition (about 7 s), then the first seconds of fight 2.
- `gideon_transition_AFTER_full.mp4`: the same take, 16 s (transition + idle + walk + first blow).
- `hoh_idle_hammer.mp4`, `hoh_walk_hammer.mp4`: Hand of Heaven idle, then walking, with the charged hammer (staged: he holds his idle 3.2 s, then walks 3.6 s at the hero without striking).
- `stills/hammer_spawn_strip.jpg`: 12 frames +4.3..+6.8 (no bare hammer; it appears in the hand bolt); `stills/hammer_spawn_frames_01..03.jpg`: EVERY frame +4.3..+6.8, centre crops.
- `stills/after_transition_tiles.jpg`: the session-3 after take at +2.2, 4.42, 4.55, 6.57, 6.62, 6.75 (the hand bolt and the hammer spawning in it), 8.5, 9.0, 9.5 (idle), 11.0, 11.8, 12.5 (walk); `stills/hammer_spawn_zoom.jpg`: crops at +4.38 (Gideon, his sword), 4.50, 5.30, 6.20 (no hammer), 6.62 (it spawns, charged); `stills/before_s14_tiles.jpg`: the old beat.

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
| 6.55 | a thick gold bolt into his right hand: the hammer appears in it, already covered in electricity (never seen before this) |
| 6.9 | the fight starts; the light comes back; the rain stops |

The hero is safe all through (no damage). Lightning is fight 2's motif: fight 1 has none before this (tested).

## The lightning hammer
Dark gold-trimmed steel (never lit by our lights, no emission) COVERED in real 3D crawling tube arcs (gold-white core, gold,
a pale blue-gold fringe; re-jagged ~18x/s): thick arcs wrapping the head with branches, spirals down the haft, a crackling shell
round the head with tendrils, ALL the time it shows: in his hand, thrown, and held stuck at the end of its line; gold sparks;
arcs leaping from the head to the floor several times a second (one pooled set); a flickering floor light under it. Nothing
while it is stowed for the sword/spear moves.

## The holy aura
Around him, never on him: dense rising gold motes, six soft gold columns of light falling from above that follow him (the one
between the camera and him faded), a strong warm filled glow on the floor with a warm light, a cracked glow round his halo behind his head (with embers), and a short arc crackling beside him now and then.
No emission, tint or light on his body (our lights leave the characters out of their cull mask; tested).

## Tests
`--only=gideon,gideon_transition` on 7e41a688: 0 script/compile errors, ALL TESTS PASSED (186 ok, 0 FAIL). Order checks
`--only=vfx_lucia,vfx_gideon` and `--only=slams,vfx_gideon`: ALL TESTS PASSED (they failed 2 checks before). Session 3 adds: the hammer
never shows before the hand bolt and only charged after it (sampled every 0.05 s; fails without the fix), the hand bolt is
thick (r >= 0.09) and deep gold, the front column dims to <= 0.1 toward deep amber. Session 2's: Group `gideon_transition` (session 1 checks, plus session 2): the hammer
is dark steel never white-hot (its meshes on CHAR_LAYER, no emission/unshaded, paint luminance <= 0.75, no light under it);
COVERED in thick arcs (>= 25 at once, core r >= 3 cm, >= 5 shell arcs, a smaller fringe shell); >= 4 floor jumps in 1.3 s
from ONE pooled set; >= 5 columns >= 5 m tall, wider at the top, that follow him (moved 1.7 m: centred on his feet), alpha >= 0.8,
front dim <= 0.3; motes >= 120, floor halo alpha >= 0.7, r >= 2.2 m, lamp >= 2.0 leaving him out; the big bolt's flash:
exposure peak <= x1.3 and <= 0.2 s over x1.1, flash up+down <= 0.25 s, light amber (g < 0.7 r, b < 0.3 r) <= 4.0, gone in <= 0.25 s.

## LOWs
- At the reveal (+4.5..+5.2) he holds his shield edge-on in front of him: a dark flat board, not the hammer.
- `hoh_walk_hammer.mp4` is quiet (peak -18.6 dBTP: no strikes in the staged walk). Peaks: BEFORE -1.2, AFTER/AFTER_full -1.7, idle -1.4 dBTP.
- At some yaws the hammer is seen end-on and its head reads as a dark block inside the arcs (the arcs win; the hammer
  shape reads best side-on, as at +11.0).
- The hammer's arcs cross his arm/shoulder on screen where he holds it up (they are on the hammer, not on him; no light on him).
- The floor halo under him is bright warm gold on the light tiles (amber, not pale).
- The strike floor pools of the build-up (1.2-4.1 s) still read light gold on the light tiles for a frame (not part of this round).
- The halo glow is a thin broken ring round the halo prop (by design: no pale discs); edge-on it reads as a dark ring with a gold edge.
- The idle/walk part is staged (`GIDEON_STAGE=hwalk`, takes only); in the game he fights at once at 6.9 s. In this take the
  staged walk ends with the hero beside him (+12.5).
- Perf: the hammer set rebuilds ~31 tubes every 0.055 s (one mesh), jumps one set; lights unchanged (<= 6, tested).

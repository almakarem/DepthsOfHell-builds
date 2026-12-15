# Gideon transition READY

Branch `tripo-rigs-gideon-transition` (from Gideon r2 s14 b3cf2b2a), game commit b56cf5a1 (session 2 fix round on a8f9f155).
AMSA: "the transition of him from normal to hands of heaven should be a lot more grand more lights more electricity ...
The hammer will spawn it will be covered in electricity all the time, and it should have an aura of electricity.
He should also have some sort of holy aura around him."

All takes: z8, floor 12, seed 52 (the refectory), HUD on, gold bar (`--bar=1 --hud`). Clip times below are from the kneel.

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
- `contact_sheet.jpg`: BEFORE (top) and AFTER (bottom) at matching moments.
- `stills/`: full frames of the after take (+2.2 storm, +4.42 big bolt, +4.55 shockwave, +6.6 hammer bolt, +8.5 idle, +11.0 walk), `hoh_hammer_zoom.jpg` (2x crops of the hammer at +8.5 and +11.0), both tile sheets.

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
`--only=gideon` on b56cf5a1: 0 script/compile errors, ALL TESTS PASSED (184 ok, 0 FAIL). Group `gideon_transition` (session 1 checks, plus session 2): the hammer
is dark steel never white-hot (its meshes on CHAR_LAYER, no emission/unshaded, paint luminance <= 0.75, no light under it);
COVERED in thick arcs (>= 25 at once, core r >= 3 cm, >= 5 shell arcs, a smaller fringe shell); >= 4 floor jumps in 1.3 s
from ONE pooled set; >= 5 columns >= 5 m tall, wider at the top, that follow him (moved 1.7 m: centred on his feet), alpha >= 0.8,
front dim <= 0.3; motes >= 120, floor halo alpha >= 0.7, r >= 2.2 m, lamp >= 2.0 leaving him out; the big bolt's flash:
exposure peak <= x1.3 and <= 0.2 s over x1.1, flash up+down <= 0.25 s, light amber (g < 0.7 r, b < 0.3 r) <= 4.0, gone in <= 0.25 s.

## LOWs
- At some yaws the hammer is seen end-on and its head reads as a dark block inside the arcs (the arcs win; the hammer
  shape reads best side-on, as at +11.0).
- The hammer's arcs cross his arm/shoulder on screen where he holds it up (they are on the hammer, not on him; no light on him).
- The floor halo under him is bright warm gold on the light tiles (amber, not pale).
- The strike floor pools of the build-up (1.2-4.1 s) still read light gold on the light tiles for a frame (not part of this round).
- The halo glow is a thin broken ring round the halo prop (by design: no pale discs); edge-on it reads as a dark ring with a gold edge.
- The idle/walk part is staged (`GIDEON_STAGE=hwalk`, takes only); in the game he fights at once at 6.9 s. In this take the
  staged walk ends with the hero beside him (+12.5).
- Perf: the hammer set rebuilds ~31 tubes every 0.055 s (one mesh), jumps one set; lights unchanged (<= 6, tested).

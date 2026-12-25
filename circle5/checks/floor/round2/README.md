# Circle 5 floor look, round 2: 5-2 Brawling Flats, 5-4 Sullen Choir

Round 2 fixes the five points from the round-1 review (round 1's pictures are in the folder above).
"Before" is round 1's take r15, "after" is round 2's take r24. Both use the same cameras, floor, seed and hero spot,
and each sheet sets them side by side. Game work: branch `c5-floor`, commit 9c65f0ba.

## Renderer (every take, round 1 and round 2, Circle 4 included)

- **Renderer:** Forward+ on D3D12. Each take's log says `D3D12 12_0 - Forward+ - Using Device #0: AMD - AMD Radeon RX 9070 XT`.
- **Settings:** Cinematic graphics, Lighting High, 1920x1080 native, `--no-warmup`.
- **Worktree:** a throwaway render worktree, next-build 80dbfd11 with the c5-floor changes laid over it.
- **Memory:** run under the 5 GB memory cap; peak 3.2-3.5 GB per take.
- **Circle 4:** floor 19 is shot in the same run as every Circle 5 take.

## What changed, per point

1. **Clean pool.** It now reads as clear water over a pale stone bed, not crackled ice or a blue lamp disc.
   - The bed is pale near the shore and darker toward the middle (depth).
   - The light net is blurred and broad, and it no longer emits light. Only the shallows glow, faintly.
   - A softer surface (roughness 0.2) spreads the light's highlight instead of glittering, and the sky mirror is capped lower so the bed shows.
   - The pool's own small light is about a third of round 1's (energy 0.55 to 0.2, range 4.5 m to 2.4 m), so it lights its bed and stones, not the mud round it.
   - Files: `shaders/flood_water.gdshader`, `scripts/world/liquids.gd`, `scripts/world/fifth_look.gd`.
2. **Planks.** The boardwalk, broken boardwalk and jetty are rebuilt (`tools/prop_models/fifth_props.py`). They are painted from a new plank atlas (`tools/prop_models/fifth_wood.py`). It follows the prop kit's way of painting a texture per material, but with one atlas for all the wood.
   - Every plank is its own box with UVs on its own strip of the atlas. The top shows face grain and the sides are wet side bands. The ends are end grain, and the stringers are beams.
   - Plank widths vary (15-26 cm) and so does their height (about 1 cm either way). Gaps vary from 1 to 3.5 cm. Each plank sags, twists, tips and skews a little. About 7% are missing and 5% are snapped half-planks. On the broken walk, the planks past the break have fallen in, tipped and drifted.
   - The atlas is painted, not tiled. It has six plank tones; grain, both straight and cathedral arcs; knots; a worn walking line; splits running in from the ends; dark wet ends and edges; a tide line; and olive algae at the ends. Iron nails sit over the stringers with rust bleeding from them, and some are gone, leaving a hole. There are mud smears on some planks. The normal map is painted from the same height.
   - Rope is lashed round every post at deck level, and round some tall posts above it. Posts are tarred and slimed below the waterline. The jetty keeps its bollard, rope coil and lantern post.
   - The atlas is saved at 128 px a metre. Prop textures are imported without mipmaps (see Open), and at 256 px the grain shimmered into a dotted pattern at the game camera.
3. **Mud cracks.** `styx_mud` is repainted (`tools/floor_models/fifth_ground.py`).
   - Cracks are only on the dry crust plates. They keep well inside the crust and never reach the wet muck.
   - Plates come in two sizes, about 45 cm and about 20 cm, and some big ones are split again. Each has its own tone, a sunk middle and a pale curled rim.
   - Eight long, wide, dark fissures run through the crust.
   - Cracks are 1.5-3 cm wide, so they stay whole lines at the game camera. Thinner ones broke into dashes there.
   - Round 1's cracks also showed through the bog, because the bog was 72% opaque with a clear shallow edge. The bog is now opaque (0.95), and its wet margin covers the crust.
4. **Walk height.** The game had no walk heights: Player and Enemy pinned everyone to y = 0 every physics tick.
   - New `scripts/world/walk_height.gd` (WalkHeight): each boardwalk, broken boardwalk and jetty registers its deck as the dungeon builder places it (`FifthLook.dress`).
   - `Player` and `Enemy` now pin y to `WalkHeight.at(position)` instead of 0. That is 0 everywhere except over a deck, where it is the deck's top (0.16 m).
   - The step up eases over 18 cm either side of a deck's edge. Decks that meet add up with no dip between them.
   - WalkHeight is cleared each time a floor is built, and it lifts nobody while its floor is hidden.
   - The shot tool no longer lifts the hero by hand. It prints his foot-bone heights, and `--walk-test` walks him from the corridor onto a boardwalk.
   - The log for that walk shows y going 0, 0.02, 0.16 over one step and staying at 0.16 along the deck. His soles sit on the planks at the game camera and in the close-up.
5. **Dark half of the Flats.** Measured over the same box (x650-1250, y650-900) at the game camera:
   - Round 1's mean luminance was 0.069, against Circle 4 floor 19's 0.080. Round 2's is 0.082.
   - The bog has shapes of its own where no lamp reaches: broad swells and sinks across the room, paler crests, and broad pale drying-skin sheets. Its fine lumps are calmer, because in the dark they read as static.
   - The circle's ambient is a little warmer: (0.24, 0.27, 0.23) at 0.62 becomes (0.27, 0.27, 0.20) at 0.68. It now keeps a little red in its shadows, as Circle 4 does, without going mauve.
   - The render is unchanged: same fog, exposure, glow and matte settings.

## Pictures

| file | what |
|---|---|
| 01_flats_before_after.jpg | 5-2 Brawling Flats, game camera |
| 02_choir_before_after.jpg | 5-4 Sullen Choir, game camera |
| 03_flats_close_before_after.jpg | 5-2, close-up |
| 04_choir_close_before_after.jpg | 5-4, close-up |
| 05_pool_before_after.jpg | clean pool, game camera (x2.25) and close-up |
| 06_planks_before_after.jpg | boardwalk and jetty, close-up |
| 07_mud_cracks_before_after.jpg | styx_mud cracks, close-up and game camera (x2) |
| 08_feet_on_boardwalk.jpg | hero's feet: round 1 lifted by hand vs round 2's game height, close-up, game camera, walk test |
| 09_dark_half_vs_c4.jpg | unlit lower half vs Circle 4 floor 19, with luminance |
| 10_c4_vs_flats_game_camera.jpg | Circle 4 floor 19 beside 5-2 |
| 11_c4_vs_choir_game_camera.jpg | Circle 4 floor 19 beside 5-4 |
| 12_plank_atlas.jpg | the plank atlas (colour), at its saved size |

## Real vs stand-in

- **The rooms are still Circle 4's floor 19, repainted.** Every ordinary room was set to the flats or choir theme for the shot, as in round 1. The Fifth Circle's own floors (5-1 to 5-6) and corridors are not generated yet.
- **No mobs, no HUD.** The wading figures are the existing prop.
- **Gameplay is not wired.** Mud slowing the hero, Stain and grabbing hands are not in. The walk height is real game code, though: Player and Enemy use it in play, not only in the shot tool.
- **Not in this pack:** the spring (5-1), tower (5-3), isles (5-5) and styx_mire themes are untouched.
- **Not part of the Circle 5 look:** the drifting orange embers are the game-wide dungeon effect.

## Open

- **Textures load without mipmaps.** The new plank atlas and the ground textures (styx_mud included) are imported with `mipmaps/generate=false`, because no `.import` is committed for them. Fine detail in a 3D texture aliases at the game camera. That is why the atlas is saved at 128 px a metre, and it is likely part of why thin cracks broke into dashes. The fix is a `.import` with mipmaps on, or project importer defaults. Workers here do not commit `.import` files.
- **Planks, close-up only:**
  - Rope round the short posts shows as small rings at the deck edges: the posts are hidden under the plank ends, so the rings read as floating on the water.
  - This walk drew fewer tall posts than round 1's, so it reads less like a walk on stilts.
  - The fix is ready: `_lash(draw=tall)` and a 0.5 chance of a tall post (a patch to fifth_props.py). It needs one Blender export, which the shared Blender queue did not reach this round. Everything in this pack is what is on the branch.
- **Close-up only:**
  - The pool's bed shows soft darker blotches under the light net.
  - A small lamp glint sits on its surface.
  - The bog's darkest parts take the circle's violet haze, which shows as faint violet patches on the lit mud. That is the render's fog, which is unchanged.
  - A few crust cracks show under the sheen where a lamp's glare falls on the crust next to the bog.
- **The mood is unchanged.** It is the same render (fog, exposure, glow, matte), as asked. Only the circle's ambient light changed, a little.
- **Not started, as asked:** the 5-1 spring, 5-3 tower, 5-5 isles, styx_mire, and the gameplay wiring.

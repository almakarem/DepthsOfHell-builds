# Circle 5 floor look, round 3: clean pool, dried-mud crust, rope rings

Round 3 makes three fixes from the round-2 review (round 2's pictures are in ../round2/).
"Before" is round 2's take r25, "after" is round 3's take r27. Both use the same cameras, floor, seed and hero spot.
Game work: branch `c5-floor`, commit bca2d6db.

## Renderer (every take)

- **Renderer:** Forward+ on D3D12. Each take's log says `D3D12 12_0 - Forward+ - Using Device #0: AMD - AMD Radeon RX 9070 XT`.
- **Settings:** Cinematic graphics, 1920x1080, `--no-warmup`, the same throwaway render worktree as rounds 1 and 2.
- **Memory:** run under the 5 GB memory cap; peak 3.2-3.5 GB per take (r26, r27). The mud repaint: 0.7 GB of 4. The Blender deck export: 0.3 GB of 8.

## What changed

1. **Clean pool.** Round 2 overcorrected: at the game camera r25 read as a dull purple-grey and almost disappeared. This round sits between round 1 and round 2.
   - **Water:** clear, with the bed visible. The deep middle is a cool turquoise, between r15's icy blue and r25's grey.
   - **Rim:** a soft bright rim all round, where the pale stones of the shallows sit just under the surface.
   - **Glow:** the light net shimmers on the bed and glows faintly again, and the shallows and rim glow softly. It still does not read as a light disc.
   - **Light:** the pool's own light is a little stronger (energy 0.2 to 0.32, range 2.4 to 3.0 m).
   - **Measured:** the pool's mean luminance at the game camera is 0.329 (r15 0.387, r25 0.262), and its colour has turned from purple-grey to turquoise.
   - Files: `shaders/flood_water.gdshader`, `scripts/world/liquids.gd`, `scripts/world/fifth_look.gd`.
2. **Dry crust.** Close up, round 2's plates still read as even polygon flagstones. Their centres sat on a jittered grid, so every cell came out about the same size. In `tools/floor_models/fifth_ground.py`:
   - **Plate sizes:** the plate centres are now scattered at random, so plates run from a hand's width to over a metre.
   - **Splitting:** a big plate is split again only sometimes (60%), and a split one again sometimes (40%). Cracks narrow with each level, from the big plates' 3 cm down to hairlines.
   - **Chips:** in patches, and where the crust thins toward the wet mud, the crust has crumbled into chips, and about a fifth of them are gone, showing the wet mud underneath.
   - **Edges:** they curl up pale, wide on the big plates and narrow on the small ones.
   - The wet muck, tar and water are unchanged and still have no cracks.
3. **Rope rings.** A few short posts, hidden under the plank ends, had a rope coil at the waterline that read as a ring floating by the deck.
   - Rope coils now go only on the tall posts, in `tools/prop_models/fifth_props.py`.
   - A short post still draws the coil's random number, so every other plank and post stays where it was.
   - The three decks are re-exported (Blender, under the shared lock).

## Pictures

| file | what |
|---|---|
| 01_flats_before_after.jpg | 5-2 Brawling Flats, game camera |
| 02_choir_before_after.jpg | 5-4 Sullen Choir, game camera |
| 03_flats_close_before_after.jpg | 5-2, close-up |
| 04_choir_close_before_after.jpg | 5-4, close-up |
| 05_pool_before_after.jpg | clean pool, game camera (x2.25) and close-up |
| 06_planks_before_after.jpg | boardwalk and jetty, close-up (the rope rings) |
| 07_mud_cracks_before_after.jpg | styx_mud crust, close-up and game camera (x2) |
| 09_dark_half_vs_c4.jpg | unlit lower half vs Circle 4 floor 19, with luminance |
| 10_c4_vs_flats_game_camera.jpg | Circle 4 floor 19 beside 5-2 |
| 11_c4_vs_choir_game_camera.jpg | Circle 4 floor 19 beside 5-4 |

(08, the hero's feet, is unchanged since round 2 and not retaken.)

## Open

- **Mipmaps:** the textures load without mipmaps (no `.import` is committed for them). That is left for the merge, as asked.
- **Close-up only:**
  - The pool's bed still shows soft darker blotches under the light net.
  - The rim is a little milky right at the shore.
  - On the big crust plates, small dark pits show where single chips are gone.
- **Mood unchanged:** the dark half of the Flats is unchanged (L 0.082 against Circle 4's 0.080). This round did not touch the bog or the mood.

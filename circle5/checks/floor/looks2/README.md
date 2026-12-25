# Circle 5 floor looks, the other four: 5-1 Fouled Spring, 5-3 Signal Tower, 5-5 Sinking Isles, 5-6 Mire

These are mock-up stills of the four floors not yet shown, in the same style as 5-2 and 5-4 (../round3/). Each look follows the design doc's floor and its Guardian's rules. They are a direction to react to: AMSA has not picked a direction yet.
Take L7. Game work: branch `c5-floor`, commit 38c9bbe8 (dressings) on top of round 3's pool and crust.

## Renderer

- **Renderer:** Forward+ on D3D12. The take's log says `D3D12 12_0 - Forward+ - Using Device #0: AMD - AMD Radeon RX 9070 XT`.
- **Settings:** Cinematic graphics, 1920x1080, `--no-warmup`.
- **Run:** under the 5 GB memory cap (peak 3.2 GB), the Godot lock and the hidden desktop.
- **Comparison:** Circle 4 floor 19 is shot in the same run.

## The four looks

1. **5-1 The Fouled Spring (the Washer).** This is where the mud starts, so the floor is still old drowned flagstone.
   - **The source:** the black spring boils up inside a ring of the old spring-house's rotten posts, with a drowned stump in it, and grey steam rises off it.
   - **The stream:** it runs from the source across the room. The mud begins on its lower reach, with the reeds.
   - **Pools:** one clean pool, and one the Washer has already fouled (black water in its ring of pale stones). That tells her rule: she fouls the pools one by one.
2. **5-3 The Signal Tower (Phlegyas).** Drowned flagstones are cut by the boatman's lane, two cells of deep black water right across the room.
   - **The tower:** the ruined tower stands in the corner farthest from the doors, with its signal fire burning.
   - **Bank fires:** they wait unlit, coals smouldering, to be lit to call the boatman. In the fight they mark where the skiff rams.
   - **Lane:** a jetty runs out over it, and mooring posts stand along it.
   - The tower's fire is the only strong warm light in the circle.
3. **5-5 The Sinking Isles (the Furies).** Black water covers the room, with three small islands of crust in it, one for each sister, each ringed with reeds.
   - The third island is already going under: half of it has drowned to wet mud.
   - Short boardwalks lead from the doors to the nearest island, and a broken length lies between two islands.
4. **5-6 The Mire (Gressil's arena).** Deep mud runs nearly wall to wall, with firm ground only at the walls and doors.
   - **Hollows:** black water stands in a few of them, boiling where the sullen lie.
   - **Springs:** three clean springs are spread round the arena, the last bright things, and one is already fouled.
   - **The wrathful:** they fight in pairs in the mud.

At a glance, bright still means safe and dark means danger, as in Gressil's brief. The clean water is the one clear bright thing, and the tower's signal fire is the one warm one.

## Pictures

| file | what |
|---|---|
| 01_spring.jpg, 02_tower.jpg, 03_isles.jpg, 04_styx_mire.jpg | each look: game camera beside a close-up |
| 01-04_*_game_full.jpg | each look at the game camera, full size |
| 05_c4_vs_looks_game_camera.jpg | Circle 4 floor 19 beside the four looks, with the unlit lower half's luminance |

Unlit lower half, mean luminance at the game camera (same box as rounds 1-3):

| floor | L |
|---|---|
| Circle 4 floor 19 | 0.080 |
| Spring | 0.069 |
| Tower | 0.082 |
| Isles | 0.058 |
| Mire | 0.104 |

## Real vs stand-in

- **Stand-ins:**
  - **The tower:** a ring of the circle's wall stones broken to different heights, with a stone drum inside. The props worker's Signal Tower model replaces it.
  - **The signal fires:** the game's stock fire bowl.
  - **The wrathful pairs:** the existing wading-soul prop.
- **Not in these stills:**
  - Phlegyas's skiff, the bells, and the Guardians and mobs (the props worker's skiff, tower and bells are not on this branch).
- **The rooms:** still Circle 4's floor 19, every ordinary room given each theme in turn. The circle's own floors are not generated yet.
- **Gameplay is not wired:**
  - rising water
  - fouling the pools
  - lighting the fires
  - the hands
- **The walls:** each floor uses the circle's drowned masonry walls and the same marsh-oil lamps.

## Open

- **Isles too dark:** the isles' lower half is darker than Circle 4's (L 0.058 against 0.080), because it is mostly black water. If it should read lighter, the water there could take more of the lamps' sheen.
- **Faint steam:** the steam over the spring is faint at the game camera. It reads at the close-up.
- **Bank fire coals:** the unlit bank fires' coals glow quite bright for "unlit".
- **The tower stand-in:** a ring of blocks, fine at the game camera, plain close up.

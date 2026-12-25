# Circle 5 floor look: mock-up check (5-2 Brawling Flats, 5-4 Sullen Choir)

The Styx swamp, as floor themes: ground, walls, mud, black water, bubbles, clean pools,
reeds, rotting boardwalks and a jetty. Seen at the game camera (45 deg yaw, 38 deg down,
zoom 22) beside Circle 4 at the same camera, then close up (zoom 9). Ajvar stands in the
middle of each room for scale.

Game branch: `c5-floor` at f5bce7c1 (off release-dec22 7f492532). Not merged anywhere.

## Renderer (every take)

All takes in this pack come from round r15. They were rendered by
`tools/c5_floor_shots.tscn` in the real game renderer:

- **Forward+ on D3D12** (`--rendering-method forward_plus --rendering-driver d3d12`), with
  the Godot log reading "D3D12 12_0 - Forward+ - ... AMD Radeon RX 9070 XT".
- Graphics set to Cinematic, Lighting High (soft shadows) and native resolution, at 1920x1080.
- Run with `--no-warmup`.

The soft shadows are on next-build, so the takes ran on a throwaway worktree of
next-build 80dbfd11, with the c5-floor changes laid over it. That worktree is never
pushed. No take in this pack used OpenGL.

## The pictures

| File | What it shows |
|---|---|
| 01_c4_vs_c5-2_flats_game_camera.jpg | Circle 4 floor 19 as shipped (left), next to the same room as 5-2 Brawling Flats (right). |
| 02_c4_vs_c5-4_choir_game_camera.jpg | The same Circle 4 room next to the room as 5-4 Sullen Choir. |
| 03_c5-2_flats_game_camera.jpg | 5-2 at the game camera, full size. |
| 04_c5-2_flats_closeup.jpg | 5-2 close up: the crusted mud, wet hollows, the clean pool with its basin stones, a post and reeds. |
| 05_c5-4_choir_game_camera.jpg | 5-4 at the game camera. The boardwalk runs from the door to the middle and on to a jetty with a lantern. |
| 06_c5-4_choir_closeup.jpg | 5-4 close up: the boardwalk planks and posts, the jetty, reeds and bubbles on the black water. |
| 07_before_after_flats.jpg | The 5-2 room in the earlier test take t1 (no props) next to now. |
| 08_texture_sheet.jpg | The four new surfaces' albedo: styx_mud, styx_peat, styx_stones and wall_styx. |

## What is real game content (on c5-floor)

- **Ground surfaces:** `assets/ground/styx_mud`, `styx_peat` and `styx_stones`.
  - styx_mud is the one shown on both floors. Its higher ground is dried to pale crust
    plates with dark cracks, so the floor still reads outside the lamplight. Its low ground
    is dark wet muck, with olive scum between, tar welling up and bone flecks.
- **Walls:** `assets/walls/wall_styx` is drowned masonry.
  - Olive-grey stone with green-black wet runs and algae.
  - Below the old 1.2 m high-water mark, the wall is tarred and slimed, with a bone-white
    scum crust and dribbles along the mark.
- **Themes:** the room themes are spring, flats, tower, choir, isles and styx_mire, plus
  corridor_styx, start_styx and arena_styx. They are in `data/ground.json` (surfaces, walls,
  lamps and stains).
- **Lamps:** the Fifth Circle's lamps burn marsh oil, with their own kinds cage_styx,
  chain_styx and bowl_styx. Their light is paler than Circle 4's orange.
- **Liquids:** `scripts/world/liquids.gd` and `shaders/flood_water.gdshader`.
  - **styx:** black water with a bronze to green-teal oil sheen and rising bubbles.
  - **bog:** deep mud with lumps and glossy hollows.
  - **clean:** a pale stone bed in clear blue-green water under a light net, with a dark
    wet rim and its own soft light. It is the one bright, clear thing.
  - Boils make the bubbles come thick where the hands wait.
- **Props:** `assets/props/fifth`, built by `tools/prop_models/fifth_props.py` (Blender):
  - reed_clump and reed_bank;
  - post and stump;
  - boardwalk and boardwalk_broken;
  - jetty, whose lantern is lit by FifthLook;
  - clean_basin, the stones round a clean pool.
- **Dressing:** `scripts/world/fifth_dressing.gd` and `fifth_look.gd` place it all.
  - **Flats:** mud blobs, a rare clean pool, black water at the edges, reeds, posts and stumps.
  - **Choir:** water over the room, and a boardwalk from each door to the middle. A one-door
    room's walk goes on to a jetty at the far side. A broken length sits off the route,
    with reeds, posts and boils.
- **Ambient:** ENV_FIFTH in `scripts/main.gd`.

## What is stand-in or mock-up only

- **The rooms are a Circle 4 floor:** floor 19's layout, repainted. For the shot, every
  ordinary room was set to the flats or choir theme and dressed again (the room shown in
  flats is forced to have a clean pool). The Fifth Circle's own floors (5-1 to 5-6 layouts,
  their room mix) and its corridors are not generated yet.
- **No mobs, no HUD.**
- **Gameplay is not wired in this look pass:** mud slowing the hero and stacking Stain, and
  hands grabbing under the bubbles, are not in yet. The pictures show where they will be.
- **The hero is lifted onto the deck by hand** in the choir shots. See "Open" below.
- **Not rendered here:** the spring (5-1), tower (5-3), isles (5-5) and styx_mire (6)
  themes are in the data but not in this pack.
- **Not part of the C5 look:** the drifting orange embers are the game-wide dungeon effect.

## Open

- **Boardwalk height:** the deck top is 0.16 m, but the hero walks at floor height, so in
  play his feet would sit about 0.1 m inside the planks. This needs a walk height on
  boardwalk cells, or a lower deck. It will be fixed when the floors are wired.
- **Close-up only:** the crust cracks show faintly through the glossy wet mud near the
  lamps. This is not visible at the game camera.

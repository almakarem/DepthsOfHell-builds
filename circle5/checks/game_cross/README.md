# Circle 5 game: the Signal Tower and the Crossing of the Styx (c5cross)

Branch `c5g-cross` (game repo), head `f30a715b` (pushed; merges circle-five 3fd79d89). f30a715b adds Phlegyas follow-ups to 9a68bb57: his stand is 6 cm lower, so the pole iron of his row clip dips into the Styx; he loops only his row; his row and grumble are found by own_prefix (phlegyas_row, phlegyas_grumble); his own body without its clips holds its rest. Worker c5cross.

## What it adds
- **Signal Tower (end of 5-3).** On 5-3, taking the floor's key no longer opens the way on.
  - The tower room's signal fires (c5-floor's `fifth:signal_fire` props, or three fire bowls by the exit if the room has none) wait for a torch: Interact lights each one.
  - The last fire makes the tower's own fire flare. The boatman's skiff comes out of the haze at the far end of the black-water lane and glides in beside the jetty.
  - The jetty then becomes the way on ("Board the skiff", and the party gathers there). The stairs open too.
  - The props worker's moored skiff, when present, is hidden, together with its collider. The bigger ride skiff is fitted to the berth itself.
- **The Crossing** (`scripts/world/crossing.gd`): a ride of about 2 minutes on the boat while the black water scrolls past. Banks, posts, reeds, stumps, bubbles and the drowned wrathful line the way.
  - **Spared** (Phlegyas lived): he rows at the stern and grumbles 12 lines.
  - **Finished**: no boatman. The skiff only drifts until a hero holds Interact at the stern and poles it, which is slower. More souls come.
  - Souls of the wrathful (`crossing_climber`, the Sullen Drowned body) rise beside the hull. One blow while one hangs on the side knocks it under (no body, no blood). Left alone, it climbs aboard and fights on the deck.
  - Half way, **Filippo Argenti** (`crossing_argenti`, his own body from c5mobs, with a boss bar) grabs the side and holds the skiff still, heaving on it. Beaten down, he is torn under by the souls.
  - The far bank leads on to 5-4 (`Main.after_crossing`).
- **Co-op:** the host runs the ride and the guests are aboard and mirror it (`cx_*` messages). The fires, the call, Argenti's heave and the end of the ride reach every PC, and the party goes on to 5-4 together. While the fires are unlit, the has_key gather waits.
- **Dev console:** `crossing [spared|finished]` calls `Crossing.dev_start` (c5flow's command).
- **Audio:** music_crossing; Phlegyas' 12 lines, run through process_voices; Argenti's grab/off lines, efforts, hurts and scream; the souls' chant and tear; 9 boat SFX ids (lap loop, hull creak, pole push, climber haul and splash, signal fire, beach, swarm thrash, argenti grab).

## Tests
All runs were headless Godot 4.7.2, with APPDATA in E:/doh_work/c5/appdata/c5cross, at BelowNormal priority, under memcap and the memory guard.
- `fifth_circle_crossing` (solo, `tests/c5_cross_tests.gd`): **ALL TESTS PASSED, 52 ok** (`tests/t_cross.txt`). It covers:
  - the defs and scripts, the Tripo bodies, the scrolled Styx shader, and the hull ends measured off the skiff model;
  - the spared ride: Phlegyas, speed, the water scrolling past, the scenery, the rim clamp;
  - a climber knocked under with one blow (no body), one aboard that fights and leaves a body, a wave;
  - Argenti at half way: boss bar, the skiff held, unmoved, beaten, torn under, the ride goes on;
  - the far bank leads to 5-4, and the grid, minimap and camera come back;
  - the finished ride: drift, poling at the stern with the pole in hand, letting go, slower and more souls;
  - a ride freed mid-way gives the floor back;
  - the Signal Tower: the key gates the fires, the way stays shut, the spot is walkable, the last fire calls the skiff, it moors in the lane beside the jetty, and the jetty becomes the way on.
- `c5_cross_coop` (host + 1 guest, normal net slots): **all ok** (`tests/t_coop.txt`). It covers:
  - the host runs the ride and the guest is on the same deck;
  - the guest sees the climbing soul, and his blow knocks it under on both;
  - Argenti grabs the side and is torn under on both screens;
  - both reach the next floor;
  - **the party's real way:** both go down to 5-3. The key is held, so nothing gathers at the stairs. The fires are lit, the skiff comes in, the party gathers at the jetty, CoopFlow "go" starts the Crossing on both PCs with the guest aboard, and both step off on 5-4.
- c5flow's `fifth_circle_way` with my 5-3 step (`Crossing.skip`): **all ok**, from 5-3 by the Crossing to 5-4 with the Sullen Choir music (`tests/t_solo3.txt`). The 2 tower FAILs in that older run were the tower test before its fix; t_cross is the run after it.
- Whole-project parse: a headless --import (import5) was clean, and the runner's "every game script compiles" check passed at 9a68bb57.
- The full suite's C5 groups (`--only=fifth_circle,c5_`) at f30a715b gave **144 ok and 2 FAIL** (`tests/t_c5.txt`). Both FAILs are in c5flow's co-op Drowning Soul pull: net_probe read_report hit a JSON parse error. Neither is Crossing code. The Crossing groups, solo and co-op, are all ok, and the compile check passed.

## What I looked at myself
- **No visual takes yet.** AMSA is back at the PC, so there is no rendering (19:21Z). The takes are in c5_status.md under "Waiting for the render window", with the resume command: tower, spared, finished, and water stills at the game camera, at zoom 10/6 and close on the surface, all in Forward+ D3D12 through hiddesk.
- I read every flag from an independent Opus code review and checked each against the code. Fixed:
  - the hidden moored prop's collider;
  - a hero pushed out of the berth;
  - the lane side in tall rooms;
  - the no-fires fallback;
  - Argenti's heave on every PC;
  - guest copies of 5-3's mobs;
  - the minimap, zoom and camera given back;
  - a stuck start, and the console on a guest;
  - the poler who left, and the stern clamp;
  - the duplicate line, and blood on the water;
  - test holes: a freed-node read, the strict guest knock, the tower lane, and the co-op real path.
  - Skipped as nits: the pole-facing turn, which SwingPose overwrites, and dead tint code.
- Audio levels: Phlegyas -18.1 LUFS; Argenti -18.9 and his scream -15.2; souls -19.2; the water lap -27.8 (loop). They still need checking in game during the takes.

## Open faults / waiting
- The review takes (above) are held for the render window. Until they are done, the look of the Styx at the game camera (black, oily sheen, the wake), the skiff's fade-in up the lane, Argenti and the souls are tested but not yet seen by me in Forward+.
- c5props3's skiff rebuild (b4: filth, a bigger ram) is coming. The hull ends are now measured off the glb, so the berth, collider, wake and banks follow it. STAND/PROW/HALF_W are still the s1 numbers (points.stand and points.prow are unchanged in the note). points.ram is not used.
- NEEDs (c5_contracts.md):
  - c5phlegyas: "Row" and "Grumble" clips. Until then the boatman loops a two-hand idle, and Grumble plays only if present.
  - c5gua: the spared/finished flag, read via `Crossing.current_fate()`.
  - c5flow: the main.gd hooks, already merged as two [c5cross] lines.

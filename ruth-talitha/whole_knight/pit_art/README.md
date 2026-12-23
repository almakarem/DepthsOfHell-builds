# The Pit's own art (the Whole Knight's arena)

Game branch `wk-pit-art`, based on story-systems. The Warden fight and the Warden half are on hold, so this work doesn't touch them.

## Files here
- `pit_empty.mp4`: 30 s of the empty Pit at the game camera (zoom 12). The Twilight line turns at 9 degrees a second while the hero walks slowly round the arena.
- `pit_fight.mp4`: 38 s of the Whole Knight fight in the Pit, with a short move list, at the game camera. It covers bash, holy, sweep, the dawn combo, the eclipse notch, the split, the pair fighting and Judgement of the Pit.
- `pit_empty_sheet.jpg`, `pit_fight_sheet.jpg`: contact sheets. The fight sheet has one tile per move.
- `before_after.jpg`: the stand-in Pit and the Pit's own art from the same camera, with the line at the same angle. Below them is the south-east rim.

Note: these takes were made at commit 4d7e925a. One change has landed since (8e0db6f4). The Judgement island is now split by the line like the floor, because the halves' rules still apply on it. Before, it was always painted gold. It is now lit by a single gold light kept to its edge. The fight take shows the older look. Also since these takes, each rim island has a dim warm light over it (a6b6cea4). In these takes the islands are mostly out of frame or lost in the dark. A retake of the fight and two stills of the rim will be added once the PC is free for Godot runs.

## What the Pit has now
- **The floor and walls are split by the Twilight line, live.** The holy half is pale gold, sun-worn stone with a gilt inlay. The hellfire half is the same stone scorched, with ember cracks that glow in patches. Along the line runs a seam lit gold on one side and ember on the other. The split follows the gameplay's own light/dark test point for point (a test checks this).
- **Fire stands on the six stand-in brazier spots.** They burn holy fire on the light half and hellfire on the dark half, and they turn as the line sweeps past. Sun-disc sconces hang on the back walls. All of their lights are coloured by the Twilight, as before.
- **Light shafts** fall on the light half and turn with the line.
- **Chained islands round the rim.** Rock pillars rise out of the drop past the low walls, chained to them, over a lava pit glowing far below.
- **Judgement of the Pit.** The safe ground is one of the Pit's chained islands. It rises flush with the floor and is split by the line like the floor. One gold light, kept to its edge, marks it on either half. The floor darkens while its cracks glow as the warning, then it drops away around the island and comes back.
- **Gameplay is unchanged.** The walkable floor matches the stand-in square for square, and so do the wall colliders. None of the pieces has a body. Every piece stands outside the leash circle. At the game camera the pieces hide 3.3% of the fight area, against 4.4% for the stand-in's braziers.
- **Cost.** At the same view: 390 draw calls and 109k primitives, against 636 and 205k for the stand-in.

## Open questions for AMSA
1. The fires switch between holy and hellfire as the line passes them. The alternative is fixed sets: three holy fires and three hellfires.
2. The stands are lit at energy 1.3. The stand-in braziers were cold (0.35).
3. The Twilight's own washes and seam are off in the Pit, because the floor paints them. Is the line readable enough?
4. Judgement darkens the floor and then drops it. It doesn't open a real hole.
5. The game still has a Classic ground option, and with it the Pit stays the stand-in. When the classic look is removed (the `no-classic` branch), the Pit art always shows.

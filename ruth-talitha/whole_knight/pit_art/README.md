# The Pit's own art (the Whole Knight's arena)

Game branch `wk-pit-art`, based on story-systems. The Warden fight and the Warden half are on hold, so this work doesn't touch them.

## Files here
- `pit_empty.mp4`: 30 s of the empty Pit at the game camera (zoom 12). The Twilight line turns at 9 degrees a second while the hero walks slowly round the arena.
- `pit_fight.mp4`: 38 s of the Whole Knight fight in the Pit, with a short move list, at the game camera. It covers bash, holy, sweep, the dawn combo, the eclipse notch, the split, the pair fighting and Judgement of the Pit.
- `pit_empty_sheet.jpg`, `pit_fight_sheet.jpg`: contact sheets. The fight sheet has one tile per move.
- `before_after.jpg`: the stand-in Pit and the Pit's own art from the same camera, with the line at the same angle. Below them is the south-east rim.
- `v2_vs_now.jpg`: the takes posted before (13521aa) against now, from the same two views, after the review fixes.
- `rim_sw.jpg`: the south-west rim. The pit stays dark behind the tall back walls.
- `hud_before_f1.jpg`, `hud_after_f1.jpg`, `hud_before_boss.jpg`, `hud_after_boss.jpg`: the full shots that sheet is cut from.
- `hud_outline_before_after.png`: the heavier outline on the HUD's objective line and hint line, in two places outside the Pit (floor 1-2 and the floor 1-6 boss arena), each enlarged 2x. The before and after shots are separate runs, so the rooms behind the text differ.

The takes and stills are at commit 901373e1 (game camera, zoom 12). They replace the ones posted at 13521aa.

## Changed since the last post (review notes)
- The hellfire floor's cracks are sparse and patchy, and the floor is calm round the fighters. Before, it glowed evenly like lava wallpaper and the hero was lost in it.
- The hellfire-side walls and the low rim walls keep their stone shape instead of going black.
- The pit below has depth: haze, rivers that vary, darker further out, and dark behind the back walls. The chains catch the light, and the islands' lights are brighter.
- The fire stands no longer throw hard octagon shadows that could be mistaken for a telegraph.
- In Judgement the floor darkens at once and stays calm round the light columns' marks, so the safe discs read on the dark half.
- The red beam at about 29 s in the old fight take was the Warden's hook telegraph (the stand-in Warden kit). It is gameplay, not Pit art, and is left as it is.
- There is no Pit look switch any more (see below).

## What the Pit has now
- **The floor and walls are split by the Twilight line, live.** The holy half is pale gold, sun-worn stone with a gilt inlay. The hellfire half is the same stone scorched, less red than before, its ember cracks glowing only in large hot patches with dark stone between them. Round every hero and boss the cracks melt into an even glow, so a dark figure stands out against smooth ground instead of a web of cracks. Nothing lights the characters themselves. Along the line runs a seam lit gold on one side and ember on the other. The split follows the gameplay's own light/dark test point for point (a test checks this).
- **Fire stands on the six stand-in brazier spots.** They burn holy fire on the light half and hellfire on the dark half, and they turn as the line sweeps past. The stands cast no shadows of their own (their hard octagons read like telegraphs). Sun-disc sconces hang on the back walls. All of their lights are coloured by the Twilight, as before.
- **Light shafts** fall on the light half and turn with the line.
- **Chained islands round the rim.** Rock pillars rise out of the drop past the low walls, chained to them. Far below, rivers of lava run hot and sluggish under a slow red haze, dimming away from the arena and dark behind the tall back walls. The chains catch the light. The walls keep their shape where no light reaches them (a faint glow thrown back on the stone) and fade into the haze below the floor.
- **Judgement of the Pit.** The safe ground is one of the Pit's chained islands. It rises flush with the floor, split by the line like the floor round it, under one gold light. As the warning starts, the floor darkens at once and its cracks glow, and it stays calm round the light columns' marks, so those read on either half. Then it drops away around the island and comes back. If the fight is won during the warning, the floor settles back.
- **Gameplay is unchanged.** The walkable floor matches the stand-in square for square, and so do the wall colliders. None of the pieces has a body. Every piece stands outside the leash circle. At the game camera the pieces hide 3.3% of the fight area, against 4.4% for the stand-in's braziers.
- **Cost.** At the same view: 373 draw calls and 103k primitives, against 636 and 205k for the stand-in.
- **HUD.** The objective line and the hint line have a heavier black outline, so they read over the bright gold half. This applies everywhere in the game (see `hud_outline_before_after.png`). The Sickness and Burden labels have the same outline.

## Open questions for AMSA
1. The fires switch between holy and hellfire as the line passes them. The alternative is fixed sets: three holy fires and three hellfires.
2. The stands are lit at energy 1.3. The stand-in braziers were cold (0.35).
3. The Twilight's own washes and seam are off in the Pit, because the floor paints them. Is the line readable enough?
4. Judgement darkens the floor and then drops it. It doesn't open a real hole.

Decided: the Pit art always shows. There is no look switch and no stand-in kept for players; the stand-in is only built by tests and takes that compare with it.

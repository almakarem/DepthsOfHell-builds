# Lazarus chained: his own attack effects (branch vfx-lazchained)

Chain-teal: Lazarus's soul-blue turned 38 degrees toward green at the same brightness. He is Lazarus bound in Verrier's
iron, so his light is kin to Lazarus's grave-light, made green and sea-cold by the chains. Hottest aqua-white
(228,250,243), pale (154,235,211), core teal (62,195,162), deep (8,55,56) over a dark backing (5,18,18). At a hue of
about 165 degrees it is clearly apart from Lazarus blue (~203), Lilith's yellow-green (~105), Malakar crimson, Isaac gold,
Evelyn violet and the Judged's bronze.

- **Effects:** 7 Effekseer effects (`VFX_LazChained_*`: Charge, Impact, Hit, Grave, Furrow, Whirl, Wisp), all
  depth-tested 3D. They are recoloured from Lazarus's sources by `vfx/src/_lazchained_recolour.py`.
- **Chains:** real 3D iron links drawn by the game (`LazChainedFx.Bind`, `Throw`, `Bolt`). They race out, slam
  aqua-white, burn teal, cool to iron and burn away.
- **Shared code:** the links share Malakar's link shader through their own teal material
  (`MalakarMarks.link_material_in`).
- **Malakar unchanged:** his material is the same shader with its default crimson values, and a test asserts that his
  material is a different one and stays red.
- **No lights, no body tint:** none of these effects adds a light, and nothing glows or tints his body (tested).
- **Fallback:** with `LAZCHAINED_FX=0`, without the Effekseer runtime, or in the Classic look, his old effects are
  drawn (tested).
- **Data:** only `"fx"` keys were added to mobs.json on his 8 abilities; no gameplay value changed.
- **Props:** lazarus_axe and lazarus_shield are 0 % metallic, so neither needs a per-prop metallic key.
- **Warnings and marks:** his warnings are opted into FloorClip, so they stop at walls. His landing and grave marks are
  his own fading teal scorch (`LazChainedScorch`), not the stock lasting black mark.

## Effects (in game, judged from the game camera)

Scores come from a fresh independent reviewer on the final floor 1 zoom 8 sheets. They are information only, out of
27 (9 criteria x 3). The final judge is by eye. The reviewer's full notes are in `review_scores.json`.

| move | starts at | look | score |
|---|---|---|---|
| every wind-up | the axe edge (sweep, cross, brand, cyclone), his right (axe) hand (tripwire, strangle), both hands (sealbreak) | chain-teal gathers on the casting part, riding it frame by frame | - |
| sweep | the axe edge -> where it bites | round 3: a broad feathered teal trail down the whole axe head, drawn up to his head's height and held 0.4 s; arcs of chain-teal turning with the axe; at contact a teal impact burst at the bite, 6 short runs of real iron links torn off and flung out (tumbling, landing, burning away by 1.6 s), and his teal scorch; a bigger teal hit on the hero; no stock arc | 19 (14 before round 3) |
| cross | where the axe bites | teal impact at the bite and two teal cracks along his two lines | 23 |
| brand | axe edge -> the seal | a wisp leaves the axe edge and lands at the strike; a ring of iron links with 4 spokes slams down round the hero, then impact and scorch | 22 |
| tripwire | his axe hand | a chain thrown from his hand lands on the point of the line nearest him (round 1). The floor chain of links is laid out both ways from there and burns teal while the line lingers | 22 |
| strangle | his axe hand -> the circle | the thrown chain is held through the root; a cage of 5 chains closes over the hero, then a grave burst and scorch | 22 |
| under | his feet | a grave opens as he sinks and furrows are torn while he tunnels; he bursts out of a grave with 6 chains torn up, and his scorch is left | 23 |
| sealbreak | both hands / his body | a charge on both hands; each of his 14 shots is a flying chain; impact, 8 chain spokes and scorch | 21 |
| cyclone | the axe / his feet | his trail and arcs on the axe; round 3: pale grave dust blown outward and round with the spin (soft billboards, mixed, not added); the 3 floor chains wind visibly tighter as the spin goes on (drawn in from the rim, more turns, turning faster) | 18 (17 before round 3) |

Rounds: all three allowed were used. The first look (all effects) was seen at floor 1 zoom 8 and floor 7
zoom 12. Round 1 made two changes:
- The sweep's arcs are 1.8x stronger and last 0.75 s, because the sweep arc was faint at zoom 8.
- The tripwire's thrown chain now lands on the point of the line nearest him, and the floor chain is laid both ways
  from there. Before, the chain went behind him to the line's far start.

Both changes were seen in game at both zooms. The sweep's arc now reads as a teal crescent on the axe through
+0.65 to +1.05 s. The thrown chain runs from his hand down onto the line in front of him at +0.65 to +0.78 s.

Round 3 (the last, sweep and cyclone only, approved by the coordinator). At contact the sweep's "after" was weaker
than the old look's big hit burst, so:
- **Sweep trail:** it is drawn wider and bolder. It used to fade out above Malakar's height, and his sweep swings
  the axe at his own head's height, so most of it was lost. It may now be drawn 1.6x higher, each slice is held 0.4 s,
  and its teal is bolder (0.30,0.98,0.76). It is still feathered and tapered at both ends. Its additive core clips to white for about 0.15 s over floor 1's brightest pink tiles (final review); elsewhere it stays pale aqua.
- **Sweep contact:** at contact there is a teal impact burst where the axe bites. Six short runs of his real 3D links
  (`LazChainedFx.shards`) are torn off and flung out: they tumble, land on the floor and burn away. His own teal scorch
  is left, gone by 3.5 s. The hit on the hero is 1.4x bigger.
- **Cyclone dust:** pale grave dust (`LazChainedFx.Dust`) is blown out from his feet and round with the spin. The
  puffs fade in and out softly, are depth-tested and use their own random numbers.
- **Cyclone spiral:** the three floor chains wind tighter through the spin. They are drawn in from 0.98 to 0.62 of
  the radius at the rim and from 0.42 to 0.14 at the centre, wind from 2.4 to 5.2 rad and turn faster. The link rings
  are kept as they were.

Seen at floor 1 zoom 8 and floor 7 zoom 12:
- **Sweep:** the trail is a broad teal fan behind the axe at +0.65 s. The bite bursts in teal at +0.80 s. The flung
  links read as teal iron tumbling over the hero at +0.90 to +1.05 s and lie at his feet by +1.40 s, with the scorch
  under them.
- **Cyclone:** the spiral is visibly wide at +0.9 s and tight at +2.8 s, with soft dust drifting out round him.

## What is here

- `clips/lazarus_chained_<move>_floor1_zoom8.mp4` and `..._floor7_zoom12.mp4`: the old look on the left and the new
  look on the right, in game, with sound.
- `lazarus_chained_before_after_phone.mp4`: every move before and then after, at floor 1 zoom 8, with sound (16 MB).
- `review_scores.json`: the reviewer's scores, worst criterion and suggested fix for each effect.
- `showcase/`:
  - the camera is on him, with the hero hidden and the room cleared;
  - it opens on him alone, then shows every move and then his death (11 MB);
  - a contact sheet.

## Seen in game / accepted minors

- **How it was seen:** at zoom 8 (floor 1) and zoom 12 (floor 7), frame by frame round each move.
- **Reads on their own:** all 8 moves read at game speed as his own, and the chains read as real iron links.
- **Anchoring:** every effect rides its casting part (axe edge, axe hand, both hands, his feet) frame by frame.
- **Trails and arcs:** the trail and arcs are feathered and tapered with a pale-aqua head (the sweep core clips briefly to white on floor 1's brightest tiles), never a
  hard-edged pane.
- **Room flash on floor 7 (not from these effects):** the whole room brightens for about 0.3 s now and then.
  - This is the game's stock hit flash, not his effects, which add no lights.
  - His old-look floor 7 zoom 12 take shows the same flash: the mean frame brightness jumps from about 79 to about
    138 at sweep +2.43 s, strangle +1.53 s and sealbreak +0.10 s.
  - The round 1 new-look take shows the same size of jump (about 79 to 139).
- **Sealbreak's old look:** it had its own big white ring and orbs that brightened the room. The new look does not.
- **Sweep (after round 3, reviewer 19, ship):** the reviewer would tint the trail's body more teal. On the pink
  floor the additive teal reads pale at its brightest; it clips briefly to pure white there (final review: not a must-fix), and the move's identity is carried at
  contact. Accepted.
- **Cyclone (after round 3, reviewer 18):**
  - The reviewer asks for a highlight and underside on the floor chains, and calls them evenly lit. They are the same
    lit 3D iron links as all his other chains, at a steady burn.
  - The dark disc under him is the whirl's scoured ring.
  - Accepted, as round 3 was the last.
- **Smaller reviewer notes (accepted):**
  - The brand's wisp is small at zoom 8.
  - The cross's cracks appear full length rather than running out.
  - Sealbreak's flying chains carry on past the burst to their real targets, because they are his actual shots.
  - The sink in under starts with the stock dark cracks.
- **Body:** his body is never tinted or lit.

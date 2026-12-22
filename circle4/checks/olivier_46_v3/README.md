# Olivier on 4-6, round 3

Game branch `c4-olivier`, commits 6099309a, 1f2653ea and 04bcd1f7. Real floor 4-6, the game's own light, seed 52, zoom 8 (the game camera), hero hidden.
The fight is staged at `--spot=-5.5,-11`, the same spot as v2.

## 1. Treasure gold under the room light (gold_z8_before.jpg / gold_z8_after.jpg)

Same shot both times, the game camera at z8. "Before" is this build with the fix switched off.

- Cause: the gold materials (oldgold_dark, oldgold, coin_old, brass_dull) were half metal with nothing to reflect. Under the room's lamps they went near black.
- Fix (`FourthLook.gild`, applied to coin piles, coin drifts, treasure stacks, money chests and sack piles):
  - albedo lifted about 1.4-1.6x toward warm gold
  - metallic down to 0.10-0.15
  - a faint emission floor taken from the gold's own texture (0.12-0.24)
- The chests' and boxes' red wood was dark too. It is lifted to a readable oxblood with the same method, and stays not gold.
- Floor coins and props now read as the same gold family under 4-6's light.
- The iron weights (the dark domes beside the scales) are iron, not treasure, and are unchanged.

## 2. The cursed turn (cursed_turn_before.jpg / cursed_turn_after.jpg)

- Before (v2 take): pale to red in one frame (frames 6000 to 6010).
- After: the colours ease over 0.8 s, and a dark oxblood ink swirl rises round him from a wax seal at his feet.
  - The ease runs through the same shaded multiply as before, so nothing glows and there is no extra darkening.
  - In fight video v3 the turn starts at 101.8 s.
  - The strip shows -0.10 s to +1.43 s.
- The first v3 take also showed a pale blink mid-turn, caused by a hit flash that was still on him as he turned. That flash's ease-back put his old pale look back on. Fixed in 04bcd1f7, and a test now covers it.

## 3. Boss loot labels (labels_before.jpg / labels_after.jpg)

- Boss deaths only: every drop is set on a ring 1.6 to 2.5 m round where he fell, at staggered radii.
  - The key sits furthest out on the side toward the hero (2.5 m), so it is the nearest to him.
  - This covers his normal kill and the cursed kill.
- Normal loot keeps its own scatter.
- Soul crystals still fly to a hero close by (3 m pull). The key's own 4.5 m pull still works, so a hero standing next to him gets the key at once. That is the game's existing behaviour.
- Test: the drops on the ring, at least 0.8 m apart (1.5-1.8 m in runs), key nearest the hero; the cursed drops on the ring too.

## 4. The cursed rise, no teleport (olivier_46_v3_fight.mp4)

- The harness no longer regroups after the curse: Bankrupt, regroup, Slam, regroup, cursed rise, then straight into a cursed Foreclosure in place.
- A Slam was added before the rise so it happens outside Bankrupt's dark ink pool and can be judged.

## 5. Altar position and the treasure mound (altar_before.jpg / altar_after.jpg)

- The altar now rises at the nearest clear spot beside where he fell: off his body (no bone within 1.5 m), clear of his drops.
  - Before, it was held 4 m off and landed by the far column.
  - "Exactly where he fell" would put it on his wings.
- The big coin drift by his desk floor moved back to the wall line, out of the starburst arms.

## Videos

- olivier_46_v3_fight.mp4: 115 s, every kit move, `--no_loot`. Strips: fight_strips_1..3.jpg. Timeline: fight_timeline.txt.
- olivier_46_v3_drops.mp4: 25 s, a real kill with every drop (`--drops=all --hud`).
  - He dies at 7.2 s; the drops land on the ring at about 10 s.
  - The banner, the Curse line, then the altar beside the body at about 19 s.
  - Overview: drops_sheet.jpg.

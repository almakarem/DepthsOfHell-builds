# Olivier on 4-6, round 2

Game branch `c4-olivier`, commit b23876b4. Real floor 4-6, the game's own light, seed 52, zoom 8, hero hidden.
The fight is staged at `--spot=-5.5,-11`, on the open floor beside the new dressing, so the dressing is in shot.

## 1. HP and damage on 4-6 only

A floor override (`difficulty.json` `floor_curve.floor_overrides.olivier`):
- HP is 1.2x the Gilt Knight's on 4-5.
- Damage scales the way the other Circle 4 Guardians scale at home, with 4-6 as his home.
- Off 4-6 his numbers are as before (tests, the r2 fight).
- The cursed rematch and the Infinite lair spawn him on the 4-6 index, so they get the new numbers too.

| Difficulty | Gilt Knight 4-5 HP / dmg | Olivier 4-6 HP before | Olivier 4-6 HP after | Olivier dmg before | Olivier dmg after |
|---|---|---|---|---|---|
| Easy | 22,356 / 131 | 3,593 | 26,827 | 94 | 128 |
| Medium | 29,063 / 177 | 4,671 | 34,875 | 127 | 173 |
| Hard | 38,005 / 229 | 6,109 | 45,606 | 164 | 224 |
| Hardcore | 38,005 / 229 | 6,109 | 45,606 | 164 | 224 |
| Hell (co-op) | 93,647 / 465 | 15,012 | 112,376 | 294 | 456 |

## 2. Death text, one line at a time (olivier_46_v2_drops.mp4, drops_sheet.jpg)

Normal kill (he dies at 7.2 s in the drops video):

| Stage | Seconds after his death | Still |
|---|---|---|
| His recorded line, "The figures... don't... balance..." | 0 | death_text_1_line.jpg |
| FOURTH CIRCLE CLEARED (his subtitle closes when it appears) | 2.5 | death_text_2_banner.jpg |
| "The Curse deepens ..." | about 8 (after the banner fades) | death_text_3_curse.jpg |
| "A cursed altar rises where Olivier fell." | about 11 | death_text_4_altar.jpg |

After the altar line comes the prince's kneel card (turned off in this take with `--no_kneel`).

Cursed kill: his line first, then "The curse breaks..." at 2.5 s. A test checks the order on both paths.

## 3. Arena

- Before: arena_before_wide_z26.jpg. The dressing was only small clerk desks on the walls and the great desk at the far end.
- After: arena_dressed_wide_z26.jpg. Added 6 brass columns, 2 more great scales flanking the floor before his desk, and coin heaps, treasure, chests, sacks, ledgers and weights between them. The heaps, chests and weights have no collision.
- The middle (within 7.5 m of the centre line) stays open, and a test checks that.
- At the game camera: arena_dressed_z8.jpg.

## olivier_46_v2_fight.mp4 (116 s, every kit move, `--no_loot`)

Strips: fight_strips_1..3.jpg. Full timeline: fight_timeline.txt. Same order as v1:

| mp4 s | Move |
|---|---|
| 3.7 | Sweep |
| 7.2 | Slam |
| 10.9 | Hook |
| 14.2 | Coins |
| 17.6 | Ledger |
| 22.0 | Tithe |
| 25.4 | Twin Pans |
| 29.2 | Foreclosure |
| 34.1 | Phase 2 at 60% HP |
| 39.2 | Interest |
| 42.8 | Compounding Toll |
| 49.3 | Collateral |
| 58.0 | Garnishment |
| 67.3 | Gilded Wings |
| 71.0 | Weights |
| 76.5 | Phase 3 at 30% HP |
| 81.5 | Judgement |
| 88.8 | Audit |
| 91.3 | Bankrupt |
| 100.2 | Cursed form |
| 104.0 | Foreclosure, cursed |
| 109.9 | Death and drops |

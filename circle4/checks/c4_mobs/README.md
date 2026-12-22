# Circle 4 (Greed) mob variants

DoH branch `c4-mobs` ada517cb (contains circle-four 4d24dcba). No Tripo calls: every variant is a recolour of an
existing rigged Tripo mob body plus fitted Blender props, the C2/C3 floor-variant method. Each keeps its base's clips.

| C4 id | base body | look |
|---|---|---|
| gilded_skeleton | MB1 skel_warrior | bones in warm gold leaf, gilt helm/pauldron/axe, oxblood shield with gold rim; when the gilt cracks the body swaps to bare bone and the gear dulls |
| miser | MB2 (candle bearer) | mustard-dun robe, a red-leather coin sack brimming with gold |
| usurer | MB2 (confessor) | bottle-green robe, gold bands and a painted chain of office, a green ledger |
| waster | MB5 reaver | crimson velvet kilt, gold bracers and straps, a coin sack in his fist |
| debt_collector | O-M1 olivier_collector | ink-navy rags, a debt hook and the gold coin sack |
| coin_hound | MB8 swill_hound | gilded hide, a studded collar of coins |
| ledger_imp | MB10 imp | slate-blue skin, gilt horns and claws, a ledger |
| gold_mimic | X2 reliquary_mimic | oxblood money chest, bright gold trims (disguised as the game's plain chest until it springs) |
| beggar_soul | O-M2 olivier_beggar | not one of the eight: the O-M2 beggar body as is (BeggarSoul extends OlivierBeggar) |

## Sheets (in game: floor 4-1, its own light, game camera)
- `c4_lineup_z8.jpg`: all of them at zoom 8, idle and attack.
- `c4_before_after_z8.jpg`, `c4_before_after_attack_z8.jpg`: the current stand-ins (Mob look Classic) beside the variants.
- `c4_closeups_z4.jpg`: each variant at zoom 4, idle / attack / death. The mimic's death falls out of its crop.
- `c4_miser_grip_before_after.jpg`: the miser's sack grip, before (1.9 cm off his hand) and after (2 mm), Idle front, Idle game camera, Chop front (Blender, neutral light).
- `c4_blender_base_vs_variant.jpg`: Blender look renders, base body vs variant, neutral and C4-like light.

## Prop gate (fv_rigid_gate, every clip, every 2nd frame; `gates/`)
Worst crossings of the posed prop with the body:
- coin_hound collar 0
- miser sack 2 (2H Chop, one frame); after the grip fix (pos x 0.15 -> 0.125, `gates/rg_miser_sack_v2.txt`): still 2, clearance to the hand 1.9 cm -> 2 mm in every clip
- ledger_imp ledger 44 (grip)
- waster sack 116 (his own fingers: grip)
- usurer ledger 205 (thumb on CastRaise, as the shipped cultist's book)
- debt_collector hook 61 (grip; hips 20 faces at Grab f12)
- debt_collector sack 1724, against 1685 for the shipped Olivier collector's own sack. Same mesh and frame; the crossings are in clips the debt collector never plays.

## Tests (Godot 4.7.2, merged base)
- Import: clean.
- Run 1 (on 5007afae): mob_, floor_variants, guardian_tripo, own_clips_only, tripo_ghost, variety, warmup, fourth_circle: ALL TESTS PASSED, coop flakes included.
- Run 2 (on 4d24dcba): the same groups plus guardian, olivier and third_circle_mobs. 4 olivier checks failed in the long combined run: kit_fx Sweep, vaults stand apart, worth gold half, foreclose pikes. Those 4 groups re-run alone: ALL TESTS PASSED. Without this branch's mob_models.gd fix, the same groups give 67 script errors.

## Fix found on the way
Under Mob look Classic, `MobModels.entry` returned the entry with its "tripo" Dictionary, which was read as true. So:
- stand-ins played own-clips-only, with no attack clips;
- beggar_soul raised a bool() SCRIPT ERROR.

The classic entry now leaves the sub-entry out.

## Miser grip fix (ada517cb)
Tests after the fix, groups mob_ and fourth_circle: 1 fail, "hoarded, the Waster shelters 3.73 m behind his brother".
That is the Avarice Twins guardian, not a C4 mob, and it passed on the same base in run 2 (1.81 m). Re-run alone,
fourth_circle_guardians: ALL TESTS PASSED. Both known coop flakes passed.

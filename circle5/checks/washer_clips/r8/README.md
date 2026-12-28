# The Washer (Circle 5, G5-1): clips round 8 of gate B

- Worker c5washer4 (after c5washer3), 2026-12-28.
- Game branch `c5-rig-washer`, commit `b6e69fcf`.
- `washer_clips.glb` is round 8 (md5 `89a8e81f`). `washer_shroud.glb` is the round-8 swing (md5 `2d122d04`). `washer_clips.glb.import` is at fps 60 (unchanged since round 5).
- Round 8 replaces round 5 (b5), the previous fallback. Round 6 lost (beater crossings 954 vs 740). Round 7 (b7) fixed the roar and the wrap, but its death sheet sank through the floor, so it was not taken.

## What changed against round 5 (the reviewer's three faults)

| fault on b5 (game camera) | round 8 |
|---|---|
| Roar f48-96: her head drops, so her face is hidden | **Fixed.** Chin up, head -20/-23, lean 6. Her face shows at yaw 0 and 45 (`before_after/*/body/gB_roar_p01.jpg`). |
| Wrap f72-132: her fists meet low, so it reads as wringing | **Fixed.** Her fists close at chest height and the sheet winds round in front of her. The beater haft passes 7 cm from her chin at yaw 45. It does not cross her. |
| Death f85-156: the sheet stands upright off her hip | **Fixed.** The let-go sheet is laid flat on the floor at her left, with nothing under the floor (swing `floor_min` 0.000). See `lying/` f40-156. |
| Death f85-156: lying on her side, the skirt is a stiff barrel, and her shins show at yaw 135/225 | **Still open.** See below. |

Bug fixed along the way: in `shroud_swing.py`, the floor clamp only took effect where the body had also pushed a point. `push()` returned the same Vector, so the clamp's change was lost. Round 7's let-go sheet sank 0.9 m through the floor because of this. Only the death's sheet reaches the floor, so no other clip changed (`swing.json` matches round 7 in every other clip).

## Old round-5 faults: none came back

Beater faces through her, summed over all frames:
- round 5: 740;
- round 7: 650;
- **round 8: 650.**

Per clip:
- boil f26 (46 faces): **gone**.
- idle f109-110: 86 → 42, f110 only.
- slam f85 left hand (293) and f116-120 skirt (≤96): unchanged from b5. These are short blend frames with the paddle at her left hand and skirt.

All other gates match round 5:
- no cap passed in any clip;
- no hip_forward over 25;
- foot slide the same (death 1.5 / 4.3 cm as her knees give; walk 0.6 / 3.3);
- walk `ground.walk` 0.66.

The full table is in `numbers/sumnum.md`. Its "prop lowest" column measures the unswung shroud. The keyed sheet's floor numbers are in `numbers/swing.json`.

## Open fault: the skirt while she lies on her side

Crops at game pitch, yaw 135 and 225, f156: `skirt_open_fault/`.

From those two yaws you look into the skirt's open hem and see her shins. It is the same as round 5.

What was tried in round 8:
- From 40° of hip tip onward, each kilt board and its lower half is turned on its own hinge toward her legs and the floor, inside the leg clearance. The `KGRAV death` log shows it acting: 476 frames.
- Three strengths were tried (`skirt_trials/`). The mild one is kept; it looks like b5. The stronger ones push the boards into her thighs and shins, so skin shows through, and boards spike out.

Why it can't be fixed this way: the boards are straight 0.84 m planks hinged at the belt and mid-board, and the legs' clearance radius is 0.17 / 0.13. Laid along her legs, they still leave a tube about 0.2 m across round her shins. Seen from the feet end, that tube is open.

What a fix would take (for the coordinator):
- Add a third hinge per board (`kilt_*_lo_lo`) to the rig.
- Reweight the lower skirt onto it.
- Set `kilt_drive` to chain mode. `helpers_drive._kilt_chain` already drives 3-link strips; Lazarus uses it.
- Run gate A again on the skirt.
- Then rebuild the clips (one round).

## What is in this pack

- `pages/`: gate B pages of every clip (yaw 0/45/90 and z8).
- `closeups/`: the extreme frames picked by `pick.py`: shoulders, hands, lower body, body, and the death every 3rd frame.
- `lying/`: the death f40-156 at yaw 45/135/225/315. It covers the let-go and the sheet on the floor, then her tip and lying.
- `before_after/b5` vs `before_after/b8`: the reviewer's frames. Roar f56/88, wrap f96/120, death f90/156, boil f107; slam f85/116-120, boil f26, idle f109-110 low; roar shoulders; slam f85 / wrap f120 hands.
  - b5's side is from the round-7 hold and shows b7's shroud on b5's body. The shroud in b5's death frames is therefore not b5's own.
- `skirt_trials/`: the two rejected kilt strengths (f92-156).
- `skirt_open_fault/`: the open fault, cropped.
- `numbers/`: wagate, swing, slide, kfloor, stow and the gate table.

## What I looked at, at full size

- Every lying page, at all four yaws.
- The b5 / b7 / b8 pairs for roar, wrap and death.
- Lower close-ups of boil f26/f107 and idle f109-110.
- Hand close-ups of the wrap at f120.
- The death close-ups f0-57 (the let-go): round 7 pages; round 8 is the same there apart from the sheet, which the round-8 lying pages f40-64 show.

No Godot shots were taken this round.

# Gilt Knight: final showcase (knight_final)

Branch `tripo-rigs-knight` at fcd5f157 (clips k20). He's filmed in game on his own floor, 4-5 The Counting Rooms (floor index 22, seed 52). The take ran at 60 fps with audio and zoom 8, on the open spot (16.2 m clear). The hero is hidden from the first frame, shadow included, and loot is off (`--no_loot`). The lighting is the game's own, with no fill light. A `regroup` cut comes before every move, and `--clear=all` wipes floor marks between moves.

The capture's first 19 frames (0.32 s) are the start room loading, before the scenario places him, so the mp4 starts at frame 20. From its first frame, no hero and no hero shadow are in shot.

Files:
- `knight_showcase.mp4`: 36.3 s, h264 + aac, 29.7 MB, 1280x720 at 60 fps.
  Order: roar (opening), run, walk, idle, combo, bash, leaf, melt-down (block, then charge), hit (in his own melt-down fire), death.
- `knight_showcase_contact.jpg`: 4 frames from each clip, labelled with the time in the clip and the time in the mp4.
- `strip_<clip>.jpg`: 8 frames across each clip, for idle, walk, run, roar, combo, bash, leaf, block, charge, hit and death.
- `light_shade.jpg`: his gold in the lamp light, in shade, and in the coin room (same floor, seed 55) next to the floor coins.
- `colour_before_after.jpg`: his paint as shipped vs re-tuned.

## His gold in game
As shipped, the rooms' light turned his gold to dark bronze, the same problem the Calf had. His breastplate measured hue 11, sat 0.41, val 0.35, against hue 42 in the texture. He now uses the Calf's opt-in body tune (`"body": {"albedo": [1.5, 1.55, 1.03]}` in mob_models.json; no mask needed). The mace and shield get metallic 0.25/0.2 and albedo x1.45.

Lit breastplate, median of the brightest 30%:
- In the lamp light (mp4 1.77 s): hue 37, sat 0.55, val 0.70. Body p99 188, max 232, 0% of pixels at 250+. No blow-out.
- In shade (mp4 10.27 s): hue 37, sat 0.55, val 0.65. Body p99 185, max 208.
- In the coin room (seed 55): hue 37, sat 0.55, val 0.61.

The floor coins (seed 55 coin drifts) measure hue 27-29, sat 0.86, val 0.25-0.33. He reads brighter and yellower than the coins and stays gold. The coin drifts themselves read dark bronze in that room; that is the prop, not him.

The only white on him is the game's hit flash, a few frames at hit +0.33 s. The melt-down fire lights him orange while he stands in it (hit strip).

## Clip changes since round C (k18 -> k20)
- Combo finisher wind-up: the shoulder raise was 129° at f122 and is now 103°.
  The combo's peak is now 111-112° for 2 frames (f111-112, the down-swing wind-up), down from 9 frames over 110.
- Leaf: the board is held further out, so the shield no longer passes through the skirt (79 faces -> 0).
  Bash 62@4, combo 55@118 and roar 90@27 are unchanged. Pushing the attack board out further (k19, a_sh_dx 0.28) made the combo worse (80), so I didn't adopt it.
- Every other gate is unchanged from k18:
  - floor: 0 frames under it;
  - caps: 0, apart from leaf elbow_low.r for 1 frame;
  - face: 0;
  - pops: identical, hand step 0.148 in the combo and 0.157 in the leaf;
  - keys IoU: max 0.779.
- Godot: import and the 12 groups pass, ALL TESTS PASSED (811 ok), 0 script errors.

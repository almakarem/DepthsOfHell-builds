# Golden Calf: final v2 showcase (4-3, floor index 20)

Branch `tripo-rigs-calf` at 77e8925f. Recorded in game on his own floor (seed 52), 60 fps with audio, zoom 8,
hero hidden from the first frame, normal game lighting, loot off (`--no_loot`), a `regroup` cut before every move
(`--clear=all --face=long --hit_push=0.25`). The mp4 starts 0.3 s in, after the floor-arrival frames.

Order: idle, idol_charge (paw + charge), calf_gore, gilded_stomp, worship (roar, then the bow-and-rise loop as his
gilded worshippers kneel), hp=0.4 (phase roar with his new hot-gold flush), idol_rampage, hit_a (Hit_A flinch),
hit (heavy blow -> stun, in the open), death.

## His colour (the fix)
`data/mob_models.json` gilded_calf.tripo `"body"` (new, opt-in, `MobModels._tune_body`, his material only):
albedo x [1.5, 1.55, 1.03], and a mask from his own texture (`golden_calf_body_mask.png`: white where the paint is not
bright gold, his armour bands, rivets, verdigris, horns) multiplied by [0.45, 0.4, 0.36] through the material's
detail layer, so the dark of him stays dark. No emission, no rim; metallic was already 0 (roughness 0.6), so not the cause.
The rooms' warm red light was turning his gold texture (hue 37 in the file) into bronze.

`colour_before_after.jpg`, the same game camera, 8.6 s into each take, lit flank:
- before (1bdf6bd5): hue 15, sat 0.46, val 0.40
- after: hue 36, sat 0.59, val 0.71 (the floor coins in that frame: hue 35, val 0.57)

`light_shade.jpg`: in shade, body max 242, p99 212. Under a floor lamp: max 255 on 0.49% of body pixels, p99 239.
No white blow-out. (The white body in strip_stun is the game's heavy-hit flash.)

## Worship
A real bow: the front sinks over bent forelegs and the head goes down to the floor (0.3-1.5 s), the bow held with
deep breathing, then he rises proud over the kneeling worshippers, head up and looking over them, and settles
(one 6 s cycle = the 6 s hold). Gate: slide <= 0.09 cm, pop 1.6 deg/frame, loop seam 0.04 deg, chain into face 0.
`gate_worship_side.jpg` shows the gate's side frames.

## Phase roar tint
`MiniBoss.enrage_blush()` (scripts/enemies/miniboss.gd) returns the stock ENRAGE_BLUSH, unchanged for every other
Guardian. `GildedCalf.enrage_blush()` overrides it with (1.0, 0.62, 0.5), a hot-gold flush instead of near-black maroon.

## Files
- `calf_showcase.mp4`: the whole take, 51 s, h264 + aac, 37 MB
- `calf_showcase_contact.jpg`: key frames of every move
- `strip_<clip>.jpg`: 8 in-game frames of each clip (idle is now a clean held idle)

## The olive patch and the stray blob
- The olive patch under his belly is the stomp's landing: `FourthGuardian.land()` throws gold dust
  (0.45, 0.38, 0.24, a=0.6) and leaves a dark stain (`Effects.scorch`, a permanent Remains mark).
  On the blue-grey flagstones the translucent gold dust reads olive. It shows only from the slam
  (22.8 s here) and the dust clears within about a second. It is shared by all of the Fourth Circle's
  Guardians, so I left it as it is.
- The "stray shadow blob" from 19 s in v1 was that stain: scorch marks stay until the floor ends (by design),
  and the stomp lands him nearer the hero than the regroup spot. In the showcase, a `--clear=all` regroup now
  wipes the floor's marks, so no slam stain is carried into the next shot. The game is unchanged.
- The dark red splat that stays to his left is the floor's own blood dressing.

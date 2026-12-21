# Golden Calf: final showcase (4-3, floor index 20)

Branch `tripo-rigs-calf`. Recorded in game on his own floor (seed 52), 60 fps with audio, zoom 8,
hero hidden, normal game lighting (no fill, no `--light`), loot off with the new showcase-only
`--no_loot` flag. A `regroup` cut before each move puts him back on the 10 m open spot, so no wall or
prop stands between him and the camera.

Order: idol_charge (paw + charge), calf_gore, gilded_stomp, worship (roar + worship, summons kneel),
hp=0.4 (phase roar), idol_rampage, hit_a (plain Hit_A flinch), hit (heavy blow -> stun), death.

- `calf_showcase.mp4`: the whole take, 47 s, h264 + aac, 35 MB.
- `calf_showcase_contact.jpg`: key frames of every move; death frames from the actual fall.
- `strip_<clip>.jpg`: 8 evenly spaced in-game frames of each clip.
- `light_shade.jpg`: gold check. Body in shade: max 199, p99 151. Body under a floor lamp: max 255 on
  0.07% of body pixels, p99 234. The gold keeps its shading in light and does not blow out to white.
  (The white body in strip_stun is the game's heavy-hit flash, not the material.)

Clip smoothing this round: gore pop 19.1 -> 11.7 deg/frame, roar 16.9 -> 9.4 deg/frame.

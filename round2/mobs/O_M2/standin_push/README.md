# O-M2: classic (stand-in) weight pushers, before/after the facing fix

`standin_push_before_after.jpg`: left column BEFORE (DoH tripo-mobs-om2 fedfd407: the node turns to the weight with
`look_at` on top of Enemy._face's model turn toward the hero), right column AFTER (b8cc632e = cherry-pick of 32c2ff52:
`_face_weight()` before `_send()`).

Shot: main.gd `guardian_look --weight --set=mob_look:classic --mobs=olivier_waster,olivier_waster,olivier_miser`,
zoom 8 game camera, `--write-movie` at 30 fps, same command for both takes (`--light=2` key light, so the scene is bright).
Rows: the whole view at the shove, the left Waster at f36/f40/f44 (shove at f40, t = 1.33 s), the Miser at f40/f50/f58.

Verdict: the off-angle was visible before and is gone after.
- Left Waster: before, he turns his BACK to the camera at the shove (facing up-left, away from his weight); after, he
  faces down-right, square to his weight.
- Miser: before, he swings side-on/away (to the right) at his shove; after, he faces down-left to his weight.
- The right Waster looks alike in both takes: his line to the weight is near the camera direction, so the doubled turn
  hardly shows for him.

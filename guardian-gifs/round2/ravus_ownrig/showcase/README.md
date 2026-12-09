# Ravus showcase (rig b12, clips k7, effects after the Fable fix; re-recorded 2026-12-09)

`ravus_showcase.mp4`: floor 7, zoom 8, `--hide_hero=1 --clear=all`, opening on him alone with his sabre in hand (no HUD,
no hero, no other mob), every move in order (cuts, phase, wanted, nooses, mist, wail, gallows, count) with his own
effects, voice and foley, then his death. `ravus_showcase_contact.jpg`: the opening frame and two frames of each move
and the death.

Fixes in this take (see round2/vfx/ravus/README.md, "Fable fix"):
- He is the same see-through ghost from the first frame to his death (his alpha is now set when he spawns, not only
  after his first phase).
- Opening: the cut starts 0.1 s into his first move; the sabre is in his hand in every frame from the first (checked
  frame by frame, 3.50-4.05 s of the take). (Fable saw about 0.1 s without it in the earlier take.)
- No skeleton: `--clear=all` (scripts/main.gd) frees every other mob on the floor at each cut, not only his summons.
- His guilty mark is not drawn while the hero is hidden, so no ring sits on the empty floor (the old white ring was
  his mark, not the game's hero marker as this README said before).
- Stars, the sabre-point charge, the trail, the poster and the olive cast as in the vfx README; lighter sabre steel.
- The reddish-orange patch on the floor is the level's dirt patch under the room's lamps; the orange light by the wall
  in the phase is a wall lantern.

Second pass (Fable re-check, 2026-12-09): re-recorded with his depth pre-pass (one see-through figure, no face mask
through the hat brim; `ravus_face_prepass_before_after.png`, opening frame face p90 94 -> 25), the stronger wanted
soul, and ash death sparks (gold px at his death 179 -> 0). The standing skeleton by the lantern is level dressing
(a "bones" prop of the level, not a mob or NPC), left.

Third pass (Fable look on the pre-pass, 2026-12-09): the x-ray flash at his death is gone (his hit flash now shows in
his own pre-pass material instead of the stock overlay drawn on every layer; `ravus_death_flash_before_after.jpg`).
Re-recorded, same setup.

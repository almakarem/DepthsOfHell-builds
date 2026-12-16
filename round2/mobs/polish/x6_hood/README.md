# X6 Flagellant: hood under Mob look Classic (tripo-mobs polish, commit 05853813)

**What was wrong.** The Classic flagellant (`assets/models/third_circle/flagellant.glb`, `build_third.py` flagellant()) wore a cowl with `point=0.32`. The point was meant to fall down his back. Instead it stood up over his crown as a peak, both from the side and from the game camera, with a V flap on the back. AMSA's rule is never a pointed hood in any form. The hood was also the light "sack" tan, not the dark sackcloth of the New look.

**Fix.** `TD.cowl(..., "sack_dk", lining="shadow", point=0, cape_col="sack_dk")` gives a round dark sackcloth hood and capelet with no point. The rebuild of the unchanged script was byte-identical to the shipped glb. Only flagellant.glb changed: no palette change and no other model.

**Mob look New** (the Tripo body, from the X6 work) was already right: its hood is darkened and blunted. It is unchanged and checked in game; see ingame_z8_new_before_after.jpg. The two frames differ only by candle flicker.

**Images.**
- classic_hood_before_after_blender.jpg: game, side, back and three-quarter back views.
- ingame_z8_classic_before_after.jpg: Mob look Classic, z8, game light. Main has a new `--moblook=classic|new` flag for this.
- ingame_z8_new_before_after.jpg: Mob look New.

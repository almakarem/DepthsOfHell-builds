# Iron Gate: the Warden of the Pit's boss gem (warden-fx)

> **IN PROGRESS (paused for a PC restart, 2026-12-25 15:05).** The take here is ig2: D3D12 before the
> particle colour fix (the pale olive haze over the floor inside the gate is that, fixed since in de60a313).
> ig3 (after the fix) replaces it; the GIF_AND_STILLS section is filled then.

Branch `warden-fx` of DepthsOfHell.

**What it does:** cast from its socket, iron bars burst up out of the floor round the hero's feet. For
6 s (+0.25 s a level) nothing can knock him down. A blow that would have thrown him flat rings off
the bars instead ("UNMOVED"), and he keeps fighting. Then the bars sink back into the floor.

**Drops:** only the Warden of the Pit drops it (boss id `warden_pit`), a half chance on every win.
That is one value in data/gems.json, so it is easy to change. It never comes from a random drop, a
shop or a chest.

**Its look:** old iron lit by the room. Nothing on the hero glows. The bars stand on the floor round
him, not on his body. Its icon is assets/ui/icons/iron_gate.svg (an iron gate).

**The knockdown it stops** (new, `Player.knock_down`): thrown flat on his back (Death_A), up again
(Sit_Floor_StandUp) where his body fell, 1.1 s all told. Then 0.6 s of i-frames, so the Warden's
Quake and mace can't chain him down. A test lands both on every frame of that guard.

## Known, not WardenFx's
- **Smoulder after a slam, on Forward+ (shared `Effects.scorch` -> `GroundMarks.smoulder`).** `shaders/ground_mark.gdshader` kind 2
  sets its embers' `EMISSION` as a raw linear value (x2.5), and Forward+'s exposure multiplies it again. On D3D12 every slam's
  scorch glows as an orange-yellow disc for about 4 s; on OpenGL it is dark char with ember flecks. Every hot `Effects.scorch` in
  the game gets this, not only the Warden. It is fixed in the shared change (next-build fx_gain, fx-colour 8526da67's ground_mark). WardenFx's two scorch calls are left as they are.
- **Lasting scorch marks after a slam, on Forward+ (shared `Remains.scorch`).** They are an unshaded vertex-coloured
  material (`vertex_color_is_srgb` off, no fx_gain), so on D3D12 the dark burn shows as a pale olive-brown blob that
  stays for the whole take. On OpenGL it is dark. Its shared fix is the dx12-colours branch
  (`vertex_color_is_srgb` on Remains' marks); WardenFx gives Remains no colour of its own, so the two can't double up.
- The Pit floor's cream discs and PitLook's "drop" lava on Forward+ are wk_pit_fwdplus's. Shared Effects (light_flash and the
  particle shaders themselves) are left alone; WardenFx only scales the colours it hands them.

## Files
GIF_AND_STILLS

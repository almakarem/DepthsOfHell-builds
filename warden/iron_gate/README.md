# Iron Gate: the Warden of the Pit's boss gem (warden-fx)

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
Take **ig3** (warden-fx b8928e28, 2026-12-25), filmed on **DirectX 12 Forward+** (what AMSA plays, Cinematic
graphics), 1280x720 at 60 fps, the game camera at zoom 8. Then an OpenGL run of the same scenario for fallback stills.
ig3 replaces ig2, which was filmed before the particle colour fix and showed a pale olive haze inside the gate.

The scenario: the stand-in Warden's Quake throws the hero flat (no gem yet). He casts Iron Gate, and three blows
that would throw him ring off the bars ("UNMOVED"). The gate sinks, and the next Quake throws him flat again.

| File | What |
|---|---|
| `iron_gate.mp4` | the whole take, 14 s |
| `iron_gate.gif` | the same, 640 px (22 MiB) |
| `iron_gate_sheet.jpg`, `iron_gate_marks.json` | a tile per mark, and the frame of each |
| `stills/iron_gate/` | full-size D3D12 frames 0.5 s after each of the 8 marks: knocked down, Iron Gate up, blows 1 to 3 ringing off the bars, the gate sinking, knocked down again, done |
| `opengl_fallback/iron_gate/` | the same marks on OpenGL (7 stills) |

**What to look at:** the bars are real iron standing on the floor round his feet, lit only by the room. Nothing on
him glows. The red ring on the floor is the Warden's Quake warning (his colour, no white). The yellow ember patch
where the mace lands is the shared slam smoulder (see below); on OpenGL it is dark char with ember flecks.

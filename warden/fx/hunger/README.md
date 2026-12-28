# Hollow Hunger: before and after (warden-fx f7133b6a)

These are single stills from the `burden` move, taken while the drain shows. Each is shot in DirectX 12 Forward+
(Cinematic) and in OpenGL, once at the game camera (zoom 8, `*_game.jpg`) and once from a closer camera
(`*_close_cam.jpg`). `hunger_sheet_game.jpg` puts all of them side by side, cropped at full size: before, then
the first rework, then the current version.

- **before:** a smooth pink-to-blue-white rope from the mace's head to the hero's chest. The colours were authored
  (the mage's mana blue cooling to ember); it was not a rendering shift. It was re-laid every 0.35 s while the
  drain ran, so it looked as if it was always on.
- **after1 (first rework, too faint):** 8 small ember motes in each pulse. At the game camera they were specks,
  and in OpenGL they nearly vanished on the bright floor.
- **after (current):** in pulses, about once every 1.4 s per hero while Hollow Hunger drains (the drain itself
  is constant within Burden's reach). 12 ember motes leave the hero's chest, each with two fading tail cards,
  and are pulled faster and faster into Duskbinder's head. They are the Warden's colours, ember with dark iron
  rims (the rims give contrast on OpenGL's bright floor). There is no light on the hero and no white outline.
- The room differs between runs (it is generated), so the floor's light varies from shot to shot. The small hard
  yellow squares in some DirectX 12 frames are the room's ember particles, not this effect.

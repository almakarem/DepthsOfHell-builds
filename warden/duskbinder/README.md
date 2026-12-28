# Duskbinder: the Warden's chain-mace in the hero's hands (warden-fx)

Branch `warden-fx` of DepthsOfHell.

> **This is dusk3** (2026-12-26 ~03:05Z, filmed on a take-only tree: an older next-build with dx12-swing 0cde79b6
> merged, but not next-build c6e0c0fc, + warden-fx f90235ee, with the head's own finish). **Two hand-off faults were found in it and are being fixed** (see "Found in dusk3"): the
> whole weapon blinks out for one frame as it is drawn, and his other hand snaps to his belly in one frame as it is
> put away. A short re-shoot of the hand-offs follows the fix.

**The model is a STAND-IN.** It is the Hall keeper's mace cut in two: its handle lengthened for two
fists, its head hung off a chain of 12 real Pit links. It uses the bone names warden_body's
`duskbinder.glb` will have (`duskbinder_grip`, `spring_flail_s_N`, `duskbinder_head`), so swapping in
their model is one path in data/item_models/weapons.json.

**Stats:** base two-handed sword, fighter. Physical 28 (a greatsword 18), speed 0.55, 2x4 in the bag.
Its light combo does about 1.13x a greatsword's damage a second, inside the other boss weapons' band
(1.07x to 1.27x over their bases). Only the Warden of the Pit drops it.

**Moveset "Chain-mace"** (slow, heavy, every blow breaks a raised guard):
- Dusk Sweep, then Iron Fall, then Binding Round (the third throws foes to the floor for 1.1 s).
- Pit Slam (charged): a ground slam that throws foes down.
- Chain Lash (dash attack).
- Guardians and bosses are never thrown; they take half again the Break instead.

**Carry (AMSA's rule: held UP, the ball never trailing or on the floor):**
- Both hands on the haft: the right fist up at his ribs, the left one and a half fists below it.
- The haft rises up and out to his right, so the head hangs on its chain beside his right hip, clear
  of his leg and above his knee.
- On his back: the haft up behind his right shoulder, the head hanging down his back.
- Drawn and put away over the right shoulder, the chain hanging the whole way.
- On the floor: lying flat, its chain laid out in a curve.

## Fixes since dusk3 (warden-fx, headless-tested; new pictures wait for a filming slot)
- **The draw's one-frame blink (draw_p01):** the chain is hung straight down from the haft's head every frame of
  the draw. Just after the grab the haft points nearly straight up, so turning it "the shortest way to down" was
  unstable, and the first links flipped sides frame to frame (drawn off behind his arm). Each hang now keeps the
  chain's twist from the last one. Needs the hand-off re-shoot (hof6) to confirm in pictures.
- **The haft turning over 50 degrees in a frame at the grab:** the draw now eases the weapon into his hand over
  0.22 s, like the Twilight Oath's. Visual only: an attack still ends the draw at once.
- **His fist and the head jumping 0.69 m at the end of that ease** (found by the headless check, never filmed):
  while the weapon glided in, his hands read its place in the world as its place in the hand. They now read it
  where the hand will hold it.
- **His other hand snapping from the haft to his belly (sheathe_p00):** it now goes on and off the haft over 0.3 s.
- **The light blows' wide pale fan:** the trail now runs from the chain's middle to the head, not the haft.
- New checks guard each of these: the head never pops, the fist never jumps, the other hand never snaps, the haft
  never turns over 30 degrees a 60th of a second.

## Found in dusk3 (kept for the record; fixes above)
- **The light blows' wide pale fan**: Duskbinder's own trail, see below.
- **The draw: the whole Duskbinder is missing for one frame.** The frame after it goes into his hand (movie frame
  1492, `closeups/handoff/draw_p01.png`) has no haft, chain or head anywhere; the frames either side
  (`draw_p00`, `draw_p02`) have it where it should be. A blink, not a jump.
- **The put-away: his other hand snaps from the haft behind his shoulder to his belly in one frame** (movie frame
  1426, `closeups/handoff/sheathe_p00.png`; not there in `sheathe_m01`). The weapon itself goes onto his back
  cleanly: grip, chain and head stay joined in every frame.

## Files
Take **dusk3** (see above), filmed on **DirectX 12 Forward+** (what AMSA plays, Cinematic graphics), 1280x720 at
60 fps, the game camera at zoom 8, the room cleared round him, **no gems socketed**. Then an OpenGL run of the same
scenario for fallback stills.

| File | What |
|---|---|
| `duskbinder.mp4` | the whole take, 30 s: idle, walk, run, the three light blows, Pit Slam (charged), Chain Lash (the rush), put away, walking with it on his back, drawn again, the hand-offs close up (zoom 3, 60 fps), then it on the floor |
| `duskbinder.gif` | the same, 560 px at 15 fps |
| `duskbinder_sheet.jpg`, `duskbinder_marks.json` | a tile per move, and the frame of each mark |
| `stills/duskbinder/` | full-size frames 0.5 s after each of the 41 marks |
| `closeups/` | frozen full-size close-ups, each from the front, the front-right and the game camera: idle, run, light 1 and 3 blows, Pit Slam blow, the rush's blow, the put-away reach, stowed, the draw reach, drawn out, on the floor |
| `closeups/*_zoom8.png`, `*_zoom8_head.png` | the carry at the game's zoom 8, centred on him, and a 1:1 220 px crop round the head |
| `closeups/*_head.png`, `*_head_back.png` | the head close up, and from behind when it is on his back |
| `closeups/handoff/` | 1:1 crops (400x440) of the 4 frames before and 6 after each hand-off at 60 fps: `sheathe_m04..m01`, `sheathe_p00..p05`, `draw_m04..m01`, `draw_p00..p05` (p00 = the first frame in its new holder) |
| `opengl_fallback/duskbinder/` | 4 OpenGL stills: idle, Pit Slam charge, Pit Slam, on the floor |

**What to look at (AMSA's carry rule):** the head is always held up on its chain. It hangs beside his right hip
in the idle and the run, and at knee height at most while he reaches over his shoulder to put it away or draw it.
On his back it hangs down behind him. It never trails and never touches the floor until it is dropped (the last
mark).

**The head's finish (since dusk2):** its own surface, shinier iron (metallic 0.85, roughness 0.35, its colour x1.4)
with rust-red spike tips, and 7% bigger; nothing on it gives off light. It reads at zoom 8 on OpenGL. On D3D12
Cinematic the whole frame's middles are washed violet by the room's Moon (being turned down per room by the
Cinematic work), which is what still hides the dark head against his dark leg.

## Known, not Duskbinder's
- **The orange pool with flames at the rush** (movie frame 967) is the starter boots' **Fire Dash** (its gem drops a
  2 m fire pool where he dashes), as designed: the take swaps only his weapon, so the starter boots stay on.
  `--gems=none` strips only Duskbinder's own sockets. Not the Fireball gem, as dusk2's notes guessed.
- **The wide pale fan on the light blows** (e.g. movie frames 785, 800) **is Duskbinder's own trail**: the stock
  WeaponTrail spanning its whole chain (from the first link to the head), so a light blow's outer share of it was a
  wide fan. Being fixed with the hand-offs: the trail now starts at the sixth link, a ribbon near the head.
- **Small pale cream patches on the floor where the skeleton was struck**: the shared hit marks, not the weapon's
  (with the effects work). 1:1 crops with their movie frame numbers in `shared_finds/`.
- **The gold beam over it on the floor** is the shared drop beam.
- **Small orange squares drifting in the air** are the Cinematic embers (untextured quads; passed to their owner).

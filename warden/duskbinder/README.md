# Duskbinder: the Warden's chain-mace in the hero's hands (warden-fx)

Branch `warden-fx` of DepthsOfHell.

> **A re-shoot (dusk3) is ready and waits for filming to be allowed again** (stopped 2026-12-25 ~19:45Z while
> AMSA plays). It is filmed on a take-only tree with next-build's shared fixes (dx12-swing's swing arc, trail
> and painted floor marks), with no gems socketed, and with extra carry shots: the game angle at zoom 8 centred
> on him and the head, a 1:1 crop of the head, the head close up, and from behind when it is on his back. Until
> then this is dusk2: the pale fans, the white splats and the orange pool below are shared looks, not the weapon.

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

## Files
Take **dusk2** (warden-fx 7ed378b4), filmed on **DirectX 12 Forward+** (what AMSA plays, Cinematic graphics),
1280x720 at 60 fps, the game camera at zoom 8, the room cleared round him. Then an OpenGL run of the same
scenario for fallback stills.

| File | What |
|---|---|
| `duskbinder.mp4` | the whole take, 29 s: idle, walk, run, the three light blows, Pit Slam (charged), Chain Lash (the rush), put away, walking with it on his back, drawn again, then it on the floor |
| `duskbinder.gif` | the same, 560 px at 15 fps (under 30 MiB) |
| `duskbinder_sheet.jpg`, `duskbinder_marks.json` | a tile per move, and the frame of each mark |
| `stills/duskbinder/` | full-size frames 0.5 s after each of the 42 marks |
| `closeups/` | frozen full-size close-ups of 12 poses, each from the front, the front-right and the game camera: idle, run, light 1 and 3 blows, Pit Slam blow, the rush's blow, the put-away reach, stowed, walking stowed, the draw reach, drawn out, on the floor |
| `opengl_fallback/duskbinder/` | 4 OpenGL stills (that run is real time and takes only some marks): idle, Pit Slam charge, Pit Slam, on the floor |

**What to look at (AMSA's carry rule):** the head is always held up on its chain. It hangs beside his right hip
in the idle and the run, and at knee height at most while he reaches over his shoulder to put it away or draw it.
On his back it hangs down behind him. It never trails and never touches the floor until it is dropped (the last
mark). Checked in every close-up above.

## Known, not Duskbinder's
- **Pale cream fans on every swing on D3D12.** These are the shared player swing looks, the same for every weapon:
  the reach arc (`Effects.slash_arc`, additive, albedo x1.6) and the blade trail (`WeaponTrail`). Forward+'s
  exposure lifts them; on OpenGL the arc is a faint fan. Fixed in the shared dx12-swing 0cde79b6, not this weapon.
- **Pale grey-white splats on the floor at the foe's feet after a heavy blow.** These are the gems' element
  marks (`ElementHit.mark` -> `GroundMarks.painted`, shaders/painted_mark.gdshader): a burn, frost or shock picture
  laid on the floor for 3.5 to 6 s. On D3D12 the picture was read as linear light, so a dark scorch drew pale. On
  OpenGL they are dark smudges. Fixed in the shared dx12-swing 0cde79b6. They seem to follow the hero only because
  the camera does; they stay where the blow landed.
- **The orange pool with flames at the rush.** The same painted mark's cooling glow, from the **Fireball gem** the
  take socketed (all three sockets: fireball, ice spear, electric shock). Not the weapon's own look; also fixed in
  dx12-swing 0cde79b6. dusk3 sockets no gems.
- **The gold beam over it on the floor** is the shared drop beam. The **embers left glowing where Pit Slam
  landed** are the shared `Effects.scorch` smoulder, fixed in next-build / fx-colour.


# Gideon, Hand of Heaven: stage 2c (left fist and mail sleeve)

Branch `tripo-rigs-hoh` (on top of c44dc9a2). There is no clip rebake, no wrist change and no rest change. Nodes, skins, inverse bind matrices, animations and primitive 0 are byte-identical to 2b (verify3).

## 1. Left fist: `fist/`, `godot_closeups/cmp_gripclip.png`, `cmp_grip.png`
- **Method.** `fist_curl.py` curls the raw left finger mesh (rigid on `hand.l`) round a bar at the finger roots. It is one smooth bend for all four fingers, so nothing tears.
  - The bar runs on a diagonal (16° tilt) to follow the cupped ring and pinky.
  - The thumb is turned 9° down onto the bar.
  - The wrap reaches up to 182°.
- **Handle.** It is rebuilt along that bar: `grip_handle.py AXFILE=fist_bar.npz`, a 3.4 cm handle.
- **Contact**, in the 2b sector format:

  | | 2b | 2c |
  |---|---|---|
  | sectors near the fist | 30/36 | 34/36 |
  | within 0.6 cm | 15 | 24 |
  | within 1.2 cm | 22 | 25 |
  | least gap | 0.06 cm | 0.13 cm |
  | worst sector | 2.80 cm | 2.45 cm (open thumb/palm side) |
  | median | 0.55 cm | 0.19 cm |

  No fist verts and no body verts go inside the handle (0 each).
- **Known (reviewer).** In close-ups the curled finger plates catch more light than the gauntlet back, and the fingers read a little soft and lumpy. At the game camera the shield hides the fist (`ingame/stills_zoom_grid.png`).

## 2. Mail sleeve: `sleeve/worst_grid.png` (before | after pairs), `sleeve/elbR_cmp.png`
- **Change.** `hoh_sleeve.py` T0 0.30, SHR 0.012 (global shrink), ELIN 0.025 (extra inset over the elbow). The texture is unchanged.
- **Check.** `sleevechk.py` VIS=1 counts the sleeve verts visible from 16 directions past the whole body. It ran on all 21 clips, every 4th frame.

  | zone, worst frame | before | after |
  |---|---|---|
  | top, right | 46 (heaven f100) | 16 (heaven f44) |
  | top, left | 28 (rain f100) | 8 (rain f76) |
  | elbow, left | 21 (shieldthrow f28) | 21 (death f104) |
  | elbow, right | 23 (combo f120) | 20 (death f104) |

- **What remains.** The mail visible inside the bent elbow crease, and a strip at the inner elbow in heaven 0.73 s (arm overhead). Both are dark on dark at the game camera.

## 3. Wrist-cap lid
Not done (left out to keep stage 3 moving).

## Checks: `checks/`
- clippen: 21 clips, same as 2b.
- shieldgap: CLEAR_MIN 0.027 m, unchanged from 2b (shield>legs in swordcombo f38). That is a clip issue for the stage-3 rebake.
- Godot import errors 0.
- Tests --only=gideon: two runs, 193/194 each. Each run failed a different fight-1 (Oath) timing check: Dawn Arc rise 0.80 m vs >0.8, then Final Judgement rays 3 of 8 lit. Both passed in 2b, and this change does not touch fight 1, so they look flaky under a loaded machine.

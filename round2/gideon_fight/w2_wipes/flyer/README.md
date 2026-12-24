# HoH thrown props: release from the grip, effects never ahead (gf_wipes)

Game commit: `70c6dcda` on `gideon-fight-wipes` (parent `7ac0e878`).
Files: `scripts/combat/gideon_hoh_fx.gd`, `scripts/combat/gideon_hoh_wipes.gd`, `tests/run_tests.gd`.

## What changed

- **First frame:** a thrown prop's first frame is drawn exactly where he holds it, with no step taken (Flyer.release).
  - His grip is read once his skeleton is posed for that frame.
  - Its spin, and the javelin's point-first turn, blend in over the first 30% of its way out.
- **Cracks** (javelin, hammer, the wipes' answer hammer):
  - laid only once the weapon's point has reached their start, never on the floor ahead of it;
  - laid only when clear of his body, in 3D and on screen.
- **Wakes** stay out of his body in 3D, whatever the camera.
- **The javelin's line** is planned again from his grip on its first drawn frame (Flyer.replan), never from a stale read at the call.
  - In the jav test the call read the spear up to 2.52 m off his grip. That is why the old "close throw" flew into his own legs.
  - The game's throw already read the grip, so it is unchanged.
- **Leg guard** (Flyer.clear_legs) keeps the shaft off his legs, in this order:
  - moves its landing on;
  - or arcs it aside, no frame more than 1.5x its own planned step;
  - or ends the flight short.
- **Walls:** the spear never goes through one.
  - It is moved on only as far as the floor runs clear.
  - It arcs only to landings inside the walls, MARGIN off any wall.
  - It ends short when nothing else works.

## Tests (hold f14, my branch tree)

gideon_hoh_thrown_props + gideon_hoh_jav + gideon_hoh_wipes: **166 ok, 0 FAIL, ALL TESTS PASSED, script errors 0**.

- **Line from his grip:** all 15 throws fly from within 0.1 m of his drawn grip, along their aim. The call itself read the spear up to 2.52 m off.
- **Steps:** worst frame 1.15x its own step (90/pocket f2). Nothing is over 1.5x.
- **Wall stress** (landing moved between his knees, a wall 0.3 m past them), 5 aims:
  - arcs 0.90 m aside;
  - lands 0.30 m short of the wall;
  - 0.162 m clear of his legs.
- **Pocket stress** (side walls 0.2 m off its line as well), 5 aims:
  - there is no room for an arc between the side walls, so it ends short;
  - it lands 1.6 m short of his legs (0.5 m out from his grip), 0.002 m clear of them;
  - nothing passes any wall.
- **Legs:** the 225/0.0 throw is now a normal 3.2 m throw away from him. The closest the shaft comes to his legs in any normal throw is 1.04 m.
- **Release frames:**
  - Each is drawn in his grip at 0.000 m, 0 deg.
  - The gap to the frame before is his hand's own move that frame: hammer 0.175 m 6.0 deg, spear 0.075 m 7.0 deg, shield 0.063 m 3.3 deg.
  - Cracks laid: javelin 15, throw 5, none early.
- **Game take, aim 225** (jav225e):
  - first frame in his fist, jump 0.000 m;
  - lands at (-2.25, 1.0, -5.04);
  - legs 1.56 m+ away every frame;
  - 0 frames with the spear both in his hand and flying.

## Pictures

- `release_throw.png`, `zoom_throw_g.png`: the hammer throw's release, close-up and game camera (re-taken with the tumble: see the update below).
- `release_shieldthrow.png`, `zoom_shield_g.png`: the shield throw's release.
- `jav225e_strip.png`: the javelin at aim 225 with this commit (game take f052-f060), close-up and game camera.
- `release_javelin.png`: the earlier front-aim javelin release strip.

## Update: the hammer tumbles (game commit `665f62d5`, on top of the kneel `464fe656`)

- **Before:** frames f056-f060 showed it upright, head up, as it dropped past his belly and shin. It read as dropped, not thrown.
- **Now:** it turns end over end from its release frame.
  - It turns about UP x its flat line, so its head goes forward over the top, the way his arm swings.
  - The release frame is still drawn exactly in his grip: jump 0.000 m.
  - Its spin ramps from zero to the full 17.2 deg/frame over its first 5 frames: 3.4, 6.9, 10.3, 13.8, then 17.2.
  - The shield and the javelin are unchanged.
- **Test** (q5): the axis is UP x its line, at 1.00. It has turned 52 deg by f6, its head moving 0.22 -> 0.90 along its line. Full spin from f6.
- **Its least 3D gap to his legs** during the flight (the 1.04 m above is the spear's):
  - 2.009 m at f057, in the in-game take (his live legs, SHAFT lines);
  - 2.033 m in the test (his legs frozen as at the release).
  - The gap only grows after that: 2.51 m at f058, 3.00 m at f059.
- **New pictures** (the take after the change, f055-f061):
  - `release_throw.png`: close-up (top) and game camera (bottom).
  - `zoom_throw_g.png`: the game camera, cropped wider, f056s-f062. The head comes forward from f059 and leads by f061.
- 0 frames with the hammer both in his hand and flying.

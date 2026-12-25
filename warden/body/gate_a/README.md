# Warden of the Pit: rig gate A (warden_body)

His own rig on the raw Tripo Warden (rig_a "warden_pit", tools/character_fit/rig_warden.py on branch warden-body).
Each bone was turned through its range one at a time, with the helper bones driven the way the clips drive them.
Sheets come from tools/character_fit/gate_a.py. Each tile is 700 px; the rows are front, back, side and the game
camera (38 degrees down). Every crop here is full size. The numbers on each tile are the worst edge stretch against
rest.

## Builds
- **b1:** the first rig.
- **b2:** small pieces (rivets, buckles) follow the plate they sit on; the helm is whole on the head bone; the hands
  are dark iron; a wider armpit blend.
- **b3:** a structural shoulder.
  - The pauldron moves as one piece on the deltoid helper (half the arm's swing).
  - The four rerebrace lames move as one piece on the upper arm; the plate on his side under the armpit is on the spine.
  - The couters carry no forearm roll (their forearm_tw share goes to lowerarm).
  - The shirt-side and crease passes were meant to run but found nothing: their piece limit (2000 vertices) was
    larger than his shirt in Blender (about 1760). Without b2's wide blend b3 came out worse (fwd 130: x13.1).
- **b4:** the shirt-side and crease passes on pieces of 300 and up; the rigid pieces put back whole after them.
  - The mail shirt's side under the arm is weighted to the trunk (134 vertices a side).
  - The crease between the sleeve and the side is opened (344 faces) and kept on the chest as a backing piece.
- **b5:** the backing split in two: its faces near the upper arm's line ride the upper arm (the sleeve's underside),
  the rest stays on the chest. b4's backing stood out from his side as pale jagged fins with the arm raised.
  Only 55 faces (left) and 5 (right) moved: the distance rule sat in the middle of the spread. Not gated.
- **b6:** the split by each backing face's own arm share before rig_a made it rigid (half or more = the upper arm):
  86 faces left, 71 right moved onto the upper arm.

## Numbers: left arm (bad edges over x2.2 / worst stretch)

| Pose | b2 | b3 | b4 | b6 |
|---|---|---|---|---|
| fwd 60 | 86 / x5.8 | 123 / x6.7 | 5 / x3.5 | 5 / x3.5 |
| fwd 90 | 236 / x7.9 | 193 / x9.4 | 9 / x4.7 | 9 / x4.7 |
| out 90 | 122 / x6.6 | 167 / x8.5 | 11 / x3.8 | 11 / x3.8 |
| fwd 110 | 338 / x9.2 | 247 / x11.2 | 31 / x5.3 | 31 / x5.3 |
| out 110 | 222 / x8.3 | 242 / x10.7 | 21 / x4.7 | 21 / x4.7 |
| up 140 | 445 / x10.4 | 295 / x13.7 | 49 / x6.0 | 49 / x6.0 |
| across 30 | 334 / x8.4 | 224 / x9.5 | 14 / x5.0 | 14 / x5.0 |
| up 110 bent | 362 / x9.6 | 262 / x11.2 | 45 / x5.3 | 45 / x5.3 |

The numbers cannot show the fins: the backing pieces are rigid, so they never stretch. b4 and b6 read the same.

Right forearm roll +-80 (the couter): b2 x6.9 / x6.3 with a hole torn through the couter at the game camera;
b4 10 edges, x3.9 each way, no hole.

## Findings
### b6: the pale fins are smaller, not gone
- **Pages:** b6/b4_vs_b6_l_front.png, _l_game.png, _r_front.png and _r_game.png. Each is the same full-size crop of
  the gate tiles, b4 above and b6 below, for rest, out 110, up 140 and across 30.
- **Front, left:** fewer and smaller pale shards at out 110 and up 140; across 30 is nearly clean. A dark jagged
  edge still shows under the pauldron.
- **Game camera, left:** b4's pale block under the pauldron at out 110 is gone. A smaller dark jagged fragment
  remains at out 110 and up 140.
- **Right:** at the game camera the pauldron hides the right armpit. From the front, shards still show at out 110
  and up 140.
- **Why** (b6/why_numpy_skin_broken_oath_078.png): this is his mesh skinned in numpy to a clip key with the left arm
  up (Broken Oath at 0.78), at the game camera.
  - Magenta: the backing pieces still on the chest. They are what sticks out.
  - Blue: inside faces (the material is double-sided). With the backing hidden (right half), the opened armpit shows
    the inside of his hollow trunk.
  - So the fins are the backing's jagged rim, and the backing is what partly covers that opening.
  - One backing piece (29 vertices, on the chest's front under the pauldron) is in plain view with the arms down.
    It must stay.
- **Next (b7):** remove the backing faces that never show with the arms down, and close the opening behind them
  with a mail wall inside the trunk. Evelyn and the Bell Ringer used the same armpit gusset for the same fault.

## Known and minor
- The CC0 hand's thumb web stretches at a full thumb curl (x7, front close-up only); not seen at the game camera.
- The chest twist at 25 degrees reads x6.6 at the shirt's chest/spine split (z 1.55). The clips twist the chest at
  most about 0.3 of their turn (under 12 degrees).

### b7-b9: the pale shapes at the raised left armpit (b9 pages)
- **What they were** (b9/why/b7_whatsat_broken_oath_078.png, b7_frontpiece.png): a face-picker over the pale pixels
  at Broken Oath 0.78, game camera, found two things:
  - the kept front backing piece (30 faces, rigid on the chest under the pauldron) seen edge-on;
  - the inside of his back (back-facing hips/spine faces) seen through the opened armhole.
  It is not the gorget, and the chest plate is not tearing.
- **b7:** the backing's side pieces deleted; a mail gusset bowl (the Bell Ringer's) in each armhole at |x| 0.19.
- **b8:** the kept front pieces wear his mail; a lining closes the hollow trunk. The lining is a copy of the inner trunk
  2 cm in toward his middle, flipped, in his mail, z 1.32-1.86, |x| up to 0.24, 3406 faces.
- **b9:** b8 with the lining's normals turned down, so the lamps hardly light it and it reads as a dark cavity.
- **Gate, b6 against b9** (b9/cmp/l_game.png, l_front.png, r_game.png, r_front.png): same tiles, rest, out 110,
  up 140 and across 30.
  - **Game camera, left:** the pale shards at out 110, up 140 and across 30 are gone; the armhole now shows dark mail.
    At rest a small mail patch shows under the pauldron, as his mail shirt at the armhole.
  - **Front, left:** fewer shards. Some dark jagged edges remain under the pauldron at out 110 and up 140.
  - **Right:** the pauldron and helm hide the right armpit at the game camera; b6 and b9 read the same.
  - **Stretch numbers:** unchanged from b6 (left up 140: 53 edges, x6.0). The new pieces are rigid.
- **Hollow-trunk scan** (tools insidescan: every 6th key of every clip, numpy skinner, 4 views). Worst inside-face
  pixels, b6 / b7 / b8:
  - broken_oath 3481 / 2246 / 1155;
  - dusk_quake 3756 / 2554 / 1432;
  - fallen_oath_c 3746 / 2522 / 1405;
  - hook_smash 3651 / 2436 / 1303;
  - swallows 3721 / 2543 / 1472;
  - tithe 1534 / 1202 / 434.
  The worst view is always the front (yaw 0), not the game camera. What remains is slivers of the cloak's dark-red
  inside at the top of the armhole (b9/why/b8_inside_worst.png, blue = inside faces).
- **In game, D3D12 Forward+** (AMSA's renderer). Renderer logged per shot: "D3D12 12_0 - Forward+ - Using
  Device #0: AMD - AMD Radeon RX 9070 XT". Zoom 8, the boss held at a clip key, b8 installed (b9/ingame_b8/):
  - z8_strip_x2.png: idle 0.3, broken_oath 0.78, the same lit, fallen_oath_c 0.68, hook_smash 0.52;
  - z8_broken_oath_078_lit_x4.png: no pale shards under the raised arm; Duskbinder up overhead.
  - In the idle frame Duskbinder lies on the floor: a held pose paused his clip, and the prop's bones fell back to
    rest. Fixed (below).

### Duskbinder in game: the springs fought the keys
- The Duskbinder's chain is keyed per clip (held_<clip>, simulated against his body and the floor in Blender). The
  game also put HeroSprings "flail" springs on top of the keys. Those springs keep out of spheres round his head and
  shoulders, and they feel gravity.
- Read through BoneAttachment followers with the clips PLAYED at 60 fps (wcheck), the head swung about 1 m. Boss idle:
  head 0.7-1.6 m high, once 1.5 m in front of him. Hall: the head hung at his back hip (ingame Hall after shot).
- Fix, in MobModels.hold, opt-in per held prop (nothing else changes; the held-prop test groups run before READY):
  - "springs": false gives no HeroSprings on this prop, so its keys alone drive it;
  - "sync_blend": 0.15 blends its bones from where they were to the next clip's keys at a clip change, so a swing
    cut short doesn't snap;
  - "sync_paused": true keeps it on the paused clip's keys during a held pose or on a frozen corpse.

### Every clip's extreme frames (b9/extremes/)
- Every boss clip (39) and Hall clip (9) is drawn at its biggest arm raise, deepest elbow bend and deepest knee bend
  (60 fps keys), skinned in numpy from the b9 glb (tools/extremes.py).
- Columns: the whole body at the game camera; shoulders/armpits from the front; shoulders at the game camera; left
  and right elbow+hand at the game camera; the knees from the side of the deeper bend.
- The deepest elbow is crater f46 at 130 degrees, which is the cap. No tearing at shoulders, elbows, hands or knees.
- Small faults left:
  - dark mail tufts at the armpits from the front in the arms-out poses (tithe, iron_rain);
  - a dark hole on the right vambrace that is painted in the Tripo texture.

### b10: the kept front pieces wear the chest under them (b10/)
- **Coordinator on b9:** at REST the kept front pieces in mail sat on the red tabard as jagged dark-grey patches.
- **b10 (rig_warden `_pit_under`, WARDEN_PITMAIL "under"):**
  - each corner of a kept face takes the UV of the nearest point on his trunk shell, clamped into that triangle;
  - a face whose corners land in different UV islands maps from the one triangle nearest its centre (20 of 47 faces);
  - at rest the pieces show the tabard or plate they cover; the lining (b8/b9) still makes the cavity a lifted arm opens;
  - the kept faces are tagged so the lining leaves them out.
- **Proof:**
  - rest_b9_b10.png (numpy skin, textured): idle 0.0 and defeat_rise 0.667, b9 rows against b10 rows. The mail patches are gone; thin dark slivers are left at the edges in the close-ups. The coordinator accepted b10 at rest.
  - cmp/l_game.png, l_front.png, r_game.png, r_front.png: the same gate tiles, b9 against b10 (rest, out 110, up 140, across 30).
    - At the game camera the rest patch is gone, and out 110 / across 30 show small dark wedges under the pauldron.
    - From the front, the dark jagged edges under the raised pauldron are as in b9.
  - extremes/boss_00-18.jpg, hall_00-03.jpg: every clip's extreme frames on b10.
    - Pixel-diffed against b9, the only tiles that changed are the mail patches, now tabard (extremes_changed_b9_b10.png: the 12 most-changed tiles side by side).
    - Left as minor: at the biggest raises a dark ragged mail mass (the gusset and lining) shows under the arm; at the game camera it reads as dark mail.
- **Hollow-trunk scan b9:** the same as b8 (the lining's normals change no visibility). broken_oath 1155, hook_smash 1303, tithe 434.

### In game on b10 + Duskbinder s6 (D3D12 Forward+, zoom 8; b10/ingame/)
- z8_*.png: the boss held at idle 0.3, broken_oath 0.78, fallen_oath_c 0.68, hook_smash 0.52 and crater 0.6, plus lit idle and broken_oath. 2x strips: z8_strip_*.png.
  - **Duskbinder:**
    - idle: on his right shoulder, its chain hanging to his right fist;
    - broken_oath: overhead; fallen_oath_c and hook_smash: up over the left shoulder;
    - crater: on the floor before him at the slam.
  - **Caught first (g8):** the look shots freeze a pose at once, so the prop drew at rest. PropClipSync now takes a paused held pose's time from its hold time (CharacterModel._hold_at), else from the last time it saw the clip play.
- **Hall keeper** (hall_before_g8_g9labels_x3.png, 3x):
  - left: the old build, the old mace hanging at his side;
  - middle: Duskbinder's head up over his right shoulder;
  - right: his labels raised by 0.6 m. The name still touched the head's top spikes, so the lift is now 1.0 m (hall_after_z8_lift10.png, when shot).
- **wcheck** (clips PLAYED at 60 fps, drawn pose read through BoneAttachment followers):
  - boss 39 clips and Hall 9, held_ swing missing for none;
  - Hall: mace head 2.06-2.17 m, lowest link 0.94 m or higher;
  - boss idle/talk: head 1.98-1.99 m, lowest link 0.89 m.
- **Held-prop test groups** (MobModels.hold's new keys are shared code; the defaults change nothing): 416 ok, 0 failed, "ALL TESTS PASSED", 18 groups.
  - held_stow, guardian_tripo, mob_models, swing_poses, oath_, keeper, hub, pan_springs, guardian_death_props, floor_variants.

### Duskbinder s6
- **The hits land on time** (duskhead: the drawn head at every floor_at):
  - hook_back: its hit was out of reach (fist held up at 1.45 m), so the head touched 14 frames late. The target is now 0.9 m from the fist; it lands at +0.
  - swallows (+2) and fallen_oath_c's second slam (+4) were moved earlier and now land at +0. Every floor_at hit is at +0 or +1.
- **Head speed (duskspeed):** steps over 0.4 m a frame come only in the last two frames before a slam lands (1.0-1.55 m). Traced, they run along arcs over or beside him (tools/duskpath.py), so they are whips. s4's snaps where a pin opened are gone.
- **The head's pushes stay on** until it is held at its pin (a reviewer catch), so a head on its way to the shoulder can't pass through his arm.
- **Left:** in swallows' wind-up (f107-f116) the head sits half into his back behind the left shoulder, up to 0.22 m (as in s5). Render: b10/r10/headin.png, when made.

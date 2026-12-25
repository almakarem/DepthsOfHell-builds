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

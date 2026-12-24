# The Twilight Oath: the hero's take

The Whole Knight's legendary drop as the hero's weapon: his flail in the right hand and his sun shield on the left. It is on branch `wk-twilight-oath` of DoH. Everything here was filmed in the game at 60 fps, on floor seed 4141 (`--seed=4141` films the same rooms again).

## Files

- `twilight_oath.mp4`: the showcase at the game camera (zoom 12) on floor 1-1, in a calm big room. The fight is staged in the half of the room away from the camera, so no near wall hides him. In order:
  - the drop on the floor (all three sockets gemmed); he picks it up, opens the bag and puts it on;
  - a walk, the flail held up and ready, the ball swinging on its chain;
  - three skeletons: the combo and its twilight burst;
  - the guard: the shield comes up in front of him; a blow clangs off it with a short burst of sparks and a small star on its sun. His body does not flash;
  - the smash, the Shield Rush, then the combo again until the last of them falls;
  - he walks on with the flail up, puts the pair away (the shield slides onto his back) and walks on stowed.
- `contact_sheet.jpg`: one frame per beat of that take.
- `oath_pack.mp4` and `oath_pack_sheet.jpg`: the close-up pack at zoom 5 on a quiet floor, him three-quarters to the camera with his right side toward it:
  - idle (the film starts once he has settled), walk and run;
  - each light move, the guard held and blocked, the smash and the rush;
  - putting it away (shield on his back, flail at his right hip), walking and running stowed, and drawing from the hip;
  - the pair lying on the floor.
- `put_away_draw_sheet.jpg`: the pack's put-away and draw at twice the size, every 4th frame at 60 fps. Put away, the ball hangs under the haft and never reaches his boots. Drawn, the flail waits in its slot while his hand closes on it, then rises with his fist, the ball below it.
- `carry_guard_sheet.jpg`: idle, walk, the guard held, a blow blocked and his rest after the smash and after the Shield Rush, each from his front, front-left and front-right and from the game camera. The last row is the game camera with him facing it: idle, after the smash, after the rush, and walking.
- `joint_sheet_01.jpg` to `joint_sheet_06.jpg`: the same pack stopped at each extreme (wind-up, blow and follow-through of every move, both ends of a stride, the draw's reach). Each extreme is shown from his front, front-left and front-right, and from the game camera.
- `label_crowd.mp4`, `label_crowd_sheet.jpg` and `label_crowd_still.jpg`: a plain fight with a greatsword (not the Oath) through five bunched skeletons. Several damage numbers pop at once and stand apart instead of piling up. This change is game-wide.

## Moves (data/attacks.json movesets.oath)

| Move | What | Blow |
|---|---|---|
| Dusk Swing (light 1) | the flail, a long diagonal swing | 1.15x, 140 deg cone, 3.4 m |
| Backhand (light 2) | the flail back across | 1.25x, 160 deg cone, 3.5 m |
| Sun Bash (light 3) | the shield into them | 1.5x, knocks back |
| Oath Smash (heavy) | hold: the shield up (the guard); let go: the flail overhead into the floor | 2.0x to 3.8x, 3 m circle |
| Shield Rush (dash attack) | through them behind the shield | 1.4x, 5 m line |

## Numbers

- Legendary, dropped only by the Whole Knight, at the floor's level.
  - Base sword, 13 physical, speed 0.8.
  - 1.11x a sword's damage per second. The other boss weapons sit at 1.07x to 1.27x of their bases.
  - Gems sit in up to three sockets: the sun at the shield's heart, the flail's collar, and below the sun. They show in the hands and on the floor. A drop rolls two of the three, as every weapon does; a third comes the game's usual ways. The films fill all three.
- The guard: while the heavy charges, the shield takes 60% of a blow from the front (within 150 deg). Blows from behind land whole.
  - A blocked blow clangs on the shield: a short burst of sparks and a small star on its sun (0.2 s).
  - Its number shows in gold and his body does not flash.
  - The hurt sound is muffled and the screen shake is halved.
- The twilight burst: 1.0 of a blow to the foe and to everything within 2.5 m, at most once a second.
  - That sits between the Halo's shockwave (0.8) and a Censer cloud (1.5).
  - A burst per combo adds 26%.

## The effect, plainly

The flail is Dusk and the shield is Dawn. A hit with one half marks the foe for 4 s, with an ember crescent for Dusk or a gold one for Dawn. Hit a marked foe with the other half and it bursts on the twilight line. A disc, half gold and half ember split by a white seam, hits it and everyone around it.

## Looks

- In the hands, held up and ready, never trailing. At rest, walking and running his flail fist is up at his lower ribs (1.23 m), 0.3 m out to his right and a little forward. The haft is up about 56 degrees and out to his right, hardly forward, so it never points at the lens. The ball hangs live on its chain out beside his right hip (1.17 m up, 0.62 m out; knee 0.48 m). This is judged on screen at the game camera: facing it, or turned up to 50 degrees either way, the ball sits above his knee line (by at least 0.4 of his knee-to-feet span; the test checks it). Through a blow the arm is the move's own; it comes back up as soon as he is at rest.
- The shield stays upright on the left hand, facing out at his side. It turns to face ahead when he guards, bashes or rushes.
- The guard: his left forearm comes across and the shield is up in front of his chest and belly (its middle 1.25 m up, 0.5 m in front of him), feet planted and knees bent. Its face swings part way toward the camera and tips back, so its sun shows. At full a small glint shows on the sun; his body never flashes.
- Put away: the shield on his back and the flail at his right hip. The draw reaches down to the hip, not over the shoulder.
  - Putting it away and drawing it, his hand carries the flail the whole way between the carry and the hip. The haft leans up and out to his right and never stands straight up. The chain hangs straight down from the haft's head until the move ends, then swings freely again.
  - So the ball stays between mid-shin and his fist: never down by his boots, never thrown up past his fist. The test traces the ball frame by frame through a put-away and a draw. Its lowest point is 0.65 m up (mid-shin is 0.31 m), and it stays at least 0.07 m below his fist. It never jumps as the flail changes hands.
  - Drawn, the shield slides off his back into his left hand over several frames, easing in and out, rather than appearing at once.
- On the floor the two lie together, the shield's sun face up.

## Known, not fixed

- Close-up only: at the Dusk Swing's blow the ball passes partly through his chest plate for about one frame. The chain's collision follows his bare animation, not the drawn pose. At the game camera it reads as a fast swing.
- Damage numbers pushed down under the boss-bar band can still stack. This was so before this change.
- The heavy's debris shows a few navy cubes. The last foe stands about 1.7 s after the killing smash, which is the stock death timing.
- While the guard is held, a few small ember motes gather round the flail (the smash charging, as every heavy charge does).
- Turned all at once (the pack's set-up snaps him 50 degrees in one frame before filming), the ball swings wide, down by his boots, for about a sixth of a second before it hangs again. In play he turns over several frames. The pack film starts after that set-up.

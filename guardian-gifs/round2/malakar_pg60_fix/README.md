# Malakar gate B at 60 fps: the axe out of his body

Branch `malakar-60fps`. All 16 clips: **0 crossings on every 60 fps frame** (prop_gate, `m2.json`), no CAPWARN in the bake log, Godot import plus the 9 test groups pass (337 ok, ALL TESTS PASSED).

Images: `close_<clip>_<frame>.jpg` is the worst frame of each clip that crossed in the approved clips, BEFORE (approved `malakar_clips.glb`) above AFTER, front / side / game camera, 0.8 m close-up (JPG q90). `body_<clip>_<frame>.jpg` shows the whole body where the look changed most.

## Gate table (prop_gate as committed, every frame at 60 fps)

| clip | frames @60 | before (approved clips) | after |
|---|---|---|---|
| block | 37 | hand_l: 10 fr (4-29), max 402 faces; skirt_legs: 13 fr (4-31), max 1534 faces; torso: 10 fr (4-31), max 278 faces | clean |
| brace | 61 | skirt_legs: 20 fr (30-49), max 54 faces | clean |
| chains | 97 | torso: 46 fr (38-83), max 476 faces | clean |
| charge | 40 | skirt_legs: 15 fr (0-39), max 206 faces | clean |
| chop | 145 | arm_l: 3 fr (11-13), max 179 faces; hand_l: 17 fr (10-128), max 1083 faces; skirt_legs: 84 fr (7-133), max 1153 faces; torso: 20 fr (7-132), max 271 faces | clean |
| death | 187 | clean | clean |
| execute | 157 | arm_l: 2 fr (14-15), max 70 faces; hand_l: 17 fr (12-145), max 1087 faces; skirt_legs: 95 fr (8-147), max 1062 faces; torso: 20 fr (9-146), max 272 faces | clean |
| hit | 28 | clean | clean |
| idle | 301 | clean | clean |
| lash | 91 | torso: 20 fr (37-64), max 242 faces | clean |
| march | 109 | head: 1 fr (50-50), max 68 faces; skirt_legs: 56 fr (0-108), max 667 faces | clean |
| roar | 145 | clean | clean |
| run | 45 | skirt_legs: 21 fr (17-43), max 169 faces | clean |
| shackle | 109 | torso: 21 fr (44-64), max 411 faces | clean |
| sweep | 121 | hand_l: 14 fr (46-101), max 823 faces; skirt_legs: 54 fr (47-104), max 1072 faces; torso: 54 fr (3-103), max 433 faces | clean |
| walk | 97 | torso: 58 fr (0-96), max 304 faces | clean |


"Before" is the approved clips read by the fixed gate. The brief's first-pass numbers differ in three ways: roar 25 (own_forearm), walk 48 and several march/sweep own_forearm frames were false (see the checker fixes below); lash and walk were already fixed by the first pass.

## What changed, per clip

Timing is the same in every clip: the same keys at the same times, the same smoothing. The grips are the same (right hand on the same place on the haft, left hand where it was); where the left hand used to slide off the wood between keys it now stays on it.

Two passes run on every clip except death, after the curves are made:

- **regrip** (two-handed clips): between two keys that both have the left fist on the haft, the eased curves let the fist drift up to 15 cm off the wood, so the haft ran through the palm. Those frames put the left hand back on the haft where it is along it (elbow where it was, hand roll kept). Where the hand lets go or takes hold, it stays on the wood for 0.03 s round the key, then the fingers and thumb open and the hand is taken 7.5 cm off the haft's line, so it never closes through the wood.
- **clear**: a frame where the axe still runs into his head, chest, belly, belt, kilt or legs has both fists (and the axe) moved the least way out, 2.5 cm clear, the move eased over 5 frames each side (no pop), each hand's turn on the haft kept. Largest move per clip: chop 15.5 cm, execute 17.9, march 15.6, charge 16.6, block 7.6, brace 4.5, chains 4.5, shackle 4.5; other clips 0.

Per clip:

- **block**: the upright hold before the chest (`to_shoulder`) leans its head out toward his right shoulder (where it is going); the wrist cap kept the old "foot forward" tilt from taking. Fists 3 cm higher, a little further out. The butt is 6 cm clear of the belt at the key (it was 3 cm inside the belt and kilt). Left hand regripped in the b_up hold (it drifted 15 cm off the haft). Clear pass at most 7.6 cm.
- **chop**: same `to_shoulder`. The bite: the fists a little further out and to his right, the haft leaning to his right, so the head now bites the floor just outside his right foot instead of between his feet (from belt-high fists a haft to his centre line runs through the kilt's front). The tug leans into the haft (hips 34, body 26 degrees) instead of back (14): leaning back with the fists held at the bite put the haft down inside his left leg (frame 93, before). The wrench fists 10 cm further out; the lift to the shoulder further out with the haft leaning further right. Regrip and clear (at most 15.5 cm, mostly 2-7).
- **execute**: the same bite, tug, wrench and lift as the chop (shared poses), same `to_shoulder`. Clear at most 17.9 cm.
- **sweep**: the wind-up held the haft pointing across him to his left, through his flank (torso up to 6 cm deep, frames 3-46). Now the head goes back to his right, behind him, as the wind-up is described in the code ("the axe head goes behind him"). The follow-through: fists further out in front, the butt off his left hip. `to_shoulder` as above.
- **march**: the bite ran down through his right thigh and the kilt front (up to 6 cm deep). As in the chop the head now bites the floor just outside his right foot, the fists further out, the edge turned down so the wrists can angle the haft to the floor. Frame 50 (head): a real graze, 0.3 cm, of the haft just above the right fist on the top of the hood (the axe head was nowhere near the hood); after the changes it is 3.4 cm clear. Regrip in the drag; clear at most 15.6 cm.
- **run**: the hold 0.08 U higher, so the butt is over the kilt's right panel as the right knee drives up.
- **charge, brace**: poses unchanged; the clear pass lifts the grip out of the kilt (charge at most 16.6 cm in two frames of the stride, brace 4.5 cm).
- **chains, shackle**: poses unchanged; the clear pass lifts the shouldered haft off the deltoid during the cast (at most 4.5 cm).
- **lash, walk**: clean since the first pass (the shoulder carry 2 cm higher).
- **roar**: no change; its one-frame forearm crossing was a checker error (below).
- **death, hit, idle**: no change.

## Checker fixes (tools/character_fit/prop_gate.py)

1. **Region trees cached by `id(X)`**: once a frame's body array was freed, a later frame's array could get the same id and the gate read the previous frame's body. That made false one-frame crossings: walk frame 48 (352 faces through the forearm at 0.02 cm, frames 47 and 49 at 5.8 cm, the three pictures identical), roar 25, and own_forearm frames in sweep and march. The trees are now built fresh each frame. (Likely also the coordinator's Lilith brew spike.)
2. **Grip test**: the fist-centre test (under 5 cm) read a closed left fist round the butt as "off the haft" (5.6-5.8 cm) while its slot, the grip point, was 1 cm from the haft's line (pictures: block 28-30). Gripping now also counts when the slot is within 2.5 cm of the line and the finger centre within 7 cm. An open hand next to the haft still counts as a crossing.
3. Each frame is set twice and the view layer updated (the coordinator's 687ddd2).

## Still not ideal

- Zero crossings everywhere, but not 3 cm clearance everywhere: least gaps after (cm) are chop skirt 0.5, execute skirt 0.4, run skirt 0.4, charge 0.7, brace 0.8, march 1.3, sweep 1.1, block 1.2; walk torso 0.5 and chains torso 0.8 on the shoulder carry. The `to_shoulder` key itself clears the belt by 6 cm.
- The bite in chop, execute and march now lands beside his right foot, not on his centre line; the sweep's wind-up head now points back right, not across to the left. These are visible changes of approved poses, needed because the old ones had the haft through the thigh, kilt or flank.
- The clear pass moves the grip up to 16-18 cm in a few frames of chop, execute, march and charge (eased, no pop).

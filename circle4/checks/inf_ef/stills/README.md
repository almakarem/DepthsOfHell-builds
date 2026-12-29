# Infinite -ef stills (partial, 12-29): what the stack changed first

**What the game code is.** It is b864f765's. The tree was inf-cbp-ef 33d06ee1, which is b864f765 plus the NetProbe preload in one test file. data/render.json was used as it is, and nothing was tuned.

**How each take was made.** Each take was run twice:
- OpenGL: the project default, gl_compatibility.
- D3D12: `--rendering-method forward_plus --rendering-driver d3d12`.

Every log names its renderer. Both use `--resolution 1920x1080 --fixed-fps 60` and the game's own camera. All runs were windowed through hiddesk, under c4guard and glock, with their own APPDATA under E:.

**The files:**
- `*_sbs.jpg`: OpenGL left, D3D12 right, each at half size.
- `*_crop.png`: the same box at 1:1 from each full frame.
- `*_strip.jpg`: the frames at 1:1. OpenGL rows come first, then D3D12.

Each pair is the same command run twice. A live fight isn't frame-identical between runs, so poses and telegraphs differ.

**Two things are in no still:**
- **Blink:** this tree has no eye-blink for characters. "blink" appears only as the dash i-frame flash and the rift hero's hit flash. So a still can't show a blink.
- **Self-lit:** no light is parented to a character in these shots. Grave Call's allies are lit by an emission tint (below).

## Boards

### rift_c1_strip / rift_c3_strip: the rift skeleton on the slowest course
The course is tier easy, so the skeleton paces at 0.75 x 2.0 = 1.5 m/s. It is circle 1's skel_minion on floor 1, and circle 3's ossuary_swarm skeleton on floor 13. The strips run at 15 fps (every 4th frame at 60).
- It trots with `Running_A` at `GraveAlly.run_rate`. The run covers 3.61 m/s at rate 1 (x0.9 body scale gives about 3.2), so 1.5 m/s asks for about x0.46. That is clamped to x0.6, and the legs then cover about 1.95 m/s against 1.5. Expect the feet to slip backward about 25% of each stride.
- In the strip, the slip shows as a slight drift of the planted foot (c1, frames 13 and 14). At the game camera it reads as a brisk trot, not an obvious skate.
- c34's old `MobModels.pace` would have chosen the same run at the same x0.6 here. The walk only takes over below walk x 1.7, about 1.3 m/s. So dropping the slow walk changes nothing at this speed.
- **c1 (floor 1):** the skeleton turns at the end of its span and walks back across the broken-stone rubble prop on the platform. From frame 16 on, its feet are hidden in the block: it walks *through* the rubble. Is the rubble placed inside its patrol span?
- **c3:** a clean back-and-forth.
- **D3D12:** the whole rift is washed toward pink haze and the skeleton loses contrast. It still reads, but flatter than on OpenGL.

### ally: Grave Call's risen by the hero (3-1 look, floor 12)
- **Both renderers:** the two risen are flat, solid mint-green silhouettes with no shading. This is next-build's glowing grave-green tint, `tint(Color(0.7,0.95,0.85), Color(0.1,0.55,0.35), 0.7)`, which the -ef stack keeps by the rule "next-build's way wins". **It reads as self-lit**, which goes against the no-self-lit rule. c34's own version had no glow. This is for the owner to decide, and is not changed here.
- **D3D12 only:**
  - three large blown-out white glow blobs (the room's fire and lantern lights blooming) that OpenGL doesn't have;
  - the hero is nearly black against the floor;
  - the skeleton allies are the brightest thing in the shot.

### bones: the bones prop (next-build's lying skeleton, `DungeonBuilder.remains`), 3-1 look
- The harness puts the hero beside the nearest Remains, 1.6 m off.
- **OpenGL:** the skeleton lies clearly by the hero's feet, dust-tinted, in a natural pose.
- **D3D12:** the same skeleton is almost lost in the dark floor and only its outline reads. This is skeleton readability on D3D12, for the renderer work.

### ossuary + ossuary_strip: the Risen Ossuary's rise on 4-2 (floor 19)
- The harness opens the chest as the hero steps up. The strip is 36 frames at 30 fps from 0.25 s after that, and the sbs is the end frame.
- Gilded skeletons stand up from the heap, and the laid-out dead (Remains) lie gold around it. The rise works on both renderers.
- **Not a matched pair:** the event scenario takes no `--seed`, so OpenGL and D3D12 got different rooms (teal floor against gold).
- The chest's loot messages and "Level 22!" lines sit over the event at the default event zoom. They don't hide the rise, but they crowd it.
- **D3D12:** warmer and brighter than OpenGL here (gold floor). The skeletons read better than in the other D3D12 shots.

### deep_c1 / deep_c2: Infinite deep starts, circles 1 and 2 (1-1 look on floor 0, 2-1 look on floor 6)
- **OpenGL:** clear rooms. The skeletons and the hero read well.
- **D3D12:**
  - much darker overall;
  - the skeletons around the hero barely read;
  - the telegraph fills are bright, flat orange-red cones and rings, and are the brightest thing on screen (the exposure-2.5 issue d3d12_recheck flagged).
  - A story-mode D3D12 still of each floor is queued, to tell Infinite's light from the general D3D12 look.

Still to come: the four lairs, deep starts c3 and c4, and the story comparison.

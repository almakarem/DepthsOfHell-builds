# Gideon, Hand of Heaven: stage 1 (idle, walk, run)

Branch `tripo-rigs-hoh`. Before = 7e41a688. In-game takes: game camera zoom 8, floor 12, seed 52 (the refectory).

## What changed
- New own loops `gideon_hoh_idle` (3.6 s), `gideon_hoh_walk` (1.1 s), `gideon_hoh_run` (0.683 s), baked at 60 fps.
  He stands upright and heavy, with the hammer held up and ready at his right, the shield on his left arm, and no dead arm.
  Bone rests are unchanged, and the other 18 clips are byte-equal.
- Ground speeds are 1.25 m/s (walk) and 3.40 m/s (run) at rate 1. Enemy._loop_move matches them:
  - chase at 5.83 m/s plays the run at x1.02;
  - circling at 2.6 m/s plays the walk at x1.25.
- Hammer lightning, thinned so the hammer reads:
  - arcs trace the head's edges;
  - the haft arcs run 8.5 cm beside it, on the side away from his body;
  - the shell is smaller and kept to the head's ends;
  - floor jumps fall to his outer side, and their landings move with him.

## Gates (all on the shipped clips)
- Wrist: 0 bad (roll at most 29 deg). Elbow: 0 bad. Elbow gate: PASS.
- Props: 0 crossings, 0 face-hide, 0 floor.
- Clearance minimum is 0.494 m (shield to head, run). Hammer to head is at least 0.59 m; hammer to halo at least 0.86 m.
- Feet slide 0.38 cm/frame (walk) and 0.52 cm/frame (run).
- In-game probe: rests differ 0; poses match Blender within 0.36 cm / 0.25 deg.

## Files
- `ingame/ingame_ba_*.png`: before (left) and after (right) at the game camera. `ingame/run_zoom.png`: three run frames.
  The raw stills are `hoh_before_*` and `hoh_after_*`.
- `clips/*.mp4`: short in-game clips. There is no before-run clip, because the old staging had no run shot.
- `gateB/`: gate-B frame sheets of every frame (`walk_all`, `run_all`, `idle_all`) and close-ups (`close_p*`: front-left, front-right, back, game angles).
- `blender/ba_*.png`: before and after side by side, rendered in Blender.

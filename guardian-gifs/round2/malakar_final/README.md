# Malakar final (tripo-rigs 25c62a7 + the lift fix after it)

Idle = the axe resting on his right shoulder (AMSA's pick, option 2).

- `ingame/0_idle_zoom5.5.png`, `0_idle_zoom9.png`: the real game, `--pose=idle --solo`.
- `ingame/hold_*_mid.png`: the real game, `--pose=hold` half way through walk, roar, block, brace, hit
  (roar also at 0.3). The rooms differ from shot to shot because each run builds a new floor.
- `ingame/malakar_ingame_*.gif` (three parts, 880 px wide, 7.5 fps, about 46 s in all) and `malakar_ingame.mp4`
  (960x540, 15 fps): open floor, walls and pillars hidden, normal zoom (22). He idles, Ajvar hits him three
  times, he blocks, walks in, uses chop, lash, shackle, march, charge, execute and chains once each, and dies.
- `gifs/`: one per clip, front | side | game camera, 15 fps at real speed, looped.
- `strips/`: every 2nd frame (idle every 4th, short clips every frame), rows front, side, game camera.

The "game camera" column is the game's own angle (38 degrees down, from in front of him, as guardian_look faces him).
Blender at that angle matches the in-game shot of the same idle.

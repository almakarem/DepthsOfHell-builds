# Gideon fight on next-build: nb2 smoke take (s2)

- Tree: `gideon-fight-nb2` 70fa7eb3 (next-build faca2b7a + the nb line: int/nb/warn/k11 8bd292be, port bb9179bc, arena 70fa7eb3).
- Renderer: D3D12 Forward+ (`--rendering-method forward_plus --rendering-driver d3d12`), 1280x720, 60 fps fixed, game camera (38°, zoom 8), seed 52.
- Scenario: guardian_fight, field arena, mob gideon, moves regroup + gideon_consecrate, `--hero_to_prayer=2.8`, `--after=27`. Ground the Storm forced with the take-only env `GIDEON_WIPES_TAKE="wait=5;storm;wait=90"`.
- Result: rc 0, 2,042 frames, end shot, 0 SCRIPT ERROR, 0 "did not unpair", no crash.

| file | what to look at |
|---|---|
| s2_f0150.png | fight 1 in the field |
| s2_f0250.png | fight 1, his warning on the grass |
| s2_f0330.png | fight 1 mid-move (consecrate ground) |
| s2_f0396.png | around his fight-1 death (FIGHTLOG 6.62 s) |
| s2_f0600.png | between fights |
| s2_f0779.png | the Hand of Heaven reveal: the crown bolt stops at his head |
| s2_f0800.png | just after the reveal |
| s2_f0820.png | storm bolt beside him, his armour reads, no white |
| s2_f1150.png | Ground the Storm mid-wipe |
| s2_f1400.png | a planted weapon: thin gold scorch ring, count 13 |
| s2_end.png | end shot |

Frames are video frame numbers of takes/s2.mp4 (60 fps).

# HoH's kneel, round 3: the enter's cape with the k10 cape (gf_wipes)

Renderer: **Direct3D 12, Forward+** (`--rendering-method forward_plus --rendering-driver d3d12`), 1280x720, 60 fps, floor 12, seed 52, field arena, phase 2.

## Game commit

- `a3986e39` on `gideon-fight-wipes` (in `gideon-fight-nb` 40782dc8): "his cape rides down his calves as he kneels, not out over his heels". The k10 cape is a glb-only change.
- The takes were filmed on `gideon-fight-wipes` f9a2ace3. That tree's gideon_hoh_clips.glb is checked to be k10's (`GLB k10 in place`).

## Verdict: the flip is smaller and settles sooner, but it is NOT gone

- **Close take, f160-172:** as he drops to his knee, the cape still stands out behind his right shoulder as a broad flat sheet.
  - It reaches up to the top of the frame at f160 and f166.
  - At f172 it is coming down, with a ragged lower edge.
  - See `close_f0160.png`, `close_f0166.png` and `close_f0172.png`.
- **From f184:** it hangs down his back and onto his calves. In the held kneel (`close_f0300.png`) it reads well.
- **At the game camera** (`game_f0172.png`, `kneel_k10_game.mp4`) the sheet shows as a brown panel behind him for about 12 frames (f160-172).
- My read: it is still the same fault the k9 round found, a little smaller. It is not fixed.

## Files

- `kneel_k10_game.mp4`: the game camera (zoom 8), from f120 (just before he kneels) to the end.
- `kneel_k10_close.mp4`: close camera (zoom 4), the same.
- `close_f0160.png` ... `close_f0300.png`, `game_f0172.png`: full-size frames from the after takes.
- `enter_close.png`, `enter_game.png`: sheets with before (k9d cape) rows and after (k10 cape) rows, f148-190.

## The before rows: compare the cape only

- The before takes (`dx_k10b_*`, k9d cape) were filmed before every Godot run got its own user folder (12-25). They ran with AMSA's own settings.
- The after takes ran on the game's default settings in a fresh user folder. So the two sets look different for reasons that have nothing to do with the cape:
  - **before:** a heavy warm haze and sun shafts, wet reflective puddles, a smaller HUD (`before_game_f0172.png`);
  - **after:** no haze, the default HUD size, and a "DEED DONE · Deep in Sin" toast at the top of the game-camera take. The toast shows because the fresh profile had not done that deed yet.
- The before tree also predates the int merge (W1's shield set-aside, the spawn ring mute). The haze makes the before cape hard to read anyway, so the after frames are what to judge.
- The "DirectX 12 · N FPS" label at the bottom right is in both sets.

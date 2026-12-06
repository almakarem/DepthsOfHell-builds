# Lazarus showcase (tripo-rigs-lazarus 779f3e2, clips i5)

Made the same way as Lilith's `lilith_final.mp4`.

- `lazarus_final.mp4`: 62.4 s, 1280x720, 60 fps, with sound, 48.6 MB.
- `lazarus_final_small.mp4`: the same cut at a lower bitrate for phones, 11.3 MB.
- `contact_sheet_every_4s.jpg`: one frame every 4 s.

## Part one, 0-23.9 s: in game, with sound
- Godot `--write-movie`, guardian_fight, zoom 8 (the game camera), full volume. The recipe is the i6 take: `--moves=lazarus_chop,hit --after=11 --shot=...` (`tools/take.sh`).
- He chops at 5.28 s and takes a hit at 9.88 s. He dies at 12.50 s, and the death clip runs to about 14.7 s.
- He lies dead for 2.5 s, then rises from about 17.2 s to 19.8 s with the shield on his arm and the axe back in his hand. After that he goes on into his graves and whirl.

## Part two, 23.9-62.4 s: turntable of all 18 clips
- Blender EEVEE with back faces culled and Lilith's lighting (video_l.py). Every clip plays at game speed under a slowly orbiting camera, with a short hold between clips.
- Each clip is labelled with its name and number. The order is idle, walk (x2), run (x3), charge, guard, block, chop, whirl, toss, graves, roots, burrow, emerge, roar, brace, hit, death, rise.
- Burrow ends, and emerge starts, with him under the floor, so those frames show the empty floor.
- Lilith's turntable script was made generic (`GID=lazarus`). The camera is wider than Lilith's medium close-up (DIST 5.4, TGT_K 0.8, EYE_UP 0.6) so the shield and axe stay in frame.

## Tools
`tools/turntable.py`, `tools/label.py`, `tools/take.sh`, `tools/assemble.sh`. The same scripts are in `LIVE_lazarus/tools`.

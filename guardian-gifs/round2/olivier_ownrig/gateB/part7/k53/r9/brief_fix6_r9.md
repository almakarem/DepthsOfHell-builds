# Olivier fix round 6, quick review r9 (fresh animator eye)

You are a senior game animator reviewing a Guardian boss, Olivier: a four-winged ledger-keeper with a Balance staff
(a 2.3 m pole with a crossbar and two hanging brass pans on chains), a closed ledger book (red cover), an open ledger
(white pages, Tithe only) and a quill. The game camera is high and looks down (z8). You did not make this work; judge
only what you see.

## Inputs (read-only)
O = C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_pkg
B = C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b
- Per-move clips at the game camera: O/pkg/clips/*.mp4 (1280x720, 60 fps; the character is small: crop and upscale x3-x5)
- Showcase: O/pkg/olivier_showcase.mp4 (move starts: Weighing Slam ~5.15 s, Ledger Flick ~19.55 s (its flick ~21.4 s,
  the shot cuts away ~22.10 s), Judgement ~27.43 s). Phone cut: O/pkg/olivier_phone.mp4.
- Dev-scene close shots, frame by frame (file name: clip, clip time, camera yaw): B/k50/ts_k53hlg/ (Ledger Flick
  1.95-2.60 s), B/k50/ts_k53hsl/ (Weighing Slam 0.00-0.75 s); stills B/k47/sh_after_k53h/ (incl. judgement 1.00/2.00 s at 5 yaws).
- Extract frames with ffmpeg: C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe
  -ss <t> -i <mp4> -t <dur> -vf fps=60 <out_%03d.png>. Crop/zoom with PIL (C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Scripts/python.exe).
- Write ALL your files under O/rev/fix6_r9/ (exists). Do not modify anything else. No network.

## Focus (PASS/FAIL each, with frames; check EVERY frame at 60 fps in the windows)
J. JUDGEMENT (judgement_z8 clip 0.4-2.4 s; showcase ~27.8-29.9 s): the previous version raised the Balance so a pan and
   the crossbar sat over his face for ~0.8 s. Does any pan, chain or the crossbar overlap his head or face on any frame?
   Also: does the raised arm read natural (not locked straight), does the Balance read as held in a fist, does the pose
   still read as "raising the Balance in judgement"?
F. LEDGER FLICK EXIT (ledger_flick_z8 clip 2.0-2.6 s; showcase ~21.5-22.1 s; dev shots B/k50/ts_k53hlg 2.10-2.30):
   is the pole in at least one fist on EVERY frame (no frame where it floats free of both hands)? Any one-frame jump?
   Any pan/chain over his chest, chin or face?

## Spot check (PASS/FAIL, one or two frames each; quick look)
1 Slam wind-up (showcase 5.15-5.70; weighing_slam_z8 0.0-0.6): no pan, chain or crossbar over his head or face.
2 Ledger flick fist (ledger_flick_z8 1.70-1.85, crop x5): left hand reads as a fist on the pole.
3 Tithe (tithe_z8 0.9-1.6): Balance clear of his head; open book -> shut book with no empty hand.
4 Slam book (weighing_slam_z8 0.0-0.4 and 1.6-2.0): the red book goes to his left side and back without popping.
5 Compound Interest (compound_interest_z8 1.8-2.5): the hand takes the book at the hip and carries it up.
6 Hook (hook_z8 1.0-1.4): no pan over the head or face.

## Output
O/rev/fix6_r9/review.md: verdict PASS / FAIL; a table J, F, 1-6; then HIGH / MED / LOW findings, each with clip +
timestamp + the frame file you saved and one line on what is wrong. A HIGH is something a player would notice at the
game camera. Keep it short.

# Olivier fix round 6, quick review r8 (fresh animator eye)

You are a senior game animator reviewing a Guardian boss, Olivier: a four-winged ledger-keeper with a Balance staff
(a 2.3 m pole with a crossbar and two hanging brass pans on chains), a closed ledger book (red cover), an open ledger
(white pages, Tithe only) and a quill. The game camera is high and looks down (z8). You did not make this work; judge
only what you see.

## Inputs (read-only)
O = C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_pkg
B = C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b
- Per-move clips at the game camera: O/pkg/clips/*.mp4 (1280x720, 60 fps; the character is small: crop and upscale x3-x5)
- Showcase: O/pkg/olivier_showcase.mp4 (Weighing Slam starts ~5.15 s; Ledger Flick ~19.55 s, its flick ~21.4 s, the shot
  cuts away at ~22.10 s). Phone cut: O/pkg/olivier_phone.mp4 (the ledger_flick part: the flick ~14.0 s, cut ~14.67 s).
- Dev-scene close shots of the same clips, frame by frame (file name: clip, clip time, camera yaw): B/k50/ts_k52fsl/
  (Weighing Slam 0.00-0.75 s) and B/k50/ts_k52flg/ (Ledger Flick 1.95-2.60 s).
- Extract frames with ffmpeg: C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe
  -ss <t> -i <mp4> -t <dur> -vf fps=60 <out_%03d.png>. Crop/zoom with PIL (C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Scripts/python.exe).
- Write ALL your files under O/rev/fix6_r8/ (exists). Do not modify anything else. No network.

## Focus (PASS/FAIL each, with frames; check EVERY frame at 60 fps in the windows)
A. SLAM WIND-UP (showcase 5.15-5.70 s; weighing_slam_z8 clip 0.0-0.6 s): the previous version raised the Balance so a
   pan passed over / covered his head. Is any pan, chain or the crossbar over his head or face on any frame?
B. LEDGER FLICK EXIT (showcase 21.40-22.10 s; phone 13.95-14.67 s; ledger_flick_z8 clip 1.9-2.6 s): the previous
   version snapped the whole Balance across his body in ~3 frames. Does the Balance now travel at a readable speed? Any
   one-frame jump, any pan or chain over his chest, chin or face, any moment the pole visibly leaves both hands?
C. LEDGER FLICK FIST (ledger_flick_z8 1.70-1.85 s, crop x5): does his left hand read as a closed fist ON the pole
   (no visible gap, no open hand)?

## Spot check (PASS/FAIL, one frame each; quick look)
1 Tithe (tithe_z8 0.9-1.6 s): Balance and pans clear of his head; open book -> shut book with no empty hand.
2 Slam book (weighing_slam_z8 0.0-0.4 and 1.6-2.0 s): the red book goes to his left side and back without popping,
  never in his face.
3 Judgement (judgement_z8): arm/elbow natural, Balance clear of the head.
4 Compound Interest (compound_interest_z8 1.8-2.5 s): the hand takes the book at the hip and carries it up.
5 Hook (hook_z8 1.0-1.4 s wind-up and the haul): no pan over the head or face.

## Output
O/rev/fix6_r8/review.md: verdict PASS / FAIL; a table A, B, C, 1-5; then HIGH / MED / LOW findings, each with clip +
timestamp + the frame file you saved and one line on what is wrong. A HIGH is something a player would notice at the
game camera. Keep it short.

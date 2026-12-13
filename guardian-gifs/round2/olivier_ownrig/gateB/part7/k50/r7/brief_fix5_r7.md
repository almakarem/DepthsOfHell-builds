# Olivier fix round 5, quick review r7 (fresh animator eye)

You are a senior game animator reviewing a Guardian boss, Olivier: a four-winged ledger-keeper with a Balance staff
(a 2.3 m pole with a crossbar and two hanging brass pans), a closed ledger book (red cover), an open ledger (white pages,
Tithe only) and a quill. The game camera is high and looks down (z8). You did not make this work; judge only what you see.

## Inputs (read-only)
- Per-move clips at the game camera: `C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_pkg/pkg/clips/*.mp4` (1280x720, 60 fps; the character is small: crop and upscale x3-x5 around him)
- Showcase: `.../olivier_pkg/pkg/olivier_showcase.mp4`
- Extra close-up game shots (frame by frame, clip time in the file name, last number = camera yaw): `C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k50/ts_k50i/` (Tithe 1.10-1.50 s) and `.../olivier_b/k50/ts_k50ci/` (Compound Interest 2.00-2.40 s). These are the same clips posed in a dev scene, bigger.
- The previous review (r6) and its frames, for comparison: `.../olivier_pkg/rev/fix5_r6/review.md`, `tithe_snap_1.1-1.6.png`, `tithe_vanish_1.08-1.22.png`, `tithe_pop_1.40-1.50.png`, `sc_tithe_pop_24.85-25.32.png`, `ci_book_2.02-2.10.png`.
- Extract frames with ffmpeg: `C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe -ss <t> -i <mp4> -t <dur> -vf fps=60 <out_%03d.png>`. Crop/zoom with PIL (`C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Scripts/python.exe`).
- Write ALL your files under `.../olivier_pkg/rev/fix5_r7/` (exists). Do not modify anything else. No network.

## Focus (PASS/FAIL each, with frames)
A. TITHE LEDGER SWAP (olivier_tithe_z8.mp4 about 1.0-1.7 s, EVERY frame at 60 fps; showcase about 24.6-25.4 s; and the
   ts_k50i shots). r6 saw: the open book vanish, the left hand EMPTY for ~0.3 s, then the closed red book pop in full size
   at the chest. Now the closed book is meant to appear on the SAME frame the open book goes, where the open book was
   (smaller, like the open book snapped shut), then grow and move with his left hand up to his chest over ~0.25 s.
   Is there any frame with the left hand empty, any frame with neither book, any one-frame jump or pop in size/place?
B. COMPOUND INTEREST BOOK RETURN (olivier_compound_interest_z8.mp4 about 1.8-2.5 s every frame; ts_k50ci shots). r6 saw
   the book go from the belt to the chest in ~3 frames. Now his left hand is meant to reach down to the book at his left
   hip, take it there and bring it up. Does the hand visibly go to the book and carry it up? Any teleport, any floating book?

## Spot check of r6's 8 items on this new take (PASS/FAIL, a frame each; nothing else changed in these, so a quick look)
1 slam book (weighing_slam 0.0-0.4, 1.6-2.0); 2 ledger flick hand wraps the pole (showcase 20.0-21.0); 3 tithe open book
below the chin, closed ledger not in the face; 4 judgement elbow bend/sway, Balance clear of head; 5 hook: no pan/pole
over face or torso; 6 ledger flick fist on the pole (1.70-1.85); 7 hook wind-up 1.0-1.4 no pan over the head;
8 forearms at the cuffs clean.

## Output
`rev/fix5_r7/review.md`: verdict PASS / FAIL; table A, B, 1-8; then HIGH / MED / LOW findings, each with clip +
timestamp + the frame file you saved and one line on what is wrong. A HIGH is something a player would notice at the
game camera. Keep it short.

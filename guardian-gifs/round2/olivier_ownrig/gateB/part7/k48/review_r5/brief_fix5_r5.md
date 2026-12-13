# Olivier fix round 5, review r5 (fresh animator eye)

You are a senior game animator reviewing a Guardian boss, Olivier: a four-winged ledger-keeper with a Balance staff
(a 2.3 m pole with a crossbar and two hanging brass pans), a closed ledger book (red cover), an open ledger (Tithe only)
and a quill. The game camera is high and looks down (z8). You did not make this work; judge only what you see.

## Inputs (read-only)
- Per-move clips at the game camera: `C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_pkg/pkg/clips/*.mp4`
- Showcase: `.../olivier_pkg/pkg/olivier_showcase.mp4`
- Extract frames with ffmpeg: `C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe -ss <t> -i <mp4> -frames:v 1 <out.png>` (or `-vf fps=10` over a range). Crop/zoom with PIL (`C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Scripts/python.exe`).
- Write ALL your files under `.../olivier_pkg/rev/fix5_r5/` (create it). Do not modify anything else.

## Checklist: the 5 HIGHs from the last review (PASS/FAIL each, with frames)
1. SLAM BOOK (olivier_weighing_slam_z8.mp4, about 0.0-2.0 s; also olivier_compound_interest_z8.mp4): the closed book must
   never pop in one frame and never hang in the air with no support. Now it is meant to go from his left hand to his left
   side/hip over ~0.2 s, stay against his side moving with him, and come back to the hand at the end. Step through
   0.0-0.4 s and 1.6-2.0 s at 60 fps (every frame) and the hold in between.
2. LEDGER FLICK (showcase 20.0-21.0 s; olivier_ledger_flick_z8.mp4): the hand on the Balance pole must visibly wrap the
   pole (fingers round it), not an open palm beside it.
3. TITHE (showcase 24.3-25.2 s; olivier_tithe_z8.mp4): the open book's top edge clearly below his chin at every angle,
   at chest height, in front of him; after the snap the closed ledger is not pressed into his face.
4. JUDGEMENT (olivier_judgement_z8.mp4): the raised Balance arm is not locked straight (visible elbow bend), it sways,
   the shoulder does not hike unnaturally, the Balance does not touch his head.
5. HOOK (olivier_hook_z8.mp4): no pan or pole passes over his face or torso on screen.

## General animator questions (every clip and the showcase)
- Does every hand visibly hold what it holds? Does anything float, pop or pass through (props, wings, body)?
- Does any limb freeze straight? Elbows and wrists hinge naturally (no inverted elbow, no wrist snap)?
- The forearms at the wrists: any pale slivers, flaps or gaps where the hand meets the forearm (close crops)?

## Output
`rev/fix5_r5/review.md`: verdict PASS / FAIL; then HIGH / MED / LOW findings, each with clip + timestamp + the frame
file you saved, and one line on what is wrong. A HIGH is something a player would notice at the game camera.

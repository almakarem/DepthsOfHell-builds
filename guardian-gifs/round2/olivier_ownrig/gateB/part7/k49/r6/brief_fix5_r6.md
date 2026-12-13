# Olivier fix round 5, review r6 (fresh animator eye)

You are a senior game animator reviewing a Guardian boss, Olivier: a four-winged ledger-keeper with a Balance staff
(a 2.3 m pole with a crossbar and two hanging brass pans), a closed ledger book (red cover), an open ledger (Tithe only)
and a quill. The game camera is high and looks down (z8). You did not make this work; judge only what you see.

## Inputs (read-only)
- Per-move clips at the game camera: `C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_pkg/pkg/clips/*.mp4`
- Showcase: `.../olivier_pkg/pkg/olivier_showcase.mp4`
- Extract frames with ffmpeg: `C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe -ss <t> -i <mp4> -frames:v 1 <out.png>` (or `-vf fps=10` over a range). Crop/zoom with PIL (`C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Scripts/python.exe`).
- Write ALL your files under `.../olivier_pkg/rev/fix5_r6/` (create it). Do not modify anything else.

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
6. LEDGER FLICK grip at the game camera (olivier_ledger_flick_z8.mp4 0.4-2.2 s, worst spot last time 1.70-1.85 s;
   showcase 20.0-21.0 s): last review saw a steady 4-6 px gap between the left knuckles and the pole, the pole standing
   beside the hand. Is the fist now ON the pole (no gap, the pole through the fist)?
7. HOOK wind-up/haul (olivier_hook_z8.mp4 1.0-1.4 s, last time 1.20-1.25 s): last review saw the upper pan cross his
   forehead and headband for ~3 frames. Does any pan now cover his head or face?
8. FOREARMS AT THE CUFFS (close crops of every clip, especially Judgement and Tithe, and both hands): last time the skin
   forearm stuck out of the sleeve cuff as ragged, torn-looking skin flaps wider than the wrist. Any flap, torn edge,
   gap or see-through where the hand meets the sleeve?

## General animator questions (every clip and the showcase)
- Does every hand visibly hold what it holds? Does anything float, pop, pass through or look torn (props, wings, body)?
- Does any limb freeze straight? Elbows and wrists hinge naturally (no inverted elbow, no wrist snap)?
- Also note (MED if seen): a pan hanging in front of his chest in the slam recovery (~1.75-1.88 s); the Tithe crossbar
  across his torso after the snap (~1.2-1.4 s); the Judgement upper pan at his ear (~2.0-2.4 s).

## Output
`rev/fix5_r6/review.md`: verdict PASS / FAIL; the checklist table (items 1-8, PASS/FAIL with frames); then HIGH / MED /
LOW findings, each with clip + timestamp + the frame file you saved, and one line on what is wrong. A HIGH is something a
player would notice at the game camera.

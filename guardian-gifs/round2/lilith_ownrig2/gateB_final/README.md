# Lilith gate B on the final rig r141 (short torn sleeve). All pages, video and six views below are rendered on r141; clips identical to r137 (byte-for-byte). Older notes in this README mentioning r137/r136 refer to earlier renders of the same clips.

The clips are on `lilith-clips` 06eeeb6, with events in fdb49c3. The rig is tripo-rigs 4e88e0d (r137).

- **Bake:** all 16 clips were baked with CAPWARN on, and no joint went past its cap. The r137 bake is byte-identical to the r136 bake, because the clip code did not change between the two rigs.
- **Tests:** the nine tests pass, with the clips and rig in assets.
- **r138:** the two back-view mantle tears you found on A6 are being fixed as r138. The clips will not change, but these pages were rendered on r137 and r136.

## Prop gate, every 60 fps frame (`prop_gate_60fps.json`)

The prop gate reads each frame twice, because a held prop could lag one frame behind. The 60 fps fix and this double read are on tripo-rigs.

| clip | frames | crossings (all regions, all frames) | min staff to head (m) | min left forearm to hair lock (m) | min book to own forearm (m) |
|---|---|---|---|---|---|
| ashstep | 61 | 0 | 0.346 | 0.138 | 0.025 |
| ashstep_in | 61 | 0 | 0.330 | 0.150 | 0.026 |
| block | 37 | 0 | 0.345 | 0.140 | 0.027 |
| book | 97 | 0 | 0.296 | 0.096 | 0.022 |
| brew | 79 | 0 | 0.323 | 0.086 | 0.026 |
| charms | 79 | 0 | 0.315 | 0.088 | 0.018 |
| death | 145 | 0 | 0.327 | 0.109 | 0.025 |
| hit | 28 | 0 | 0.341 | 0.176 | 0.027 |
| idle | 241 | 0 | 0.323 | 0.190 | 0.040 |
| pages | 85 | 0 | 0.312 | 0.067 | 0.015 |
| pyre | 91 | 0 | 0.346 | 0.237 | 0.025 |
| roar | 127 | 0 | 0.346 | 0.109 | 0.021 |
| run | 30 | 0 | 0.460 | 0.200 | 0.040 |
| skycurse | 133 | 0 | 0.346 | 0.132 | 0.021 |
| twigs | 79 | 0 | 0.346 | 0.219 | 0.025 |
| walk | 49 | 0 | 0.298 | 0.191 | 0.040 |
Every clip has 0 crossings on every frame.
- The closest the staff comes to her head is 29.6 cm (book).
- The closest the left forearm comes to the hair lock is 6.4 cm (pages).
- The book never enters her forearm (minimum 1.5 cm, pages).

What changed from the earlier bake:
- Every casting hold now keeps the book cover-out, as the carry does. It had swung through her forearm in book, brew, charms, pages, roar and skycurse.
- Brew's back swing and skycurse's gather were moved clear of the cuff.
- The walk's staff now passes 29.8 cm from her head (it was 25.5 cm).

## Frames per clip (`frames/`)

Every 8th frame of every clip from the front, side (her right), back and game camera, in 500 px tiles. Back faces are culled. The death has its own set below.

What I checked, and how:
- I looked at every clip on overview sheets.
- At full size I checked the death (every frame 70–100, every 4th 60–100, and the end) and every frame with the left upper arm forward past 80. Those are book 47–65, charms 45–48 and death 77–85, in `death/left_upperarm_fwd80_every_frame_3x_front_lside_game.jpg` (front, inner-left side and game, close on the forearm).
- At overview size I saw no pops, no crossings, no sleeve sheets and no floating pieces.
- The left-shoulder twig leaf that floated off the mantle (death 77–85, charms 45) was fixed in r137 (twig_cluster). The fwd-80 page was rendered on r136, before that fix.

## Death (`death/`)

These pages were rendered on r136. The clip is identical on r137.

- `death_every4_60-100_and_143_front_side_back_game.jpg`, `death_every_frame_70-100_side_game.jpg` and `death_curves_hips_head_feet.png` (r137).
- **Hips lead the fall:** the head passes its halfway mark at frame 86 (1.18 m), when the hips are at 0.607 m, under the 0.625 m target.
- **No rise before landing:** before landing, the hips rise only 0.6 mm (frames 8–10, the let-go) and the head does not rise at all. After landing the hips settle 8 mm and the head 7 mm.
- **Trunk:** it curls sideways into a C, with the head tucked to the landing shoulder at frames 76–88. In the front view, feet-to-head is no longer one straight line.
- **Feet and end pose:**
  - The feet stay down until the hip lands.
  - The end pose has hip 29° and knee 58°, inside her caps (30 and 60), as you decided.
  - The shape by the hood is her left hand.
- **Floor event:** the floor event now fires at frame 91. The hips touch at 92 and reach their lowest at 93. The rule changed from 4 cm to 1.5 cm above the lowest point.

## Sound events (`data/guardian_events/lilith.json`)

These were read again from the new clips. Event kinds changed in 6 clips, compared with the old file from 355ad74, many rounds back:

| clip | change |
|---|---|
| ashstep_in | lost its whoosh |
| brew | lost cloth and both step_r; it keeps step_l at 0.6 |
| death | gained cloth at 1.48; one body floor at 1.52 (was four); staff floor 0.28, drop 0.30 |
| pyre | lost step_r |
| twigs | gained a scuff at 0.45 |
| walk | same kinds; the cycle phase moved (step_r 0.367, step_l 0.767) |

Other clips have small timing shifts only.

## AMSA's six rejected views (`six/`)

Each one was matched to package 1's review video by template match, score 0.86–0.94. Each is shown with AMSA's own picture first, then the package-1 frame, then the final rig at the same clip time, camera and crop.

| # | clip | time |
|---|---|---|
| 1 | twigs | 0.67 s |
| 2 | pages | 0.88 s |
| 3 | pyre | 0.48 s |
| 4 | pyre | 0.95 s |
| 5 | skycurse | 1.68 s |
| 6 | roar | 0.72 s |

All six use the close three-quarter camera, except roar, which uses the game camera.

What I see:
- The long sleeve is gone in every view, and the book is cover-out. The staff and arms read cleanly.
- **Still showing:** in 2, 3 and 5, a beige patch is still visible under her RIGHT armpit. It is the inside of the robe's armhole, painted in her arm's shaded tone (paint_lining). It is smaller than in package 1, but it is there, and it is likely part of what AMSA rejected. I am flagging it, not calling it fixed.

## Videos

- `lilith_final_review_30fps.mp4`: every clip at game speed. The game camera (the close three-quarter camera for attacks) is on the left and the front view on the right. Back faces are culled as the game draws them. Without culling, EEVEE showed the robe's inner lining through the bodice as grey patches, and the first render had that.
- `lilith_final_ingame.mp4` and `_zoom.mp4`: a real fight in the game, with sound (`--full_volume`). Moves: twigs, pages, charms, pyre, brew, hit, skycurse, book, ashstep, roar, then death. `lilith_final_ingame_sheet.jpg` shows 15 moments.

## Still open

1. The beige patch under her right armpit (six views 2, 3 and 5).
2. The two mantle tears from behind (A6 review). They are being fixed as r138, with a spot crop to follow.
3. A6 stretch items at fwd 90, all hidden behind the book or hair: front-armpit edge ×7.5, collar seam ×6, hollow under the arm ×6.2.

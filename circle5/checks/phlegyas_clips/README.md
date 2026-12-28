# Phlegyas (Guardian G5-3, the ferryman): his own clips, gate B

- **Game branch:** `c5-rig-phlegyas`. b16 is commit `ee352728`; the take-meter fix is commit `6067ea35`. Both are pushed.
- **Body:** `assets/characters/guardians/phlegyas/phlegyas_tripo.glb`, md5 `dfb3b38d140e878ba3f961cf0235aff2` (gate A).
- **Clips:** `phlegyas_clips.glb`, build b16, md5 `6cd2d63b5d222a8f0c0588361ded4420`. They are imported at 60 fps with the optimizer off.
- **Pole:** `assets/models/guardian_weapons/fifth/phlegyas_pole.glb`, md5 `19153f3df1c130f598efbb7ccb1ae25a`.
  - The haft is thinned to 3.25 cm across, about its own bent centre line, by `tools/character_fit/phlegyas_clips/thinpole.py`.
- **Builder:** `tools/character_fit/gmoves_c5_phlegyas.py`.
- **Parse checks:**
  - g6 on b16: import 0 errors; tests ok 259, FAIL 0, SCRIPT ERROR 0.
  - g7 before the meter fix: import rc 0, 0 parse or script errors.
- **Co-op (g7):** c5_cross_coop + c5_gua_coop at memcap 15 --proc 5: ok 45, FAIL 0, SCRIPT ERROR 0, crash 0; peak 4.4 GB.

## What's here (everything below was looked at full size)

- **`pages/`:** Blender gate-B pages of b15f, textured and double-sided as in game.
  - Folders: `sh/` (shoulders and armpits), `hand/` (both hands on the pole), `fist/` (the closed left grip), `elb/` (elbows), `lo/` (hips, knees, feet), `land/` (the vault and death landings).
  - `grid/` holds the death every third frame, plus `grid_death_c90_*`.
  - The pages show the extreme frames and the whole death.
  - b16 changed only row and grumble (I checked the key logs: the other 11 clips have identical keys), so these pages also stand for b16.
- **`free/`:** b16 pages of the two clips with the free left fist (row, grumble), front and game camera.
- **`game/`:** the in-game take on Forward+ D3D12, springs live, own APPDATA, nothing saved, `--no-warmup`, 1280x720 at 60 fps.
  - `ride.mp4`: the Crossing ride (spared) at the real crossing camera.
    - It covers boarding, a climber, the push, an 8 s fight and the rowing.
    - Stills are in `ride_*.png`.
    - `ride_face.txt` gives the pole over his face for every frame.
  - `fight_game.mp4` (game camera), `fight_front.mp4` (yaw 0) and `fight_side.mp4` (yaw 90) show idle, walk, sweep, vault, tow, ram and die.
    - `*.events.txt` gives the frame where each move starts, and the hit frame where its wind-up ends.
  - `md5.txt`: the take ran on the body, clips and pole above.
- **`stills/`:**
  - Crops from the take:
    - `stern_zoom.jpg`: board, push, fight and row at the crossing camera, 2.5x.
    - `game_zoom.jpg`: idle, sweep wind-up, sweep hit and tow at the game camera, 3x; wrist bands and armpits.
    - `vault_hit_close.jpg`, `vault_land_game.jpg`: the vault landing against the hero's damage flash.
    - `*_sheet.jpg`: overview sheets.
  - Blender before/after renders:
    - `b16_before_after.jpg`: the free fist.
    - `b14_wide.jpg`, `b16_wide.jpg`: wide game view.
    - `b16_row.jpg`, `b16_grm.jpg`: side view of row and grumble.
- **`checks/`:** the numeric gate over every frame of b16 (`b16_gate.log`, `b16_check.json`) and the arm table (`b16_arm.log`, `b16_arm.json`).

## Numbers

- **Bake gate b16:** REFUSED [], FAILED [], PIN SHORT 0. Every key is inside the caps: knee 90, hip forward 45, wrist 35.
- **Pole against the hull, every frame:** 0 frames in.
  - Least clearance: row 0.075 m, grumble 0.134 m.
  - Right boot inside the rim: row 0.278 m, grumble 0.323 m. Body to the hull wall: 0.12 / 0.165 m.
- **Skull iron:** least gap is 59 cm in the roar and 68.8 cm in the vault.
- **Grip:**
  - The haft centre is within 1 cm of the left grip point at f20/f40 on every pole clip.
  - The left fingers close on the 3.25 cm haft.
- **Free left fist (row, grumble), every frame:**
  - 0 hand verts inside his coat or skin: row 0/145, grumble 0/133.
  - 0 chain or hook through the fist: row 0/145, grumble 0/133.
  - Idle, walk and run also read 0 on the same test.
  - Elbow bend 40-43 deg; the fist trails the chest by 3 frames.
- **Feet:**
  - No slide in any clip, except kneel at 0.38 cm.
  - Hover: death 5.2 mm on 1 frame; vault 7.7 mm, over 5 mm on 10 frames.
- **Pole over his face at the real crossing camera (in-game take):** 1431 frames measured, 0 with any face point covered, worst 0.0%.
  - The least gap from the haft edge to the face is 7.9 px at 720p, at frame 311.
  - The Blender wide 45-degree view puts the pole top on his face at row f20/f80, but the real crossing camera does not.
- **Vault hit:** he lands at movie frame ~806-808 and the hero's damage flash shows at 810. That is the wind-up end at 768 plus the 0.7 s air, so the hit and the damage agree within about 2 frames.
- **Take memory (memcap 5, `--no-warmup`):** ride 3.5 GB, fight 4.1 / 3.9 / 3.9 GB. Everything ran with rc 0, SCRIPT ERROR 0 and parse 0.

## Open points (accepted as good, not perfect)

1. **Thumb daylight ring:** on the closed free fist a ring of daylight shows between the thumb and the index. It is visible in close-up only, not at the game camera.
2. **Fore-aft sway lead:** the free fist's fore-aft sway leads the chest by about 10 frames (5.2 cm against the chest's 1.4 cm). The vertical motion trails correctly by 3 frames. The lead is small.
3. **Roar f40 front finger fan:** this is the mesh's own finger spread.
4. **Death settle:** the body settles 1.4 cm after landing (f91-92, then lands f93-96). It does not show at the game camera.
5. **Kneel foot slide:** 0.38 cm.
6. **Vault hover:** 7.7 mm, on 10 frames.
7. **Takes are 720p:** Movie Maker records the project viewport, 1280x720, so the takes are not 1080p.
8. **Vault f54, hands read open:** at f54 the gate-B close-up shows both hands looking open, with the pole across the palm. The fingers are keyed closed in all 229 frames of the vault and never change: the mean finger angle stays 86 deg (left) and 78 deg (right).
   - `stills/vault_hands_f40_66.jpg` steps through f40-66 every 2 frames at the game camera, right hand on top and left below. The fingers wrap the haft in every frame.
   - The open look comes from the close camera on the palm side during the plant, about f52-56 (5 frames or fewer), where the curled fingertips sit behind the haft.
   - Close-up only. A deeper curl at the plant is for the next touch-up; no rebake now.
9. **Roar f96/f98, back:** two small dark diamond spots show on the coat's lower back, just above the belt, about 0.1 m each side of the spine. They are not there at f79/f80.
   - They are a poke-through, not paint. He is one Tripo shell, coat and shirt together. While he hunches (f87-f104) an inner-layer triangle (tri 25215) that sits about 1.2 cm under the coat at rest comes up to the surface. A lining triangle facing forward (tri 14452) also turns into view from behind and draws its dark back face.
   - Close-up only: it is on his back, only while he hunches, a few pixels at the game camera. No rebake.

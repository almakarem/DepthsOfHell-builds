# Malakar bite, round 3: the left-elbow lobe

Branch `malakar-bite` @ f1a10d5 (DepthsOfHell). NOT merged into tripo-rigs: waiting for the coordinator's review.
Before = ff0b2ad (the set the reviewer looked at, `review/malakar_bite2`). After = f1a10d5.

## What changed
The reviewer found that the deeper bite folded his left elbow on chop f61 and execute f67 into a pointed bicep lobe with a hard crease.
- **Cause:** the bite pass raised the fists by arm IK, which bent the left elbow up to 68 degrees. Before the bite pass, the arm was straight (-15) on every frame.
- **Fix (pose only, in the clip bake, no rig change):** on each hold frame, both upper arms turn about the line through his two shoulder joints.
  - Arms and axe turn as one rigid piece, so the grip holds and neither elbow bends.
  - The angle is found by bisection so the edge sits 4.5 cm into the floor.
  - The turn eases in and out over 8 frames.
  - It turns at most 17 degrees. In the game view the axe lands a little nearer to him.
- `MK_BITE_MODE=body` keeps the earlier body-shift try (17be8e2), which spread the depth from 0 to 15 cm and was not used.
- Changed clips: march, chop, execute. The other 13 clips are unchanged: the axe's lowest point differs by 0.0 cm on every frame.

## Items
| # | Item | Status | Proof |
|---|------|--------|-------|
| 1 | Left-elbow fold/lobe, chop f61 | **FIXED** | `pages/00_left_elbow_chop61_execute67_before_after.jpg`; `pages/chop_3_upper.jpg`. Left elbow is -15 (straight) on every frame f50-100, the same as before the bite pass (ff0b2ad reached 54). Data: `data/left_elbow_*.json` |
| 2 | Left-elbow fold/lobe, execute f67 | **FIXED** | Same page, plus `pages/execute_3_upper.jpg`. Elbow is -15 on every frame f55-115 (ff0b2ad reached 52). March: -15 on f45-75 (ff0b2ad reached 68). |
| 3 | Bites 3-6 cm into the floor | **KEPT** | Edge depth: march f54 4.6 cm, hold 4.4-4.6 cm; chop f61 4.4 cm, hold f61-96 4.4-4.6 cm; execute f66 4.6 cm, hold f66-113 4.3-4.6 cm. Never deeper than 4.6 cm. Data: `data/axe_low_cm_per_frame_after.json` (cm, 60 fps) |
| 4 | Approved look: bites outside the right foot | **KEPT** | `pages/*_4_lower.jpg`. The legs and feet are identical to before, and the blade lands outside the right foot. |
| 5 | Approved look: sweep wind-up past the right side | **KEPT** | Sweep is unchanged (0.0 cm difference on every frame). |
| 6 | Death axe lands once and lies still | **KEPT** | Still from 0.68 s, lowest point 0.5 cm (bake log; death unchanged). |
| 7 | Fist path through the bite | **Better than before** | Largest frame-to-frame jump of the right fist in the hold: ff0b2ad had 13-18 cm jitters (chop f88-93, execute f102-106). Now 0.1-4 cm, close to the pre-bite clips. |
| 8 | Bicep shape on the straight left arm (a sculpted ridge from the Tripo mesh) | accepted minor | It is visible only in 0.9 m crops and is the same as on the pre-bite clips. It is not a fold. |
| 9 | Impact recoil of the arms on the hit frame (march f55, up to 12 degrees over 2 frames) | accepted minor | The edge stops at 4.5 cm while the clip's swing would carry it deeper, so the arms take up the stop. At the game camera it reads as the axe hitting the floor (`video/`). |

## Gates
- Bake: CAPWARN 0. Joint caps unchanged.
- 60 fps prop gate (`data/prop_gate_60fps.json`): 0 crossings on all 16 clips.
- Floor events were regenerated (data/guardian_events/malakar.json) and stay on the hit frames: march 0.90 s, chop 1.00 s, execute 1.10 s.
- Godot tests: 10/10 suites passed (350 ok, 0 fail): guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props.

## Pages (before | after; gate B of the changed clips)
- `*_1_z12.jpg` and `*_2_z8.jpg`: the game camera at zoom 12 and zoom 8, at the game's own pixel size at 720p (cropped around him), every 6th frame at 60 fps. Each pair is before on the LEFT and after on the RIGHT.
- `*_3_upper.jpg` and `*_4_lower.jpg`: medium close-ups of the whole upper body and the whole lower body (front, game and side views) on the bite frames. Before is above, after is below.
- `video/malakar_bite3_review_30fps.mp4` (and a 10 fps slow version): lit review of march, chop and execute, game camera next to a close three-quarter view.
- `video/malakar_bite3_ingame_zoom12.mp4` and `video/malakar_bite3_ingame_zoom8.mp4`: in-game takes with sound (guardian_fight, 1280x720, 60 fps), plus contact sheets.

## Own pass at the bar
I checked every page at full size:
- Game camera, zoom 12 and zoom 8: no lobe, no axe through the body, and the bites land in the same places.
- Upper-body close-ups: the left arm is straight through every hold, and the lobe is gone at every bite frame.
- Lower body: the same as before.
- In-game takes: the bites read cleanly with sound, and nothing at the bar showed.

Nothing new appeared in the full pass of the changed clips.

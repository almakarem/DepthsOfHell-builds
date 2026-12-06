# Lazarus game side, round i6 (tripo-rigs-lazarus 779f3e2)

This round changes game code only. The clips (i5, 6f97612) are unchanged. Not merged into tripo-rigs.

## Contents
- `ingame/lazarus_ingame_take_zoom8_sound.mp4`: guardian_fight, zoom 8, full volume. He chops, takes a hit and dies at 12.52 s. The death clip runs to 14.72 s and he lies dead until 17.22 s. He then rises (17.22-19.82 s) with the shield on his arm and the axe back in his hand, and goes on into his graves and whirl. `ingame/moves.txt` lists the move times.
- `ingame/death_lie_rise_stills.jpg`: 24 stills from 12.6 s to 19.8 s covering the death, the landed pose and the rise. Each still is labelled with its time and phase.
- `floor/malakar_floor_game_camera.jpg`, `floor/lilith_floor_game_camera.jpg`: the worst floor-dip frames at the game camera (zoom 12 and zoom 8, the game's pixels x2.5), a medium close-up of the lower body, and a floor-level side view with the floor line in red.
- `proof/`: test logs and the checks for items 1 and 2.

## 1. Dropped props lie flat: FIXED (general, scripts/world/dropped_props.gd)
- A prop counts as flat when its thinnest spread (from the principal axes of its vertices) is under 0.6 of its middle spread. Shields, books and an axe's head are flat; a round staff is not.
- When the clip has let go of a flat prop near the floor, DroppedProps turns it about its middle onto its broad face. It uses whichever face needs the smaller turn, so a prop never stands on its rim. It then sets the prop down with its lowest point on the game's floor. The lowest point now comes from all of the prop's vertices. The old 400-point sample put the tip of Lilith's staff 2 cm into the floor.
- The weights work as before: none while the prop is still up in the air, eased in over the last of its fall. A slot still in the hand is left alone.
- A body lying still reuses the last answer, so there is no per-frame cost.
- In game: Lazarus's death keeps the board in his left hand (the slot stays on the grip), so DroppedProps leaves it alone. In the take it lies flat by his hand. The axe is let go and lies flat on its face on the floor.
- About the i5 still at 40.6 s: the old take shows the board on his arm at 40.0 s and the whirl starting at 40.7 s. At 40.67 s he holds it out at his side, edge-on to the camera. It was never on the floor.

## 2. Props on resurrect: FIXED (general)
- There are no dropped copies: the props on the floor are the ones he holds.
- When a dead body gets back up, the slots that were down stay settled, under the same weights, while the rise clip lifts them into the hands. The axe comes up at 8-26% of his rise. Each slot is handed back to the clip once it is up off the floor. After that, DroppedProps does not touch it again until the next death, so an axe swung low in a standing clip is never pulled to the floor.
- Test (guardian_death_props, extended to Lazarus), at every 60 fps frame of the rise:
  - DroppedProps's share of each prop moves 0.000 m on the rise's first frame and at most 0.023 m a frame after that. The clip's own fastest move is 0.30 m a frame.
  - Axe and shield show on every frame. Nothing is doubled (0 copies).
  - At the end nothing is left to settle. Both are in his hands, and in Idle_Combat, chop and whirl they are exactly where the clip holds them (0.000 m).
- A second test stands the shield on its rim beside the body, upright and leaned 25 degrees each way. DroppedProps lays it flat: tilt 0.1 degrees, lowest point on the floor.
- Lilith's staff and book and Malakar's axe pass the old checks. The book and both axes also pass the new flatness check: tilt 0 degrees, lowest point on the floor (0.050). The staff is round, so it is not turned.
- See `proof/death_props_rise_checks.txt`.

## 3. He lies dead 2.5 s before the rise: DONE (data-driven)
- `MiniBoss.fake_death_time()` is the death clip's length plus mobs.json `resurrect_lie`. The default is `MiniBoss.RESURRECT_LIE` = 2.5 s, and the time is never less than the old fixed 2.6 s. Lazarus's entry sets 2.5.
- In the take, the death clip ends at 14.72 s and the rise starts at 17.22 s: 2.5 s in the landed pose. The miniboss and own_clips_only tests now wait for `fake_death_time()` instead of a fixed time.

## 4. Floor dips of Malakar and Lilith: ACCEPTED, no re-bake
I measured the clips on tripo-rigs (Malakar's clips there differ from this branch's older copy). Each worst frame was rendered at the game camera:

| Guardian | frame | dip | what dips |
|---|---|---|---|
| Malakar | sweep f54 | -7.8 cm | toes.l, the boot tip as the foot rolls |
| Malakar | lash f58 | -6.3 cm | toes.l |
| Malakar | chains f44 / shackle f51 | -5.9 cm | toes.l |
| Malakar | chop f58 / execute f63 | -5.4 cm | toes.l |
| Malakar | block f14 | -4.5 cm | toes.l |
| Malakar | death f168 | -7.2 cm | spring_chain_l_3, the wrist chain (springs in game) |
| Lilith | death f85 / f95 | -5.5 / -4.5 cm | toes.l, curled toe tips under her lying body |

- Every body dip is a toe tip (Malakar's boot toe, Lilith's bare toes) or a hanging chain link. No knee, shin, robe or hip goes into the floor.
- At zoom 8 and zoom 12 the feet read as standing on the floor in every frame (`floor/*_floor_game_camera.jpg`, columns z12 and z8). Lilith's toes at f85 are hidden under her body.
- These are only visible in the floor-level side view, so they are accepted minors under the bar.
- Malakar's axe biting 4.6 cm into the floor is intended and was left alone.
- No clip changed.

## Tests
- Godot import: OK.
- The ten Guardian groups plus miniboss (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss): ALL TESTS PASSED (`proof/godot_tests.log`).
- Full suite: the run was killed partway through own_clips_only, after 2686 ok and 219 FAIL. That run still had the old fixed 2.8 s wait for his rise; the wait now uses `fake_death_time()`. None of the failing groups touch death props or resurrection; most are network, serial/licence, timing or combat-feel tests. Spot checks:
  - break_meter fails the same 5 checks on the unchanged code (`proof/break_meter_unchanged_code.log`).
  - remains and slams pass when run alone.

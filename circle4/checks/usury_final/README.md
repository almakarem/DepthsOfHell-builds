# Madame Usury: final showcase (4-4, floor index 21), bake k13

Branch `tripo-rigs-usury`, commits 6c6f6c9e (round C) and 5b0931be (showcase staging flags).

## The take

- Recorded in game on her own floor (seed 52). 60 fps with audio, zoom 8.
- The hero is hidden from the first frame (`--hide_hero=all`).
- Normal game lighting: no fill light and no `--light`.
- Loot is off (`--no_loot`, the same showcase-only flag as on the Calf's branch).
- She starts 0.5 m from the 17.8 m open spot. A `regroup` cut before each move puts her back there, so no wall or prop stands between her and the camera.
- The hero waits 6 m away (`--gap=6`, 2.2 m for the swipe), so every cut opens with her full-speed chase.
- The blow for the hit uses `--hit_push=2`. Without it the game's poise-breaking blow launches her about 4 m into a wall nook, which is what happened in take sc1.
- Order:
  1. roar (fight open, with her loan seal)
  2. interest_bolts
  3. signed_contract
  4. collection_hands
  5. foreclose (6 s hold)
  6. ledger_swipe
  7. hit
  8. death

## Files

- `usury_showcase.mp4`: the whole take, 34 s, h264 + aac, 14 MB.
- `usury_showcase_contact.jpg`: each move at +0.1, +0.6, +1.2 and +2.0 s.
- `strip_<clip>.jpg`: 8 evenly spaced in-game frames of each of her 11 clips that play (crop round her).
- `chase_6frames.jpg`: the full-speed chase, every 3rd frame (one stride) at zoom 8, in the open.
  - `chase_6frames_consecutive.jpg`: the same chase, 6 consecutive frames.
- `timeline.txt`: move and clip times. mp4 time = fight time.
  - The take's stdout log lost its tail at exit. The last three moves (hit 26.33, regroup 27.95, death 30.15) come from the scenario's fixed waits; the movie ends 4.0 s after the death, as `--after` sets.
- `gate_*_k13.jpg`: the off-game gate pages for the run (every 3rd frame), the new hold loop, and the death f30-44.

## Round C fixes

1. **Foot slide in the chase.** She moved at 4.4 m/s while her clips covered about 1.3 m/s.
   - Her chase speed went from 105 to 55: 2.29 m/s, or 2.52 m/s with the loan refused.
     - Her blows reach 9-14 m (foreclose 99 m). Only the swipe is melee (3.4 m), so a slower chase does not starve her offence.
   - The run is quicker: 0.46 s cycle (was 0.56), stride +12%. Rule 1 still holds: hip 21.4, knee 26.2.
   - `mob_models.json` ground: run 0.9 -> 1.17, walk 0.37.
   - The full chase now plays the run at rate 1.47, inside its 1.5 clamp. Circling (1.13 m/s) plays it at rate 0.66.
   - Leftover slide at full chase: about 0.1 m/s on the left foot and 0.5 m/s on the right. That is under 1 px a frame at zoom 8 (was about 3 m/s).
2. **Foreclose hold.**
   - The ability now plays on from the strike (`hold_seek` 0.42) instead of restarting at the active phase.
   - For the rest of the 6 s hold she loops a new 2.4 s clip, `madame_usury_hold`: arm presiding, breathing, 1-2 degree drift.
   - No frozen frame: foreclose 16.25-18.18 s, then hold 18.20-23.02 s.
3. **Black silhouette at t7.50.** This was hers.
   - The refused-loan "HOW RUDE" flush multiplied her albedo by (0.5, 0.1, 0.05), which turns the dark green gown pure black.
   - It is now a warm flush (1.0, 0.62, 0.55).
   - The refusal is not staged in this take. This fix is checked in code only.
4. **Death hand in the gown.** The buckle's left upper arm is now carried out. The limb gate's hand_l>trunk (3.6 cm at f37) is gone.
   - What remains is arm_l>trunk from f97 on (2.8 cm), the same as k12: her arm lying across her body on the floor.

## Gates on k13

| Gate | Result |
|---|---|
| Rule 1 | 0 failing frames in every clip |
| Caps | 0 |
| Shoulder > 85 degrees | 0 frames |
| Face | 0 frames over 0.02 (run, hold) |
| Stocking at game views | walk, run and hit 0; death 12 frames, 28 px or less (as k12) |
| Seams | run 6.3 degrees (foot.r), walk 2.5, idle 0.6 |
| Hold curves | max step 0.2 degrees/frame |
| Dropped scroll | 0.004 m off the floor |

## Tests

- Full suite on 6c6f6c9e: about 52 failing checks.
  - The serial gate, license, crash reports, slams, launcher and coop/net checks fail the same way in the coordinator's own full logs. Run in isolation, the hero motion, room events, sins offer, olivier kit fx and slams groups pass.
- The full run also found a real regression of mine from gate B.
  - In `enemy.gd`, the springs-tune block had swallowed the stock-idle `anim.stop()` of every other Tripo Guardian.
  - That broke the vfx checks for Lilith, Lazarus, the Abbess and the Bell Ringer.
  - Fixed in commit "enemy.gd: the stock idle stopped again".
- After the fix, every group passes: vfx lilith, lazarus, abbess and bellringer, all her groups, fourth_circle_guardians and mobs, guardian_sounds, pan_springs and fourth_circle_coop. That is 824 ok, ALL TESTS PASSED.
- Her behaviour is unchanged by the fix: she has a tune, so her idle was always stopped. This take stands.

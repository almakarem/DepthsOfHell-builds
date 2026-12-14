# Gideon k28b — READY (the Oath sword turn plays whole in game)

k28b changes no clips, no mesh and no rests. Clips are still k28f (`gideon_clips.glb` md5 d8eee822) and the mesh is still fix12d (808bed79), so every k28 clip gate still holds. Changed in the game branch (commit aea48696):
- `scripts/enemies/gideon.gd`: rate holds (`held_rate`, `_apply_holds`).
- `data/test_mobs/gideon.json`: Oath `rate_holds: [[1.90, 2.15, 1.0]]`, with a comment.
- `tests/run_tests.gd`: one new check.

## What it does
The game plays Oath's third swing (clip 1.352 → 2.08, where the blow lands at 0.8 × 2.6 s) in one combo gap of real time. At the default wind-up that gap is 0.43 s, so the whole stretch played at 1.70x, and the sword turn at 1.92-2.07 went by in 6 frames.

`rate_holds` names stretches of clip time that must play at a fixed rate. While the wind-up is running, Gideon re-solves the clip rate every physics frame:
- **Before the hold:** the clip runs faster, at (clip still to play outside the hold) / (real time left − time the hold will take). At the default wind-up that is about 2.2x for 1.35-1.90.
- **Inside the hold:** the clip plays at 1.0x.
- **When only held clip is left before the blow:** the rate is (clip left) / (real time left), so the clip reaches the hit frac on the exact frame the blow lands.
- **After the blow:** the 2.08-2.15 tail plays at 1.0x too, then the post-blow 1.4x returns.

The wind-up clock (`_t`) is never touched, so damage, telegraphs and the blow's timing do not change. Clip events (data/guardian_events, including the 2.083 hit) follow the clip position, which still reaches about 2.08 on the blow.

Limit: if a shorter wind-up (enraged, or slowed by move_mult) would need more than 2.5x before the hold, the pre-hold stretch is capped at 2.5x. The rate inside the hold then rises just enough to land the blow on time, so the turn plays a little faster than 1.0x but never late.

`GIDEON_RATE_HOLDS=0` restores the k28 timing; the "before" takes used it.

## Frame counts (in game, z8, floor 12, seed 52, the refectory; frame_counts.txt from FIGHTLOG)
| | Frames with the clip in 1.92-2.15 (the sword turn) | Rate | Third blow after the Oath starts |
|---|---|---|---|
| k28 (no hold) | **9** (0.15 s) | 1.70x before the blow, 1.40x after | +1.650 s |
| k28b | **14** (0.233 s) | 1.0x (one 1.40 sample on the blow frame itself) | +1.650 s |

The counts are the same in the facing and front-right takes and for both Oaths in each take. The new test, run headless, counts 12 frames. It also checks that all three blows land on the wind-up clock (frames 46/72/98, due at 0.78/1.21/1.64 s) and that the clip is at 2.084 s on the third blow.

## Look at it
- `gideon_oath_turn_k28_vs_k28b.mp4`: left k28, right k28b, facing view on top and front-right below. It plays at in-game speed, then again at 0.25x.
- `takes/`: the same per view at in-game speed.
- `turn_tiles_f.jpg` / `turn_tiles_fr.jpg`: every frame of the turn, k28 | k28b.

Gideon's placement varies from run to run, so the paired takes show him at slightly different angles. Each pair is aligned on its own Oath clock, at the moment clip 1.70 is reached.

What I saw: in k28 the sword goes from raised to the cut in 3-4 visible frames. In k28b it rises and turns over his sword shoulder for about 8-9 frames, then cuts. It reads as a deliberate turn at z8 from both views.

## Consecrate 1.90 gauntlet blob
Left as LOW. In the z8 clip, magnified 3x (the k28 reviewer's crop), the fist is intact at 1.900-1.917 with the blade pointing end-on toward the camera. That is foreshortening, not a mesh or skin fault. At native z8 the hand is about 40 px and reads as a fist. The other k28 LOWs are also left.

## Tests
`tests --only=gideon`: ALL TESTS PASSED, 50 ok (49 + the new rate-hold check), 0 SCRIPT ERROR (tests.txt).

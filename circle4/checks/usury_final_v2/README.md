# Madame Usury: round D showcase (4-4, floor index 21), bake k17

Branch `tripo-rigs-usury`, commit b7635161, on top of 6c6f6c9e, 5b0931be and 7e739a57. The rig is unchanged (b20).

## What changed

1. **The flush no longer darkens her.**
   - Every path that tints her now goes through one warm lift, `FLUSH = (1.35, 1.1, 1.0)`. That covers the lapsed offer (`_offer_tick` calls `refuse_loan`), a blow during the offer (`_intake` calls `refuse_loan`) and her enrage.
   - Her enrage uses `MiniBoss.enrage_blush()`. That hunk is byte-for-byte the one from tripo-rigs-calf 77e8925f, and she overrides it to return `FLUSH`.
   - `refuse_loan` is her script's only other `blush()` call. No other `tint` or `albedo` call touches her.
   - Measured in this take (`flush_rgb.jpg`): mean RGB of the bluish gown pixels round her, the same box in every frame.

     | moment | before | flush | after |
     |---|---|---|---|
     | expiry (6.95 s) | 6.40 s: (11,15,31) | 6.95 s: (20,19,33) | 8.0 s: (8,11,26) |
     | refusal (27.85 s) | 27.6 s: (9,11,27) | 27.9 s: (16,15,28) | 28.8 s: (9,11,28) |

   - The round C flush took the gown to (8,2,9). Now it only warms and lightens, then fades back.
2. **Signed Contract wind-up.**
   - By about 0.25 s she swings the scroll up and holds it high out at her right, level across, chin up.
   - She holds it until 0.34 of the clip, then slams it down onto the seal at the cast frame (0.42).
   - The arm is raised sideways (out more than forward), so the 85° forward/overhead rule holds: rules.py reports sh>85 [] on both sides.
   - Two fixes after the first bake:
     - The face gate showed the raised arm hiding 42% of her face from the 3/4 game camera, so the arm was moved further out. Worst is now 0.04, under the 0.15 limit.
     - The slam had a 52° wrist snap in one frame, so the slam tweens now interpolate the keys' bone rotations instead of posing the arm again. Max step is now 13.6°.
   - See `gate_contract_k17.jpg` and `strip_contract.jpg`.
3. **Hit is a backward recoil.**
   - 1.0 s: torso and head thrown back and round, left arm flung up beside her head, scroll arm jerked down and out.
   - The hold runs about 0.2-0.5 of the clip and is lopsided (a slight drift). She then sways forward past upright and settles home.
   - In game, `on_hit` holds her in `recover` with velocity 0 for 0.8 s (0.48 s for a light flinch, which plays at 1.6x), at most once per 1.5 s so blows can't pin her.
   - Take log: `madame_usury_hit@0.10`-`@0.77` all `recover v=0.00`, for both blows.
   - See `gate_hit_k17.jpg` and `strip_hit.jpg`.
4. **Sleeve caps: NOT fixed.**
   - Untextured close-ups (`caps_closeup_untextured.jpg`) show what the flecks are. They are plates of a second, loose layer of Tripo's shell lying on the sleeve. When the arm is raised or spread they stand out of it, with hard edges that catch light.
   - Tried at rig level, each rebuilt and checked in close-ups:
     - b21/b26: Taubin shoulder correctives at 50-120°. Worse at the armpit.
     - b22-b25: re-texelling the sleeve head and the fused-arm walls, and the small uv islands. No visible change.
     - b27: weight smoothing (wsmooth) raised from 4 to 14. No change.
     - b29/b31/b32: making inner and outer layers ride one set of weights, by ray-cast and by spatial blending. Little change on one side, and new hanging sheets at the left armpit.
     - b30: deeper fused-arm tubes. No change.
   - None improved the game-camera look, so the rig stays b20 and the trial code was reverted.
   - `caps_gamecam.jpg` shows the caps at the game camera (pixels x2) at the roar, contract raise, hands, swipe and both hits. At zoom 8 they read as small dark ragged edges at the shoulder tops.
5. **Foreclose on camera.**
   - Its hold loop is cut in the mp4 from fight time 19.60 to 21.20 (`CUT` in `timeline.txt`).
   - It now shows the windup and cast (16.23-18.2) and about 2.4 s of the held foreclose.
6. **Death root slide.**
   - Her turn onto her side now finishes by the last tilt key (the hips' spin is complete at 64° of tilt), so after the hips land they only drop.
   - In the clip, after landing (f99) the hips move 0.07 rig units. Before, they swept about 0.9 rig units round her feet over about 15 frames once down.
   - In game: `dead v=0.00` throughout. See `gate_death_f80-156_k17.jpg` and `strip_death.jpg`.
   - The skirt (optional) is unchanged.

## main.gd (`guardian_fight` showcase scenario only; the game itself is unchanged)

From round C, kept:
- `--no_loot`: after `g.floor_index = f`, the same text as on the Calf's branch (`g.drop_loot = false`, `g.no_rewards = true`).
- `--hide_hero=all`: right after `var hide_hero := _flag("--hide_hero", "") != ""` it adds `if _flag("--hide_hero", "") == "all": player.visible = false`. The hero is hidden from the first frame, not only from the first cut.

Round D:
- `--hit_push` is renamed `--hit_shove` (flag name and comment only) in the `hit` move, after `g.on_hit(...)`: `g._push = hd.normalized() * float(_flag("--hit_shove", "0")); g._launched = false`. This keeps it apart from the Calf's `--hit_push`, which is a knock-back multiplier.
- A new move `loan_offer`, just before the `hit` move: `if id == "loan_offer" and g.has_method("offer_loan"):` it prints FIGHTLOG_MOVE, calls `g.offer_loan()`, waits `--offer_hold` (default 1.5 s) and continues. She lays the contract again, so the next `hit` (a real `take_hit`, which goes through `_intake`) refuses it on camera.

## The take (sd2)

- Args: `--mob=madame_usury --floor=21 --seed=52 --zoom=8 --open=4 --apart=1 --gap=6 --gap_ledger_swipe=2.2 --hide_hero=all --no_loot --full_volume --clear=all --face=long --hit_shove=2 --after=4.0 --moves=regroup,interest_bolts,regroup,signed_contract,regroup,collection_hands,regroup,foreclose,regroup,ledger_swipe,regroup,loan_offer,hit,regroup,hit,regroup`
- Order:
  1. roar, with the loan seal at the fight's open
  2. the offer lapses at about 6.9 s (the expiry flush)
  3. interest_bolts
  4. signed_contract
  5. collection_hands
  6. foreclose (trimmed)
  7. ledger_swipe
  8. loan_offer, then a hit that refuses it (the refusal flush and the hit recoil)
  9. a second hit (a clean recoil)
  10. death
- The chase speed is unchanged.

## Files

- `usury_showcase.mp4`: 36.9 s, h264 + aac, 15 MB, with the foreclose cut. `timeline.txt` gives each move's fight time and mp4 time.
- `usury_showcase_contact.jpg`: each move at +0.1, +0.6, +1.2 and +2.0 s.
- `strip_<clip>.jpg`: 8 in-game frames per clip.
- `chase_6frames.jpg`: the full-speed chase, every 3rd frame.
- `flush_rgb.jpg`: the expiry and refusal frames with gown RGB.
- `caps_gamecam.jpg`, `caps_closeup_textured_k13.jpg`, `caps_closeup_untextured.jpg`: the sleeve caps (item 4).
- `gate_hit_k17.jpg`, `gate_contract_k17.jpg`, `gate_death_f80-156_k17.jpg`: Blender gate pages. Columns are zoom 8, game pitch and silhouette.

## Gates (k17, every frame)

- rules: rule1 0, sh>85 none, elbow ok on every clip.
- face: contract worst 0.04. All other clips 0.
- stock game views: 0 on hit and death. Death was 12 frames at k13.
- seam, dprobe and keys: no new issues.
- limb: only the death's arm_l>trunk at 2.8 cm from f97, the same as k13.
- abgate's report crashed on the `hold` clip, which carries no scroll. This happened in k13 too. Its print is fixed in the gate script and it now runs every clip.

## Tests

- Before the hold change: own_clips_only, guardian_clips, joint_lock, guardian_death_props, clip_events, mob_models, guardian_tripo, held_stow, skinning, fourth_circle_guardians, fourth_circle_mobs, guardian_sounds, pan_springs, fourth_circle_coop and vfx_lilith/lazarus/abbess/bellringer: 824 ok, ALL TESTS PASSED (twice, k14 and k17).
- After the hold change: 813 ok, and fourth_circle_coop fails 2 checks ("the party goes down to 4-2 together", "Bob's hero stands on the host's floor"). Both are networked, with a `!peers.has(p_id)` error.
- It fails the same with round C's madame_usury.gd swapped back in, so it is not this change. It looks like the net test's environment.

# Lazarus, Second Circle Form (lazarus_chained): clips B_i2

The code is on tripo-rigs-lazchained (not merged):
- bab3d61: the enrage tint fix and the prop test fix
- 3630ed1: his voice and foley

The clips, the rig and the gate pages have not changed since clipsB (24a73d4), so no gate pages are re-sent. This round changes only game code, data, audio and one test.

## Contents
- `ingame/lazarus_chained_ingame_take_zoom8_sound.mp4`: a new take with sound. It is guardian_fight on the room's open floor (`--open=4`), at zoom 8, full volume and 60 fps. It runs every ability: sweep, cross, brand, tripwire, strangle, under/emerge, sealbreak and cyclone. Then a hit, the death at 36.82 s, the 2.5 s lie, and the rise at about 41.4 s. `ingame/moves.txt` lists the move times.
- `ingame/death_lie_rise_stills.jpg`: 24 stills, one every 0.4 s, from 36.7 s to 45.9 s.
- `ingame/rise_closeup_stills.jpg`: 12 stills, one every 0.25 s, from 41.0 s to 43.75 s.
- `ingame/abilities_stills.jpg`: each move 0.6 s and 1.1 s after its start.
- `proof/tests_12_groups.txt`: every check in the 12 groups.
- `proof/prop_test_bisect.txt`: the timing runs behind item 2.

## Items
1. **Red body after the rise: FIXED (all Guardians).**
   - Cause: `MiniBoss._enrage()` called `model.tint(..., glow (0.7, 0.05, 0.02), energy 1.4)`. That put a red emission on every body surface for the rest of the fight. It added unshaded light over the texture, so the body read flat bright red.
   - Lazarus, chained, enrages when he rises (`_rise_again` -> `_enrage`), which is why it showed from 41.45 s on.
   - The same code runs for every Guardian that enrages at half health. That is Lazarus, Lazarus chained, Lilith, Malakar, Isaac and Evelyn, and every other Guardian that runs on MiniBoss. All of them glowed. One fix covers them all.
   - Fix: a new `CharacterModel.blush(color, time)`.
     - It multiplies each surface's own colour by a dark blood red (0.62, 0.2, 0.17).
     - The surface stays lit and shaded. There is no emission and no unshaded mode.
     - It holds for 0.15 s, then fades back to the body's own look by 1.0 s, and restores the body's own material.
     - The shockwave, red burst and light flash around him still carry the rage.
   - In the take: at 41.5 s he is a shaded dark red. At 41.9 s it is mostly gone. From 42.3 s his body is normal and lit.
   - New checks in tests/miniboss:
     - the flush is on and never emissive;
     - it is gone within about 1 s;
     - Lazarus, chained, rises with a lit body.
   - Not changed: the cursed-altar "Cursed Form" tint (the purple tint with emission 0.6 in miniboss.gd, behemoth.gd and verrier.gd). That is a separate, permanent transformation, not the enrage or resurrect tint. **Flagged for AMSA** in case the no-glow rule covers it too.
2. **Lazarus prop test ("standing (lazarus_chop) ... 0.022 m off"): FIXED (the cause was in the test).**
   - No commit between 69b4b20 and f194861 broke it.
     - A worktree at 69b4b20 that runs the group alone fails the same way (0.059 and 0.072 m).
     - At f194861, the full suite passed (manager's isaacmerge_tests run) and the group alone failed (0.023).
     - Turning JumpGuard off changes nothing (the same 2.44 s and 0.17 s left).
   - Cause: a wall-clock race in `_rise_props`, present since that test was written (779f3e2/949ef29).
     - `m.revive()` starts the rise with `play_once`, whose timer counts down 2.6 s of real time.
     - The test holds the rise at speed 0 and seeks it frame by frame. That took about 2.44 s, so about 0.16 s was left when the standing checks began.
     - The timer ran out during the lazarus_chop check. The model then blended to his idle while the check compared two frames, which gave 0.02 to 0.13 m depending on frame pace.
     - It passed only when earlier groups changed the pace.
   - Fix (tests/run_tests.gd `_rise_props`, safe to cherry-pick to tripo-rigs as is):
     - The test calls `m.set_rate(0.0)` while it drives the rise at speed 0, as the game does when it slows a clip.
     - Afterwards it plays the rise's last frame at speed 1 and waits until he is no longer busy, as the game would.
     - It waits out the blend back to his idle before the standing checks.
     - No tolerance was changed. Alone, the group now reports 0.000 m for Idle_Combat, lazarus_chop and lazarus_whirl.
3. **His voice: FIXED (imported).**
   - Source: the takes at builds 640dc93, `audio_req/lazarus_chained_voice_out`. They were read with git archive, so no branch was switched. Nothing was generated or downloaded.
   - Shouts: 27, three takes each for sweep, cross, brand, tripwire, strangle, under, sealbreak, cyclone and enrage.
     - The raw takes are in tools/voice/raw.
     - process_voices ran with his voice_fx (pitch 0.86, formant shifted, highpass/lowpass, his echo, loudnorm), giving `voice_lazarus_chained_shout_*_0..2.mp3`.
     - mobs.json `lazarus_chained.shouts` is added, and voice_script.json is regenerated.
   - Efforts: 14 files, one picked from 3 candidates each by gen_efforts' rule (length inside `seconds`, then the loudest). Each was reshaped, trimmed, levelled and written as `vox_lazarus_chained_*.wav`.
   - Two picks fall slightly outside their length: grunt_3 at 0.98 s and hurt_3 at 1.00 s, against 0.15-0.9. All three candidates of each were longer, and the rule takes the nearest. **Accepted minor.**
   - data/guardian_sounds.json: his kits are now `heavy` + `voice`, and the silent grunt, roar and breath are gone.
   - Sealbreak: its stock chain_rattle + weapon_shatter at him is now left out when his clip sounds the sealbreak (`cast_voiced`), as with Isaac's first flare.
4. **Foley stand-ins: FIXED (stand-ins, still to be recorded).**
   - Made with tools/derive_guardian_foley.py from takes already in assets/audio:

     | Sound | What it is | Used for |
     |---|---|---|
     | `gd_step_bone` | bone on stone with a chain clink | steps |
     | `gd_chain_swing` | short heavy links | his hanging chains |
     | `gd_chain_whip` | the chain flung out | tripwire and strangle whoosh |
     | `gd_chain_haul` | the chain drawn tight | strangle tug |
     | `gd_lazarus_chained_hit_brand` | searing iron hiss | `brand:hit` |
     | `gd_lazarus_chained_hit_sealbreak` | iron links bursting | `sealbreak:hit` |
     | `gd_body_fall_bone` | bones and chains on stone | the fall, and the knee at a higher pitch |
     | `gd_drop_shield_wood` | the board landing | `drop/board` |

   - guardian_events now has `drops` for him, so his death lands `drop/axe` (0.22 s) and `drop/board` (1.47 s). His lazarus_chained.json was regenerated, and only those two moments changed. The axe keeps the heavy kit's `gd_drop_heavy`.
   - New check in tests/clip_events: each of these, his voice, and every shout take is there.
5. **Accepted minor (from clipsB, unchanged):**
   - emerge f13-20: the axe is in the skirt while he is still underground, so it is hidden.
   - A chain run hangs straight down at rest between blows.
   - The hit flash is white for about 0.2 s.

## Tests
- Godot import, then the 12 groups in one suite run (run_job, `--no-cpu`, godot.lock): guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss and spring_jumps.
- Result: **432 ok, 0 FAIL, ALL TESTS PASSED.**
- guardian_death_props + miniboss alone: 58 ok, 0 FAIL.

## NOT FIXED
- Nothing from the review list.
- Still open: recorded foley in place of the stand-ins (a sound designer's job), and the Cursed Form question in item 1.

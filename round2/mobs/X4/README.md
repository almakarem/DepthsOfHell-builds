# X4, the Glutton (tripo-mobs-x4)

Serves `glutton` (mobs.json scale 1.25). Body 2.35 rig units x entry scale 0.681 x 1.25 = 2.0 m. 18,999 triangles,
no stock animations, no emissive (checked: no emissiveFactor / KHR_materials_emissive_strength), material double-sided.

## Rig
- rig_a `mob_x4` (JOINTS/FEAT), then `tools/mob_tripo/x4_belly.py`: a `belly` bone under spine (graded weights over
  the belly and the bib apron), hip_forward cap opened to 45, a guard that refuses a scrambled build.
- His arms are fused to his flanks in the source mesh from armpit to hip. `arm_split` divides that zone into arm
  and trunk and keeps the faces across the seam twice (once per side). Shoulder raise is capped at 90 (out 75):
  above that the seam opens.
- Raw audit (loincloth/apron insides open): solved with a double-sided material at no triangle cost.

## Clips (gmoves_x4.py), lengths and blows
Idle 3.4 s | Walk 1.5 s (0.43 m/s) | Run 0.9 s (1.35 m/s) | Hit 0.55 s | Death 2.6 s |
Belly 2.15 s, blow 0.9 s (= windup; HIT_FRAC 0.42) | Maul 1.8 s, blow 0.75 s.
Belly slam: a gather, a heave up with the arms out and the head thrown back, then he drops his whole weight (knees
give, hips sink, trunk pitched over) and the belly swings out and bounces. Maul: wound right, both clawed hands
raked across his front to the left. The belly bone is keyed in every clip and trails the body (lag 0.09).

## Gate numbers
See gateB/gate_b_summary.txt and gateA/summary.txt. Every clip: 0 past cap, 0 roll fails, 0 roll flips, 0 wrist over 40.
Hand snaps only in strike windows (Belly 8, Maul 10, Hit 1 frames; max 34 deg/frame in the Maul swipe).
Foot slide: 0 in Idle/Hit/Belly/Maul; Walk/Run are in place (their slide = ground speed); Death 4.3 cm/frame at
frame ~112, the frames where the hips land.

## Accepted minors
- A small fold sticks out behind the upper arm when the trunk bows with the arms hanging (Belly 56-110).
- Black notches show at the inner elbows in front close-ups (the seam; culled render). In game the material is double-sided.
- Death: the toes drag over the landing frames.

## Godot (tripo-mobs-x4, Godot 4.7.2)
- `--import`, then tests `--only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs`: ALL TESTS PASSED
  (284 ok; "a glutton spawns, attacks (maul) and hurts", "a Glutton bursts into slowing sludge").
  SCRIPT ERROR 0, Parse Error 0, "couldn't resolve track" 0 (import, tests, probe and all 13 takes).
- Bone probe (lessons §20, `tools/mob_tripo/x4/probe.tscn` + `probe_blender.py`): the game's own clips on the body
  against Blender at the quarters and at the attack peaks. Worst per clip in ingame/probe.txt: Idle 0.001 ru,
  Belly 0.002, Hit 0.004, Death 0.007, Walk 0.003, Run 0.012, Maul 0.040 ru (right hand in the fastest swipe frames,
  about 3.4 cm in game; Godot's animation import compression). Rests unchanged; nothing off at the peaks.

## In-game take (ingame/)
main.gd `guardian_look`, `--mobs=glutton`, Mob look New, 1280x720 at the game camera:
idle z12/z8, Belly slam at its blow (frac 0.42 = 0.9 s) z12/z8 and side z8, Belly gather (0.25) z12,
Maul at its blow (0.42 = 0.75 s) z12/z8 and side z8, Hit z12, Death (end) z12, back z8, and beside the hero z12
(`glutton_player_z12`: he stands about the hero's height and twice his width, as a 2.0 m glutton should).
crops_sheet1/2.jpg are 2-3x crops of the same frames.
Checked by eye at z12 and z8: no see-through (well under 1 %), no arm tears or seam openings in the raised Maul arm or
the Belly heave, body textured (not white), no glow. No fixes were needed.

## Round 2 clips (review: "Belly reads as Idle at the game camera"; branch tripo-mobs-x4 ae0a9d23)
`tools/character_fit/gmoves_x4.py`, blow times kept at 0.42 of each clip (Belly 0.9 of 2.15 s, Maul 0.75 of 1.8 s), all
inside his caps (shoulder raise 90 / out 75 / back 30: the build refuses any key past them).
- **Belly**: rocks back and gathers (arms up and out); lurches forward with a heavy step of the left foot (lifted mid-way),
  hips riding forward, belly thrust out; at 0.42 his weight drops onto the belly (hips 0.48 of the leg down, trunk pitched
  34 deg, head down, arms flung out wide), the belly bounces, then he heaves back up with his hands on his knees and draws
  the foot back. Arms swing back only as far as the shoulder_back cap (30) allows with the trunk pitched over.
- **Maul**: both arms raised to the shoulder cap with the elbows bent so the clawed hands are at the top of his head, the
  trunk arched back from the hips (hip_pitch -12, so the hands sit higher without passing the cap); then hammered down
  and across to his left in 4 frames: right hand across his front low, left arm flung out, trunk folded 38 deg, tilted and
  twisted 38 deg; the follow-through low by his left knee. True overhead is past his proven 90 deg raise (the fused
  armpit seam opens), so "high" is head height.
- **Run**: pitched forward 22 deg, a deep bounce (bob 0.045, drop 0.09), the head down, bent arms pumped fore and aft.
- Idle, Walk, Hit, Death unchanged.

Gate B (gateB/round2/gate_b_summary.txt, every frame): every clip 0 past cap, 0 roll fails, 0 flips, 0 wrist over 40.
Hand snaps over 15 deg/frame only in the strikes (Maul 12, Hit 1). Foot slide 0 in Idle/Hit/Belly/Maul (the Belly
step lands lifted, no slide); Walk 0.8 and Run 4.9 cm/frame are the in-place ground speed; Death 4.3 at the landing.
Elbow max: Maul 117 (cap 125). Sheets: gateB/round2/mob_x4_{Belly,Maul,Run,Walk}.jpg (front, side, game views).

Silhouettes at the game camera (silhouettes/): `blender_idle_belly042_maul042_walk_run.jpg` (tools/mob_tripo/x4/sil.py:
ortho, pitched 38 deg as iso_camera.gd) and the same three poses in game, three gluttons side by side
(`ingame_z12_...`, `ingame_z8_...`). Belly 0.42 is low and wide with the head down; Maul 0.42 is lopsided (one arm
flung out, one across). Both differ from Idle and from each other.

Godot (one glock hold, 5 take launches of several gluttons each): import, tests (ALL TESTS PASSED, 284 ok), probe and
takes: SCRIPT ERROR 0, Parse Error 0, "couldn't resolve track" 0. Probe vs Blender (worst per clip, rig units): Idle 0.001,
Belly 0.002, Hit 0.004, Death 0.007, Walk 0.003, Run 0.036 (foot), Maul 0.115 (left hand, exactly at the 0.75 s blow;
0.011 at 0.65 s). The Maul error is in the 4-frame smash: the clips glb imports at Godot's default animation/fps=30,
so the game interpolates the 60 fps keys at half rate. Mob clip .import files are not tracked; a 60 fps import
would remove it (manager's call).
In-game round 2 (ingame/round2/): side by side at z12/z8, turned (Belly from his right, Maul from his left, Idle from
behind), Walk/Run/Hit, and Idle beside the hero. In that last shot the dead glutton lies hidden behind a prop. The
Death clip is unchanged, so ingame/glutton_death_z12.jpg from round 1 still stands.
Accepted minors as before, plus: the Maul blow frame's forward fold is foreshortened from the game camera (the fold
reads in the follow-through frames 0.46-0.6).

## Round 3: Maul re-key (branch tripo-mobs-x4 aa45c7af; folder round3/)
- The blow frame (0.42 = 0.75 s) is keyed on the folded pose itself: hips bowed 40-43 deg (hip_pitch, which is not
  lagged), spine/chest lean 30-38, head nodded 36 deg, right hand low across his front toward his left, left arm flung
  out. The fold is keyed 0.035 s ahead of the blow as well, so the lagged chest and head are down on the blow frame:
  the hips-to-head line is pitched ~31 deg at frame 45 (it was ~18 in round 2).
- Windup unchanged in kind: the trunk arched back from the hips, arms at the 90 deg shoulder cap, hands at head height
  (cap kept at 90).
- Snap eased: the downswing starts at 0.3 with a mid key at 0.35, and the palms turn down during it. The hand snap peak
  falls from 57 to 35 deg/frame; 18 frames are over 15, most of them 15-18.
- Gate B (round3/gate_b_summary.txt): every clip 0 past cap, 0 roll fails or flips, 0 wrist over 40. Maul elbow max
  117.5. Foot slide 0 in Maul. Other clips unchanged from round 2.
- Silhouettes: round3/blender_sil_idle_belly042_maul042.jpg (Blender, game camera); in game
  round3/ingame_z8_sbs_2x_idle_belly042_maul042.jpg (three gluttons in one launch, 2x crop), plus the full frames at
  z8 and z12. In game at z8 Maul 0.42 shows the top of his head (bowed) with one arm out, Belly 0.42 is low and wide,
  and Idle is upright.
- Godot (one glock hold): import, tests ALL TESTS PASSED (284 ok), probe and takes: SCRIPT ERROR 0, Parse Error 0,
  "couldn't resolve track" 0. Probe vs Blender Maul worst 0.038 ru (was 0.115 in round 2: the eased downswing).
- Light: these takes use the game's own light (no guardian_look --light). No take in rounds 1-3 passed --light.

# Aria gate B2: the run fixed, kiss and charm lifted (bake B2, game commit d22244b on tripo-rigs-aria)

The coordinator's check of gate B (bake k16) passed every clip but the run: at the game camera her arms hung at her sides, hands down, and her wings stood spread in a wide V above her shoulders, so she read as hovering. This round changes three clips (run, kiss, charm) in `tools/character_fit/gmoves_c1.py` (aria_own) and leaves the other eleven as they were. Mirror differs by 2.5e-07 at most, below float32 precision (see "Other clips").

## The run

**Arms:** a real pump.
- Each hand swings from 0.08 m to 0.43 m ahead of its shoulder, and from 0.13 m to 0.40 m above her hips.
- At the front of the swing the hand reaches her chest, with the forearm 10 degrees above level.
- At the back the hand is beside her hip, with the forearm 45 degrees down.
- The arms swing against the legs: the right hand is forward when the left foot is forward. The correlation is +0.95; k16 was -0.32, out of phase.
- The claws are loose (curl 0.45).

**Elbows:** bent 72-88 degrees all through the stride (mean 81).
- k16's elbows were bent about as much (73-88). What read as limp was the rest of the arm. The forearms always pointed 20-53 degrees down. The hands only moved from 0.05 m to 0.29 m ahead, at waist height (0.17-0.24 m above the hips). And they swung out of phase with the legs.

**Wings:** swept back and down behind her, half folded and trailing low like a cloak.

| per frame | k16 | B2 |
|---|---|---|
| wing top over the shoulder joint | 0.36-0.40 m | 0.16-0.22 m |
| wing tip (the farthest vertex) over the hips | 0.56-0.68 m | 0.06-0.24 m |
| wing tip behind the hips | 0.68-0.89 m | 1.12-1.22 m |
| closest approach of the two wings | 0.000-0.033 m | 0.036-0.04 m (they never touch) |

**How the wings are posed:**
- The wing arm is swept back 48 degrees, lowered 47 degrees behind her and rolled out 14 degrees.
- The outer fan is half closed (45 degrees), swept back a further 50 degrees past the wing's wrist, and its tip trails down.
- The wings bounce at twice the stride (drop ±3 degrees, fan ±5 degrees).
- `wsearch.py` searched about 1,800 static wing poses for this one. Sweeping the whole wing back further than about 60 degrees makes the two membranes cross over her spine. Narrowing them past the wing's wrist instead keeps them apart behind her back.

**What stayed the same:**
- The 16 degree lean, the stride and the stance plan (walk_feet unchanged).
- Ground speed: the toes while planted move at 3.51 / 3.53 m/s, the same as k16 (proof/gspeed_run.txt).
- The tail streaming.

**From every game angle** (angles/: facing, ±45, ±70 and side, at zoom 8 pixels and close; the before/after sheet is k16 against B2):
- The arm pump reads from the side and ±70.
- From the front the bent forearms show coming forward.
- From the front the wings show only as a dark mantle falling behind her shoulders to her hips.
- No cloth, hair or wing edge reads as a weapon. At ±70 the trailing wing fingers show as thin dark struts in the membrane, behind and below her, not held or pointed.

## Kiss and charm

The silhouette at zoom 8 now changes clearly from idle. The event timing and the casting parts are unchanged: kiss cast at the lips 0.28 s, hit hand_r 0.75 s; charm cast and hit from the hands at 0.37 s and 1.10 s. `data/guardian_events/aria.json` rebuilt from the new clips is byte-identical to before.

**Why the wings barely moved before:** `wings()` reads a positive beat as down (checked: +25 lowers both wings). The old "lift" in kiss and charm was really a slight droop. These two clips now use a true lift (negative beat). Other clips are untouched.

**Kiss:**
- The wings rise a little as she gathers the kiss (beat -6 to -10).
- They flare up and open on the throw (beat -22 to -16, fan open 14).
- The lean on the throw goes from 10 to 15 degrees. Her free left hand sits 6 cm further forward to keep it inside the shoulder-back cap.

**Charm:**
- The wings rise and open as she beckons (beat -20 to -24, fan 10), and she arches back a little more (lean -5).
- On the pull the wings are raised and wide round her (beat -16 to -12, sweep -14), and she leans in 6 degrees (was 4).

The before/after sheets at zoom 8 (game camera, then facing) are in zoom8/.

## Gates (every 60 fps frame)

| gate | B2 |
|---|---|
| CAPWARN (her caps: shoulder raise 140 / back 30, elbow 130, forearm 80, wrist 35, hip 45/25/30, knee 90, arm across 0, head turn 30) | **0** in all 14 clips |
| limb gate (proof/limb_gate.py, all 14 clips, every frame) | **0** failing pair-frames (proof/limb_b2.txt) |
| floor pass | **0** frames under in every clip (run: 2 foot raises, as k16) |
| death | unchanged (feet planted from f31, knees f104, hips f114) |

## Other clips (proof/same_k16_vs_B2.txt)

`same.py` compared every key of every channel (790 channels a clip) of the B2 clip file with k16's (the committed aria_clips.glb):
- **Identical (difference 0):** idle, walk, roar, hit, death, tail, gust, claws, masquerade and heartbreak.
- **Mirror:** at most 2.53e-07 (rad / unitless quaternion), about 2 float32 steps. Mirror is made right after charm, and its first key's arm solve starts from charm's last pose. That residue is far below anything visible: 1.4e-05 degrees.
- **Determinism:** the committed 5b4d843 script, rebaked here, reproduces k16 byte for byte. Every difference above comes from this change.

## Tests (proof/tests.txt)

The Godot import and these 13 test suites ran on the B2 clips under handoff/godot.lock. Each log was checked for SCRIPT ERROR and Parse Error, with **0 hits**, and every suite reported ALL TESTS PASSED:
- guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips;
- clip_events, guardian_death_props, miniboss, spring_jumps, second_circle_guardians, second_circle_movesets.

## In game (ingame/)

**Setup:** floor 8, zoom 8, sound on, under the frozen-frame guard (run_job.py rc 0, the guard never fired). She starts 12 m away so the run-in is long, then does kiss and charm.

**aria_B2_ingame_floor8_zoom8.mp4 (15.5 s):**
- the run-in, 2.4-3.6 s;
- kiss: the bolts leave her right hand at about 9.0 s;
- charm: its pink pull ring shows from about 10.5 s.

**Stills:**
- aria_B2_ingame_stills.jpg: four run frames, then kiss and charm. The move labels are approximate (read from the effects).
- aria_B2_run_still_zoom8.png: a full frame of the run at zoom 8 (f200). Her right forearm is forward and bent, and the wings trail low behind her.
- aria_B2_ingame_end.png: the end frame.

## Files
- **angles/:**
  - run_angles_k16_vs_B2.jpg: every 4th frame, each angle k16 over B2;
  - run_angles_B2.jpg: the B2 sheet alone.
- **zoom8/:** kiss and charm before/after at zoom 8.
- **pages/:** gate pages for every run frame, every 3rd kiss frame and every 4th charm frame. Columns are zoom 12, zoom 8, upper front / game / side / back, and lower front / game / side / back.
- **ingame/:** the take, the run still and the end frame.
- **proof/:**
  - the bake log and the gmoves_c1 diff;
  - the limb gate results and script;
  - same.py and its output;
  - meas.py and the per-frame arm and wing numbers (k16 and B2);
  - wsearch.py, the wing pose search;
  - gspeed;
  - ba.py (the before/after sheets);
  - the test logs.

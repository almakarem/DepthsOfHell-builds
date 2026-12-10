# Cerberus gate B, k2: his own clips, reworked after the k1 review

This round answers the k1 reviewer FAIL (handoff/queue_cerberus_k2.md). The bake is **k2e**, installed as
`assets/characters/guardians/cerberus/cerberus_clips.glb` on branch `tripo-rigs-cerberus`, commit 3560cf6.

- 18 clips at 60 fps, built by `tools/character_fit/clips_cerberus.py`.
- Stripped by `clips_strip.py`: bone rotations plus the hips position only.
- Audited by `sheets_cerberus.py`.

The rig, the mesh, the gate-A caps, the clip names and the wiring are all the same as k1 (see `../clipsB/README.md`).

## What changed since k1

1. **Every head strike is now a forward and slightly upward lunge, not a nod** (snap, three, roar, breath, pounce).
   - The snout is between 0 and +25 deg at every bite, roar and three peak. Breath is -3 to -4 deg.
   - The neck reaches 24-57 game cm past the chest.
   - The open mouths face the game camera. Proof: `snout_table.md`, `ingame/mouth_crops.jpg`.
2. **Snap:** the front legs brace and the chest drives forward. The middle neck shoots out with the jaws wide at f24, then snaps shut at f28. The side heads pull back.
3. **Three:** three strikes about 10 frames apart. The left head bites at f23, the middle at f33, the right at f43. Each head recoils as the next one goes, and the idle heads stay up.
4. **Death:**
   - The order is a hit recoil, a stagger, then the hind legs give.
   - He falls onto his belly, leaning onto his right side, with the hips down. The legs go slack.
   - The three heads drop one by one (r at 1.0 s, m at 1.32 s, l at 1.66 s), chins down and mouths slack.
5. **Breath:** the pouring head points forward and a little down with the mouth wide. It is no longer aimed at the floor.
6. **Roar:** heads up and out, mouths wide, in turn: middle f37, left f52, right f67, then all three at f91.
7. **Pounce:** a deeper coil, then a flight with the forelegs reaching and the hind legs trailing. Air, leap and land are cut from the same pounce.
8. **Hit** is a recoil: the heads snap back and to the side, the body jolts and a forepaw lifts.
9. **Rush** is lower, with a longer stride. **Lap** is a short 0.42 s burst.

## The death floor fix (manager ruling, this session)

The first k2 bake (k2d) had the down-side legs under the floor in the death: fore leg -19, toes -14, foot -11 game cm.

- **The fix:** `floor_guard()` in the builder, which is on for the death only. On every frame, each leg's pose is moved as little as it can, inside the caps, until every point of the leg is on or above the floor. The search starts from the previous frame's answer, so the motion stays smooth.
- **The caps alone could not save the right foreleg.** A grid search over all its joints found no legal pose from the old shoulder position. So the death's lying pose also changed:
  - the body is 3.8 cm higher (hips offset -0.22);
  - the right shoulder blade is drawn back 14 deg;
  - the right foreleg is swept back along the chest;
  - the right hind leg is stretched back.
- **Result:** on every death frame no leg point and no trunk point is under the floor.
  - Proof: `proof/death_floor.txt`, made by `proof/dl.py` from the bake readback. It lists nothing under the floor.
  - The views in `proof/death_floor_views.jpg` include a camera below the floor, which shows nothing poking through.
- **The cost, accepted by the manager:** the chins sit 6-7 cm above the floor for the middle and right heads (they were 2-3 cm) and 16.5 cm for the left head.

## Numbers (read back from the bake, game cm)

- **Caps:** no joint goes past its gate-A cap (CAPS_OVER: none). Jaw max 34.5 deg (cap 35). Tail pitch max 24 deg (cap 25).
- **Heads:** 0.0 cm head-into-head penetration on every frame of every clip (every sheet header).
- **Snout at every peak:** `snout_table.md` (25 peaks, all OK).
- **Toe dips under the floor at planted contact:** run -2.8, rush -4.0, breath -1.2, pounce and leap -2.5. These are the toe pads at contact; the paw contact points themselves stay on the floor.
- **Foot slide (sheet headers):**
  - idle, snap, three and brace: 0.0-0.14;
  - walk 0.9;
  - run front-left 4.0 (f8);
  - pounce takeoff 10.8 hind and 7.0 fore (f44), and leap 8.0 (f23): the paws are leaving the floor, accepted in k2;
  - death stagger: 5.9 (front-right, f4) and 4.2 (hind-left, f27).
- **Yaw-0 silhouette difference from idle** (1 - IoU, `proof/silhouette_diff_yaw0.txt`): snap 0.22, three 0.18/0.19/0.22, breath 0.31, roar 0.30/0.31, howl 0.28, maul 0.29, pounce coil 0.14, pounce flight 0.26, hit 0.40, brace 0.29, death 0.73.

## Evidence

- **`ingame/`:** Godot 4.7 in game.
  - Setup: Sleet Fields floor 12, zoom 8, 1920x1080. He fills about a third of the frame height. A plain white key light rides on him (see "Dev-only change" below).
  - Content: the peak frames of snap, three l/m/r, breath, roar (middle and all), howl and the death end, at yaw 0, 45 and -45.
  - `ingame_peaks_a.jpg` and `ingame_peaks_b.jpg` show the whole frame plus a mouth crop per pose.
  - `mouth_crops.jpg` has 1:1 crops of the heads from the full-resolution stills.
  - `death_crops.jpg` shows the death end at the three yaws.
- **`silhouettes.jpg`:** the key frame of every attack beside idle, at yaw 0 and 45, as flat silhouettes and textured (plus textured at yaw 90).
- **`sheets/`:** every frame of every clip from the game camera and from the side (`ef_*`), the springs (`spring_*`) and `readback.json`.
- **`proof/`:** the bake report, the bake readback JSON, the death floor check, and the silhouette difference numbers with the scripts that made them.

## Self-review (guardian_lessons section 13)

One fresh reviewer got the sheets and `review_checklist.md` only. Here is what it raised, and what I found when I checked each flag.

**Pass (verified):**
- caps;
- head clearance;
- springs move in every clip, including air and brace;
- snap reads as a lunge;
- three: l, m and r about 10 frames apart, each forward and up;
- roar differs from breath and brace at yaw 45;
- hit reads as a recoil;
- lap is a short burst;
- the leap-to-air join is clean;
- nothing is under the floor in the death.

**Flags, checked, and NOT fixed in this round (open for the manager):**

1. **Death reads as "lying down", and the rear sits higher than the shoulders.**
   - Measured: the pelvis region's lowest point is 34 cm above the floor at the end, while the chest is at 0-1.5. Standing, those are 67 and 52.
   - I tried a lower rear:
     - root pitch 0-6 with the hips 11-12 cm lower;
     - the hips then come down to 24-25 cm;
     - but the chins lift 10-22 cm off the floor (the neck nod is already at its cap) and the down-side legs dip 3-5 cm again.
   - So I kept the accepted pose.
   - He lies on his belly leaning to his right, which the brief allows ("side or belly with the hips down"). He does not roll fully onto his side.
   - A full side roll (root about -70 deg) was tried. The right head then goes 40 cm into the floor, so it needs new head rests. That would be a larger rework.
2. **At yaw ±45 the far head's mouth is hidden** (the left head at +45 in three_l and breath; the right head at -45 in three_r).
   - Each active mouth can be seen at yaw 0 and at the yaw that puts that head on the near side: three_l at -45, three_r at +45 (`ingame/mouth_crops.jpg`).
3. **The far head renders dark, with hard-edged shadow patches, in the in-game stills; the mane reads as a dark hood.**
   - The far-head darkness comes from the shadow the middle head casts under the review key light. That light has `shadow_enabled` and sits right above him.
   - The mane is its own dark-painted texture.
   - The mesh and texture are gate A's and were not changed in k2. The render was not changed to hide it.
   - Worth a look under the room's own lamps, in a gate-A or package pass.
4. **The pounce coil is still shallow** (yaw-0 difference 0.14, the lowest of all). The coil asks for an 0.5 unit body drop. The hind lowerleg and fore upper leg sit at their gate-A caps (-39.5 deg), so the body bottoms out at about 0.4 units (22 game cm). A deeper coil needs wider leg caps, a gate-A change.
5. **Yaw-0 readability of the bites:** snap and the three strikes differ from idle by 0.18-0.22. They read mainly through the head positions, not the body.
6. **Rush is close to run** (a minor brief item). Its body offset is only 0.03 units (about 1.7 game cm) lower than run's, with a 1.3x stride, not more.
7. **Run front-left slides 4.0 cm at f8.** That clip was marked clean in k1 and was not touched in k2.

## Tests (DoH_rigs_cerberus, --retries 0)

guardian_tripo, joint_lock, skinning, mob_models, guardian_death_props, own_clips_only, third_circle_mobs, third_circle_guardians, guardian_clips, clip_events, third_circle_floors, spring_jumps, third_circle_movesets.

All 13 groups print ALL TESTS PASSED with 0 SCRIPT ERROR / Parse Error, run one at a time on the installed k2e bake.

## Dev-only change to shared code

`scripts/main.gd` gets a new `guardian_look` flag, `--light=E`. It adds a plain white OmniLight (energy E, range 9, shadows on) as a child of the Guardian, above him and toward the camera, so a review still is lit wherever the floor's lamps fall.

- It only runs when the flag is given, so the game itself does not change.
- It is shared code on the tripo-rigs branches. Merge it with the other Guardians' main.gd edits.

## Known, accepted minors

- The pounce and leap takeoffs slide on one frame (hind 10.8 cm, fore 7 cm) as the paws leave the floor.
- The dead heads lie face down (snout -30 to -66) because of the neck caps.

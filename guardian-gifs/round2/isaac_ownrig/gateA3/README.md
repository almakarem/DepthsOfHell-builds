# Isaac, gate A round 3 (build j27)

Rig: `assets/characters/guardians/isaac/isaac_tripo.glb` (j27). Built by `tools/character_fit/rig_a.py` with `FEAT["isaac"]`.

## What changed in round 3

- **Armpit and shoulder.**
  - The coat round the armpit is weighted by a harmonic field (`coat_armhole`), as Lilith's is, followed by shoulder and elbow smoothing (`coat_smooth`).
  - Tiny edges are welded at the shoulders only (`weld_tiny`), and seams get equal weights (`seam_equal`).
  - The biggest cause of armpit stretch was `skin_relax` moving coat vertices after weighting. It is now off for Isaac (`no_relax`). Stretch at a 90-100 raise fell from about 4-5x to under 3x.
- **Lining.** The duplicated lining shell is gone. Every body material is double-sided, so the inside of the coat shows the coat's own texture. There are no lining polygons, so 0 lining px can show anywhere, inside or outside an opening. The unused `isaac_lining_exclude.json` is left in place.
- **Holes.** Small holes in the Tripo mesh are filled (`fill_holes`, up to 0.16 m). Holes between parts that move apart are skipped.
- **Straps.** Small leather frog straps are added: two rings on the staff's stow (on the back) and one ring on the rosary's stow (on the hip). Each strap rides wholly on the prop's stow bone, so it does not stretch with the coat.
- **Staff while the rosary is out.** HeldStow has a new `away` list. The staff goes to its stow while `isaac_ring` or `isaac_brimstone` plays (the clips where the rosary is drawn), so only one weapon is in hand at a time.
- **Rosary chain.**
  - It is a spring chain (`HeroSprings` kind `rosary`) with 4 collision spheres that follow his bones: head and brim, chest, and both upper arms (`OWNER_HITS`).
  - A test checks that the 4 spheres are in place.
- **Camera flag.** `guardian_fight` takes `--focus_up` so the camera can frame his chest for the necklace take.
- **Caps.** Elbow is lowered from 140 to 90 (see below).

## Caps (rig_a `JOINTS["isaac"]`)

| joint | cap | why |
|---|---|---|
| shoulder_raise | 90 | see below |
| shoulder_back | 30 | |
| elbow | **90** (was 140) | 120 and 140 crumple into shards and facets at the inside of the elbow at 3x |
| forearm_roll | 80 | |
| wrist | 35 | |
| hip_forward | 30 | the coat front over the right knee creases at 30 (listed under still wrong) |
| hip_back | 20 | |
| hip_out | 25 | |
| knee | 60 | 100 tears shards off the coat at the side |
| arm_in | 15 | |
| head_turn | 25 | |

**Shoulder raise.**
- Measured stretch (edge length against rest):
  - Left arm: forward 90 2.84, forward 100 3.09, out 100 2.99, forward 120 3.57, forward 150 4.04.
  - Right arm: forward 100 2.75, forward 120 3.16, forward 150 3.6.
- At 60, 75 and 90 the stretch is under 2.75. 150 is not clean on either arm.
- The cap is therefore 90. Overhead reach comes from clavicle lift (up to 25), spine lean and the elbow.
- This cap limits `isaac_sunburst`, `isaac_brimstone` and `isaac_roar`, which raise the arms. The clip maker has to build those raises from clavicle plus spine.

**Twist ±40.** About 2.0x at 3x. The round-2 notch at in 40 and the hard creases at out 40 no longer show as a slit, but a soft fold remains at out 40 on the front.

## Per joint: what I looked at, and at what zoom

All close-ups come from gate_a `PAGE=` mode (ortho, framed on the joint). Pages are listed as files in this folder.

| joint | pages | zoom | views | what I saw |
|---|---|---|---|---|
| shoulder l / r | shoulder_l_3x, shoulder_r_3x, 92_shoulderz_* | 3x | front, back, side, game, below (inside of the armpit) | Clean to forward 90. At out 90 and out 120, the front shows coat folds and flat-shaded facets (120 is above the cap). On the posed side and game views there are pale polygon patches on the upper arm under the capelet. The right shoulder's empty staff straps show on the back. |
| elbow l / r | elbow_l_3x, elbow_r_3x | 3x | front, back, side, inside | 60 and 90 are acceptable. 120 and 140 are crumpled with shards, so the cap is now 90. A small black notch at rest on the right elbow (front and back) is still there. |
| wrist / hands | hands_l_3x, hands_r_3x, *_rosary_drawn, 90_wrist_* | 3x | front, back, outside, inside, below | Wrist bends are clean at 35. Fingers close in a fist. |
| grip | grip_3x_staff_right_fist, grip_3x_rosary_left_fist | 0.10 m frame (about 3x) | 5 views | Staff at rest: the fingers wrap the haft. In the carry pose, the thumb does not wrap and the haft sits at the finger roots. |
| hip l / r | hip_l_3x, hip_r_3x | 3x | front, back, side, game | Clean at forward 30, back 20 and out 25. The belt, book and satchel ride with no tearing. |
| knee / ankle l / r | knee_ankle_l_3x, knee_ankle_r_3x | 3x | front, back | Knee 60 is clean. The torn trouser knee patch is in the model. At knee 100 (above the cap) shards come off the side. Ankle toes up 25, toes down 35 and roll 15 are clean apart from the hem catching at the heel when the toes point down. |
| skull / neck | skull_2x, 03_head | 2x | 4 views | Head turn 25, nod and up are clean. The hat brim rides with the head. |
| trunk | trunk_2x, 00-02 | 2x | 4 views | Bend, back and twist are clean. |
| skirt / coat | skirt_*_leg, 94_robe_* | 2x | front, back, side, lside, game | Coat over the right knee creases at hip forward 30 (see below). |
| necklace | 93_necklace, 14/15 spring pages | 2x | 4 views | The cross stays on the chest. Its chain is a damped spring. |
| stow | stow_page | about 1.5x | back, side | The staff hangs in two straps on the back and the rosary in one strap on the right hip. |

## Checks (numbers)

**Stow.** `stow_check.json` gives the staff's least distance to the body, with the straps excluded. The straps hold the staff, so they are not counted as body.
- Every hip and leg sweep (forward 30, back 20, out 25, knee 60, each side) is **0.122 m** clear.
- Chest back 15: **0.000, contact**.
- Chest back 10: 0.057.
- Spine back 10: 0.091.
- Right arm back 30: 0.041.

**Rosary.** `rosary_check.txt` gives the hung chain's least distance (with sphere-limited hanging) over arm raises to the cap, plus held poses.
- Worst: **0.037 m** at "hand at breast" (chest).
- Brim and head: 0.086 at the closest.

**prop_gate** (`prop_gate.json`, merged version with 60 fps and frame-twice; Isaac was added to its PROPS table). It runs over the existing `isaac_clips.glb`. Limits of this run:
- It puts both props in hand in every clip. It does not model HeldStow's stow and away states.
- It treats the rosary as rigid, hanging straight down from the fist, not as a spring.

As a result, "rosary through skirt_legs" (900-1800 faces) in every clip is the rigid chain hanging into his legs, and that is not what the game does. The real finding is that the **staff crosses the torso in every clip**, including idle 69 faces, walk 116, ray 267 and ring 256, and crosses the left arm or hand in brimstone, pages, ray, ring, roar and sermon. Those clips predate this rig. I did not make clips.

## Tint `#c080ff`

- It comes from `data/mobs.json` (commit 8d99c80, "Build the Floor 1 trailer").
- `Enemy.look_tint()` returns the mob_models `custom_look.tint` when a mob_models entry exists. Since no mob_models entry for malakar, lazarus, lilith or isaac has a tint, the mobs.json tint does **not** apply to own-model Guardians, Malakar included.
- The purple seen in takes is the floor's lighting.
- No data was changed.

## Shared files changed (all gated to Isaac)

- `tools/character_fit/rig_a.py`:
  - new FEAT flags (`weld_tiny`, `seam_equal`, `fill_holes`, `straps`, `double_sided`, `no_relax`, `coat_armhole`, `capelet_ride`);
  - `JOINTS["isaac"]`;
  - no other gid sets these flags.
- `tools/character_fit/gate_a.py`: Isaac shoulder `PAGE` branch, `OWNER_HITS` and sphere-limited `hang_props`, stow and away mapping, `GATE_DRAWN`, culling off only when every body material is double-sided.
- `tools/character_fit/lining_audit.py`: Isaac's cuff mouths.
- `tools/character_fit/prop_gate.py`: Isaac's line in `PROPS`.
- `scripts/world/hero_springs.gd`: `rosary` kind and `OWNER_HITS`. Other kinds are unchanged.
- `scripts/world/held_stow.gd`, `scripts/world/mob_models.gd`: optional `away` list, empty by default.
- `scripts/main.gd`: `--focus_up` flag, default 0.
- `tests/run_tests.gd`: held_stow checks for the away staff and the rosary spheres.
- `data/mob_models.json`: Isaac only.

## Still wrong

1. **Shoulder.**
   - At 90 (the cap) the front of the coat at out 90 folds and shows flat facets at 3x.
   - Pale polygon patches show on the upper arm under the capelet in posed side and game views.
   - The raise cap is 90, not 150.
2. **Elbow.** A small black notch hole at rest on the right elbow, front and back, is not closed by `fill_holes`. 120 and 140 are crumpled, which is why the cap is now 90.
3. **Coat over the right knee.** It creases at hip forward 30.
4. **Staff stow.** It touches at chest back 15. It is 4.1 cm from the right arm at arm back 30, which is under the 5 cm asked for.
5. **Empty straps.** When the staff is in hand, the frog straps are crude box rings floating on his back.
6. **Staff carry grip.** The thumb does not close round the haft.
7. **Rosary.** It comes within 3.7 cm of the chest with the hand at the breast. The chain holds its limits by collision spheres, not by angle limits.
8. **Existing clips.** The staff crosses the torso in every Isaac clip in prop_gate. The clips need remaking for this rig.
9. **Twist.** A soft fold remains at out 40 on the front.

## Timing and memory

- Build: 214-258 s, peak 1.17-1.45 GB (j27: 231 s, 1420 MB).
- All pages: 299-530 s (j27: 299 s).
- Godot import plus tests: 207 s, all passed.
- Movie: about 4 min.
- prop_gate over the 11 clips: 353 s.

## In-game necklace take

`isaac_necklace_ingame.mp4` (993 frames at 60 fps, 1280x720) and `isaac_necklace_ingame_sheet.jpg` (8 frames).
- Recorded with `guardian_fight --mob=isaac --moves=hit,isaac_ring,isaac_sunburst --zoom=3 --focus_up=1.9 --chase=4 --circle=4` on the j27 rig.
- It covers his walk (chasing), the turns while circling, two casts (`isaac_ring`, `isaac_sunburst`), the roar and his death. There is **no run**: Isaac's clip set has no run, so he walks.
- **Still wrong with the take:** the game camera looks steeply down. At zoom 3 the hat brim covers most of the chest, and the head leaves the top of the frame in some frames. The cross shows only in glimpses, so the necklace is not well framed. A lower camera pitch would need a new camera flag in main.gd, which I did not add.
- The staff goes to his back in `isaac_ring` (the away list), as asked.

# The Sullen Hand (Circle 5, the Hands): its own body and clips

- **Game branch:** `c5-rig-sullen-hand` (from origin/circle-five), round 2 tip `c4b9968f`, pushed (round 1 was `32190efd`).
- **Contract:** c5_contracts.md:15, "a drowned forearm + hand cut from the X8 Mired Soul body", own clips Rise / Grab / Hold / Sink (and Idle). Helper: SullenHandBody (scripts/world/sullen_hand_body.gd; round 2 adds grab_leg, see below).
- **Body:** `assets/characters/mobs/sullen_hand/sullen_hand.glb` (b5), md5 `4deb5b24d2273d4b384554a5edba27c5` (round 1: 11a4bff7b49e7ee94602972c1e11f05b).
- **Clips:** `sullen_hand_clips.glb` (b5), md5 `75ae96a94aa97ef0a0754b493becf5a8` (round 1 b2: 79db2e8d90331877d9c637d23629deec). They import at 60 fps with the keyframe optimizer off.
- **Builder:** `tools/mob_tripo/fv_c5/c5_sullen_hand.py` (Blender, headless; stage A = gate A, stage B = clips + gate B + export).
- **X8 untouched:** the builder reads a scratch copy of `x8_tripo.glb`. md5s before and after: `x8_tripo.glb` 69272eec39d8434d0c9e740327ecce93, `x8_clips.glb` 3051fdd0fae7663af0fb18a7232f09ce (`checks/x8_md5_before.txt`).
- **No Tripo, nothing paid or downloaded.**

## Build

- **Forearm:** X8's right forearm, cut out of its body. Its glTF UV-seam splits are welded; it gets one simple subsurf. The cut elbow end is capped shut, and no edge is left open.
- **Hand:** the CC0 hand. X8's own hand is a low fused claw that can't grip.
  - Licence: Blender Studio Human Base Meshes v1.4.1, "Hand - Realistic", by Dan Ulrich, CC0 1.0 (`tools/character_fit/assets/hand_realistic_cc0.npz` + LICENSE).
  - It is zipped to the forearm at the wrist, with one wrapped band of UVs.
- **Materials:**
  - The forearm keeps material "x8", so the game dresses it with X8's drowned paint and rough map.
  - The hand's material "sullen_hand" is a tile of the same paint: roughness 0.8 (damp, not rubbery), metallic 0, emission 0. World light only.
- **Rig Rig_Hand:** root at the elbow (the only position track), lowerarm.r, forearm_tw.r at the wrist, wrist.r, hand.r, three bones for each finger and the thumb, and handslot.r.
- **Weights:**
  - Each digit is isolated, so no finger pulls on another.
  - At the thumb web, thumb_2's share goes to thumb_1 and the hand.
- **Scale:** the mob_models entry has scale **1.3** (main's call, 12-29). The drowned fist is a little bigger than the hero's small stylised gauntlet. It closes at knee and shin height, between his legs.

## Round 2: a hand grabs your legs (b5, 12-29)

- **Grip (builder, stage B):** a shin cylinder r 0.085 at the low boot, 0.12-0.30 m up the leg (below the tassets, which hide anything higher), touches the palm with 1.5 mm of air. Each finger curls along a searched path, joint by joint, as far as it goes without entering the cylinder; the thumb backs off if it would go in. Fits: index [1.52, 2.0, 1.995], middle [1.2, 2.0, 1.875], ring [1.486, 1.923, 1.803], pinky [1.431, 1.852, 1.736], thumb -0.16. Gaps to the shin: index 0.9 mm, middle 1.6 mm, ring 7.3 mm, pinky 17 mm, thumb -2 mm (2 mm of thumb pad overlap, allowed). Grab, Hold and Sink use the grip; Rise and Idle keep the round-1 fist.
- **Clips:** Grab opens and wraps (0.36 s), Hold is the wrapped grip with a slow strain (no wrist sway, which pushed fingers in), Sink opens first, then drops straight down (no sweep through the leg). Every frame of Grab/Hold is checked against the shin: fingers 1.5 mm, thumb 4 mm, the rest 1.5 mm; palm at most 1.2 cm off.
- **Elbow end:** cap top Rise -0.0791, Idle -0.0790, Grab/Hold/Sink -0.0566 (limit -0.03). Worst stretch 5.65 at the ring_1/pinky_1 web.
- **Game: SullenHandBody.grab_leg(world, hero)** (Hands.at / Hands.look call it when the hero is in reach): the hand takes the leg nearer the camera (IsoCamera), or at yaw 0, where the legs tie, the one away from his sword; it turns so its palm faces the leg from the camera side and follows that leg (BoneAttachment followers on lowerleg/foot) each frame until it sinks.
- **mob_models "sullen_hand":** `grip` {axis, y 0.16, r 0.085}; body albedo [1.5, 1.5, 1.55] (a pale drowned grey) and the drowned rough map on the hand surface too (wet). Data only, in this hand's own entry; X8's entry and files are untouched. No emission, no light of its own.
- **Tests (r2i):** import 0 errors; c5_sullen_hand, guardian_tripo, own_clips_only, fifth_circle_rules, fifth_circle_mire, c5_mobs_solo: ok 359, FAIL 0, SCRIPT ERROR 0 (`checks/tests_r2i.log`). The new leg test: the hand holds and follows the leg, the palm is on the boot (0.176-0.178 m from the leg axis, 0.11-0.20 allowed), it is on the camera side (palm side . camera 0.94), no finger joint is inside the boot (nearest 0.117 m from the axis), and it lets go.
- **Take t11** (`game/t11_pale_wet/`): shot on a local tree only, `c5hand-light-take` = next-build lighting `fe70b8c8` + this branch (never pushed). The take tool prints C5HAND_LEG: palm side . camera 0.99 (yaw 0), 0.94 (yaw 45), 0.98 (yaw 90).
  - `leg_x3_yaw0_45_90_t10_vs_t11.png`: x3 game-camera crops, X8 look (t10) beside pale and wet (t11). `zz45_raw_bright_x3.png`: yaw 45, raw and brightened. `boot_x6_*`: the boots at x6. `close_yaw45_t10_t11.jpg` and `*_close.png`: zoom 3.5.
  - **Glow guard:** at the game stills, the hand pixels' luma is mean 25-34, max 65-80; the hero's head and horns are p95 52-55, max 76-147 under the same light. The hand is never brighter than his lighter parts, so it doesn't read as self-lit.
  - **Honest line:** contact is right and proven in close-ups; at the game camera the hand is ~7 px on the boot. Pale and wet makes it a little lighter clasp in the close-ups; at x3 it is still only a few dull px. The coordinator makes the call.
- **Wrist lines:** the wrapped UV band at the wrist shows a few dark lines across the wrist and lower palm in the gate close-ups. At the game camera they are not visible (the hand is ~7 px).
- **Pages:** `pages/gateB_b5/` (every frame, palm/side/top with the shin proxy and wide); `checks/b5.log`, `checks/gateB_b5.json`.

## Caps (written on the rig as joint_caps, enforced by the builder)

- lean -25..35
- side -30..+55 (round 2, main's call; it was 12): the forearm leans sideways so the palm can close round a shin
- forearm roll 45
- wrist 35, wrist side 20
- finger joints [-20,85] / [-10,100] / [-10,75]
- splay 15
- thumb -15..35
- root z at most -0.08 (the elbow stays under the mud)

## Clips (60 fps, own/)

| Clip | Length | Notes |
|---|---|---|
| Rise | 0.7 s | Fingers splayed, clawing up out of the mud. SullenHandBody scales it to rise(secs). |
| Idle | 2 s loop | |
| Grab | 0.36 s | A fast clench at rate 1. |
| Hold | 1.2 s loop | A closed grip with a slow straining drift. The forearm stays near upright: lean 12±4, wrist 26±4, root -0.10. |
| Sink | 0.8 s | Back under. SullenHandBody scales it to 0.6 s and hides the body at 0.95. |

**Elbow end against the mud (y 0 at the spawn).** Every frame of every clip is checked, and the builder stops on anything above -0.03 m.

| Clip | Highest point (b2, rig size) | Frame |
|---|---|---|
| Rise | -0.0791 | f42 |
| Idle | -0.0790 | f3 |
| Grab | -0.0647 | f16 |
| Hold | -0.0668 | f1 |
| Sink | -0.0668 | f0 |

At scale 1.3 the worst case is -8.4 cm.

## What's here (everything was looked at full size)

- **`pages/gateA/`:** one sheet per bone, rest beside pose, from palm, side, back and 3/4. Also `gateA_combined.jpg` (fist, claw, leg grip, fist+flex+roll) and `gateA_00_rest.jpg`. Main passed gate A.
- **`pages/gateB_b1/`:** every frame of every clip, first clip build (Hold lean 26).
  - `*_hand_*`: palm and side close-ups following the hand.
  - `*_wide_*`: a 3/4 view with a mud plane.
  - Main passed these.
- **`pages/gateB_b2/`:** the same pages for the final b2 clips (near-upright Grab/Hold for the 1.3 scale). Rise and Idle are unchanged from b1.
- **`checks/`:**
  - `b1.log`, `b2.log`: the builder logs (cap top per clip, worst stretch per clip).
  - `gateA.json`, `gateB_b1.json`, `gateB_b2.json`.
  - `tests_t1.log`, `tests_t2.log`: the Godot test runs.
  - `x8_md5_before.txt`.
- **`game/`:** in-game takes with `tools/c5hand_take.gd`. Forward+ D3D12, 1280x720 at 60 fps, `--no-warmup`, own APPDATA, memcap 5, nothing saved. They run on the Mire floor (5-6), because 5-1 has no mud cells.
  - `t5_scale13/`: the final take.
    - `hand.mp4`: a hand bursting up beside the hero through the bubbles (Hands.at); a slow Rise, then Idle, Grab and Hold; a hand gripping at his leg; Hands.at on the hero.
    - `hand_*.png`: game-camera stills (size 22) and `_close` stills (zoom 3.5).
    - `leg_*_x3.jpg`: x3 crops of the leg grip next to the hero's own hand.
    - `events.txt`: frames and the hand.r height. In the leg grip it is 0.29 m.
  - `t4_scale15/`: the same leg stills and take at scale 1.5, for the scale call.
  - `leg_x3_15_vs_13.jpg`: 1.5 next to 1.3.

## Tests

- **t1:** import 0 errors. Groups guardian_tripo, own_clips_only, c5_sullen_hand, fifth_circle_rules, fifth_circle_mire, c5_mobs_solo: ok 354, FAIL 0, SCRIPT ERROR 0.
  - In this run c5_sullen_hand stopped early on a freed object. Its lambda now holds only a weak ref.
- **t2:** c5_sullen_hand: ok 16, FAIL 0, SCRIPT ERROR 0.
  - Checks: the body, the X8 paint, the rig, that no stock clip gets through, that nothing glows, and Rise, Grab, Hold, Sink and gone on own clips only.
- **t3** (scale 1.5): c5_sullen_hand, guardian_tripo, own_clips_only: ok 246, FAIL 0, SCRIPT ERROR 0.
- **t4, the pre-push parse check:** import 0 errors; c5_sullen_hand ok 16, FAIL 0, SCRIPT ERROR 0 (`checks/tests_t4_prepush.log`).

## Reconcile (also in MERGE_NOTES.md)

- The mob_models "sullen_hand" entry used to point at the MB6 Gnasher's paint (c5mobs' c5_hand_body.py plan). It now follows the contract: paint {"x8": x8_c5_drowned.jpg}, rough {"x8": x8_c5_drowned_rough.jpg}, scale 1.3, and a notes line.
- c5_hand_body.py is not used and not changed.
- sullen_hand_body.gd's header comment still says "MB6". That is c5mobs' file, so it is left alone.

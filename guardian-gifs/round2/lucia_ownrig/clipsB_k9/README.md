# Lucia gate B, k9 (rig b16, bake k9m)

Rework of the k8 clips following queue_lucia_k9.md (items A to G). The same 16 clips are still her own. Rig b16 is installed.

## Per item
- **A, weapon read.** New guard pose for idle, walk and run, solved as a whole hold. The forearm is carried out to her right and level. The fist sits outside her silhouette at the waist. The blade stands about 11 degrees out from vertical, with its flat face to the foe. Lugate elevation: idle 81..81, walk 81..81, run 80..82. Proof:
  - `ingame/weapon_yaws_ingame.jpg` and `ingame/y*.png` are real Godot takes at zoom 8, yaws 0, ±20, ±45 and ±90, with idle, walk and run held at 0.3. They come from the new `--turns` flag in main.gd's guardian_look.
  - `weapon_angles/` holds the Blender pages for the same views.
- **B, distinct attacks.** Every attack was reworked:
  - roar: chest out, head back, sword to the sky, left fist, wings flared.
  - shard: left hand up to the halo, coil, then a forward fling with the left arm.
  - supernova: crouch with the wings wrapped forward, then a wide burst.
  - dive: crouch, wing beat, leap with tucked legs, then a downward plant.
  - eclipse: one-handed wind-up, then a two-handed 360 degree spin with the blade low, ending in a low guard.
  - lance: thrust with the left fist as counterweight.
  - constellation: three rising stabs, then a left palm push.
  - feathers: the wings snap forward, lean in, left sweep, sword pulled back.
  - starfall: both hands raise the sword, a held charge with tremor, then the point slams down.
  - hit: torso and sword arm knocked back, head back, left fist up.

  `silhouettes_k9.jpg` shows each attack's key silhouette with idle as reference. Row 1 is the game camera at zoom 8, row 2 yaw 0, row 3 side.
- **C, free arm.** In hits and holds the left arm is a fist, a counterweight, a reach or a cast.
- **D, wing primaries.** Done at the rig in b16 (rig_a.py):
  - A new `wing_tip.<s>` bone, child of wing_hand, takes the lowest primary group (l 195 and r 186 verts), so those primaries fan with the wing.
  - `trim_box` removed 48 verts of the longest torn tips.
  - The clips key a wing_tip spread that keeps the fan open in feathers.
- **E, kneel.** The sword is planted point-down in front of her right foot and the left hand rests on the hilt. Hips drop 0.32, lean 22, head bowed, wings drooping. Knees reach 60 (the cap), with the left foot set back. Standup reverses it.
- **F, death.** The sword drops first. The knees then buckle in two stages (d_bk) before she tips over, with the hips lowered through the fall (no plank pivot).
- **G, walk loop.** The duplicate end frame is dropped. Loops are now idle 0-179, walk 0-65, run 0-42.
- **Dive root motion.** The game drives the leap: enemy.gd lerps the position and lifts the model by `sin(k*PI)*leap_height`. A new per-attack `leap_height` was added (default 3.0, so other Guardians are unchanged). lucia_dive is set to 2.1 m because her clip lifts its own root about 0.8 m (probe: hips +0.82 m, feet off the floor at f40).

## Numbers (bake k9m, every 60 fps frame; tables/gates.txt, lugate.json)
- **Blade clearance:** worst skull 0.150 m (supernova), worst halo 0.134 m (supernova). Every other clip is at 0.17 m or more.
- **Limits:**
  - elbow ≤ 88, so roll_rule is 0 frames
  - wrist ≤ 30
  - knee ≤ 60 (kneel)
  - hipF ≤ 35
  - wing fold -15, curl 0
- **CAPWARN:** only eclipse ec_guard shoulder_back.l 33 > 30.
- **Strut** (strut_k9.py, b16 parts, 7 yaws, every 2nd frame): 141 fails, against 345 in k8.
  - Hair: 0 fails.
  - Robe: up to 0.272 m, at constellation and death, yaw +45/+70.
  - Wing: up to 0.40 m, in feathers (the beat), dive, and kneel/standup at ±90 (drooped wings).
  - Not fully met.
- **Foot slide** (tables/slide.json): planted drift is 0 in every one-shot except these:
  - dive 2-5 cm (the landing)
  - death 6-7 cm
  - walk about 2 cm
  - run 5-9 cm (unchanged from k8)
  - eclipse 22-32 cm: the feet pivot under the full turn, so this is a spin, not a slide.
- **Limb gate:** 1543 pair-frames, all shallow (worst 5.5 cm). These are the same rest contacts as k8: arm_l and arm_r against the trunk, and the wing roots.
- **Events:** regenerated with guardian_events.py into data/guardian_events/lucia.json.

## Tests
Godot 4.7.2 with --retries 0: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips, clip_events, guardian_death_props, second_circle_guardians, second_circle_movesets, vfx, cast_fx. Result on bake k9m: all 13 groups print ALL TESTS PASSED, 0 SCRIPT ERROR.

## Self-review (lessons section 13)
An independent reviewer subagent got only the checklist and the sheet paths. Its flags, checked one by one:
- **(a) Sword near the head/halo (roar, starfall f42, supernova f28, constellation f58, gait side views).** Measured in 3D every frame, the minimum is 0.134 m (above 8 cm). These are overlaps in projection, not contact. No change.
- **(b) Dark gap under raised arms, and the dark oval on the robe side at the thigh when the legs part.** This is the known robe side-slit hollow from k8. It is not fixed in this round.
- **(c) Idle secondary motion is weak at sheet scale.** Accepted.
- **(d) Hip plate dark slab, wing seam, and sawtooth row of primaries behind the legs in lo_front.** The plate is the texture. The primaries are the torn feather tips, which b16 already trimmed. Not changed further.
- **(e) Hit f10 had no readable sword, and the sword is hidden at the game camera in the starfall slam, dive landing and kneel.**
  - Hit is **not fixed** at yaw 0 and -20. With the arm knocked back at f10, the blade hides behind her body there. It shows at +20, ±45 and ±90 (`weapon_angles/gB_hit_p01.jpg`). This is a 0.6 s flinch.
  - The planted blades are hidden by her body and robe. They are not in the floor: the lowest tip is 0.14-0.26 m above it.
- **(f) hit looked like idle.** Fixed: hit was rebuilt with a lean of 31, the sword arm flung out and the left fist up. The reviewer also judged shard, dive and starfall-charge close to idle and to each other. In the yaw 0 and side rows they differ (left arm at the halo, crouch and tuck, two-hand raise), but at the game camera they all keep a raised sword. **Partly met.**
- **(g) The hit left hand was slack.** Fixed: it is now a raised fist.
- **Other: kneel never kneels.** The knees were raised to the 60 cap and the left foot set back. It still reads as a deep bow on her sword more than a kneel, because the 60 degree knee cap rules out a real kneel. **Partly met.**
- **Other: dive shows no lift.** The sheets frame each frame on her own bounds. The lift is real (probe +0.82 m), and in game it is added to the enemy.gd arc.
- **Other: the dive sword snaps between f48 and f49.** This is the strike frame of the downward plant (tip speed peak at f49, slide.json). Not changed.

## Not met or known
- kneel: reads as a bow more than a kneel.
- kneel, standup and starfall: the planted tip is 0.20-0.26 m above the floor. The hammer grip limits how low it can go.
- Wing strut is still over 0.25 m in feathers, dive and kneel.
- The robe side slit is hollow.
- Eclipse CAPWARN: shoulder_back.l 33.
- The attack silhouettes at the game camera all keep the sword raised.
- In hit f10 the sword hides behind her body at yaw 0 and -20.

## Files
`sheets/` (every frame, game camera plus side), `closeups/` (up and lo, side and front, at key frames), `silhouettes_k9.jpg`, `weapon_angles/`, `ingame/`, `tables/`.

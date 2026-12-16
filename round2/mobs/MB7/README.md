# MB7: the legless ghost (round 2, mobs)

The base for **Lost Soul** (wail), **Gloom** (brush) and **Rain Wraith** (sleet shoot and touch). Branch `tripo-mobs-mb7`, commit 9db40aa7 (round 2 4867c609, then the no-emission fix).

## Round 2 rework (manager review of 63be55f / f9947124)
1. **Hit** is now a real recoil. The chest snaps back and away (chest X-16 Z12), the head whips (X-20 Z18), and both arms come IN and up (raise 60-64, elbow 84-88), then counter-sway and settle by 0.6 s. At the game camera it reads clearly differently from Wail's spread arms (gateB/attacks.jpg, cols 3 and 7).
2. **Cast** has a gather at 0.45 s: the hands are drawn in before the chest, and the body draws back. At 0.63 s both arms thrust FORWARD (raise 100, elbow 8), the wrists extend so the palms face out, and the hips lean in 18.
3. **Death:** the old one-arm reach is gone, and the body keeps moving through f10-f50. A short recoil at 0.15 s (head back, arms tucking), then a drift at 0.5 s (the body dips 10 cm, the arms fall), then the sink and fold (death_every3.jpg rows 1-3).
4. **Triangles 23.9k → 17.9k.** The robe gets a back only below z 1.12 m, the part the game camera sees under the hem tatters; the cloth above lies on the body. The backs are thin (0.5 mm robe, 0.3 mm hair) with no rim. See-through from the game camera, 8 yaws: rest 0.00 %. The worst clip frame is 0.16 % (Death f150, the pooled hem), all ≤ 1 % (closeups/hair_backs_r4_vs_r6.jpg: hair backs old (top) vs new).
5. **Variants** (variants/variants.jpg: base / gloom / rain wraith, front and game; variants/hood.jpg):
   - `mb7_gloom.glb`: the same body, repainted near-black with faint pale-violet eyes. 17.9k tris.
   - `mb7_rain_wraith.glb`: a pale sleet repaint, pale-blue eyes, and a simple cloth hood (lat-long cowl round head and hair, face opening, draped to the shoulders, weighted to head/neck/chest). 19.4k tris.
   - Both share the skeleton, so mb7_clips.glb drives them. The tripo entries for gloom and rain_wraith point at them (data/mob_models.json, tools/mob_tripo/entries/mb7.json).
   - **Never self-lit** (manager fix after round 2): the eyes are albedo paint only, toned down: faint pale violet (0.48,0.42,0.62) on Gloom and pale blue (0.62,0.72,0.82) on Rain Wraith. Neither glb has an emissiveFactor or KHR_materials_emissive_strength. variants.jpg and ingame/ingame_z8*.jpg are re-shot on this build.
   - **Gloom size:** mobs.json scale 0.55 × entry scale 1.0. The drawn height in Godot (tests' _drawn_height: mesh top × model scale) is 0.99 m, under the 1.44 m (0.8 × 1.8 m) limit. The test line reads "the gloom is small (1.0 m)". ingame/ingame_z8_crop.jpg shows it between a Lost Soul and a Rain Wraith.
   - A Godot fix was found here. Blender's jpg carries Exif/ICC segments, Godot 4.7's glTF import refuses that embedded jpg, and the body came in white. variant_mb7.py now strips those segments.

## Base
- **Body:** the raw Tripo file, turned to face -Y and scaled to 1.8 m. The hem tip sits at z = 0.
- **One-sided cloth:** the robe and the hair cards were one-sided. Each now has a back (solidify, 0.5 mm robe below z 1.12 / 0.3 mm hair, no rim, 0.55 darker inner material).
- **Rig:** `Rig_Medium`, so RigClips attaches.
  - Trunk: root, hips, spine, chest, neck, head.
  - Arms: shoulder, upperarm, elbow_h, lowerarm, wrist, hand, handslot.
  - Hem: 8 chains `spring_robe_<f|fl|l|bl|b|br|r|fr>_1..4`. HeroSprings kind is robe.
  - There are no leg bones. The weights are analytic, not bone heat.
  - 47 deform bones, 17.9k triangles (raw 11.0k).
- **Clips (60 fps, Bezier, eased).** The hem is baked from a lagging spring follow with wind, a stir, neighbour coherence, a per-link cap and a floor.
  - Float 3.0 s loop, Float_Drift 1.6 s loop, Float_Fast 1.0 s loop, Hit 0.6 s (recoil).
  - Death 2.6 s: starts at the float height (Enemy._on_died drops a dead float's model to y 0), recoils, sinks, and folds forward onto the floor with the robe pooling.
  - Death_Low: the same fall from y 0, for the non-float rain_wraith.
  - Wail 1.8 s (peak 0.76), Claw 1.2 s (strike 0.5; touch/brush), Cast 1.5 s (gather 0.45, two-handed forward thrust 0.63; sleet shoot).
  - Grasp 2.0 s and Rise 1.4 s were made before the mapping change. They are in the file, unaliased.

## What was checked
- **gateA/** (re-run on the round-2 body; the worst stretch is 8.7 at the clavicle-up + side-90 extreme, against 27 on the old body; the worst red share is 0.9 %, from the hem front-only back-45 sweep)
  - `weights.jpg`: weights.
  - `sweep_*.jpg`: every bone through its range (trunk, head, shoulders, elbows with wrists, hem, combos), at front/side/back/game/up-game, with red see-through and stretch numbers.
  - `mesh_audit_arms.jpg`: the mesh audit (`handoff/tools/mesh_audit/audit.py`). Raw vs rigged: 0 cm² of raw surface lost, arm coverage 100 % at the 140° test raise. The crops are at the clips' largest raise (Grasp f21, raise 117, elbow 54).
- **gateB/**
  - `clip_<Name>.jpg`: 8 frames per clip at game / front / side / game z8.
  - `death_every3.jpg`, `death_side.jpg`, `attacks.jpg` (silhouettes at the strike).
  - `gateb.json`: every-frame numbers.
- **closeups/**: per clip, the extreme arm frame and the extreme hem frame from 5 views.
- **ingame/**: `ingame_z12_z8.jpg` and `ingame_z8_crop.jpg` (final build, Mob look New). Lost Soul, Gloom and Rain Wraith side by side in the game (guardian_look shot), zoom 12 (top) and 8 (bottom), idle (left) and attack at 0.42 (right), each in its own glb.

Caps (joint_caps on the rig): shoulder raise 120, back 30, elbow 110, forearm roll 45, wrist 40 / side 25 / roll 30, spine 25/20, chest 20/15, hips 35/30, neck 25/25, head 30/35/20, hem link 45.

| clip | frames | cap fails | max raise | max elbow | max fore roll | max wrist | hem max / range deg | hem tip flicker, last 0.5 s, deg/frame | lowest z m | hand-trunk cm |
|---|---|---|---|---|---|---|---|---|---|---|
| Float | 181 loop | 0 | 33 | 38 | 0 | 20 | 11.0 / 7.1 | 0.24 | -0.040 | 23.1 |
| Float_Drift | 97 loop | 0 | 40 | 27 | 0 | 10 | 9.6 / 6.6 | 0.22 | -0.004 | 27.1 |
| Float_Fast | 61 loop | 0 | 44 | 18 | 0 | 15 | 11.2 / 8.5 | 0.57 | 0.104 | 32.2 |
| Hit | 37 | 0 | 64 | 88 | 0 | 25 | 19.1 / 15.9 | 1.02 | -0.010 | 11.9 |
| Death | 157 | 0 | 100 | 50 | 0 | 30 | 111.8 / 110.9 | 0.76 | -0.041 | 14.0 |
| Death_Low | 157 | 0 | 100 | 50 | 0 | 30 | 111.8 / 110.9 | 1.47 | -0.030 | 14.0 |
| Wail | 109 | 0 | 105 | 60 | 0 | 30 | 20.8 / 19.2 | 1.09 | -0.062 | 27.3 |
| Claw | 73 | 0 | 117 | 70 | 0 | 35 | 36.7 / 36.2 | 2.19 | -0.024 | 25.3 |
| Grasp | 121 | 0 | 95 | 43 | 0 | 36 | 19.0 / 15.8 | 0.22 | -0.120 | 24.7 |
| Cast | 91 | 0 | 105 | 45 | 0 | 35 | 19.6 / 19.2 | 1.70 | -0.029 | 24.5 |
| Rise | 85 | 0 | 95 | 60 | 0 | 12 | 16.8 / 16.4 | 1.16 | -1.190 | 4.5 |

- **Elbow roll §18:** never flex >110 (max 88, Hit), and forearm roll 0 throughout.
- **Wrist §19:** max 36 ≤ 40. Wrist snaps (>15°/frame) 0. Angular spikes 0. Loop seams 0.0°.
- **Prop gate:** n/a (holds nothing). **Foot slide:** n/a (no feet). A ghost drifts.
- **Springs differ from rest in every clip:** per-link swing range 6.5-8.5° in the loops and 14-37° in the moves. The one-shots' hem is smoothed over ±3 frames, so settled cloth doesn't flicker (Death tip 5.7 → 0.7°/frame).
- **Lowest z:**
  - Hem tips dip 1-6 cm under the floor in Float and Wail. In the game the floats ride 0.5 m up and the rain wraith's hem is sleet.
  - Grasp's -12 cm is on its reach-down. It is unaliased now.
  - Rise starts in the floor by design.
- **In-game probe §20** (tools/character_fit/mb7/probe_mb7.gd): the own clips, as Godot imports them, are played on the tripo body's skeleton and compared with Blender at 6 times per clip, over 10 bones (hips, head, hands, forearms, 4 hem tips).
  - Rests: equal (0.06°, 0 cm).
  - Max error per clip is under 1 cm (round 2, final build): Wail 0.94, Hit 0.62, Death_Low 0.42, Cast 0.37, Grasp 0.28, Death 0.19, the rest ≤ 0.13.
  - This run caught and fixed two faults:
    - The clips started at 1/60 s, which gave each loop a held frame at the seam (fixed with export_anim_slide_to_zero).
    - Death's pooled hem flickered about 6°/frame (fixed with the smoothing above).
- **Godot:** the import and tests `guardian_tripo, mob_models, own_clips_only, second_circle_mobs, third_circle_mobs` all passed, with 0 "couldn't resolve track" warnings. The body glbs carry no animations.

## Reviewer flags (one independent reviewer, given the sheets and the checklist)
1. The death hem showed red (back faces) where it folded under at the floor (f73-79, visible at the game camera).
   - FIXED: the hem splays outward early in the fall, and on the floor a strip spreads away from the body, never back under it.
   - closeup_Death now shows only specks.
2. Red slivers at the sides of the neck when the head goes back. They show only in medium close-ups and come from the hair cards' rims. ACCEPTED MINOR.
3. The idle and fast drift had low amplitude.
   - FIXED: the idle bob went 2.5→4 cm, with fore/aft sway 1.5 cm.
   - Arm sway went ±5→±9° plus ±4° out, with elbows ±10° and wrists ±8°. The hem stir went from 9° to 14-16°.
4. Death_Low looks like Death. This is by design: it only drops the start lift for the non-float mob. Hit's recoil reads close to Wail's peak (MINOR).

## Accepted minors
- Neck-side hair-rim slivers in close-ups.
- Small red specks at the waist wrap in 3x close-ups.
- Upper-arm girth -8 to -11 % at raises ≥ 90 (seen only at Wail/Grasp peaks).
- A single hem chain swung alone tears between strips (gate A hem sweep). The clip bake keeps neighbours within about 20°, so it never happens in the clips.
- Round 2 reviewer (one independent reviewer, given the sheets):
  - Hit PASS and Death PASS (the opening could drift more; it does).
  - Cast's gather was at the face: FIXED, now the hands are before the chest and the palms face out at release.
  - See-through PASS, variants PASS. Nit: the hood top is a smooth dome. ACCEPTED: it reads as cloth at the game camera.

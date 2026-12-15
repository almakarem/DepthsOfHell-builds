# MB7: the legless ghost (round 2, mobs)

The base for **Lost Soul** (wail), **Gloom** (brush) and **Rain Wraith** (sleet shoot and touch). This follows the mapping change in MAPPING 2c52fcc: Mired Soul and Possessed get their own bodies, X8 and X9. Branch `tripo-mobs-mb7` in the game repo, commit f9947124.

- **Body:** the raw Tripo file, turned to face -Y and scaled to 1.8 m. The hem tip sits at z = 0.
- **One-sided cloth:** the robe and the hair cards were one-sided. Each now has a back (solidify, 5 mm robe / 1.5 mm hair, with a 0.55 darker inner material). The see-through share at rest is at most 0.1 % from every view.
- **Rig:** `Rig_Medium`, so RigClips attaches.
  - Trunk: root, hips, spine, chest, neck, head.
  - Arms: shoulder, upperarm, elbow_h, lowerarm, wrist, hand, handslot.
  - Hem: 8 chains `spring_robe_<f|fl|l|bl|b|br|r|fr>_1..4`. HeroSprings kind is robe.
  - There are no leg bones. The weights are analytic, not bone heat.
  - 47 deform bones, 23.9k triangles. The raw was 11.0k; the robe and hair backs double it.
- **Clips (60 fps, Bezier, eased).** The hem is baked from a lagging spring follow with wind, a stir, neighbour coherence, a per-link cap and a floor.
  - Float 3.0 s loop, Float_Drift 1.6 s loop, Float_Fast 1.0 s loop, Hit 0.6 s.
  - Death 2.6 s: starts at the float height (Enemy._on_died drops a dead float's model to y 0), recoils, sinks, and folds forward onto the floor with the robe pooling.
  - Death_Low: the same fall from y 0, for the non-float rain_wraith.
  - Wail 1.8 s (peak 0.76), Claw 1.2 s (strike 0.5; touch/brush), Cast 1.5 s (two-handed release 0.63; sleet/shade shoot).
  - Grasp 2.0 s and Rise 1.4 s were made before the mapping change. They are in the file, unaliased.

## What was checked
- **gateA/**
  - `weights.jpg`: weights.
  - `sweep_*.jpg`: every bone through its range (trunk, head, shoulders, elbows with wrists, hem, combos), at front/side/back/game/up-game, with red see-through and stretch numbers.
  - `mesh_audit_arms.jpg`: the mesh audit (`handoff/tools/mesh_audit/audit.py`). Raw vs rigged: 0 cm² of raw surface lost, arm coverage 100 % at the 140° test raise. The crops are at the clips' largest raise (Grasp f21, raise 117, elbow 54).
- **gateB/**
  - `clip_<Name>.jpg`: 8 frames per clip at game / front / side / game z8.
  - `death_every3.jpg`, `death_side.jpg`, `attacks.jpg` (silhouettes at the strike).
  - `gateb.json`: every-frame numbers.
- **closeups/**: per clip, the extreme arm frame and the extreme hem frame from 5 views.
- **ingame/**: `ingame_z12_z8.jpg`. Lost Soul, Gloom and Rain Wraith side by side in the game (guardian_look shot), zoom 12 (top) and 8 (bottom), idle (left) and attack at 0.42 (right). They wear the base paint; the recolours are not part of this round.

Caps (joint_caps on the rig): shoulder raise 120, back 30, elbow 110, forearm roll 45, wrist 40 / side 25 / roll 30, spine 25/20, chest 20/15, hips 35/30, neck 25/25, head 30/35/20, hem link 45.

| clip | frames | cap fails | max raise | max elbow | max fore roll | max wrist | hem max / range deg | hem tip flicker, last 0.5 s, deg/frame | lowest z m | hand-trunk cm |
|---|---|---|---|---|---|---|---|---|---|---|
| Float | 181 loop | 0 | 33 | 38 | 0 | 20 | 11.7 / 7.0 | 0.24 | -0.040 | 23.1 |
| Float_Drift | 97 loop | 0 | 40 | 27 | 0 | 10 | 11.3 / 6.5 | 0.22 | -0.004 | 27.1 |
| Float_Fast | 61 loop | 0 | 44 | 18 | 0 | 15 | 13.0 / 8.5 | 0.62 | 0.105 | 32.2 |
| Hit | 37 | 0 | 78 | 50 | 0 | 25 | 17.4 / 14.3 | 0.34 | -0.012 | 25.7 |
| Death | 157 | 0 | 100 | 40 | 0 | 30 | 111.7 / 110.5 | 0.70 | -0.038 | 14.0 |
| Death_Low | 157 | 0 | 100 | 40 | 0 | 30 | 111.9 / 110.8 | 1.45 | -0.035 | 14.0 |
| Wail | 109 | 0 | 105 | 60 | 0 | 30 | 22.6 / 19.2 | 1.10 | -0.062 | 27.0 |
| Claw | 73 | 0 | 116 | 70 | 0 | 35 | 37.3 / 36.5 | 2.19 | -0.023 | 25.3 |
| Grasp | 121 | 0 | 95 | 43 | 0 | 36 | 20.7 / 16.9 | 0.21 | -0.119 | 24.7 |
| Cast | 91 | 0 | 79 | 104 | 0 | 35 | 19.5 / 19.0 | 0.99 | -0.021 | 12.3 |
| Rise | 85 | 0 | 95 | 60 | 0 | 12 | 16.8 / 16.4 | 1.16 | -1.189 | 4.5 |

- **Elbow roll §18:** never flex >110 (max 104, Cast), and forearm roll 0 throughout.
- **Wrist §19:** max 36 ≤ 40. Wrist snaps (>15°/frame) 0. Angular spikes 0. Loop seams 0.0°.
- **Prop gate:** n/a (holds nothing). **Foot slide:** n/a (no feet). A ghost drifts.
- **Springs differ from rest in every clip:** per-link swing range 6.5-8.5° in the loops and 14-37° in the moves. The one-shots' hem is smoothed over ±3 frames, so settled cloth doesn't flicker (Death tip 5.7 → 0.7°/frame).
- **Lowest z:**
  - Hem tips dip 1-6 cm under the floor in Float and Wail. In the game the floats ride 0.5 m up and the rain wraith's hem is sleet.
  - Grasp's -12 cm is on its reach-down. It is unaliased now.
  - Rise starts in the floor by design.
- **In-game probe §20** (tools/character_fit/mb7/probe_mb7.gd): the own clips, as Godot imports them, are played on the tripo body's skeleton and compared with Blender at 6 times per clip, over 10 bones (hips, head, hands, forearms, 4 hem tips).
  - Rests: equal (0.06°, 0 cm).
  - Max error per clip is under 1 cm: Wail 0.94, Hit 0.62, Cast 0.34, Grasp 0.28, Death 0.14, the rest ≤ 0.16.
  - This run caught and fixed two faults:
    - The clips started at 1/60 s, which gave each loop a held frame at the seam (fixed with export_anim_slide_to_zero).
    - Death's pooled hem flickered about 6°/frame (fixed with the smoothing above).
- **Godot:** the import and tests `guardian_tripo, mob_models, own_clips_only, second_circle_mobs, third_circle_mobs` all passed.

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
- The in-game takes (ingame/) were shot on clip build c8. The final c11 differs only in the hem smoothing on the one-shots, the Grasp wrist (-6°) and the clip start time.

# Lucia gate B k10 (bake k10c, rig b16 unchanged)

This round covers only the five items in queue_lucia_k10.md. The other 7 clips are unchanged from k9 (idle, walk, run, lance, constellation, supernova, death).

## 1. Five attacks get their own shapes
See `silhouettes_k10.jpg`. Its six rows are:
1. the game camera, as a silhouette
2. yaw 0, silhouette
3. yaw 45, silhouette
4. yaw 0, textured
5. yaw 45, textured
6. side view, textured

The yaw 0 and yaw 45 silhouettes are the textured tiles thresholded off their flat background.

- **roar f55:** the sword arm is flung out to her right, level, with the blade rising out past the fist (angles ua 88, out 86, roll 45). The left fist is out to her left, the head is back, and the wings spread high (beat +34).
  - It reads as a T with a diagonal blade more than a full X: the wings spread level rather than up.
- **starfall f42, the charge:** both hands are overhead in front of her brow and the sword stands vertical above the halo. The wings are raised high and close (beat +30, sweep +18, fan +8). This reads as an I.
  - The left hand is an open palm against the grip's side, not closed on the hilt. A left hand on the hilt overhead crosses the arm (an arm_across CAPWARN).
  - A new key at 0.07 (sf_lift) raises the sword out in front of her face on the way up. Before it, the blade passed through her head (skull clearance was 0.002).
- **shard f31, the pluck:** the left arm is straight up above the halo with the hand open. The sword is lowered at her right hip, blade down and out, and stays low through the coil and the fling.
- **dive f40, airborne:** the body pitches forward by up to 48 degrees (a hip pitch over the leap) and the sword points down beneath her. The wings sweep back and up (beat +22, sweep +22).
  - The left hand's key places it on the hilt, but the reviewer saw only one hand on the sword.
  - The last airborne key moved from 0.40 to 0.38, so the pitched-to-upright landing is spread over about 5 frames instead of 2.
- **feathers f45, the beat:** the wings sweep forward round her front (sweep -62) and the sword is pulled back low behind her right hip, blade down and back.
  - At yaw 0 this reads as a wrapped column rather than widest at mid-height. Sweep -44 left the wings beside her, and -78 closed them into a cocoon.

## 2. Kneel: the tip touches the floor
The tip is now 0.004 m off the floor at f59 (standup f0: 0.006 m), down from 0.20-0.26 m.
- The plant uses a hilt that slides through her fist. The handslot.r bone is keyed up to 0.17 m along the blade, so the fist stays on the grip, toward the pommel; the pommel sits 0.228 m below the fist.
- With the blade more upright and the lean at 46, the arm alone gets the tip to 0.16 m. The slide covers the rest.
- The left hand stays on the hilt.
- The game already keys handslot.r (the death sword drop), so the slide plays in game.

## 3. Eclipse: a pivot on the planted left foot
- The body orbits the left foot: the hips shift by L - R·L each key. Keys are 20 degrees apart.
- The right foot steps round, lifted up to 0.06 m between plants every 120 degrees.
- The wind-up and the guard now keep the rest stance.
- The feet are set directly with gmoves.stand. The capped wrapper had eased the steps in, which slid the pivot foot.
- Slide: pivot foot 1.2 cm (was 22-32 cm), stepping foot 2.8 cm.

## 4. Strut: the 8 worst fails
`tables/strut_worst8.jpg` shows each one at its failing yaw, in game pitch close-up, unchanged:
- wing: feathers f32 (-70) and f36 (+45), standup f8 (+90), kneel f52 (+90) and f16 (-90), dive f30 (-45)
- robe: constellation f94 (+70), death f26 (+45)

Strut total: 189 fails, up from 141 in k9m. New fails come from the starfall raise (wings high, at most 0.31 m) and the roar spread. Full table: `tables/strut.txt`.

## 5. Hit f10: the blade stays out of the body
- The guard is knocked out and back (guard dx -0.14, dy +0.08, dz +0.10).
- `weapon_angles/gB_hit_p01.jpg` shows the full blade at yaws 0, ±20, ±45 and ±90.

## Checks (bake k10c, every frame; tables/gates.txt, lugate.json)
- **Clearance:** blade to skull min 0.150 m and to halo min 0.105 m (dive f25). All are above 0.08.
  - roar: skull 0.350, halo 0.333
  - starfall: skull 0.209, halo 0.340
  - feathers: skull 0.399, halo 0.390
  - shard: skull 0.472
  - hit: skull 0.472
- **Caps:**
  - elbow ≤ 107; roll rule 0 frames
  - wrist ≤ 30
  - knee ≤ 60
  - hipF ≤ 35
  - fold -16, curl 0
- **CAPWARN:** only eclipse ec_guard shoulder_back.l 33 > 30, the same as k9.
- **Slide:** 0 in roar, starfall, shard, feathers, hit, kneel and standup.
  - eclipse: 1.2 and 2.8 cm
  - dive: 3.6 and 5.3 cm
  - death: 6-7 cm (unchanged)
  - run: 5-9 cm (unchanged)
- **Limb gate:** 1615 pair-frames, all shallow rest contacts (worst 5.5 cm).
- **Events:** regenerated.

## Tests
13 groups at --retries 0 (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips, clip_events, guardian_death_props, second_circle_guardians, second_circle_movesets, vfx, cast_fx). Result on bake k10c: every group prints ALL TESTS PASSED, 0 SCRIPT ERROR.

## Self-review (section 13)
One independent reviewer saw only the checklist and the sheet paths, on bake k10b. I checked its flags against bake k10c:
- **Fixed in k10c:**
  - roar missed the X. The sword now goes out to her right, not up beside her face.
  - feathers' wings stayed beside her. They now sweep round her front.
  - dive's pitched-to-upright pop at f49-50 is now spread over more frames.
- **Not real (the measurement disagrees):**
  - Sword within 8 cm of the face in starfall f42, roar f55 and hit f10. These are projection overlaps; the per-frame clearances above are all at least 0.105 m. In starfall f42 her fists, not the blade, are in front of her brow.
  - Eclipse f49-50 snap: this is the spin itself, 20 degrees per 1.6 frames (a full turn in 0.5 s).
- **Known and out of k10 scope:**
  - the robe side-slit hollow (dark wedge in the side views)
  - kneel still reads as a deep bow, with knees at the 60 cap
  - the dive wings read as flat slabs at f40
  - shard pluck and fling both carry the low diagonal sword
  - hit f10 still has the sword up beside her at the game camera, but the blade stays outside her body (item 5)

## Files
- `sheets/`: every frame of the changed clips (hit, kneel, standup, roar, starfall, shard, dive, feathers, eclipse)
- `closeups/`
- `silhouettes_k10.jpg`
- `weapon_angles/gB_hit_p01.jpg`
- `tables/`: strut_worst8.jpg, strut.txt, slide.json, gates.txt, lugate.json, limb.json

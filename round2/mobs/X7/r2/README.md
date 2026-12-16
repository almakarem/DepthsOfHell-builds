# X7 Hollow Cherub - round 2 (attack silhouettes)

Branch tripo-mobs-x7 @ 3ec95ef5 (origin/tripo-mobs 836e5195 merged in first). Only clips_x7.py (Triple, Light),
gateb_x7.py (it now measures wing clearance too) and x7_clips.glb changed. Body, rig, Hover, Fly, Hit and Death are unchanged.

- attack_silhouettes_z8.jpg: one page of in-game stills (guardian_look) at the game camera, zoom 8, --float=-1, game light.
  It shows Hover, Triple at 0.30 and 0.42, and Light at 0.30 and 0.42.
- ingame/: the re-shoot.
  - Hover at z8 and z12.
  - Triple and Light at 0.2, 0.3, 0.42 and 0.52 (z8).
  - Both attacks at 0.3 and 0.42 (z12).
  - Triple at 0.42 and Light at 0.3 from behind (z8).
- gateB_triple.jpg, gateB_light.jpg: Blender frame sheets (game, front and side views).
- gateb.json: gate B for all six clips, with wing-to-head/neck and wing-to-chest/spine/hips minimum distances.
- probe_vs_blender.txt: Godot bone probe compared with Blender on the new clips.

## Triple (release at 0.42 of 2.0 s)
- Wind-up (0.26-0.37):
  - the body leans back (pitch -12..-14, chest -10..-12, hips back);
  - both arms are pulled back past the hips (hands 0.30 m behind the chest, at the hips);
  - the wings are swept up and back.
- Release (0.42-0.54):
  - both arms are straight out in front at shoulder height (raise 78, elbow straight);
  - they are spread wide so the hands clear his body at the game camera;
  - the wings flare forward;
  - he lurches forward (hips forward 0.09 U).

## Light (release at 0.42 of 1.5 s)
- Wind-up (0.28-0.38):
  - the right arm goes up to his 90 shoulder cap, with the forearm turned up;
  - a 32-34 degree side bend away from it and the driven collarbone lift put the hand above his ear and head line;
  - the left arm is out to the side;
  - the wings are open and raised, and the body is twisted +22..28.
- Throw (0.42-0.54):
  - a full body twist through to -26..-30, with the side bend reversed and the head following;
  - the right arm comes over and forward (an overhand throw);
  - the left arm swings back down.

## Numbers
- Caps: none over in any clip. Light's wrist reaches 26.5 (cap 35).
- Skin stretch: Triple 7.34x, Light 7.28x. Round 1 was 7.37 / 6.92, and the bar is 7.4.
  - The worst edge in both is the same back edge near the right wing root that was worst in round 1.
- Wing clearance, minimum over every frame:
  - head and neck: Triple 17 mm, Light 11 mm. The round-1 clips already reach 1.6-2.9 mm (Death, Fly), so this is no worse.
  - chest, spine and hips: 18-21 cm.
- Probe: worst bone miss 0.28 cm. Clip lengths are the same in Godot and Blender.
- Tests (guardian_tripo, mob_models, own_clips_only, third_circle_mobs): ALL TESTS PASSED, 299 ok.
  - SCRIPT ERROR, Parse Error and "couldn't resolve" counts are all 0.
- All of it ran in one glock hold, behind a headless compile gate, with timeouts and heartbeats.

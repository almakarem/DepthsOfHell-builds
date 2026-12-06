# Isaac (the Watchman) - own clips, gate B (clipsB)

Rig: build b8 (passed gate A), not changed. Caps not changed.
Code: DoH_rigs_c branch `tripo-rigs-isaac` at 8f0c94a (clips) + f434f7f (texture fix, below) (maker `isaac_own` in
tools/character_fit/gmoves_c1.py; installed clips assets/characters/guardians/isaac/isaac_clips.glb).

14 clips at 60 fps: idle 4.0 s, walk 1.2, run 0.66, roar 2.4, sunburst 1.6, pages 1.3,
sermon 2.4, ring 1.5, brimstone 1.6, rapture 1.6, ray 4.0, hit 0.45, block 0.6, death 2.4.
Ground speeds (mob_models.json): walk 0.91 m/s, run 5.04 m/s.

## Gate numbers
| check | result |
|---|---|
| CAPWARN | **0** |
| prop gate 60 fps, all 14 clips (body, floor, staff vs hat brim / pouch / waist, rosary, stowed staff) | **0 crossings**, CROSS_CLIPS_WITH_FAULTS 0 |
| floor (body or a prop under the floor, tol 5 mm) | **FLOOR_TOTAL 0** |
| death plant | hips land **f93**; feet planted until then, worst slide **0.9 cm/frame** (f77, right foot, the planned step); right foot steps 42 cm f63-79; worst foot miss 0.1 cm |
| Godot import | OK |
| tests (11 groups: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss) | **401 ok, 0 FAIL, ALL TESTS PASSED** |
| events | data/guardian_events/isaac.json regenerated: 60 moments, no silent kinds |

Proof: proof/gate_summary.txt, proof/prop_gate.json, proof/tests.txt.

## Tasks
1. **gate_a: Lazarus clip-rule poses limited to Lazarus - FIXED.** `LAZ_RULES = GID.startswith("lazarus")`; the "up 110 bent, roll -90" and the "axe elbow 135 / shield elbow 60" poses only run for Lazarus.
2. **Pale coat lining - accepted (reads dark in game); white coat back - FIXED.** Checked in game at zoom 4/8/12 first: from the front the lining reads dark at the game camera (lining_ingame_z8_crop.png, lining_ingame_z8.png); the pale parts there are the fur capelet and leg wraps, by design.
   The first in-game take (camera behind him) showed a real fault the review renders could not show: **the whole coat back drew pure white in game.** Cause: Godot 4.7's libjpeg-turbo could not read Blender's JPEG of the `isaac_remesh` Color bake (the remeshed coat back from rig b8), so that surface imported with no albedo. Fix (f434f7f): the embedded image re-encoded as a baseline JPEG inside isaac_tripo.glb (geometry, skin, weights and caps unchanged), the extracted texture added, and remesh_regions.py now saves its bakes as PNG so a rebuild cannot repeat it. Before/after: ingame_coat_back_after_fix.jpg (after) - the coat back is now dark leather. Tests re-run after the fix: 401 ok, ALL TESTS PASSED.
3. **isaac_own clip maker - FIXED (new).** smooth_clips, stance_lock, 60 fps, a run clip, `isaac` own-clip prefix, full move list (above). Staff held up and ready in every clip (head up, never a tip on the floor); one weapon at a time: in ring and brimstone the staff goes to the back (HeldStow, chest bone) and the rosary comes to the left hand; the rosary is on the hips otherwise. A floor pass keeps toes and props above the floor.
4. **Prop gate 0 crossings, CAPWARN 0, death above floor + planted - FIXED.** Numbers above. Events regenerated.
5. **final5 extras, import, 11 test groups - FIXED/passed.** extras/stow_page.jpg, extras/grip_3x_staff_right_fist.jpg, extras/grip_3x_rosary_left_fist.jpg, extras/rosary_check.txt (0.000 only at wrist.l = the fist holding it), extras/stow_check.json (stowed staff clears the body by >= 6.8 cm through all stow poses).
6. **Gate B pages, video, in-game take - FIXED.** pages/: zoom 12 and 8 at the game camera plus medium close-ups (upper/lower x front/game/side/back), death every frame, other clips every 8th frame. isaac_clips_review.mp4 (review video). In-game take with sound: isaac_ingame_take_zoom8_sound.mp4 (zoom 8, 60 fps, 20.3 s; sunburst 7.13 s, ring 9.50 s, brimstone 11.63 s, hit 13.33 s, death 15.95 s; sound mean -19.8 dB), stills isaac_ingame_take_stills.jpg. Staff up and ready, staff stowed and rosary in hand for ring/brimstone, staff dropped on the death. My own pass through the pages at the bar: done (each clip page checked at the game camera).
7. **Audio gaps - FIXED (request written, no audio generated).** audio_req/isaac_voice.json on builds branch claude/project-thread-mccams (ea988db): 8 shouts x3 + all effort kinds, 38 takes / 992 chars, plus a gaps list (all voice missing; booted step; spell caster-side hits; rosary beads; heavier iron staff drop + stow clack; coat swish).

## Reviewer faults (independent review of the pages)
- ray looked frozen - **FIXED** (keyed sweep and push every 0.1 s).
- rapture frozen / too like the roar - **FIXED** (arms rise through the clip + living layer).
- block did not read as a guard - **FIXED** (staff diagonal across the body, head up to his left, left forearm raised).
- brimstone hat brim grazed the stowed staff - **FIXED** (less lean and nod; 0 crossings).
- old template clips held the staff head down in game - **FIXED** by the new clips.
- (my own in-game check) coat back pure white in game - **FIXED** (texture, see task 2).

## Accepted minors (not visible / small at the game camera)
- Stowed staff stands 10-20 cm off the back in ring/brimstone (stow data, not visible at the game camera).
- Run reads close to a jog.
- Roar holds near a T-pose.
- Death stagger f24-59 is slow.
- The z12/z8 death page framing crops him a little because the dropped staff is included in the frame (page framing only, not the clip).

## NOT FIXED
- None.

# Isaac (the Watchman) - showcase, round i3

Code: DoH_rigs_c branch `tripo-rigs-isaac` at a6f3903. Rig b8 and caps unchanged.

## Video
- `isaac_showcase_small.mp4` (12.8 MB, 61 s, 1280x720 60 fps, with sound). The full-quality file is 77 MB, over the 50 MB limit, so it is not pushed; it is at `Documents/Projects/handoff/isaac_showcase.mp4`.
- In game (Godot, guardian_fight `--open`, seed 11, open floor 11 m clear), his own sounds, labelled:
  1. 0-16 s, close camera (zoom 6, lowered, `--face` so he faces the camera): roar, walk in, sermon, ray, pages.
  2. 16-52 s, game camera at zoom 8: every move (roar, walk in, rapture teleport, sunburst, pages, sermon, ring, brimstone, ray), the regroup cut, hit, death.
  3. 52-61 s, close camera: the hit (knockback) and the death, 2 s held at the end.
- `contact_sheet.jpg`: a frame every 2 s. `rosary_*.jpg`: crops after the rapture teleport, after the regroup/hit/run (the frames where the rosary used to stick out), and the close hit.

## Fixes
- **Rosary sticking straight out (i2 take, about 30.0-30.8 s): fixed in the game code.** The cause was the run, not only the jump: Godot's spring bones drag against the world, so at his run speed (5.25 m/s, just after the hit's knockback) the hip rosary streamed straight out behind him (1.15 m off, measured). `HeroSprings` now has a `JumpGuard` modifier that runs just before the springs every frame and moves their centre node with the skeleton: a jump over 0.5 m in a frame (teleport, rapture, regroup, respawn, a prop moved to the hand) is carried whole, a shove over 12 m/s (knockback) is not felt, and ordinary travel is felt only in part (beads/chains/ropes 8-10 %, cloth 15 %, at most 1.5 m/s). It covers every Guardian and hero with spring bones; nothing else is hooked.
- Test `spring_jumps` (`spring_test.txt`): teleports of 6 m and 5.4 m and a 0.4 m hop keep every chain tip within 2 cm and 0.1 m/s on the next frames; a 24 m/s knockback moves them 0.31 m at most (a robe tail swaying as he stops; it was 1.67 m); running in his run clip the rosary leans 11 degrees at most.
- **Death staff drop slowed:** it now falls from his hand in 0.53 s (was about 0.2 s, most of it in 0.1 s), landing before the stagger. Gates (`gates_k5.txt`): CAPWARN 0, prop gate 0 crossings on all 14 clips, FLOOR_TOTAL 0, death plant kept (hips land f93, worst slide 0.9 cm/frame). Events regenerated (drop at 0.6 s).

## Tests
- Godot import OK. The 11 Guardian groups plus spring_jumps: 412 ok, 0 FAIL, ALL TESTS PASSED. ajvar_rig, hero_look and training_dummy (hero springs): ALL TESTS PASSED.

## Accepted minors
- At zoom 8 the sermon and ray happen by a wall after his rapture, and he faces away from the camera there; his face shows in the close part.
- The lying staff rises 4 cm for about 4 frames at f62 of the death. This was already in the earlier bake. The regenerated events now hear it as a faint `bounce` at 1.08 s.
- In the last close shot a summoned page stands partly in front of his body.

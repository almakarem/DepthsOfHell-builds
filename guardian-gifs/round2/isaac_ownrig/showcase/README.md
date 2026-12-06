# Isaac (the Watchman) - showcase, round i4

Code: DoH_rigs_c branch `tripo-rigs-isaac` at d0b871e (not merged). Rig b8, caps and clips unchanged.

## What changed in i4
- **Spring guard scoped back.** The i3 `JumpGuard` also cut ordinary travel for every spring group, which changed the approved swing of the other Guardians' cloth and chains. It is now global only for:
  - a jump over 0.5 m in a frame (teleport, rapture, regroup, respawn, a prop moved to the hand): carried whole,
  - a knockback shove over 12 m/s: carried, together with the rest of the shove while it slows,
  - a turn over 50 degrees in a frame: the chains are reset.
  Ordinary walking and running is felt in full again by every group, as before a6f3903. Only a kind with a `carry` value in `HeroSprings.KINDS` feels less. Just one has it: Isaac's rosary (`carry` 0.92, so the beads feel 8 % of his travel).
- **Check against tripo-rigs** (`spring_test.txt`): Lilith running with a turn gives the same tips as tripo-rigs frame by frame (0.0000 m). Lazarus gives the same max swing on every chain; one skirt tail is up to 8 cm off for a few frames in the turn (float rounding). The i3 code was 0.95 m and 1.21 m off.
- **spring_jumps**: teleports of 6 m and 5.4 m and a 0.4 m hop leave the tips within 2 cm. A 24 m/s knockback moves them 0.08 m at most (it was 0.31 m). Running, the rosary leans 11 degrees at most; the test now fails above 15.
- **Close hit-and-death shot re-filmed (52-61 s).** In i3 a summoned yellow page stood in front of him. The regroup cut now clears his summons (`--clear=1`) and hides the hero (`--hide_hero=1`), so nothing is between the camera and him and his whole fall is in frame. 0-52 s is unchanged (filmed with the i3 springs).

## Video
- `isaac_showcase_small.mp4` (12.3 MB, 61 s, 1280x720 60 fps, with sound). The full-quality file is too big to push; it is at `Documents/Projects/handoff/isaac_showcase.mp4`.
- In game (Godot, guardian_fight `--open`, seed 11), his own sounds, labelled:
  1. 0-16 s, close camera (zoom 6, `--face`): roar, walk in, sermon, ray, pages.
  2. 16-52 s, game camera at zoom 8: every move, the regroup cut, the hit and the death.
  3. 52-61 s, close camera (new): the hit (knockback) and the death, held 2 s at the end.
- `contact_sheet.jpg`: a frame every 2 s. The `rosary_*.jpg` crops are from i3.

## Tests (d0b871e)
- One run of spring_jumps, ajvar_rig, hero_look, training_dummy and the 11 Guardian groups (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss): 444 ok, 0 FAIL, ALL TESTS PASSED.
- Death gates as in i3 (`gates_k5.txt`, clips unchanged).

## Accepted minors
- At zoom 8 the sermon and ray happen by a wall after his rapture, with his back to the camera. His face shows in the close part. This was not re-filmed.
- Isaac's robe tails feel his full run again, like every other Guardian's cloth. Only the rosary is held back.
- The lying staff rises 4 cm for about 4 frames at f62 of the death. This was already in the earlier bake.

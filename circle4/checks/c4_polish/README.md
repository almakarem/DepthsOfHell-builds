# c4_polish (branch c4-polish of DepthsOfHell)

**REJECTED by AMSA (2026-12-23): the Knight's new idle bends his mace arm wrongly, and Usury's raised scroll arm opens her armpit. Both changes are backed out on c4-polish (c64e9bee: the shipped clips are back; only the Circle 4 / Olivier music remains). A redo will go to circle4/checks/c4_polish_v2/. Keep these files only as a record of what was rejected.**

Polish on Circle 4: Madame Usury's contract hold, the Gilt Knight's idle and his guard after the charge,
and the Circle 4 music hooked up. Rendered at the game camera's angle (38 degrees down); "game zoom 8" tiles
are at the game's own pixel size, enlarged.

## Madame Usury: Signed Contract
`usury_contract_hold_before_after.jpg`: before, she held the scroll up for 0.7 s (f24-f66) and bowed after
the slam for about 0.8 s (f96-f150) in one frozen pose. After: she turns the terms round the room (body,
scroll and eyes), gathers just before the slam, then sways in the bow and lifts her eyes before she rises.
The timing (slam at 1.30 s) and her other clips did not change.

## Gilt Knight
- `knight_idle_before_after.jpg`: before, the idle barely moved. After (4.0 s loop): his weight shifts from
  foot to foot, two deep breaths, his helm turns, and the mace slants out past his right hip and comes back
  up to his guard. The loop starts and ends on his guard pose.
- `knight_settle_strip.jpg`: new 0.9 s "settle" after Melt Down's charge. Before, he snapped straight from
  the lunge into his idle. Now he lands the lunge low behind the board, rocks back up, swings the mace down
  by his side and up into his guard, takes a breath, and the idle carries on from there.

## In the game (game camera, 60 fps takes, same fight and seed before and after)
The two takes drift apart a little (sound picks use the same dice), so he does not always face the same way.
- `knight_charge_to_guard_ingame.jpg` and `_2.jpg`: both of his Melt Down charges, frames every 0.13 s.
  Before, he stops dead and stands. After, the settle plays over the whole 0.9 s recovery and hands over to his walk.
- `knight_idle_ingame.jpg`: 3 s of standing idle, frames every 0.31 s.
- `usury_contract_ingame.jpg`: Signed Contract from the raise to the end of the bow, frames every 0.23 s.
- Side-by-side clips, left before and right after, 60 fps: `knight_charge_settle_before_after.mp4`,
  `knight_charge2_settle_before_after.mp4`, `knight_idle_before_after.mp4`, `usury_contract_before_after.mp4`.

## Checks
- Blender gates on the changed clips: within the joint caps, the props pass through nothing, foot slide under 1 cm.
  Every other clip of both is byte-identical to what shipped.
- Godot (D: worktree, branch c4-polish): fourth_circle way, mobs, bodies, hazards, guardians, voices, extras
  and olivier_floor gave 292 ok, 0 failed, and no script errors. The guardian groups (own_clips_only, guardian_clips, joint_lock,
  clip_events, guardian_tripo, held_stow, guardian_death_props, mob_models, skinning, sound) gave 722 ok, 0 failed and no
  script errors. Still owed: fourth_circle_coop, which waits for the co-op window.

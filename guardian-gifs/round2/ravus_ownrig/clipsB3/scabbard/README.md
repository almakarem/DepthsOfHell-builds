# Ravus k7: the "downward blade" line at his hip (coordinator check, before AMSA sees the arm images)

## What it is
It is not a scabbard, a strap or a prop. It is his **own coat's front skirt, seen edge-on**: Ravus body mesh `ravus` in assets/characters/guardians/ravus/ravus_tripo.glb. The Tripo mesh is triangle soup (2,863 loose parts). I identified the parts with a per-part ID render, sampled along the line's pixels.

- **Front-right view:** the line is his LEFT front skirt. It is made of:
  - the front-edge strip, part 1191 (22 verts, z 0.26-1.28 m, at the coat's opening);
  - its lining, part 1236 (43 verts);
  - the outer panel, part 1193 (73 verts).
- **Front-left view:** the line is his RIGHT front panel, part 13 (90 verts), plus the edge strip 153.
- **Weights:** about upperleg 0.5, lowerleg 0.3-0.45, hips 0.15. This is gate A's coat "legs" mode (leg share 0.95, shin share 0.55).
  - The pieces move together; the gap between them grows by at most 1.4 cm in idle, walk, run, dash and hit.
  - The swinging leg carries the opening edge out in front of the shin. Seen edge-on, the thin skirt curves from his belt to a torn point at the hem.
- **Concept and Tripo source:** there is no scabbard in M7 (the concept turnaround) or in the Tripo body. The open coat with lighter edges is on the concept.

Close-ups (red = the parts named): ident_front_right.jpg, ident_front_left.jpg.

## In game (front-right: him turned 45 deg from the camera, floor 7)
Files: ingame/front_right_{walk,run,dash}_z{6,8}.jpg, front_right_idle_z6.jpg and front_right_sheet.jpg (top row zoom 6, bottom row zoom 8).

- **Walk, zoom 6 and zoom 8:** it reads as a thin dark curved line hanging from his belt to his ankle, much like a blade or scabbard.
- **Dash:** a shorter line.
- **Run:** barely visible.

These stills used a temporary `--model_yaw` flag in scripts/main.gd's guardian_look, under godot.lock. The edit was reverted before the lock was released (git diff clean) and was never committed.

## Fix trials (Blender only, weights changed in memory, nothing saved; proto_fixes.jpg)
- **A. Delete the edge strips (1191, 153):** the line stays. The lining and panel carry it.
- **B. Move the shin weight onto the thigh:** the line stays. The thigh swing alone carries the hem forward.
- **C. Move 70% of the front skirt pieces' leg weight onto the hips:** the curved line is gone. But untreated neighbour pieces tear off, and the leg pokes out ahead of the coat (side view).

A real fix is therefore a rig re-weight: the coat's front opening rides the hips, blended by distance from the edge. It has to be done in rig_a.py FEAT["ravus"]: a front-edge band in kilt mode, smoothed across the pieces. That needs a ravus_tripo.glb rebuild, gate A's checks and a re-bake.

**Not done.** It changes a file outside my three, and the coordinator asked to be told before a glb change. Waiting for the coordinator's decision.

# Golden Calf (gilded_calf): Gate B sheets, 2026-12-21

**Source.** Branch `tripo-rigs-calf`. The clips come from `tools/character_fit/clips_calf.py` and the sheets from `tools/character_fit/sheets_calf.py`. The sheets are read back from the exported clips, which is what Godot gets: the clips glb is `assets/characters/guardians/gilded_calf/gilded_calf_clips.glb`.

## Pages

| File | What it shows |
|---|---|
| `ef_<clip>_game.jpg`, `ef_<clip>_side.jpg` | Every frame at 60 fps, from the game camera (38° down) and from the side. Red labels mark frames over a bar. |
| `spring_<clip>.jpg` | The horn chains and tail as springs. They follow the Godot sim: a head capsule, the 20° forward limit, an 8° inward limit and a floor plane. |
| `sil_attacks.jpg` | The attacks at hit time 0.42 (the charge at its stride), at yaw 0, 45 and 90, flat then textured. |
| `peaks_head.jpg` | z8 close-ups of the head and neck at each peak, with the share of eye vertices seen. |
| `readback.json` | All numbers. |
| `*_chainfix.*` | Re-run after the review fix: the inward chain limit. The `ef_` and `spring_` pages of gore, stomp, worship, hit, stun and death are from this run. |

## Clips

Length in seconds; "loop" marks a looping clip.

| Clip | Length | Loop |
|---|---|---|
| idle | 4.0 | loop |
| walk (4-beat) | 1.15 | loop |
| run (transverse gallop) | 0.62 | loop |
| charge (head-low gallop) | 0.56 | loop |
| paw (scrape and launch) | 1.9 | |
| gore | 1.5 | |
| stomp (rear and slam) | 2.4 | |
| roar (bellow) | 2.4 | |
| worship | 3.2 | loop |
| hit | 0.6 | |
| stun (wall) | 1.1 | |
| death | 3.2 | |

## Numbers

All distances are game cm.

- **Planted hoof slide:**
  - at most 1.1 in the walk and 0.8 in the run;
  - 0 in idle, roar, worship, gore, hit and stun;
  - the paw's scrape hoof drags 9.9 on purpose;
  - after the stomp's impact the hoof skids 7.2;
  - in the death's stagger the front-right hoof slides 9.1.
- **Floor:**
  - no body part goes under it;
  - hooves dip at most 0.6, except the paw scrape at 1.8 and the stomp impact at 1.2.
- **Loop seams:**
  - idle 0.45°, walk 5.1°, run 8.6°, charge 6.5° and worship 0.7°;
  - each is below one frame's step (0.55 to 0.82 of it), except worship at 1.49.
- **Head at the charge and gore peaks:**
  - the head drops at most 27° at the charge and 32° only at the gore's tuck;
  - eyes seen from yaw 0 and ±45: 21–26% at the charge, 41–45% at the gore hit.
- **Chains in the face, after the fix:**
  - 0.3 in hit, 1.0 in gore, 1.5 in death and 1.8 in stun;
  - 3.1 in stomp and 2.4 in worship, where the head is raised.

## Still known wrong

- The stomp slam is fast: a hoof moves 19 cm in one frame at the impact.
- At the charge and stomp peaks you see more of the poll than the face.
- At the neck-plate/shoulder seam, a thin slit shows in the side close-up (gore f24, stomp f48). It does not show at the game camera.
- The worship loop seam is 1.49 times a frame step.

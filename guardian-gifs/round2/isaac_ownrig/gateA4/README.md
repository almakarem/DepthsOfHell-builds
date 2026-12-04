# Isaac, gate A round 4 (build k15)

Rig: `assets/characters/guardians/isaac/isaac_tripo.glb` (k15), built by `tools/character_fit/rig_a.py` with `FEAT["isaac"]`. All pages here are from k15 and are JPG q90.

## Caps

| joint | round 3 | round 4 | notes |
|---|---|---|---|
| shoulder_raise (forward and out) | 90 | **140** | Forward raise is clean at 3x. Out 120 and 140 fold hard at the front of the armpit; see "Still wrong". |
| elbow | 90 | **130** | Clean at 3x through 130 on both arms. |
| shoulder_back | 30 | 30 | |
| forearm_roll | 80 | 80 | |
| wrist | 35 | 35 | |
| hip_forward | 30 | 30 | |
| hip_back | 20 | 20 | |
| hip_out | 25 | 25 | |
| knee | 60 | 60 | |
| arm_in | 15 | 15 | |
| head_turn | 25 | 25 | |

## What changed

### Elbow

- **Wider bend band for the sleeve.** `elbow_band` 0.14 (was ±8 cm). The upper arm, the `elbow_h` volume helper and the forearm now blend over ±14 cm. The helper bone sits at the elbow and takes half the forearm's bend; at the centre of the band it holds half the weight. With his thick sleeve (9 cm from the arm's line to its outside), the old ±8 cm band folded the inside of a 130 bend through itself, and those folds showed as the shards.
- **Elbow smoothing on the sleeve only.** It now covers 20 cm round the elbow, 40 passes (`coat_smooth`, `coat_smooth_arm`). It touches only the sleeve's own vertices, and any trunk weight the smoothing draws in across the sleeve-to-coat seam is given back to the arm. Without this, the coat's side by the elbow rose with every arm raise (10x stretch).
- **Extra edge rings were tried and dropped.** A second cut round the elbow (`subdiv_twice`) opened rows of small dark notches in the coat at rest, so it is not used.
- **Mesh relax stays off** (`no_relax`).

### Shoulder (Malakar v6 method)

| part of the method | how it stands on Isaac |
|---|---|
| Joint in the deltoid ball | Already the case for Isaac; unchanged. |
| Girdle lift from 45 | `helpers_drive.CLAV_FROM` = 45, shared by every own rig. |
| Pit and deltoid helpers | `coat_armhole`: one smooth weight field between the sleeve and his side, with the pit helper taking 2a(1-a) of the blend. |
| Skin split by facing | Only his bare skin uses it (`skin_from_heat`). His coat uses the armhole field above. |
| Capelet riding the girdle | New. Within 30 cm of the shoulder joint, the arm's share of the capelet's weight goes half to the collarbone (`shoulder.<s>`) and half to the deltoid helper (`capelet_ride: "girdle"`, `CAPELET_GIRDLE` 0.5). |

On the capelet change:
- The capelet now lifts with the collarbone and a quarter of the arm's turn instead of following the whole arm.
- The first try also caught the cuff's turned-back layer at the wrist (it was pinned to the shoulder: 20x stretch). Limiting the change to 30 cm round the shoulder fixed it.

What I tried and dropped:
- A second subdivision of the armpit and shoulder made more facets, not fewer.
- Cutting the big faces between 1.40 and 2.00 m added 9,000 vertices for little gain, plus dark specks.

### Staff stow

- The staff rides 24 cm higher on his back: stow position [-0.06, -0.06, -0.33] in the chest bone's frame (was -0.30 on the second axis).
- Least clearance to his body over every pose (`stow_check.json`, straps excluded): **6.9 cm at chest back 15**.
- Arm back 30: right 8+ cm, left 7.4 cm.
- Rest: 11.5 cm.
- Every hip and leg sweep: 11+ cm.

### Thumb

- His thumb now closes round the haft (`gmoves.fingers` reads two new rig properties: `thumb_grip` 50/55/45 and `thumb_swing` 45° about the hand slot's Z).
- The swing turns the thumb's root across the palm to the haft. Before, it curled into the empty palm, 3.4 cm from the haft.
- Shown in `grip_3x_staff_right_fist.jpg`: carry pose, inside view.

### Straps

Each strap now has:
- a leather patch sewn flat on the coat;
- a tab out to the loop;
- an iron buckle: a four-bar frame round the tab with a tongue, using the iron of his necklace's chain;
- a 16-segment loop round the item, smooth shaded.

The staff's two loops moved down the staff, to 0.30 m and -0.02 m along it, so the top loop no longer stands above his hat.

### Camera

- New `--pitch` flag in `guardian_fight` (main.gd), off by default.
- Necklace take: `isaac_necklace_ingame.mp4` and `isaac_necklace_ingame_sheet.jpg`. Recorded with:

```
--scenario=guardian_fight --mob=isaac --moves=hit,isaac_ring,isaac_sunburst --zoom=4.0 --focus_up=2.5 --pitch=-10 --chase=4 --circle=4
```

## Per joint: what I looked at, and at what zoom

All close-ups come from gate_a `PAGE=` mode, ortho, framed on the joint.

| joint | page | zoom | views | poses | verdict |
|---|---|---|---|---|---|
| shoulder l / r | shoulder_l_3x, shoulder_r_3x | 3x | front, back, side, game, below (inside of the armpit) | raise 60/90/120/140, out 90/120/140, across 15, back 30, twist ±40 | Raise to 140: cloth folds, no shards. Out 120/140: hard-edged fold at the front of the armpit. |
| elbow l / r | elbow_l_3x, elbow_r_3x | 3x | front, back, side, game | 60/90/120/130 | Smooth bend and crease through 130 on both. A small black notch at rest (right elbow, front and back) and small dark slits on the left sleeve's side. |
| grip | grip_3x_staff_right_fist, grip_3x_rosary_left_fist | 0.10 m frame (about 3x) | front, back, outside, inside, below | rest, carry | The thumb reaches the haft beside the index finger. |
| hands | hands_*_3x, *_rosary_drawn | 3x | 5 views | | Unchanged from round 3. Fist closed, wrists clean at 35. |
| hip l / r | hip_*_3x | 3x | 4 views | | Unchanged, clean. |
| knee / ankle | knee_ankle_*_3x | 3x | front, back | | Unchanged. Knee 60 clean; the hem catches the heel at toes down 35. |
| skull, trunk | skull_2x, trunk_2x | 2x | 4 views | | Unchanged, clean. |
| necklace | 93_necklace, 14/15 | 2x | 4 views | | Unchanged. The cross stays on his chest. |
| stow | stow_page | about 1.5x | front, back, side, lside | | Staff in its two straps; rosary on the hip loop. |

## Rosary

`rosary_check.txt`: worst clearance is 3.7 cm, at "hand at breast" against the chest.

## Shared files changed (all gated to Isaac)

- **`tools/character_fit/rig_a.py`:**
  - `ISAAC_FEAT` environment override (merges only into Isaac's FEAT; used for the trial builds);
  - `elbow_band`, `coat_smooth_arm`, `capelet_ride: "girdle"`;
  - `thumb_grip` and `thumb_swing` written onto the rig;
  - new strap geometry.
  - Each new flag is read only from `FEAT[gid]`, and only Isaac sets it.
- **`tools/character_fit/gmoves.py`:** `fingers()` uses `rig["thumb_grip"]` and `rig["thumb_swing"]`, and `thumb_axis` uses `rig["thumb_target"]`, only when the rig carries them. No other rig does.
- **`scripts/main.gd`:** `--pitch` flag, off unless given.
- **`data/mob_models.json`:** Isaac's staff stow position.

## Still wrong

1. **Shoulder out 120 and 140, front view at 3x.** The coat folds with hard edges where the sleeve's underside meets his side. Forward raise to 140 is clean, but out past 90 is not. If the reviewer reads this fold as faceting, out has to come back to 90 while forward raise stays at 140.
2. **Pale patches on the upper arm under the capelet.** With the capelet on the girdle, patches show again in the raise 60/90 side views: the texture under the capelet is unpainted (Tripo). When the capelet followed the sleeve instead (k3), the patches were gone.
3. **Elbow:**
   - a small black notch at rest on the right elbow, front and back;
   - small dark slits on the left sleeve's side;
   - both are holes in the Tripo mesh that `fill_holes` does not close.
4. **Empty staff loops.** With the staff in hand they stand about 12 cm off his back on their tabs, because the staff must ride clear of his back.
5. **Staff carry grip.** The thumb reaches the haft beside the index finger but does not fully wrap over the fingers.
6. **Rosary.** It comes within 3.7 cm of his chest with the hand at the breast.
7. **Knee and coat.** Unchanged from round 3:
   - the coat front over the right knee creases at hip forward 30;
   - the hem catches the heel at toes down 35.
8. **Necklace take.** See the note below.

## Timing and memory

- Build: about 210-260 s alone, peak 1.2-1.4 GB.
- Do not run two builds at once: they share one texture temp file, and build k10 failed on it.
- All pages: 276 s.
- Godot import plus tests: 195 s, all passed.

## Necklace take, in plain words

- 993 frames at 60 fps.
- With the camera at -10 pitch he is seen whole, mostly from the side: hat, chest, coat and boots.
- It covers his walk while chasing, the turns while circling, two casts (`isaac_ring`, `isaac_sunburst`) with the staff going to his back during the ring, the roar and his death. Isaac has no run clip.
- **Still wrong:**
  - Seen from the side, the cross and chain show only in some frames. A front-on angle would need a yaw flag too, which I did not add.
  - The take still plays the old `isaac_clips.glb`, which is retired, so the motion itself (the staff held low, for example) is not this rig's to judge.

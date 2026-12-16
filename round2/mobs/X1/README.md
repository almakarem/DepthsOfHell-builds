# X1 the Maw: own body and own rig (tripo-mobs, worker mob_x1, 2026-12-16)

Raw: `tripo-models/mobs/X1_maw.glb`, facing +X, with the ring tipped 19 degrees. It is levelled by a plane fit of the
stone ring, turned to face -Y and scaled to 1.6 m across (x1.478). The ring's underside sits at z 0.02; the game
floor's top is 0.05. In game it is mobs.json scale 1.2 x entry 0.8333 = 1.0.

Branch `tripo-mobs-x1`. Tools in `tools/character_fit/`:
- `rig_x1.py`: mesh prep, rig and weights
- `x1_common.py`: poser, measures, renders with the game's opaque floor
- `gate_x1.py`: gate A
- `clips_x1.py`: clips
- `sheets_x1.py`: gate B
- `audit_x1.py`: mesh audit
- `probe_x1.gd` + `probe_x1_check.py`: Godot vs Blender bone probe

Also `tools/mob_tripo/shrink_images.py` (from X3: maps 4k to 2k plain jpg, no Exif; the body goes from 11.7 MB to
1.7 MB).

## Raw audit fixes
- **Open throat bottom.** The throat is cut at z 0.04, under the opaque floor, and each cut loop is closed with a
  fan. The open bottom is gone; what you see down the throat is the dark painted gullet.
- **Bowl under the floor.** The mouth's bowl and the tongue root dipped 5 cm below the floor top. They are eased up to
  at least 6.5 cm (183 verts), so no floor shows inside the mouth.
- **Drool strands.** Two thin strands across the opening are removed; they cannot follow both lips. The other small
  bits (pebbles, a tooth chip) ride their nearest bone whole.
- **Budget.** 12,599 triangles (budget 8-20k).

## Rig (13 bones, not humanoid)

| Bone | Drives |
|---|---|
| root | the floor and the stone ring, rigid; never keyed |
| hips | the flesh's base; it moves only to sink in Death |
| throat | the bowl; it **scales** for the gulp (swell 0.93-1.13, lift 0.92-1.08) |
| jaw_u | the hood / upper lip, hinged at its back base (open -30 to shut 38) |
| jaw_l | the lower lip (open -22 to shut 12) |
| lip.l / lip.r | the mouth corners (out -8 to 18) |
| tongue_1..6 | the tongue, one bone a segment; the clips lag it down the chain. tongue_1's scale draws it in |

There are no chest, spine or head bones, so PoseLayer's flinch lean has nothing to tip.

## Clips (60 fps, all own/)

| Clip | Length | What it does |
|---|---|---|
| Idle | 4.0 s loop | breathes; the tongue lolls |
| Swallow | 2.4 s | gapes wide, slams shut at 0.42 x L (enemy.gd HIT_FRAC), gulps twice (the hood heaves, the throat swells to its cap), reopens |
| Snap | 1.2 s | rears open, bites at 0.42 x L, then worries the bite |
| Chew | 3.0 s | for maw.gd's hold: six chewing bites (the hood lifts 20 degrees each), shut at both ends |
| Spit | 1.0 s | for maw.gd's release |
| Hit | 0.7 s | a recoil: flinches down, the lips clench, jerks aside, comes back |
| Death | 3.0 s | two gasps (the hood swings between -28 and -14 degrees), closes, and the flesh sinks under the floor until the clip's last frame, leaving the empty stone ring. No hold |

## Gate B (every frame; `gateB/report.json`)

| Clip | Frames | Stretch p999 max | Ring move | Lowest flesh (z) | Frozen 0.3 s windows | Fast moves |
|---|---|---|---|---|---|---|
| Idle | 240 | 1.37 | 0 | 0.069 | 0 | none (loop seam 1.9 deg) |
| Swallow | 145 | 4.37 | 0 | 0.059 | 0 | jaws at the slam (by design) |
| Snap | 73 | 4.34 | 0 | 0.059 | 0 | jaws at the bite (by design) |
| Chew | 181 | 4.42 | 0 | 0.062 | 0 | none |
| Spit | 61 | 4.28 | 0 | 0.059 | 0 | jaw opening |
| Hit | 43 | 3.20 | 0 | 0.055 | 0 | the flinch (by design) |
| Death | 181 | 4.65 | 0 | sinks to -0.41 | 0 | spasm |

The highest stretch is where the shut hood folds over the mouth corner. At the game camera it reads as a clenched
mouth.

Two counts are not failures:
- `bite_in` counts teeth interlocking when shut.
- `tongue_in` counts tongue verts inside the closed mouth.

## Independent review (round 1) and fixes
The reviewer's should-fixes were fixed in r5:
- Chew was too subtle; the bites are now twice as big.
- The Swallow gulp was too faint; it now has two gulps with the hood heaving.
- The tongue dipped 7 mm under the floor top at the slam; it is now kept up.
- Death looked like a hold early on; it now gasps twice.

Accepted minors:
- Pale smear inside the gape in close-ups; it still reads dark at the game camera.
- Tiny back-face slivers between the teeth when shut; close-up only.
- The tongue tip shows over the hood from behind.
- A drool strand inside the gape.
- The Hit tongue jerk is 4.4 deg/frame.

## Game wiring
`tools/mob_tripo/entries/x1.json`, and the maw `tripo` sub-entry in `data/mob_models.json`:
- look_setting `mob_look`
- attacks swallow -> own/Swallow, snap -> own/Snap
- free_scale and clip_scale ["throat", "tongue"]

Game-code changes (minimal, tested in `tests/run_tests.gd`):
1. **`MobModels.own_clips`** strips every scale track. It gains an opt-in `keep_scale`, fed from a new entry key
   `clip_scale`, so the Maw keeps its throat gulp and tongue draw-in. Every other mob is unchanged; Cerberus's
   free_scale is untouched.
2. **`maw.gd`**:
   - `_knock_resist()` returns 1.0, so it is never shoved, launched or flinched.
   - `_die()` sets the meta `fell`, so the killing blow never turns or throws the ring.

## Godot (one glock hold)
- Tests `--only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs`: ALL TESTS PASSED. 0 SCRIPT ERROR or Parse
  Error, and 0 "couldn't resolve track".
- **Bone probe** (`probe_x1.gd` against `probe_x1_check.py`): 9 bone points × 7 times × 7 clips, with the game's
  JointLock rules (only root and hips move; throat and tongue scale). Godot and Blender agree to 1.6 cm at worst, at
  Snap's fastest jaw frame. The rests are identical.
- **The probe caught a bug, fixed in this hold.** The clips glb had been exported at Blender's default 24 fps, so every
  clip ran 2.5× too long in game. The export now sets 60 fps: Swallow is 2.417 s and Snap 1.217 s, so the blow lands
  at 0.42 × L.
- **In-game takes (`ingame/`).** Floor 12 (the Third Circle), zoom 12 and 8, Mob look New.
  - Covered: idle, then Swallow / Snap / Hit / Death held at 0.34, Swallow / Chew / Spit / Death at 0.6, and the end
    frames at 0.97.
  - The shot tool lines the spawns up in a row, so on some takes the third maw lands under a refectory table and the
    fourth is off frame.

## Mesh audit (`audit/`)
- 0 raw faces lost.
- Missing faces are all on purpose:
  - 3361 faces cut under the floor;
  - 34 faces of drool strand;
  - 72 bowl faces eased up out of the floor.
- See-through at zoom 8: no back faces. The only green specks are the ring/flesh seam at floor level, which the
  opaque floor covers.

## Round 2 (manager review): back view, spawn, launch

### 1. The back of the hood read as buttocks
From behind, the raw hood showed two round lobes split by a vertical crease, 2-4 cm deep, with the paint putting
two dark-red ovals on the lobes. Fixed in `rig_x1.py` mesh prep:
- **Crease relaxed out.** Welded Laplacian smoothing of the outer shell along the back centre line (40 iterations,
  mostly sideways, at most 2.6 cm). The lobes now run together into one mound.
- **Shallow folds.** Horizontal folds of 3 mm were added down the back to carry on the hood's wrinkles from higher up.
- **Repaint.** The back's lower window was repainted:
  - a blur of the region's own texels (masked, so no other UV island bleeds in);
  - pulled 60 % toward one shared flesh tone, since the two lobes are separate UV islands;
  - shaded with the same horizontal folds.

  The dark ovals are gone. Close up, faint texture seams remain at the smoothed region.

Images:
- `back_fix/back_before_after.jpg` and `back_fix/back_closeup_before_after.jpg` (r4 against r7);
- `gateB/gateB_back_all.jpg`: the game camera from behind, every clip, 10 frames each.

Gate B numbers are unchanged, and the audit still loses 0 faces: the 183 smoothed back faces are listed as
`back_smoothed`. Triangles: 12,614.

### 2. Spawn under a table
- **Real spawns.** They go through `Enemy.spawn` â†’ `navigator.free_spot`, the prop-clear rule every mob uses. Its
  clearance was 0.5 Ã— scale + 0.1 = 0.7 m, narrower than the Maw's 0.8 m stone ring.
  - mobs.json maw gains `"body_radius": 0.8`.
  - `Enemy.spawn` uses `body_radius` when a mob has one; every other mob is unchanged.
  - Test: a Maw put on a table spawns with its whole ring clear of it.
- **The earlier shot.** The under-table Maw came from the `guardian_look` shot scenario, which places mobs in a row
  without the rule. Its new `--clear` flag applies the same `free_spot`, and the re-shot takes use it.

### 3. Launch
A blow carrying `info.body` (a boss's body blow) always launched, and the launch's throw would hop the root, which is
the stone ring.
- `maw.gd` drops `body` from the blow before `Enemy.on_hit`.
- `maw.gd` overrides `_launch` to do nothing.
- Test: a body blow never launches, shoves or hops a Maw.

### In game (round 2, floor 12, refectory, `--clear` spawns)
- `ingame/z8_front_two_gaping.png`: two Maws mid-attack (Swallow, Snap), both clear of the tables.
- `ingame/z8_back_view_hero_far_side.png`: two Maws behind the hero, seen from their backs at the game camera. Each
  reads as one fleshy mound in its stone ring, with no cleft.

### Tests (round 2)
`--only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs`. The new tests:
- a Maw put on a table spawns with its whole ring clear of it;
- a body blow never launches a Maw, shoves it or hops its ring.

Script errors: 0. Unresolved tracks: 0. Probe: 13 bones, rest pose off by 0.0 degrees, 7 clips.

### Import
`assets/characters/mobs/x1/x1_clips.glb.import` is now tracked with `animation/fps=60`; it was 30. The tests above ran
on the 30 fps import. The keys are authored at 60, so the change only makes Godot's resample finer.

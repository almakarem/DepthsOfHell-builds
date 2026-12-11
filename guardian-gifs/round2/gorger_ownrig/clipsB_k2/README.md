# Gorger (own rig) - gate B clips, k2

This answers the k1 review (`handoff/queue_gorger_k2.md`).

- **Bake:** k2k, installed as `assets/characters/guardians/gorger/gorger_clips.glb` on DoH_rigs_gorger, branch tripo-rigs-gorger, commit f16718c.
- **Build:** `tools/character_fit/gmoves_c1.py gorger` (the `gorger_own` moves). Clips are eased at 60 fps, with smooth_clips and stance_lock. He uses only his own clips.

Every attack's blow now lands at 0.42 of its clip, which is where the game strikes (`enemy.gd` HIT_FRAC). k1 had the forks burst and the rats summon at 0.7, so in game they fired before his body moved. Both now land at 0.42 (f55 and f60).

> **Correction (package step 0, 2026-12-11):** this was wrong for forks and rats. `enemy.gd` `_begin_attack` plays the nova and summon shapes at `L * 0.7 / windup`, so the game bursts the forks at f92 and summons the rats at f101 (0.7), not at 0.42. Step 0 of the package (bake k4a, `../pkg/step0/`) re-keys both so the burst lands at 0.7.

## The brief, item by item

| # | item | what changed | evidence |
|---|---|---|---|
| 1 | BRACE ready guard | Knees bent (drop 0.11), weight forward (lean 12-14), feet wide. Cleaver fist at chest height, blade 56-63 deg up (gate: elev 56..63), flat to the camera (flat >= 0.93 every frame). The ham is raised in front as a second weapon. The right foot still paws. | `key/gB_brace_p01.jpg`, `silhouettes.jpg` brace, `sheets/sheet_brace_*` |
| 2 | each hit its own shape | **chop:** a two-stage overhead drop (lift, a hitch at 0.33-0.37, then the cut). It ends folded over a blade buried low in front, the meat arm swung out and back to the shoulder-back cap. **club:** the meat is the weapon: a wind-up turned away with the meat back, then a horizontal sweep across, meat arm leading and the cleaver held back high. **belly:** gather crouch, knee lift, then the thrust: gut forward, head thrown back, both arms flung back and out (66 deg), stomp. **rats:** the meat is waved overhead to call them, then he stoops with the meat held out low like bait and the cleaver pointing at the floor ahead (elev -18). **hit:** a recoil (see below). The shared k1 spread pose is gone: every windup and burst has its own pose. | `silhouettes.jpg` / `silhouettes_dark.jpg`, `key/gB_<clip>_p01.jpg` |
| 2 | hit = recoil | Head and trunk snap back (lean -19, head -26) and twist away (turn -22), both arms thrown loose, and he steps back on his right foot. He then shakes it off and steps back in. | `key/gB_hit_p01.jpg` (f8, f14), `sheets/sheet_hit_s01.jpg` |
| 3 | FORKS | Gathered by f20: crouched, both fists pulled in to the chest, shoulders hunched, head down. The shake builds to f50 and the burst is at f55 (0.42). | `key/gB_forks_p01.jpg` (f20, f55), `sheets/sheet_forks_*` |
| 4 | DEVOUR | The cleaver stays raised back over his shoulder through the whole clip while the meat arm reaches out and seizes. Flat >= 0.69 in every frame, so the k1 edge-on vanish at f169-173 is gone. | `key/gB_devour_p01.jpg` (f86, f170), `hitflat.txt` |
| 5 | cleaver flat at each hit | Measured on the mesh at yaw 0 / +20 / -20 at each attack's game hit frame (0.42): see the table below. Every attack is at least 0.44, and all but chop are at least 0.5. Shown in Godot in `ingame/`. | `hitflat.txt`, `ingame/*` |
| 6 | FEAST | The meat is held in front of his mouth from the game camera, with his head turned to it. Every bite cycle (one a second through the hold) has a bite, a tear, four chews with the jaw-nod, a shoulder heave and a re-grip (fingers ease open and close). | `key/gB_feast_p01.jpg` (f92, f150), `sheets/sheet_feast_*` |
| 7 | ROAR | What it really does: both fists are drawn up flexed at his shoulders, the cleaver standing upright beside his head (0.346 m clear of the skull) and the ham at his left. The head goes up for the roar from f46 to f110. Roar is on the silhouette page. | `key/gB_roar_p01.jpg`, `silhouettes*.jpg` |
| 8 | rats stutter f78-98 | One smooth motion from the bait stoop into the recovery, with no re-keyed hold. | `sheets/sheet_rats_s02.jpg` |
| 9 | walk | Longer, heavier stride (0.46 m, 7.5 cm lift), hip/spine/chest sway and weight shift, an arm swing on both arms, and the cleaver held up (elev 66..84). | `sheets/sheet_walk_*`, `key/gB_walk_p01.jpg` |
| 10 | death | Kept. The side view is now fitted to the whole body every frame, so it is no longer cut after f96. The floorpass lifts (25 frames, worst 14.2 cm) **do not show at z8**: the every-frame z8 cells (`sheets/sheet_death_s02.jpg`, f60-119) show a steady fall, and the settle pass keeps every frame at least as high as the frames after it, so he never rises once down. | `sheets/sheet_death_*` |
| 11 | widen cells | Every game-camera and side tile is fitted at the same pixel size to body plus props, so a raised cleaver is never cut (chop f27-51, all of charge, club, devour, hit). Sheet tiles were raised from 128 to 192 px. | `sheets/sheet_chop_s01.jpg`, `sheet_charge_s01.jpg` |
| - | idle, charge, retch, death | Kept. Retch's spew pose was adjusted only to keep its cleaver flat at the hit (it was 0.009 edge-on). | |

### Cleaver flat at each attack's game hit frame (1 = full flat to the camera, 0 = edge-on)
| clip | hit frame | blade elev | yaw 0 | yaw +20 | yaw -20 |
|---|---|---|---|---|---|
| chop | f55 | -5 | 0.464 | 0.502 | 0.442 |
| club | f50 | 29 | 0.784 | 0.664 | 0.873 |
| belly | f60 | -26 | 0.691 | 0.843 | 0.51 |
| devour | f86 | 30 | 0.91 | 0.836 | 0.937 |
| retch | f50 | -27 | 0.785 | 0.923 | 0.596 |
| forks | f55 | 34 | 0.776 | 0.727 | 0.731 |
| rats | f60 | -18 | 0.807 | 0.626 | 0.913 |

## Gates (bake k2k, every 60 fps frame)
- **Clearance, every frame, all 15 clips:** low 0 (nothing under 8 cm against the skull, crown or belly). The tightest values:
  - meat to head 0.115 m (feast bite)
  - meat to head 0.155 m (forks gather)
  - cleaver to head 0.242 m (forks)
  - meat to pot 0.216 m (hit)
  - cleaver to belly 0.329 m (forks)
- **Arm rules:** both arms past 110 together: 0. Roll rule: 0. Elbows within 120 (the highest is 102, in forks). No cap breach: the bake has no CAPWARN lines.
- **Limbs:** LIMB_TOTAL 0 (no limb through the body in any frame). Struts: STRUT_FAILS 0.
- **Planted-foot drift:** 0 to 0.4 cm on every attack. Brace 3.1 / 1.9 cm (left / right) and walk 1.4 / 3.0 cm, both over the whole loop; charge 4.1 cm, the same as k1 (that clip was kept).
- **Tests** (`--retries 0`): guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips, clip_events, guardian_death_props, third_circle_guardians, third_circle_movesets, third_circle_mobs. Result: ALL TESTS PASSED, 0 SCRIPT ERROR (bake k2k).

## Self-review (guardian_lessons section 13)
One fresh reviewer subagent got the sheets, the silhouette pages and the section 13 checklist, with none of my conclusions. It reviewed bake k2i. I checked each flag myself:

| flag | verdict | action |
|---|---|---|
| Sheet cells too small (128 px), so a raised cleaver could not be judged against the skull; ef pages are not close-ups | **real** (presentation) | Sheet tiles raised to 192 px. Added `key/` close-ups (zoom 8, yaw 0 / +20 / -20, plus the side view) of every key frame. A 300 px check of club f50 showed the blade fully in frame: it was low contrast at 128 px, not cut. |
| One-frame cleaver pops at f59-60, f109-110, f119-120, f129-130 in several clips | **not real** | Those are sheet-page boundaries, where each page frames itself. The per-frame blade elevation steps there are 0.2-6 deg. Every clip's biggest steps are inside its strike window. |
| Props near the skull: club, devour, rats, forks, hit | **not real** | Measured every frame on the mesh. The nearest is 0.115 m (meat, feast) and the nearest cleaver is 0.242 m. All are over 8 cm. |
| Chop: meat arm not swung back | **partly real** | Meat arm taken further back (raise -26, near the 30 deg shoulder-back cap). With his trunk folded 34 deg forward, it still hangs near vertical in the side view. |
| Belly: arms hang instead of flung back/out | **real** | Both arms flung wider (out 48 to 66). |
| Club and devour key silhouettes alike at yaw 0 | **real** | Club's key frame on the silhouette page moved to f47, mid-swing with the meat leading out to the side. |
| Chop hit-frame blade thin at yaw 0 | **partly real** | The flat is 0.46-0.50 at hit (the blade lies low and flat in front of his feet; it reads in `key/gB_chop_p01.jpg`). It is the weakest of the seven attacks. |
| Rats cleaver points up | **not real** | Its elevation at the summon is -18 deg (pointing down and ahead), with flat 0.63-0.91. |
| Long near-static holds after the hits | known, kept | These are recovery holds. The game blends out of them. |
| Feast meat at the temple | **not real** at the game camera | It is at the mouth at yaw 0 / +20. The temple reading is the z8 sheet (yaw 45). |
| Hit reads as a raise | judged acceptable | The arm placement was changed once already (k2f) so the cleaver is thrown out to the side, not overhead. The trunk snaps back and twists (see the side view in `key/gB_hit_p01.jpg`). |

## Files
- `sheets/sheet_<clip>_sNN.jpg`: every 60 fps frame of every clip; game camera zoom 8 and side, tiles fitted to body plus props.
- `silhouettes.jpg` / `silhouettes_dark.jpg`: every clip's key frame at model yaw 0 and yaw 45, textured and flat dark.
- `key/gB_<clip>_p01.jpg`: the key or hit frames at zoom 8, yaw 0 / +20 / -20, plus the side view.
- `ingame/`: Godot stills of the final bake at the game camera (1920x1080, zoom 10), each Gorger cropped to fill his own shot. Every attack is held at 0.42 (its strike) at yaw 0 / +20 / -20 (`ingame_A/C/D/F.jpg`). Roar is at 0.42, idle and brace at 0.3, and hit and walk at 0.25, all at yaw 0 (`ingame_G/B/E.jpg`). Belly, forks and roar were shot two to a still, because the third Gorger of a three-mob still stands under the minimap.
- `gg.txt`, `hitflat.txt`, `slide.txt`, `limb.txt`, `strut.txt`, `events.txt`, `tests.txt`.

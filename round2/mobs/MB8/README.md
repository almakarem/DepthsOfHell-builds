# MB8 hound: Swill Hound body (tripo-mobs, worker mob_mb8, 2026-12-15)

Raw: `tripo-models/mobs/MB8_hound.glb`, facing +X. It is turned to -Y (the glTF +Z), scaled x1.53 to 0.85 m at the withers,
centred and grounded. Rig, clips and gate tools live on branch `tripo-mobs-mb8`:
- `tools/character_fit/rig_mb8.py`
- `clips_mb8.py`
- `gate_mb8.py` (gate A)
- `sheets_mb8.py` (gate B)
- `closeups_mb8.py`
- `tools/probe/mob_probe.gd` (in-game bone probe)

## Mesh fix (AMSA): genitals removed
- The genitals are removed. Every midline vertex under a smooth belly line (the sheath under the belly and the wedge
  between the thighs, 228 verts) is lifted onto that line.
- The patch and three edge rings round it are relaxed along the surface. The UVs stay as they are, so the hide's own
  paint covers the fill.
- The patch normals are rebuilt from the welded surface. Before this, Tripo's split normals made the fill look faceted.
- Mesh audit (`handoff/tools/mesh_audit/audit.py`, raw vs rigged, `mesh_audit.json`): same triangles (16863), raw
  aligned to the rigged mesh at 1.37 mm mean. The removed clusters are the sheath and scrotum. The arm checks do not
  apply (quadruped).
- Raw vs rigged: `closeups/belly_raw_vs_rigged.jpg`.

## Rig
Rig_Medium names, kept from the classic swill_hound so QuadGait and the tests find them. The biped arm bones are parked
and do not deform.

| Group | Bones |
|---|---|
| Spine | root, hips, back, front |
| Tail | tail + spring_tail_1..4 (spring chain) |
| Hind legs | upperleg, lowerleg, foot, toes (.l/.r) |
| Forelegs | scapula, fleg, fleg_fore, fleg_paw, fleg_toes (.l/.r) |
| Head (one) | neck, neck_up, skull, jaw |

Weights and fixes:
- Heat weights on a voxel proxy, then rule fixes:
  - The ears go wholly to the skull.
  - The muzzle goes to the skull ahead of the atlas.
  - The jaw is split by a surface-distance cut from the lip seeds, so each tooth goes with its gums. The lips are
    ripped ahead of the mouth corner so the jaw opens without tearing.
- Rigid parts: the collar (on neck_up), the eyes (on the skull) and the tongue (on the jaw).

Caps (degrees, in the glb extras `joint_caps`):

| Bones | Caps |
|---|---|
| hips/back/front | pitch +-15, yaw +-15 (front +-20), roll +-10 |
| upperleg | -40..50, out -10..20 |
| lowerleg | -45..40 |
| foot | -35..50 |
| toes | -30..40 |
| scapula | +-15 |
| fleg | -40..55 |
| fleg_fore | -25..95 |
| fleg_paw | -95..10 |
| fleg_toes | +-30 |
| neck, neck_up | nod +-30, turn +-25, tilt +-12 |
| skull | nod +-30, turn +-30, tilt +-15 |
| jaw | -6..26 |
| tail | -10..45, yaw +-40 |
| springs | swing +-40 |

## Gate A (`gateA/`, every bone through its range, stretch metric, bad = edge stretched over x2.2)
- Clean: hips, back, front, tail, upperleg, foot, toes, scapula, neck, neck_up, fleg_toes (worst x1.0 to x1.9,
  0 bad edges).
- Not clean (accepted, none visible at z8):

| Sheet | Worst | Where | Why accepted |
|---|---|---|---|
| fleg fwd 55 | x2.8, 4-7 edges | the sternum midline between the forelegs | the clips reach fleg 35-40, not 55 |
| lowerleg back 45 / fwd 40 | x2.9 / x2.3, 2-6 edges | the inner thigh | reads smooth |
| skull nod +-30 | x4.0, 11 edges | the bristle spikes behind the ears | the head reads clean |
| spring_tail link 1 side 40 | x3.3, 4 edges | a bristle at the tail root | |
| zz_combined lunge reach / run stretch | x3.7 | the same sternum midline | |

## Gate B (`gateB/`, every frame at 60 fps, read back from the exported clips)

| Clip | Length | Ground | Foot slide, cm (hl / fl / hr / fr) | Jaw, deg | Notes |
|---|---|---|---|---|---|
| Idle | 3.0 s loop | | 0 / 0 / 0 / 0 | 0..7 | pants |
| Walk | 0.5 s loop | 2.22 m/s | 0.1 / 1.0 / 0.2 / 0.3 | | a trot, so the 3.6 m/s strafe stays under the game's rate clamp 1.7 |
| Run | 0.36 s loop | 5.74 m/s | 0.1 / 1.6 / 1.0 / 1.6 | | rotary gallop; the 7.9 m/s chase plays it at rate 1.38 |
| Lunge | 1.65 s | | 1.1 / 1.7 / 1.1 / 1.7 | -4..26 | coil 0-0.6 s (the game's windup), take-off 0.6, flight, snap at 0.96, land 1.02, recovered 1.65 |
| Bite | 1.0 s | | 0 / 0 / 0 / 0 | -4..26 | brace, head back, strike and snap at 0.45 s (the game's windup) |
| Hit | 0.55 s | | 0 / 0 / 0 / 0 | | |
| Death | 2.2 s | | 2.3 / 0.5 / 0.1 / 0.3 | | the up-side hind paw, one frame as it lifts |

- **Caps:** 0 keys outside the caps in every clip (`caps_over` empty).
- **Roll, wrist, prop gate:** n/a (no arms or props).
- **Tail spring travel vs rigid:** 9 to 38 cm.
- **Snout at the bite peaks (rule 0..+25):**
  - Bite: open +22.3, shut +21.7.
  - Lunge: reach +22.7, bite +20.3, shut +17.6.
- **Death:**
  1. The recoil and stagger.
  2. The body sinks over its paws.
  3. The root rolls it 80 degrees onto its right side, with a bounce and settle.
  4. The down-side paws stay planted through the landing. The up-side legs lift as it rolls, then go slack.
  5. The head drops last.

  The trunk and head never go under the floor (floor lift per frame); the legs are kept out of it by the floor guard.

## Closeups (`closeups/`)
Medium close-ups of the extreme frames of every clip, plus the belly.

## In game (`ingame/`)
- Godot bone probe (guardian_lessons 20): the game's own build of the model (`MobModels.entry("swill_hound")` + its own
  clips) against Blender, the same bones at the same frames. The worst difference is under 0.4 cm in every clip.
  All 7 clips load into the "own" library, and Idle/Walk/Run loop.
- Takes at zoom 12 and 8 (`main.gd` guardian_look, floor 4, `--pose=hold`, 45 % of the clip), left to right Idle,
  Bite, Lunge and Death: `hold_z12_full.jpg`, `hold_z8_full.jpg` and `hold_z8_crop2x.jpg`. The hounds face the camera.
  The game scales the model x0.8 (mobs.json) x1.25 (entry), so it stands 0.85 m at the withers.
- Probe numbers per clip: `probe_vs_blender.json`.

## Self-review and the independent reviewer
Reviewer flags and what was done:
1. **Snout aimed at the floor at the game camera in both attacks: fixed.** The neck now lifts the head at the peaks
   (snout +17..+23 now, was +10..+18).
2. **Bite body barely moved: fixed.** It now draws back, then shoots forward 10 cm at the snap.
3. **Lunge windup read as Idle: fixed.** The crouch goes deeper at the front and the head drops lower.
4. **Death opened with 0.8 s of standing: fixed.** It is now 0.55 s: the stagger is bigger and the fall starts at 0.56 s.
5. **Lunge hind-leg tuck folded the croup: fixed.** The tuck is about half what it was.
6. **The down-side forepaw ended in the mouth: fixed** (self-review, Death end pose).
7. **Death end pose had the upper hind leg sticking up: fixed** (manager). It now eases down and falls across the lower hind leg (Death_f080_game, Death_f132_game). Death metrics unchanged.

Accepted minors (close-up only):
- The belly fill is a little lighter and streaked against the hide at a 3x crop, and a small nub remains between the
  hind legs.
- A seam line on the throat at full nod up.
- A thigh crease at upperleg back 40.
- The gate A stretch spots listed above.
- The Run's stance phase reads slightly bound-like.

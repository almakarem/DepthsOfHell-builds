# Mire Leech (M5-L) - gate B: clips, round 2 (c5leech3, 2026-12-25)

Worktree `E:\DoH_Projects\DoH_c5_leech`, branch `c5-rig-mire-leech` (gate A rig 8118a620 and skin unchanged).
`assets/characters/mobs/mire_leech/mire_leech_clips.glb` (armature + skin copied byte-exact from
`mire_leech_tripo.glb`, no mesh, 10 animations, one LINEAR key per 60 fps frame: rotation on all 22 joints, translation
on `root`) and the tools that make and check it, `tools/character_fit/mire_leech/clips/`.
STOP: gate B checkpoint. Nothing is merged into a game branch.

## Round 2: what changed (main: "at the game camera Lunge, Latch and Drain read almost like rest, Coil like the death")

Rig and skin untouched; every change is keys, inside the gate A caps (no channel over its cap, readback every frame).
`sheets/attack_silhouettes.jpg` now has Strike, Lunge, Latch/Drain, Coil and Rest/Death rows, each Godot frame beside
the filled silhouette of the exported mesh at the game camera.

- **Latch** clamps at the player's belt line: **1.00 m up** (was 0.61 m), 0.83 m ahead of the leech's origin, the cup
  tilted ~22 deg up. Ajvar in game (ajvar.glb 1.989 m x AJVAR_SCALE 1.15 = 2.29 m): hips joint 0.77 m, spine/waist
  1.14 m, chest 1.37 m, neck 1.66 m. Its tell is now a **flat sideways swing**: the front (seg_07..head) swings out low
  to one side, toward the camera side, sucker turned back at the target (0.27-0.35 s; the mouth moves ~1 m across the
  screen), quivers, then sweeps back across while it springs up into the clamp. The Strike cocks up and back, the
  Lunge gathers into a whole-body S, so the three tells differ. A reared front needs seg_06 to lift (seg_05 takes the
  same 'up' back so the rear stays flat); the pose is solved inside the caps by `front_solve.py`. IK holds the cup
  from the clamp on (slide 0.16 cm), and the last frame is still Drain's first frame.
- **Drain** (2.0 s, two gulps): the sucker pumps (lips -12 -> +14 deg), the head rocks 4 deg on the held cup, a swallow
  kink runs down the neck rings (seg_10/11 -> seg_08/09), the base pumps 3 deg, and an 11 cm hump plus an 8 cm sideways
  bulge travel down the lying rear with a 10 deg sway wave. No bone scaling. Screen motion of the skin at the game
  camera over the cycle: p50 9.7 cm, p90 24.3 cm, max 27.1 cm. The cup stays held (mean slide 1.00 cm).
- **Lunge**: a wide S gather from disc to mouth (0.24 m sine, rear bends turned about the world vertical so the belly
  stays down) that reads from above; the thrust straightens it by the dash start (0.588 s); through the dash the front
  rides raised (sucker 0.72 m up, pitched 10 deg up, lips flared 22 deg); at 0.885 s the neck lifts and the head cocks
  up, then it snaps down onto the target at 0.935 s (sucker 0.42 m, 18 deg down, lips clamp), shakes, settles.
- **Coil** (defensive): belly down, the rear curls flat into a tight C to its right (turned about the world vertical;
  the tail disc stays edge-on, it is not a pink plate facing the camera), the front rises to 0.92 m and draws back
  0.30 m from its rest reach, the sucker toward the threat (pitched 30 deg up), flared and pulsing; tremble and sway in
  the hold, uncoils by 2.25 s. The death curl lies on its side with the pale belly showing.
- **Strike** unchanged (main: it already reads).

## The game's clip contract (read from the code) and how the clips fit it

- `mob_models.gd` own clips: the clips glb is a separate library; the anims alias map points stock names at `own/<Clip>`.
  Rotation tracks for every bone, position only for `root`/`hips`, scale dropped. A clip whose name starts with
  Idle/Walk/Run/Crawl/Float/Drift/Fly/Hover loops (OWN_LOOPING) - so the slither is `Crawl` and the inchworm `CrawlInch`.
- `enemy.gd`: HIT_FRAC 0.42 (the attack clip is timed so 0.42 L lands on the hit), so every attack's contact is keyed at
  exactly 0.42 L. Hit_A/Hit_B via HitReact (peak 30-40 %, recovered by 85 %). Death_A: the corpse freezes at
  L + 0.15 s, so the death ends in a held curl (still drifting).
- A "line" attack with "dash" and `"attacks": {id: {"anim": "own/Lunge", "keep": true}}` moves the body from the hit
  frame for 0.32 + dist/40 s while the own clip keeps playing: the Lunge is IN PLACE and the dash carries it.
- The Mire Leech is not in `data/mobs.json` yet, so there is no attack data to match; suggestion below.
- **Merge note: the clips glb's `.import` must say `animation/fps=60`** (Godot's default is 30; x1_clips/mb8_clips do
  this). `.import` files are not committed here.


## For c5mobs: suggested data (the Leech is not in `data/mobs.json` yet)

**`.import`: the clips glb's import file must say `animation/fps=60`** (Godot's default is 30, which would halve the
keys; x1_clips / mb8_clips do the same). No `.import` is committed here.

Suggested `data/mobs.json` entry (numbers in game metres at scale 1; hp / damage / speed are placeholders for c5mobs to
balance; `drain` / `stain` / `mash` are for the script that holds the player while latched, like the Maw's chew):

```json
"mire_leech": {
  "name": "Mire Leech",
  "_comment": "Fifth Circle (design extract: a giant leech that drains health and adds Stain). Slithers (own/Crawl), inches when slow (own/CrawlInch). latch: swings its front out low to one side, then sweeps up and clamps its sucker on your belt line (own/Latch, contact 0.504 s), then drains while it holds you (own/Drain, a 2.0 s seamless cycle the script replays): drain x damage a second and stain Stain a second, until you break free with mash presses (as the Maw). lunge: a line dash, sucker first (own/Lunge, keep: the dash moves it). Up close it rears and bites (own/Strike). Blocking a hit makes it coil (own/Coil).",
  "script": "res://scripts/enemies/mire_leech.gd",
  "scale": 1.0, "body_radius": 0.45,
  "hp": 70, "damage": 11, "defence": 4, "speed": 95, "aggro": 10, "xp": 20, "loot_table": "basic",
  "poise": 4, "weight": 3, "material": "flesh", "blood": "#3a3020",
  "idle": "Idle", "move": "Walking_A", "death": "Death_A",
  "drain": 0.5, "stain": 1, "mash": 6, "hold": 3.0,
  "attacks": [
    {"id": "bite",  "type": "melee", "range": 1.9, "windup": 0.55, "anim": "Unarmed_Melee_Attack_Punch_A",
     "shape": "cone", "length": 2.2, "arc": 60, "mult": 1.0, "cooldown": 1.6, "recover": 0.5, "knock": 4},
    {"id": "lunge", "type": "melee", "range": 6.0, "min_range": 2.5, "windup": 0.59, "anim": "own/Lunge",
     "shape": "line", "length": 6.5, "width": 1.0, "dash": 5.5, "mult": 1.2, "cooldown": 4.0, "recover": 0.6, "knock": 6},
    {"id": "latch", "type": "melee", "range": 1.4, "windup": 0.50, "anim": "own/Latch",
     "shape": "line", "length": 1.6, "width": 0.9, "mult": 0.6, "cooldown": 6.0, "recover": 0.8, "knock": 0}
  ]
}
```

Suggested `mob_models` entry keys (tripo body + own clips):

```
"glb": "res://assets/characters/mobs/mire_leech/mire_leech_tripo.glb", "rig": "Rig_Medium",
"clips": "res://assets/characters/mobs/mire_leech/mire_leech_clips.glb", "own_prefix": "own/",
"anims": {"Idle": "own/Idle", "Idle_Combat": "own/Idle", "Walking_A": "own/CrawlInch", "Running_A": "own/Crawl",
          "Unarmed_Melee_Attack_Punch_A": "own/Strike", "Hit_A": "own/Hit", "Hit_B": "own/Hit", "Block_Hit": "own/Coil",
          "Death_A": "own/Death", "Death_B": "own/Death"},
"attacks": {"lunge": {"anim": "own/Lunge", "keep": true}, "latch": {"anim": "own/Latch"}},
"ground": {"walk": 0.34, "run": 1.64, "run_clip": "own/Crawl", "run_from": 1.7}
```

- The latch clamps at 1.00 m (x mob scale), 0.83 m ahead of the leech's origin, sucker tilted about 22 deg up: Ajvar's belt
  line (his hips joint is at 0.77 m, his spine/waist joint at 1.14 m in game: ajvar.glb x AJVAR_SCALE 1.15). With the
  player capsule radius 0.45 the latch connects with the player's centre about 1.3 m from the leech's origin.
- Drain: frame 0 = its last frame = Latch's last frame (one pose), so Latch -> Drain -> Drain ... plays without a seam;
  its name deliberately does not auto-loop (the script decides how long it holds).
- Lunge is in place: from 0.42 L the game's dash carries the body (`keep` keeps the clip playing).

## Clips

What each clip does (all in place unless a speed is given; the game moves the node):

- **Idle** 4.0 s loop: slow travelling body pulse (lateral 1.8-2.4 deg, breathing twist 1.2 deg), the head tastes the
  air over head/seg_11/seg_10, sucker breathes; tail disc planted. No blink (no eyelids).
- **Crawl** 1.1 s loop (slither): path-following lateral undulation, wavelength 1.8 m, amplitude 0.13 m,
  **ground speed 1.64 m/s at rate 1** (model units at scale 1; the game plays it at clamp(gs/1.64, 0.6, 1.5)).
  Lateral turns are made about the world vertical so the belly stays on the mud.
- **CrawlInch** 1.3 s loop (inchworm): sucker plants, body arches (0.51 m) and the disc plants ahead, then the front
  reaches; stride 0.446 m, **ground speed 0.34 m/s at rate 1**.
- **Strike** 1.3 s: anticipation dip, rear-up S hook (wind-up peak f27), 3-frame strike, bite at 0.546 s (f33),
  overshoot f38, rebound f48, settle with drift; tail disc planted.
- **Lunge** 1.4 s, for a dash attack with `"keep": true`: wide S gather (peak f26), thrust straight by 0.588 s (f35,
  dash start), front carried raised and flared through the dash, neck lift f53, snap-down clamp f56, shake, settle.
- **Latch** 1.2 s: sideways swing low (f16-f22), sweep up, clamp at 0.504 s (f30) on a point 1.00 m up / 0.83 m ahead,
  IK hold, small overshoot, ends in Drain's first pose.
- **Drain** 2.0 s seamless cycle (its name does not auto-loop; the script replays it): two gulps as above.
- **Coil** 2.5 s: curl and rise by ~1.0 s (f62), hold with tremble and sway, uncoil by 2.25 s.
- **Hit** 0.7 s: the front snaps back up and aside (peak f10), a ripple runs down the body, recovered by 0.6 s.
- **Death** 2.8 s: agony jolt, two writhes about the middle, rolls 90 deg onto its side, curls into the death curl
  (belly in), last twitches, still drifting at the end; the lowest skin point is held on the mud every frame.

| clip | length | keys | loop | contact (0.42 L) | ground speed | extremes rendered |
|---|---|---|---|---|---|---|
| Idle | 4.00 s | 241 | yes (name) | - | in place | seam f0 |
| Crawl | 1.10 s | 67 | yes (name) | - | 1.64 m/s at rate 1 | maxbend f2, seam f0 |
| CrawlInch | 1.30 s | 79 | yes (name) | - | 0.34 m/s at rate 1 | arch f39, seam f0 |
| Strike | 1.30 s | 79 | no | 0.546 s | in place | windup f27, contact f33, overshoot f38, rebound f48 |
| Lunge | 1.40 s | 85 | no | 0.588 s | in place | gather f26, contact f35, dash f45, lift f53, clamp f56 |
| Latch | 1.20 s | 73 | no | 0.504 s | in place | gather f19, rise f26, clamp f30, end f72 |
| Drain | 2.00 s | 121 | seamless cycle, script loops | - | in place | heave f34, trough f13, f0 f0 |
| Coil | 2.50 s | 151 | no | - | in place | coiled f62, hold f78 |
| Hit | 0.70 s | 43 | no | - | in place | recoil f10 |
| Death | 2.80 s | 169 | no | - | in place | jolt f11, roll f81, curl f168 |

| clip | lowest skin vs mud (cm) | band delta min..max (cm) | planted points: slide of the mean / any vertex (cm) | stretch min-max | tris flipped | 1-frame reversals | dead stops | dead holds | self-contact (cm) | seam (mm) |
|---|---|---|---|---|---|---|---|---|---|---|
| Idle | -0.39 (f99) | -0.66..0.44 | tail 0.08 / 1.21 | 0.80-1.23 | 0 | 0 | 0 | 0 | 0.0 | 0.000 |
| Crawl | -0.00 (f52) | -0.50..0.00 | - | 0.61-1.41 | 0 | 0 | 0 | 0 | 0.0 | 0.000 |
| CrawlInch | -0.00 (f77) | -0.27..52.32 | mouth 0.36 / 0.31; tail 0.00 / 0.0 | 0.43-1.51 | 0 | 0 | 0 | 0 | 0.0 | 0.001 |
| Strike | -0.32 (f25) | -0.33..73.31 | tail 0.07 / 0.96 | 0.33-1.89 | 0 | 0 | 0 | 0 | 0.0 | - |
| Lunge | -0.24 (f40) | -0.32..59.71 | tail 0.20 / 2.9 | 0.41-1.77 | 0 | 0 | 0 | 0 | 0.0 | - |
| Latch | -0.03 (f28) | -0.10..80.33 | tail 0.02 / 0.22; sucker cup 0.16 / 0.45 | 0.41-1.75 | 0 | 0 | 0 | 0 | 0.0 | - |
| Drain | -0.16 (f12) | -0.29..81.27 | tail 0.08 / 1.21; sucker cup 1.00 / 1.5 | 0.34-1.74 | 0 | 0 | 0 | 0 | 0.0 | - |
| Coil | -0.00 (f6) | -0.19..73.55 | - | 0.38-1.90 | 0 | 0 | 0 | 0 | 0.0 | - |
| Hit | -0.12 (f14) | -0.15..21.13 | tail 0.06 / 0.83 | 0.45-1.58 | 0 | 0 | 0 | 0 | 0.0 | - |
| Death | -0.00 (f44) | -1.12..25.86 | - | 0.36-1.86 | 0 | 0 | 0 | 0 | 0.0 | - |

key spacing error max 2.2e-07 s; glb vs solver max 2.7e-06; inverse binds identical to the shipped file: True
slither sideways slip (rms, m/s, travel 1.64): {'seg_11': 0.099, 'seg_10': 0.108, 'seg_09': 0.061, 'seg_08': 0.115, 'seg_07': 0.059, 'seg_06': 0.052, 'seg_05': 0.073, 'seg_04': 0.042, 'seg_03': 0.067, 'seg_02': 0.05, 'seg_01': 0.024}

Band delta = lowest skin point of each of 13 body bands vs that band's own rest height. Negative values are not sinks
when the lowest-skin column is ~0: e.g. Death's head band -1.12 cm is the head, whose rest bottom sits 1.1 cm up,
touching the mud after the roll. Slides are measured in the world with the node's travel added.

## Ground contact (slither, inchworm, idle) - `sheets/ground_contact.jpg`

- Idle: every band within -0.66..+0.44 cm of rest, every frame; disc mean slide 0.08 cm (one rim vertex 1.21 cm: the
  disc swivels on its contact, it does not slide).
- Crawl: every band 0.00 cm except the head band -0.50 cm, every frame; sideways slip of the bands 0.02-0.12 m/s RMS
  against 1.64 m/s travel (3-7 %).
- CrawlInch: contact bands within -0.27 cm, the arch lift up to 52 cm by design; sucker plant slide 0.36 cm, disc plant
  0.00 cm.

## How it was made and checked

- Keys authored in numpy (pchip curves, lag-based overlap down the body, 1-2 deg drift on holds), then a per-frame
  solve: tail disc / sucker plants (root solved, disc yaw-free), cap-aware damped IK for the latched sucker (round 2:
  backtracking line search, a 1.5-3 deg margin under every cap), a 'lowest point on the mud' solve for the death, and
  a gaussian ease over every angle curve. Reared fronts (Latch clamp, Lunge ride and bite, Coil) are solved by
  `front_solve.py`: sucker height and facing pitch inside the caps. Caps from gate A are never exceeded.
- Written straight to glTF at 60 fps, one key a frame (export_clips.py); key spacing checked = 1/60 s exactly.
- check_clips.py reads the EXPORTED glb back, poses the shipped mesh with its own skin, every 60 fps frame: ground,
  plants, stretch, flipped tris, self-contact, per-joint velocity (one-frame reversals, dead stops, dead holds), seams.
- Godot 4.7.2 Forward+ D3D12 (hiddesk + glock + memcap 5, user data in the c5 sandbox): the clips glb imported with
  fps=60 and played through an AnimationPlayer the way own_clips does it (rotation tracks, root position, no scale).
  Bone probe: Godot's played pose vs the glb keys, take g3: every clip within 4.3e-3 rad (0.25 deg) / 3.4 mm (Godot's import key optimiser); the final Latch and Drain within 1.2e-3 rad / 0.44 mm.
- Renderer for every image here: Godot (step pages, close-ups, attack silhouettes, ground-contact frames); the
  silhouette fills are the exported clip's skinned triangles at the same camera.

## What I looked at myself, at full size (round 2)

attack_silhouettes (round 2a and the final one); step_Latch_1, step_Lunge_1, step_Drain_1, step_Coil_1 (round 2b, and
step_Latch_1 again after the sideways swing); cu_Coil_coiled (before and after the curl was turned); final (round 2c): attack_silhouettes, step_Latch_1, cu_Latch_gather, cu_Drain_heave.
Numbers for every candidate in numpy before rendering: mouth and skin screen motion at the game camera, sucker hold
error per frame, lowest skin, caps.

## Independent review (one Opus reviewer, given only the sheets and tables.md, round 2a pages)

No deformation faults: no tearing, pinching, candy-wrapping or flipped faces, bends spread over several rings, no pops.
Its flags, and what I did after checking each one myself against the pages and the numbers:

- Critical, Latch: no readable tell; its rise looked like the Strike's wind-up hook and the clamp barely moved.
  Agreed (step_Latch_1). Round 2b first tried a low lateral S gather: at the game camera it was invisible (a 4 cm
  offset inside a 0.5 m thick body), so round 2c replaced it with the flat sideways swing above (mouth ~1 m across the
  screen), then the sweep up into the clamp.
- Critical, Drain: pulse too faint, the sucker does not pump. Partly fixed: the lip pump is doubled (-12 -> +14 deg),
  the head rocks on the cup, the sway is back alongside the hump and bulge. Bigger is over the caps: a 14 cm hump
  puts the tail at 1.10 and seg_05 at 1.04 of their caps, and a bigger sway or rock breaks the 1 cm cup hold. Open
  fault 1.
- Should-fix, Lunge: no clamp beat. Fixed: the neck lifts and the head cocks up (f53), then snaps down (f56-f60).
- Should-fix, Coil: front not cocked back, sucker up, C reads as an arch, the tail disc stands as a pink plate facing
  the camera. Fixed the curl (tight C to its right, the disc now edge-on and dark) and the sucker (30 deg up, toward
  the camera side). The draw-back stays at 0.30 m: pulling the mouth further back pins seg_07..head at their caps
  (front_solve: maxratio 1.00 for every tried y).
- Should-fix, Strike reach and the shared raised hook: Strike is kept as main asked; Latch and Coil no longer use
  its up-and-back hook as their tell.
- Minor (checked, numbers in the table): Lunge disc rim 2.9 cm (the disc swivels on its contact; mean 0.20 cm),
  stretch peaks 1.75-1.90 without visible faults, small sinks within 0.39 cm.

## Open faults (known)

1. Drain: the pulse is clear in the close-ups and in the rear at the game camera (p90 24 cm of skin motion), but the
   latched front barely moves, by design; bigger is over the caps or breaks the cup hold.
2. Drain cup: mean slide 1.00 cm, one rim vertex 1.5 cm (the head rocks on it).
3. Lunge: tail disc rim vertex moves 2.9 cm as the disc swivels with the S (mean 0.20 cm).
4. Coil: the front draws back 0.30 m and no further (caps); the sucker faces 30 deg up.
5. Strike: the bite reaches only back to the rest length (kept, main: it reads).
6. Death writhes are unplanted: the body thrashes about its middle and slides on the mud (round 1).
7. CrawlInch: while the sucker is the anchor it faces forward with its lower lip on the mud (round 1).
8. The tail disc stands upright like a fin, touching the mud with its lower rim, in every clip (the base model).

Commits on `c5-rig-mire-leech`: `c257df14` (round 1), `f1170488` (round 2: clips glb + tools). Gate B checkpoint: nothing merged.

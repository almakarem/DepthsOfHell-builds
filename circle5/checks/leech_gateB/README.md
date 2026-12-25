# Mire Leech (M5-L) - gate B: clips (c5leech3, 2026-12-25)

Worktree `E:\DoH_Projects\DoH_c5_leech`, branch `c5-rig-mire-leech` (gate A rig 8118a620, unchanged).
New: `assets/characters/mobs/mire_leech/mire_leech_clips.glb` (armature + skin copied byte-exact from
`mire_leech_tripo.glb`, no mesh, 10 animations, one LINEAR key per 60 fps frame: rotation on all 22 joints, translation
on `root`) and the tools that make and check it, `tools/character_fit/mire_leech/clips/`.
STOP: gate B checkpoint. Nothing is merged into a game branch.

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

Suggested `mob_models` tripo entry keys (for the merge; model units at scale 1):

```
"clips": "res://assets/characters/mobs/mire_leech/mire_leech_clips.glb", "own_prefix": "own/",
"anims": {"Idle": "own/Idle", "Idle_Combat": "own/Idle", "Walking_A": "own/CrawlInch", "Running_A": "own/Crawl",
          "Unarmed_Melee_Attack_Punch_A": "own/Strike", "Hit_A": "own/Hit", "Hit_B": "own/Hit", "Block_Hit": "own/Coil",
          "Death_A": "own/Death", "Death_B": "own/Death"},
"attacks": {"<lunge attack id>": {"anim": "own/Lunge", "keep": true}, "<drain attack id>": {"anim": "own/Latch"}},
"ground": {"walk": 0.34, "run": 1.64, "run_clip": "own/Crawl", "run_from": 1.7}
```

Drain is a seamless 2.0 s cycle (frame 0 = last frame = Latch's last frame, 1.6 mm apart) that a script replays while
latched (like the Maw's Chew); its name deliberately does not auto-loop.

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
- **Lunge** 1.4 s, for a dash attack with `"keep": true`: low S gather solved so the sucker stays on the aim line,
  thrust straight by 0.588 s (dash start), the front rides high (sucker 0.53 m up, level, aimed ahead; front up-bends
  sum +8 deg) with a swim ripple through the dash, clamp bite at 0.95 s (neck lifts, head snaps down, tearing shake),
  overshoot and settle.
- **Latch** 1.2 s: rises, clamps the sucker at 0.504 s on a point 0.61 m up / 1.07 m ahead, IK holds it; ends in
  Drain's first pose.
- **Drain** 2.0 s seamless cycle: two gulps - a hump heaves the back 14 cm and runs down the body, the sucker pumps
  (lips -9 deg), sucker cup held by IK (0.41 cm), disc held.
- **Coil** 2.5 s: curls flat to its left head-first (turns about the world vertical, belly and disc on the mud),
  purses the sucker, trembles in the hold, uncoils by 2.25 s.
- **Hit** 0.7 s: the front snaps back up and aside (peak f10), a ripple runs down the body, recovered by 0.6 s.
- **Death** 2.8 s: agony jolt, two writhes about the middle, rolls 90 deg onto its side, curls into the death curl
  (belly in), last twitches, still drifting at the end; the lowest skin point is held on the mud every frame.

| clip | length | keys | loop | contact (0.42 L) | ground speed | extremes rendered |
|---|---|---|---|---|---|---|
| Idle | 4.00 s | 241 | yes (name) | - | in place | seam f0 |
| Crawl | 1.10 s | 67 | yes (name) | - | 1.64 m/s at rate 1 | maxbend f2, seam f0 |
| CrawlInch | 1.30 s | 79 | yes (name) | - | 0.34 m/s at rate 1 | arch f39, seam f0 |
| Strike | 1.30 s | 79 | no | 0.546 s | in place | windup f27, contact f33, overshoot f38, rebound f48 |
| Lunge | 1.40 s | 85 | no | 0.588 s | in place | gather f30, contact f35, dash f45, clamp f57 |
| Latch | 1.20 s | 73 | no | 0.504 s | in place | rise f25, clamp f30, end f72 |
| Drain | 2.00 s | 121 | seamless cycle, script loops | - | in place | heave f79, f0 f0 |
| Coil | 2.50 s | 151 | no | - | in place | coiled f45 |
| Hit | 0.70 s | 43 | no | - | in place | recoil f10 |
| Death | 2.80 s | 169 | no | - | in place | jolt f11, roll f81, curl f168 |

| clip | lowest skin vs mud (cm) | band delta min..max (cm) | planted points: slide of the mean / any vertex (cm) | stretch min-max | tris flipped | 1-frame reversals | dead stops | dead holds | self-contact (cm) | seam (mm) |
|---|---|---|---|---|---|---|---|---|---|---|
| Idle | -0.39 (f99) | -0.66..0.44 | tail 0.08 / 1.21 | 0.80-1.23 | 0 | 0 | 0 | 0 | 0.0 | 0.000 |
| Crawl | -0.00 (f52) | -0.50..0.00 | - | 0.61-1.41 | 0 | 0 | 0 | 0 | 0.0 | 0.000 |
| CrawlInch | -0.00 (f77) | -0.27..52.32 | mouth 0.36 / 0.31; tail 0.00 / 0.0 | 0.43-1.51 | 0 | 0 | 0 | 0 | 0.0 | 0.001 |
| Strike | -0.32 (f25) | -0.33..73.31 | tail 0.07 / 0.96 | 0.33-1.89 | 0 | 0 | 0 | 0 | 0.0 | - |
| Lunge | -0.19 (f41) | -0.20..39.02 | tail 0.03 / 0.38 | 0.33-1.76 | 0 | 0 | 0 | 0 | 0.0 | - |
| Latch | -0.20 (f8) | -0.59..51.89 | tail 0.01 / 0.19; sucker cup 0.59 / 0.54 | 0.38-1.91 | 0 | 0 | 0 | 0 | 0.0 | - |
| Drain | -0.46 (f40) | -0.62..46.06 | tail 0.01 / 0.09; sucker cup 0.41 / 0.4 | 0.42-1.93 | 0 | 0 | 0 | 0 | 0.0 | - |
| Coil | -0.00 (f100) | -0.12..1.28 | - | 0.34-2.06 | 0 | 0 | 0 | 0 | 0.7 | - |
| Hit | -0.12 (f14) | -0.15..21.13 | tail 0.06 / 0.83 | 0.45-1.58 | 0 | 0 | 0 | 0 | 0.0 | - |
| Death | -0.00 (f44) | -1.12..25.86 | - | 0.36-1.86 | 0 | 0 | 0 | 0 | 0.0 | - |

key spacing error max 2.2e-07 s; glb vs solver max 2.7e-06; inverse binds identical to the shipped file: True
slither sideways slip (rms, m/s, travel 1.64): {'seg_11': 0.099, 'seg_10': 0.108, 'seg_09': 0.061, 'seg_08': 0.115, 'seg_07': 0.059, 'seg_06': 0.052, 'seg_05': 0.073, 'seg_04': 0.042, 'seg_03': 0.067, 'seg_02': 0.05, 'seg_01': 0.024}

Band delta = lowest skin point of each of 13 body bands vs that band's own rest height. Negative values are not sinks
when the lowest-skin column is ~0: e.g. Death's head band -1.12 cm is the head, whose rest bottom sits 1.1 cm up,
touching the mud after the roll. Slides are measured in the world with the node's travel added.
Hard sink anywhere: none below -0.68 cm. Seam: last key vs first key.

## Ground contact (slither, inchworm, idle) - `sheets/ground_contact.jpg`

- Idle: every band within -0.66..+0.44 cm of rest, every frame; disc mean slide 0.08 cm (one rim vertex 1.21 cm: the
  disc swivels on its contact, it does not slide).
- Crawl: every band 0.00 cm except the head band -0.50 cm, every frame; sideways slip of the bands 0.02-0.12 m/s RMS
  against 1.64 m/s travel (3-7 %).
- CrawlInch: contact bands within -0.27 cm, the arch lift up to 52 cm by design; sucker plant slide 0.36 cm, disc plant
  0.00 cm.

## How it was made and checked

- Keys authored in numpy (pchip curves, lag-based overlap down the body, 1-2 deg drift on holds), then a per-frame
  solve: tail disc / sucker plants (root solved, disc yaw-free), cap-aware damped IK for the latched sucker, a 'lowest
  point on the mud' solve for the death, and a gaussian ease (1.5 frames, lips 2.5) over every angle curve - the
  builder's smoothing step. Caps from gate A are never exceeded (cap-aware IK; no channel over its cap).
- Written straight to glTF at 60 fps, one key a frame (export_clips.py); key spacing checked = 1/60 s exactly.
- check_clips.py reads the EXPORTED glb back, poses the shipped mesh with its own skin, every 60 fps frame: ground,
  plants, stretch, flipped tris, self-contact, per-joint velocity (one-frame reversals, dead stops, dead holds), seams.
- Godot 4.7.2 Forward+ D3D12 (hiddesk + glock + memcap 5): the clips glb imported with fps=60 and played through an
  AnimationPlayer the way own_clips does it (rotation tracks, root position, no scale). Bone probe (lesson 20): 22
  probes, Godot's played pose vs the glb keys within 2.4 mm / 0.25 deg (Godot's import key optimiser).
- Renderer for every image here: Godot (step pages, close-ups, attack silhouettes, ground-contact frames); the
  silhouette fills are the exported clip's skinned triangles at the same camera. `lunge_final_numpy_preview.jpg` is my
  numpy painter (see open faults).

## What I looked at myself, at full size

attack_silhouettes; cu_Strike_windup; cu_Lunge_gather; cu_Coil_coiled (before the coil fix); cu_Death_curl;
step_Strike_1; step_Death_1 and _2 (the whole death); step_Lunge_1 and step_Coil_1 after the review fixes; numpy
strips of every clip while keying (mouth paths and per-frame numbers for every clip). One independent Opus reviewer was
given only the sheets and the numbers; it found no criticals; its should-fix flags (Lunge held straight after the
thrust with no visible clamp; Coil tail disc lifting 5.5 cm and popping; Drain pulse too small at the game camera) were
checked by me against the numbers and fixed (Lunge overshoot + front ride-high + clamp bite and shake; Coil turns about
the world vertical: tail band 5.45 -> 0.00 cm, slower curl/uncoil, 2.5 s; Drain heave x1.5 to 14 cm + stronger pump).

## Open faults (known)

1. **Lunge Godot pages are one key behind**: the front ride-high through the dash (sucker 0.25 -> 0.53 m up) went in
   after Godot take g2; Godot grants are blocked right now, the re-render is queued. Its numbers in the tables are
   from the committed glb; `lunge_final_numpy_preview.jpg` shows the committed key (numpy painter, not Godot).
   The attack silhouette page's Lunge row shows the g2 render next to the committed key's silhouette.
2. Lunge's gather S reads as lumps along the fat body at the game camera; its read in game is the dash itself.
3. Coil ends in a C like the death curl; only the upright body (vs the rolled pale belly) tells them apart.
4. Drain pulse is ~14 cm of back heave: clear in close-ups, small at the game camera.
5. Self-contact up to 0.7 cm (Coil f94, seg_11 skin into the seg_08 tube): the inner neck crease, not visible.
6. CrawlInch: while the sucker is the anchor it faces forward with its lower lip on the mud (not cupped down).
7. Latch: the cup holds (0.59 cm) but the lip ring moves 1.8 cm as the lips squeeze after the clamp (by design).
8. Death writhes are unplanted: the body thrashes about its middle and slides on the mud.
9. Godot pages for Coil and Drain are the fixed keys (take g2); the close-up `cu_Coil_coiled` is at f45.

Commit: `c257df14` on `c5-rig-mire-leech` (clips glb + tools). Gate B checkpoint: nothing merged.

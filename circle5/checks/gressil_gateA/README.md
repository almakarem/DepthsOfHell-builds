# Gressil (P5, the Stain): gate A, round 2 (+ round c5)

Circle 5, 5-6 The Mire. Prince of Thrones: a tall, thin Throne (2.35 m to the crown in rig units, matted wings
to 2.34 m and 1.85 m across at rest) in a white shirt and an open dark vest/over-robe soaked black from the hem up,
a cracked porcelain face. Rig built by `tools/character_fit/rig_a.py` from `tripo-models/characters/c5_gressil_clean.glb`
with his own steps in `tools/character_fit/rig_c5_gressil.py` (branch `c5-rig-gressil`). Gate A only: no clips are keyed.

STATUS (c5, 2026-12-26 05:45Z): build c5 on top of c4 -- the robe over the shins, the front panels draping, shoulder
raise cap 110; see "Round c5" just below and `c5/`. Everything after that section is round 2 on c4 as it was.

STATUS (c4): gate A rendered on build c4 (2026-12-26 03:17-03:27Z, the render window opened 02:28Z) and looked at
(below: "Gate A on c4: what was seen"). The shoulders pass my look; older faults below the waist and in the hands
are open for main and the coordinator to rule on. The independent review is still to come. c3 is kept as the
fallback.

Round 1 (build b6, its review FAILED on the shoulders) is kept as it was under `round1/` for before/after.
`mesh/` (the raw mesh audit before rigging) did not change: see `round1/mesh/`.

## Round c5 (2026-12-26, worker c5gressil6): the robe over the shins, the front spring panels, shoulder raise cap 110

STATUS: c5 built, proven (4/4 identical, switches off = c4) and looked at full size, c4 beside c5. The robe now
covers the left shin up to hip forward 30 and through the gait; the front panels drape at swing 30; shoulder raise is
capped at 110. Files of this round are under `c5/` (gate, pages, pairs, numbers, proof); the top-level `gate/`,
`pages/`, `pairs/` stay c4's. c4 remains the fallback (both switches off rebuild it byte for byte).

What changed (in `tools/character_fit/rig_c5_gressil.py` only; `rig_a.py` untouched, see "c5 proof"):

1. **The robe over the shins** (`robe_front`, a final-hook step before `hem_drips`). On c4 the robe's front over each
   shin (z 0.2-0.45) was 0.55-0.75 the static spring chains' (`spring_robe_f*_3`) and only ~0.35 the leg's, 12-15 cm in
   front of the shin, so a stride carried the shin out through it: at hip forward 25-30 and the walk's contact frames
   the LEFT shin came through the robe's front (its cut top and the robe's glossy inside showing), the right one
   through the front slit. Now, over each leg's front, the chains' share is brought down to a profile (0.30 at the hem
   easing to none at the sash, z 0.95) and the rest goes to that leg's thigh and shin in the vertex's own thigh:shin
   ratio; the panel keeps a spring share that eases from the waist down, so it still lags in the game but bends with
   the leg instead of standing as a board. Each front chain's split between its two hinges (`_2` above, `_3` below)
   is blended by height over 0.10 round the `_3` head, so a panel bends at its knee. The hem's front slit (right of
   centre) is sewn in the weights: its left side rides the right leg and chain as its right side does (eased back to
   the left leg by x 0.16), then both sides are evened within 7 cm; at rest it is the slit it was. The robe's back is
   left as c4 had it (see "trailing leg" below).
2. **`hem_drips` takes a mean** when `robe_front` ran: each tatter point / drip under the hem takes the distance-weighted
   mean of the robe above it within 6 cm (c4: the nearest one's weights). Without it, where the robe above changes
   fast across the floor plan, the two sides of a 4 mm drip took two different rows and drew out x29 at a stride.
3. **Shoulder raise cap 110** (the coordinator's ruling, option b): raise 140's shoulder ball bulged out of the sleeve at
   the front and the game camera (c4 `pairs/shoulder_pairs_l.jpg`, raise-140 column: a pale ball and sleeve-edge
   shards). `JOINTS["gressil"]["caps"]["shoulder_raise"]` = 110 in `rig_c5_gressil.py`; `rig_a.py` writes the caps into
   the glb armature's `joint_caps` (rig_a.py:20865) and `helpers_drive.check` refuses any clip key past it, both upper
   arms (no side caps; `shoulder_out` has no cap of its own, so the measured raise covers it too). On the c5 sheets
   (`c5/gate/04_upperarm_l`, `08_upperarm_r`) the up-140 tile now reads `[past cap: shoulder_raise 140>110]`; fwd 110,
   out 110 and up 110 bent are the tiles at the cap. The arms' weights did not change (no vertex above z 1.0 moved),
   so every arm tile and number is c4's.
4. **`robe_swing` 30** in `joint_caps`: the front panels are clean at the gate's swing 30 each way (below). Nothing reads
   it yet: **the game's robe springs have no angle limit** (`scripts/world/hero_springs.gd` KINDS["robe"]: stiffness
   1.2, drag 0.5, gravity 0.35, radius 0.06; robe chains only collide with the leg capsules, thigh r 0.10 / shin r
   0.075; only the necklace and head chains have limiters). A limiter would be game code; with c5's weights the
   front panels' hem carries about 0.30 of the chain (c4 0.55-0.75), so a swing moves it roughly half as far and
   the robe stays clean at 30 by weights alone (gate: worst edge at fl_2 swing fwd 30 x7.0 -> x2.1, fr_2 swing back 30
   x7.0 -> x2.5; no shin out, the robe's inside back to about its rest area).
5. Switches: `GRESSIL_ROBE5=off` (the robe's weights as c4, `hem_drips` as c4, no `robe_swing` cap);
   `GRESSIL_CAP110=off` (shoulder raise cap 140, c4's). Both off rebuild c4 (see "c5 proof").

### c5 numbers (offline LBS on the built glbs, `r2/py6/shin.py`; c4 -> c5)
Leg vertices "out through the robe": leg-piece vertices above rest z 0.30 whose line from the hip joint crosses the
robe. "Seen at the game camera": leg-piece area above rest z 0.42 visible at pitch 38 from 7 turns (front, both
front 45s, both sides, both back 45s, back). "Cut-top zone": leg area above rest z 0.55 visible from any view.
"Robe inside": back-facing robe area visible (rest ~280).

| pose | leg vertices out through the robe l / r | leg seen at the game camera, cm2, l / r | cut-top zone seen, cm2, l / r | robe inside seen, cm2 |
|---|---|---|---|---|
| rest | 0 / 0 -> **0 / 0** | 0 / 12 -> **0 / 12** | 0.0 / 0.0 -> **0.0 / 0.0** | 280 -> **280** |
| l hip fwd 25 | 70 / 5 -> **0 / 5** | 75 / 0 -> **0 / 0** | 0.0 / 0.0 -> **0.0 / 0.0** | 436 -> **419** |
| l hip fwd 30 | 142 / 11 -> **1 / 11** | 136 / 0 -> **0 / 0** | 15.5 / 0.0 -> **0.0 / 0.0** | 481 -> **470** |
| l hip back 25 | 14 / 0 -> **14 / 0** | 0 / 42 -> **0 / 17** | 0.0 / 1.0 -> **0.0 / 0.2** | 576 -> **582** |
| l hip out 25 | 9 / 0 -> **9 / 0** | 0 / 26 -> **0 / 12** | 0.0 / 0.0 -> **0.0 / 0.0** | 640 -> **632** |
| l hip fwd 30 knee 30 | 13 / 5 -> **0 / 5** | 0 / 0 -> **0 / 0** | 0.0 / 0.0 -> **0.0 / 0.0** | 422 -> **409** |
| r hip fwd 25 | 0 / 51 -> **0 / 0** | 0 / 42 -> **0 / 52** | 0.0 / 11.8 -> **0.0 / 3.2** | 556 -> **434** |
| r hip fwd 30 | 0 / 111 -> **0 / 1** | 0 / 109 -> **0 / 57** | 0.0 / 13.8 -> **0.0 / 4.2** | 610 -> **484** |
| r hip back 25 | 0 / 17 -> **0 / 17** | 0 / 0 -> **0 / 0** | 0.0 / 0.0 -> **0.0 / 0.0** | 528 -> **518** |
| r hip out 25 | 0 / 1 -> **0 / 1** | 0 / 0 -> **0 / 0** | 0.0 / 0.0 -> **0.0 / 0.0** | 600 -> **642** |
| r hip fwd 30 knee 30 | 0 / 10 -> **0 / 3** | 0 / 18 -> **0 / 34** | 0.0 / 11.5 -> **0.0 / 1.8** | 606 -> **442** |
| glide L | 0 / 22 -> **0 / 22** | 0 / 0 -> **0 / 0** | 0.0 / 0.0 -> **0.0 / 0.0** | 371 -> **367** |
| glide R | 22 / 0 -> **22 / 0** | 0 / 44 -> **0 / 31** | 0.0 / 2.8 -> **0.0 / 1.0** | 501 -> **418** |
| walk contact L | 70 / 44 -> **0 / 44** | 81 / 0 -> **0 / 0** | 0.0 / 0.0 -> **0.0 / 0.0** | 568 -> **564** |
| walk passing L | 0 / 0 -> **0 / 0** | 0 / 1 -> **0 / 4** | 0.0 / 0.0 -> **0.0 / 0.0** | 289 -> **302** |
| walk contact R | 50 / 59 -> **50 / 1** | 41 / 65 -> **41 / 60** | 0.0 / 30.0 -> **0.0 / 5.0** | 607 -> **570** |
| walk passing R | 0 / 21 -> **0 / 21** | 0 / 0 -> **0 / 0** | 0.0 / 0.0 -> **0.0 / 0.0** | 326 -> **324** |
| walk contact L 30 | 150 / 56 -> **1 / 56** | 150 / 0 -> **0 / 0** | 17.2 / 0.0 -> **0.0 / 0.0** | 646 -> **646** |
| walk contact R 30 | 62 / 119 -> **62 / 3** | 54 / 114 -> **54 / 67** | 0.0 / 36.5 -> **0.0 / 7.8** | 683 -> **640** |
| both fwd 25 | 85 / 74 -> **0 / 0** | 88 / 64 -> **0 / 52** | 0.0 / 0.8 -> **0.0 / 2.2** | 489 -> **412** |
| both fwd 25 knee 30 | 0 / 8 -> **0 / 8** | 0 / 8 -> **0 / 21** | 0.0 / 0.0 -> **0.0 / 0.5** | 461 -> **375** |
| both fwd 30 knee 20 | 54 / 44 -> **0 / 0** | 56 / 26 -> **0 / 44** | 0.0 / 0.0 -> **0.0 / 2.0** | 542 -> **434** |
| spring_robe_fl_2 swing fwd 30 (in) | 77 / 0 -> **0 / 0** | 72 / 18 -> **0 / 12** | 0.0 / 0.0 -> **0.0 / 0.0** | 348 -> **303** |
| spring_robe_fl_2 swing back 30 (out) | 0 / 0 -> **0 / 0** | 0 / 0 -> **0 / 10** | 0.0 / 0.0 -> **0.0 / 0.0** | 360 -> **285** |
| spring_robe_fl_2 swing side 25 | 0 / 0 -> **0 / 0** | 0 / 1 -> **0 / 11** | 0.0 / 0.0 -> **0.0 / 0.0** | 430 -> **337** |
| spring_robe_fl_3 swing fwd 30 (in) | 0 / 0 -> **0 / 0** | 0 / 12 -> **0 / 12** | 0.0 / 0.0 -> **0.0 / 0.0** | 270 -> **276** |
| spring_robe_fl_3 swing back 30 (out) | 0 / 0 -> **0 / 0** | 0 / 11 -> **0 / 12** | 0.0 / 0.0 -> **0.0 / 0.0** | 292 -> **281** |
| spring_robe_fr_2 swing fwd 30 (in) | 0 / 66 -> **0 / 0** | 0 / 44 -> **0 / 20** | 0.0 / 0.0 -> **0.0 / 0.0** | 325 -> **294** |
| spring_robe_fr_2 swing back 30 (out) | 0 / 0 -> **0 / 0** | 0 / 0 -> **0 / 4** | 0.0 / 0.0 -> **0.0 / 0.0** | 371 -> **289** |
| spring_robe_fr_2 swing side -25 | 0 / 0 -> **0 / 0** | 0 / 0 -> **0 / 12** | 0.0 / 0.0 -> **0.0 / 0.0** | 408 -> **327** |
| spring_robe_fr_3 swing fwd 30 (in) | 0 / 0 -> **0 / 0** | 0 / 10 -> **0 / 12** | 0.0 / 0.0 -> **0.0 / 0.0** | 271 -> **272** |
| spring_robe_fr_3 swing back 30 (out) | 0 / 0 -> **0 / 0** | 0 / 9 -> **0 / 10** | 0.0 / 0.0 -> **0.0 / 0.0** | 299 -> **284** |

| clip (every 6th frame at 60 fps) | worst leg seen at the game camera, cm2, l / r | worst cut-top zone seen, l / r |
|---|---|---|
| walk | 0 / 35 -> **0 / 35** | 0.0 / 4.2 -> **0.0 / 2.2** |
| run | 0 / 36 -> **0 / 37** | 0.0 / 15.8 -> **0.0 / 2.8** |
| drown_hold | 0 / 2 -> **0 / 0** | 0.0 / 0.0 -> **0.0 / 0.0** |
| drown | 61 / 26 -> **0 / 19** | 1.2 / 11.0 -> **0.0 / 0.8** |
| tide | 32 / 24 -> **0 / 20** | 0.0 / 4.5 -> **0.0 / 2.0** |
| death | 78 / 106 -> **78 / 106** | 66.5 / 80.8 -> **66.5 / 80.8** |

The clips are c5gressil5's bake on c4 (`E:/doh_work/c5/c5gressil5/out/b2_clips.glb`), played on both weight sets by
`r2/py6/clips.py`. `death` lies on the ground: the legs are bare of the robe the same on both. The gate poses
"walk contact R" leave his LEFT (trailing) leg's calf seen from behind (41 cm2, gb_r): the robe back, unchanged (below).
Gate stretch per pose, c4 vs c5: `c5/numbers/gate_stretch_c4_c5.txt` (front panels' sheets x2.5-7.0 -> x1.3-2.7; upper legs
max x5.4-9.6 -> x4.7-7.5 but more edges over x2.2 at fwd 30 / 45 / out 25, the robe now moving with the leg).

Robe stretch (`r2/py6/stretch.py`, offline): robe edges stretched past x4 at the walk contacts 17 / 15 -> 7 / 12, hip forward 30 l 7 -> 2,
r 36 -> 23, his run (frame 0) 8 -> 3; the worst edge x8.9 -> x7.3; `c5/numbers/stretch_c4_c5.txt`.

Hip forward 30 is clean for both legs: no shin out through the robe, nothing of the left leg seen. The clips need
no lowering for the robe. **The right shin through the front slit, honestly:** a slit shows the leg in a stride. Its
cut-top zone is down everywhere (c4 up to 36.5 cm2, c5 up to 7.8). The shin seen through the slit is down at the deep
strides (hip forward 30: 109 -> 57 cm2; both forward 25: 64 -> 52) but UP at some shallower ones (hip forward 25: 42 ->
52; hip forward 30 knee 30: 18 -> 34; both forward 30 knee 20: 26 -> 44; both forward 25 knee 30: 8 -> 21), because
the panel right of the slit now goes forward with the leg instead of lying over it. In his walk and run clips it is
the same as c4 (35 / 37 cm2 worst, cut top 2.2 / 2.8 vs 4.2 / 15.8).

### c5: what I looked at (full size, c4 beside c5)
- `c5/pairs/34_upperleg_l_c1_fg`, `38_upperleg_r_c1_fg` (hip forward 30, front and game camera): c4's left shin stands
  out of the robe's front with its cut top and the robe's inside; on c5 the robe covers it from both views. The right:
  c4 shows the shin and a dark triangle of the robe's inside at the slit; c5 shows the shin's lower part through the
  slit. Minor, close-up only: at the game camera a dark, sharp-edged fold of the robe's inside sits in the slit at
  hip forward 30 (dark on dark; `skirt_r_leg_c1_r34` lower right).
- `34/38_*_c3_fg` (back 25, past the hip_back cap 20): both clean, the robe front follows the leg back.
- `30/32_spring_robe_f*_2_c1/c2_sg` (panels swing 30, side and game): c4's panels stand out as flat boards with their
  inside showing; c5's stay draped and bend at the hem. Minor: at fr_2 swing back 30 the side view shows the hem's
  drips bunched at the panel's corner.
- `skirt_l_leg_c1_r24`, `skirt_r_leg_c1_r34`, `c5_r04`, `c3_r14`, `c0_r04`: the same from his sides; at rest
  (`skirt_r_leg_c0_r04`) the slit is the slit it was, both edges as on c4.
- Pages `hip_l/r_3x`, `knee_ankle_l/r_3x` c4 over c5: the hips and knees are c4's (knee 60 / 100 are past the cap
  30, as on c4).
- Real clips at the game camera (pitch 38, front, both front 45s, back; `k_clip_*`): walk 0 / 6 / 18 / 24, run 0 / 24,
  drown 90, tide 102. c4's left shin out through the robe front at drown 90 and tide 102 is gone; walk and run read as
  c4 or cleaner (less of the robe's inside); from behind nothing of the legs shows on either.
- The gait test poses (glide, walk contact, walk passing, each leg) at the game camera from 7 turns (`k_gait_*`):
  walk contact left is covered on c5 (c4: the left shin out at the front and front 45s). Walk contact right from his
  left front: the shin is seen through the slit on both, less of the robe's inside on c5. From his right back both show
  the trailing left calf through the back split, the same.
  (These are `r2/py6/look5.py` renders of the glb with each weight set, the same texture; the gate's own gait page
  was not rendered in this hold: the bone list I gave gate_a.py lacked "gait".)
- The upper-arm sheets: the same numbers as c4, the raise-140 tile marked past the new cap.

### Known, not fixed this round
- The finger-curl test poses crumple (fist, index); the real grip on the aspergillum holds.
- The right thumb-web flap (close-up).
- The wing lobes (`wing_fore_r` spread) and the `wing_prim3` web.
- Small neck holes at nod / turn.
- Trailing leg (the gait test pose walk contact right, from behind): the left calf shows through a split in the robe's
  back at the back 45 / back views (as on c4: 41 cm2). It does not show in his walk or run clips (c5gressil5's bake,
  every 6th frame: 0 cm2); a weight change there (tried: the back's chains' share down to 0.12) stretched the back's
  middle x4-6 between the legs, so the back is c4's.
- `death` lying on the ground: the legs are bare from the robe (as on c4: same numbers).

### c5 proof
`c5/proof/j0c5_proof.txt` (r2/jobs/j0c5.sh, in the same Blender hold as the build): Waster and Madame Usury built with
rig_a.py as it is (untouched) are IDENTICAL to their old builds and to c3's a239a141 builds (4/4); Gressil with
`GRESSIL_ROBE5=off GRESSIL_CAP110=off` is IDENTICAL to the c4 glb (12610216 bytes). The c5 glb's weights differ from
c4's on 3347 of 47405 vertices, all at z 0.19-0.90 (the robe); its rest positions and joints are c4's.
c5 = branch `c5-rig-gressil` f16b5c02 (rig_c5_gressil.py only), built 2026-12-26 05:27Z in one Blender hold
(05:27-05:35Z: build, proof, gate sheets for the legs / robe springs / upper arms, hip, skirt and knee pages; peak
1.2 GB under memcap 8). Body glb `r2/b/c5/gressil_tripo.glb` 12610240 bytes, md5 3e28e3b08a588a06e4d4f6ab039c9512
(sha1 1f74d5301b9b; not tracked). Pushed to `c5-rig-gressil` 06:2xZ after the parse check of the whole worktree
(headless import, c5 APPDATA, Godot under memcap 5): rc 0, 0 parse / compile errors (06:18:39Z); Godot's .import
rewrites restored from HEAD.

## What changed since round 1
1. The shoulders (the round-1 fault): the sleeve is parted from the vest along the vest's armhole, the mesh ripped
   there instead of cut, with a closed inner sleeve and a closed shirt wall in his side. See "The shoulder surgery".
   Before/after pairs: `pairs/shoulder_pairs_l.jpg`, `pairs/shoulder_pairs_r.jpg` (round 1's b6 over this build, the
   same poses, cameras and crops).
2. The knee cap is 30 (was 60; round 1's calf came out through the robe's back at knee 40-60). Written in the glb.
3. The real Filth Aspergillum (props worker, `assets/models/guardian_weapons/fifth/gressil_aspergillum.glb`, 0.85 m
   with the drip) replaces the placeholder; the fist is re-solved on its grip (data/grips.json, embedded in the glb).
4. `gate/09_lowerarm_r` / `05_lowerarm_l`: the elbow-140 tiles now say `[past cap: elbow 140>130, never keyed]`.
6. (c4) The shoulder band's weights evened after the rip (`shoulder_band` in rig_c5_gressil.py, numbers only so
   far): c3's armhole front drew a 3 mm edge out to 3.3 cm at forward 110 (x13 left, x8 right); c4 peaks at x3.0
   left / x3.7 right over every shoulder pose, 0 strands. See "The shoulder surgery" and the Self-review table.
5. A new page `pages/both_arms.jpg`: both arms together (rest, both overhead at the raise cap 140, raise 110,
   forward 60/90, out 90/110, back 30, across 30) from the front, back, his left, his right and both game angles.

## The shoulder surgery
What Tripo made: the shirt's sleeve and the vest are ONE hull from about z 1.72 up (the sleeve's cap is sewn into
the vest's armhole), and below that the arm's inner wall and his side meet in a groove. Round 1 opened that crease
with `armpit_cut`: a raised arm tore the sleeve's root open round the shoulder, the hollow sleeve's black inside
and Tripo's never-painted chest side showing (front and side at forward 60-110, raise 110-140).

What round 2 does (rig_a's `fused_arm`, the shoulder build proven on the Waster and Madame Usury, adapted to him
with new options that are off for every other body):
- The band (x 0.13-0.40, y -0.16..0.15, z 1.56-1.90) is parted wholly arm / wholly trunk, faded back to the heat
  weights over its top 5 cm so the shoulder's top over the strap still blends:
  - above z 1.70 along the vest's armhole, an oval seen from the side whose front and back trim were read off the
    texture (`armhole`): inside it is the sleeve's (the arm's), outside the vest's (the trunk's);
  - in the groove under the armhole (z 1.695-1.745) by the way each wall faces (`crease_normal`): the wall facing
    his middle is the arm's inner wall, the wall facing out is his side;
  - his wing roots are left out of all of it (`skip`).
- The mesh is RIPPED along that line instead of opened (`rip`): the crease's faces are kept, each going to the side
  holding most of its corners (in the groove by its facing; on the rim by its paint: the vest's dark trim stays with
  the vest), and every vertex used by both sides is split in two, each copy weighted wholly to its own side. At rest
  nothing moves: the faces lie where Tripo put them.
  (Build c1 used bmesh split_edges for the rip: it left 14 of the 83 seam vertices joined where a face still to be
  deleted broke the fan round the vertex, and the arm drew them out as dark strands into the armhole, x100-200.
  Since c2 the faces to be deleted go first and every trunk face at a seam vertex is re-made on ONE new copy of
  that vertex, its uvs copied: 83 seam vertices split, 148 trunk faces re-made, 0 strands at every pose.)
  `rip_arm_near` (c3): the rip's arm-side vertices take the nearest wholly-arm band vertex's weights (in c2 they
  kept heat weights with no deltoid while the band round them has deltoid 0.4: a 3 mm edge at the armhole front
  drew out to 3 cm at forward 110, x13).
- A closed inner tube in each sleeve's root and a closed shirt wall in each side under the armhole (his side's own
  surface under the arm, `wall_under`), both inside the hull at rest, textured with one lit texel of the shirt and
  weighted from the nearest vertices wholly on the arm (tube) or the trunk (wall); tube faces under the sleeve are
  pruned (only the opened root keeps them).
- Weights: the armpit helper's share on the parted arm goes to the upper arm (as the Waster's); the pec and chest
  stay the trunk's.
- (c4) `shoulder_band`, Gressil's own last step (rig_c5_gressil.py, after fused_arm; `GRESSIL_SHBAND=off` builds
  c3's weights): fused_arm left the band's arm side in flat copies of weights that met 3 mm apart (upper arm 0.64 /
  twist 0.36 against deltoid 0.40 / upper arm 0.30 / twist 0.29) and a top fade that climbed from 0.3 to 0.85 of the
  arm in 1.5 cm. On both sides with the same numbers:
  - which arm bone: the arm chain's shares evened over the mesh's edges within 18 cm of the upper arm's head (faded
    out from 9 cm so the rim keeps its own), on every vertex more than 5% the arm's; each edge counts 1/length
    (Tripo's triangles are uneven: a plain average leaves the same step on a 3 mm edge as on a 2 cm one);
  - the deltoid helper stays on the cap: its share is eased to the upper arm from 6 cm above to 5 cm below the
    joint line along the arm (under the joint it pulled the ring in: x0.81 left at raise 140 in c3);
  - the inner tubes at the sleeve roots take the evened shares of the sleeve round them (8 nearest, by distance),
    so they keep to the sleeve (their gap changes at most 0.2 cm; c3 0.8 cm with the left tube 1 mm out at raise
    140; evened without this, 2.1 cm);
  - how much arm, where it blends above z 1.80 within 16 cm: evened the same way; the wholly-arm and wholly-trunk
    vertices (the rip's two sides, the pec) are held;
  - the pit helper keeps none on the arm's side (fused_arm's pit_to_arm): a pit share there (0.3-0.5 over 4-8 cm)
    swelled the underarm x1.11-1.16 and took no stretch off. The pec carries no upper-arm weight (0.000 both sides).
  1564 vertices rewritten, at most 5 bones each, the wings' roots left out.

## Shared tool: rig_a.py `fused_arm` (new options are OFF unless a body sets them)
`rig_a.py` is shared by every Guardian. Round 2 adds options to `fused_arm` (`y`, `skip`, `armhole`,
`crease_normal`, `fallback`, `rip`, `rip_owner`, `wall_under`) and one new helper `_fused_rip`. Only
Gressil's FEAT sets them. How I proved the other bodies build exactly as before:

1. Code paths (diff 888e2769 -> this commit, `tools/character_fit/rig_a.py`, 5 hunks, 3 removed lines):
   - every new block is behind `if spec.get(<option>)`; with the key absent nothing in it runs;
   - `skip` absent: the skip weight is all zeros, so `band &= skipw < 0.5`, `big & (skipw < 0.5)` and the
     tube/wall `pbig` test give the same booleans as before;
   - the arm-side weight normalisation `Wa = Wa / sum` moved below `Wt = ...` (Wt does not read Wa) and
     below the `fallback` block (skipped): the same arithmetic in the same order;
   - the crease faces go to `dead` exactly as before unless `rip` is set (`_fused_rip` is called only when
     `rip` collected faces);
   - `wall_under` is read only inside its own `if`.
2. Byte test (`r2/jobs/j0.sh`): the Waster (C4W) and Madame Usury (C4U) built with rig_a.py of 888e2769 (before the
   shoulder surgery) and with the new one give byte-identical glbs (waster 11651980 bytes, madame_usury 11123796 bytes)
   and identical fused_arm log lines (12 and 19). Run on rig_a of 004ad267 (`r2/b/proof_c1`); FINAL RUN on the
   committed rig_a: PASSED on a239a141's rig_a.py (sha1 92d366a4, the committed file): waster and madame_usury
   byte-identical again, identical fused_arm lines (`r2/b/proof`, 2026-12-26 01:02-01:09Z). Every change after 004ad267 is inside `_fused_rip`, which runs only when a body
   sets fused_arm `rip` (only Gressil does).
3. c4 changes only `rig_c5_gressil.py` (Gressil's own module; rig_a.py is a239a141's). Byte proof re-run on c4 (`r2/jobs/j0c4.sh`, `r2/b/proof_c4`, 03:11-03:17Z): Waster and Madame Usury byte-identical old/new, identical fused_arm lines (12 and 19), and byte-identical to c3's a239a141 builds; rig_a.py sha1 92d366a4, rig_c5_gressil.py sha1 e979ae5a (the committed file).

## The rig (unchanged from round 1 except the shoulders, the knee cap and the prop)
- KayKit Rig_Medium skeleton fitted to his own joints (measured from cross-sections of the mesh): shoulder
  (0.235, 0, 1.84), elbow (0.325, 0.012, 1.475), wrist (0.452, -0.035, 1.19), hip (0.12, 0, 1.10), knee
  (0.138, -0.01, 0.66), ankle (0.148, 0.018, 0.11) (rig units, he is 2.35 tall, faces -Y). Clavicles run from the
  collar to the shoulder cap; the upper arm's head sits in the deltoid.
- Helpers driven by the game's helpers_drive: deltoid, pit, elbow_h, upper-arm and forearm twist, knee_h, thigh twist.
- Hands: his own five long clawed fingers rigged as `bony` fingers (three bones each and the thumb).
- Wings: his own chain on each side (`wing`, `wing_fore`, `wing_hand`, `wing_sec`, `wing_prim3/2/1`), parented to
  the chest; details in `round1/README.md`.
- Robe: rides the hips and thighs (robe "legs" mode), its low half also lags on the four `spring_robe_*` chains;
  his legs are their own pieces inside it (`legs_own` below 0.55 m), the hem drips ride the robe above them.
- Aspergillum: in `handslot.r`, solved against the closed fist by fit_grip (grip angles in data/grips.json,
  embedded in the glb); data/mob_models.json's "gressil" entry holds it (metallic 0.5, roughness 0.35, the props
  worker's hint).

## Bones and caps
Every bone a clip keys has its own sheet in `gate/` (the finger bones of a hand share `07/11_fingers_*`;
`90/91_wrist_*` the wrist); helpers show on their parent's sheet; caps are written in the glb's joint_caps.
Since round 1: the knee cap is 30 (was 60); the shoulder band's vertices moved from pit/deltoid to the upper arm.

| bone | parent | vertices (weight > 0.05) |
|---|---|---|
| root | Rig_Medium | - (helper / socket) |
| hips | root | 1770 |
| spine | hips | 1717 |
| chest | spine | 5553 |
| head | chest | 5203 |
| shoulder.l | chest | - (helper / socket) |
| deltoid.l | shoulder.l | 490 |
| pit.l | shoulder.l | - (helper / socket) |
| upperarm.l | shoulder.l | 1242 |
| elbow_h.l | upperarm.l | 298 |
| lowerarm.l | upperarm.l | 406 |
| forearm_tw.l | lowerarm.l | 228 |
| wrist.l | lowerarm.l | 146 |
| hand.l | wrist.l | 945 |
| handslot.l | hand.l | - (helper / socket) |
| index_1.l | hand.l | 71 |
| index_2.l | index_1.l | 75 |
| index_3.l | index_2.l | 69 |
| middle_1.l | hand.l | 58 |
| middle_2.l | middle_1.l | 63 |
| middle_3.l | middle_2.l | 82 |
| pinky_1.l | hand.l | 59 |
| pinky_2.l | pinky_1.l | 66 |
| pinky_3.l | pinky_2.l | 82 |
| ring_1.l | hand.l | 36 |
| ring_2.l | ring_1.l | 61 |
| ring_3.l | ring_2.l | 71 |
| thumb_1.l | hand.l | 24 |
| thumb_2.l | thumb_1.l | 68 |
| thumb_3.l | thumb_2.l | 66 |
| upperarm_tw.l | upperarm.l | 720 |
| shoulder.r | chest | - (helper / socket) |
| deltoid.r | shoulder.r | 500 |
| pit.r | shoulder.r | - (helper / socket) |
| upperarm.r | shoulder.r | 1243 |
| elbow_h.r | upperarm.r | 297 |
| lowerarm.r | upperarm.r | 405 |
| forearm_tw.r | lowerarm.r | 227 |
| wrist.r | lowerarm.r | 154 |
| hand.r | wrist.r | 978 |
| handslot.r | hand.r | - (helper / socket) |
| index_1.r | hand.r | 61 |
| index_2.r | index_1.r | 69 |
| index_3.r | index_2.r | 66 |
| middle_1.r | hand.r | 66 |
| middle_2.r | middle_1.r | 62 |
| middle_3.r | middle_2.r | 82 |
| pinky_1.r | hand.r | 60 |
| pinky_2.r | pinky_1.r | 66 |
| pinky_3.r | pinky_2.r | 77 |
| ring_1.r | hand.r | 32 |
| ring_2.r | ring_1.r | 61 |
| ring_3.r | ring_2.r | 76 |
| thumb_1.r | hand.r | 26 |
| thumb_2.r | thumb_1.r | 73 |
| thumb_3.r | thumb_2.r | 75 |
| upperarm_tw.r | upperarm.r | 707 |
| wing.l | chest | 4318 |
| wing_fore.l | wing.l | 3056 |
| wing_hand.l | wing_fore.l | 4115 |
| wing_prim1.l | wing_hand.l | 545 |
| wing_prim2.l | wing_hand.l | 1453 |
| wing_prim3.l | wing_hand.l | 3424 |
| wing_sec.l | wing_fore.l | 3621 |
| wing.r | chest | 4165 |
| wing_fore.r | wing.r | 2978 |
| wing_hand.r | wing_fore.r | 4138 |
| wing_prim1.r | wing_hand.r | 546 |
| wing_prim2.r | wing_hand.r | 1535 |
| wing_prim3.r | wing_hand.r | 3613 |
| wing_sec.r | wing_fore.r | 3530 |
| spring_robe_bl_1 | hips | - (helper / socket) |
| spring_robe_bl_2 | spring_robe_bl_1 | 67 |
| spring_robe_bl_3 | spring_robe_bl_2 | 483 |
| spring_robe_br_1 | hips | - (helper / socket) |
| spring_robe_br_2 | spring_robe_br_1 | 69 |
| spring_robe_br_3 | spring_robe_br_2 | 423 |
| spring_robe_fl_1 | hips | - (helper / socket) |
| spring_robe_fl_2 | spring_robe_fl_1 | 504 |
| spring_robe_fl_3 | spring_robe_fl_2 | 1256 |
| spring_robe_fr_1 | hips | - (helper / socket) |
| spring_robe_fr_2 | spring_robe_fr_1 | 742 |
| spring_robe_fr_3 | spring_robe_fr_2 | 1508 |
| upperleg.l | hips | 3877 |
| knee_h.l | upperleg.l | 376 |
| lowerleg.l | upperleg.l | 3115 |
| foot.l | lowerleg.l | 417 |
| toes.l | foot.l | 1239 |
| thigh_tw.l | upperleg.l | 16 |
| upperleg.r | hips | 4037 |
| knee_h.r | upperleg.r | 369 |
| lowerleg.r | upperleg.r | 3212 |
| foot.r | lowerleg.r | 401 |
| toes.r | foot.r | 1202 |
| thigh_tw.r | upperleg.r | 16 |

| cap | degrees |
|---|---|
| arm_across | 0.0 |
| arm_in | 30.0 |
| elbow | 130.0 |
| feather_curl | 8.0 |
| feather_spread | 10.0 |
| forearm_roll | 80.0 |
| head_turn | 30.0 |
| hip_back | 20.0 |
| hip_forward | 30.0 |
| hip_out | 25.0 |
| knee | 30.0 |
| shoulder_back | 30.0 |
| shoulder_raise | 110.0 (c5; c4 140.0) |
| wing_fold | 20.0 |
| wing_fore_twist | 15.0 |
| wing_hand_curl | 20.0 |
| wing_hand_fold | 12.0 |
| wing_hand_spread | 15.0 |
| wing_spread | 30.0 |
| wrist | 35.0 |
| robe_swing | 30.0 (c5; read by no game code yet, see Round c5) |

## Clip rules (what the caps alone do not stop)
- Legs: he glides and walks inside a floor-length closed robe. The knee cap is now 30, the gait's (hip forward 25 /
  back 15, knee 30, `gate/97_zz_gait.jpg`); hip forward 30 / back 20 / out 25. Past the caps (labelled on the
  tiles) the leg comes through the robe.
- The aspergillum (right hand, `pages/props_head_clearance.jpg`): the generic rules of the props page (round 1): elbow under 100 with the upper arm 20 forward or less; past
  elbow 100 roll the prop forearm -90 (-120 past 125); both arms up and in at once is never keyed; raised and bent: roll
  -90. Within them the real aspergillum keeps 18.0 cm or more from his head (build c1: elbow aimed 157, roll -120:
  18.0 cm; elbow 150 roll -90: 27.8 cm; up 140: 43.6 cm). Re-measured on c4 in the render window.
- Wings: the folded pose is `wing_fold` 20 / `wing_hand_fold` 12 with the wing swept back 20; the full spread is
  `wing_spread` 30 / `wing_hand_spread` 15; Tar Wings is the wind-up and the fling (`pages/wings_combined.jpg`).

## Godot takes
- None in this pack: gate A is Blender sheets only (gate_a.py, Blender Workbench). Any later Godot shot is rendered
  with `--rendering-method forward_plus --rendering-driver d3d12`.

## Self-review (guardian_lessons section 13) and what it fixed
### Gate A on c4: what was seen
Looked at in full size by me: both upper-arm sheets (front, back, side, game, every raise), the both-arms page, the
knee 30 pages, the right hand's grip page, and the c3-over-c4 shoulder pairs (`pairs/`, every pose BEFORE c3 over
AFTER c4). The other 41 gate sheets, the pages and the mesh-audit pictures were swept tile by tile at native size by
three helper agents (about 1,330 tiles); I re-opened every critical find myself.
- Shoulders (the c4 change): c4 reads cleaner than c3. c3's angular corner where the sleeve meets the vest at raise
  140 (side and game camera, both sides) is a rounded join in c4; fwd 60-110, out 90/110, back 30 and across 30 match
  c3 or are fuller. Nothing tears; the armhole stays closed round the shoulder; both arms overhead together is clean.
  To judge at the game camera: the flat cream shirt wall seen in the armhole whenever an arm is raised (side views;
  the same in c3) and small light shards on the armhole's front rim at raise 140 (3x close-up; also c3).
- Legs (round 2, not c4): within the caps the LEFT shin comes through the robe front at hip forward 30
  (`gate/34_upperleg_l`, `pages/skirt_l_leg`, `pages/hip_l_3x`, game camera): the shin's cut top (legs_own, the hidden
  surface cut at 0.68 m) and the robe's glossy inner face show. In the walk's contact-left frame (`gate/97_zz_gait`,
  hip forward 25) the shin steps out under the robe front, which mostly reads as a leg out of the slit. The right leg
  leaves through the slit (milder). Knee 30 alone: the robe bends over the knee; its layer shards are there at rest.
- Robe springs: swing forward 30 lifts the front panels like boards over the bare shin (fl_2, fr_2); swing back 30
  shows a front panel's inner face with its drip over the foot (fl_2, fr_2, fr_3), at the game camera.
- Hands: the finger-curl tests from the open hand (fist and index curl, both hands; the empty fist on the left x12.8)
  crumple into faceted blocks. The held grip itself holds the aspergillum (`gate/10_hand_r`, `pages/hands_r_3x`).
  A paper-thin flap at the right thumb web, there at rest, turns into a hard panel at elbow 90 (`gate/91_wrist_r`,
  close-up).
- Wings: the known lobes under the coverts at wing_fore spread 30 (both sides now) and wing_sec spread 10, the prim3
  web at close 10 (both sides), feather kinks and one-through-another patches at close/curl (close-framed sheets).
- Minor: small dark holes on the neck at nod/turn/tilt, pale shards on the lower back at bend forward 25, elbow seams
  at 60-90, the collar twisting at turn 45.
None of the non-shoulder faults come from c4: shoulder_band moves only the arm chain's weights within 26 cm of the
shoulders, and c3 has the same mesh and the same weights everywhere else.

Done without frames: (b) the strands (c1) found by
the numeric gate and fixed (c2); the x13 armhole-front sliver (c2) fixed (c3, rip_arm_near).

Numeric shoulder gate (`r2/py3/numgate.py`: numpy skinning at each shoulder pose, both arms; max edge stretch in
the shoulder zone, edges over x2.2, and 'strands' = stretched triangles with wholly-arm and wholly-trunk corners).
b6's low numbers are its fault: the crease was cut open (a gap, nothing stretched).

| pose | b6 (round 1) | c1 | c2 |
|---|---|---|---|
| l fwd 60 | x3.4, 26 > 2.2, 0 strands | x107.0, 45 > 2.2, 14 strands | x7.7, 18 > 2.2, 0 strands |
| l fwd 90 | x4.2, 72 > 2.2, 0 strands | x146.9, 83 > 2.2, 14 strands | x11.3, 56 > 2.2, 0 strands |
| l fwd 110 | x4.9, 143 > 2.2, 0 strands | x173.8, 125 > 2.2, 14 strands | x13.4, 100 > 2.2, 0 strands |
| l out 90 | x3.4, 44 > 2.2, 0 strands | x123.1, 47 > 2.2, 14 strands | x7.6, 20 > 2.2, 0 strands |
| l out 110 | x4.3, 99 > 2.2, 0 strands | x157.8, 75 > 2.2, 14 strands | x9.1, 50 > 2.2, 0 strands |
| l up 140 | x5.4, 199 > 2.2, 0 strands | x201.7, 150 > 2.2, 14 strands | x15.6, 125 > 2.2, 0 strands |
| l back 30 | x2.2, 0 > 2.2, 0 strands | x54.1, 28 > 2.2, 14 strands | x4.0, 1 > 2.2, 0 strands |
| l across 30 | x4.0, 110 > 2.2, 0 strands | x153.6, 131 > 2.2, 14 strands | x13.8, 106 > 2.2, 0 strands |
| r fwd 60 | x3.4, 26 > 2.2, 0 strands | x96.8, 47 > 2.2, 16 strands | x4.6, 16 > 2.2, 0 strands |
| r fwd 90 | x4.2, 84 > 2.2, 0 strands | x132.2, 90 > 2.2, 16 strands | x6.8, 59 > 2.2, 0 strands |
| r fwd 110 | x4.9, 149 > 2.2, 0 strands | x156.4, 135 > 2.2, 16 strands | x8.0, 104 > 2.2, 0 strands |
| r out 90 | x3.4, 48 > 2.2, 0 strands | x107.1, 51 > 2.2, 16 strands | x4.8, 20 > 2.2, 0 strands |
| r out 110 | x4.3, 105 > 2.2, 0 strands | x137.4, 77 > 2.2, 16 strands | x5.7, 46 > 2.2, 0 strands |
| r up 140 | x5.4, 211 > 2.2, 0 strands | x182.6, 175 > 2.2, 16 strands | x9.4, 144 > 2.2, 0 strands |
| r back 30 | x2.2, 4 > 2.2, 0 strands | x46.9, 32 > 2.2, 16 strands | x2.7, 1 > 2.2, 0 strands |
| r across 30 | x4.0, 108 > 2.2, 0 strands | x132.0, 124 > 2.2, 16 strands | x8.2, 93 > 2.2, 0 strands |
| l up 140 + r up 140 | x5.4, 410 > 2.2, 0 strands | x201.7, 325 > 2.2, 30 strands | x15.6, 269 > 2.2, 0 strands |
| l fwd 90 + r fwd 90 | x4.2, 156 > 2.2, 0 strands | x146.9, 173 > 2.2, 30 strands | x11.3, 115 > 2.2, 0 strands |
| l out 90 + r out 90 | x3.4, 92 > 2.2, 0 strands | x123.1, 98 > 2.2, 30 strands | x7.6, 40 > 2.2, 0 strands |

c3: identical to c2 at every pose (0 strands; l x4.0-15.6, r x2.7-9.4). `rip_arm_near` changed the rip's
152 arm-side vertices but not the worst pair: (0.216, -0.058, 1.757) and its neighbour 3 mm away are band
vertices outside the rip, one weighted upper arm 0.64 / twist 0.36, the other deltoid 0.40 / upper arm 0.30 /
twist 0.29 (two populations of the band's arm weights meet there). A 3 mm edge draws out to 3.3 cm at forward
110 (left; right x8). To judge on the c3 sheets at the game camera; the fix if it shows: smooth the arm-side band
weights across that boundary.

c4 (`shoulder_band`, done): the same numeric gate on c3 and c4 side by side, plus (`r2/py4/gate4.py`) the ring of the
sleeve under the joint (posed/rest mean radius on the outer hull, 15% of the way to the elbow) and the deltoid cap
(posed/rest distance of the cap's vertices to the joint). Further down the arm (25-70%) every pose stays within 4%.

| pose | c3 | c4 | ring under the joint / cap, c3 | c4 |
|---|---|---|---|---|
| l fwd 60 | x7.7, 18 > 2.2, 0 strands | x2.1, 0 > 2.2, 0 strands | x0.94 / x0.98 | x0.98 / x0.98 |
| l fwd 90 | x11.3, 56 > 2.2, 0 strands | x2.6, 4 > 2.2, 0 strands | x0.89 / x0.95 | x0.95 / x0.95 |
| l fwd 110 | x13.4, 100 > 2.2, 0 strands | x2.9, 13 > 2.2, 0 strands | x0.85 / x0.93 | x0.94 / x0.92 |
| l out 90 | x7.6, 20 > 2.2, 0 strands | x2.2, 0 > 2.2, 0 strands | x0.93 / x0.96 | x0.96 / x0.96 |
| l out 110 | x9.1, 50 > 2.2, 0 strands | x2.3, 4 > 2.2, 0 strands | x0.92 / x0.95 | x0.95 / x0.95 |
| l up 140 | x15.6, 125 > 2.2, 0 strands | x3.0, 24 > 2.2, 0 strands | x0.81 / x0.90 | x0.91 / x0.89 |
| l back 30 | x4.0, 1 > 2.2, 0 strands | x1.4, 0 > 2.2, 0 strands | x1.01 / x1.00 | x1.00 / x1.00 |
| l across 30 | x13.8, 106 > 2.2, 0 strands | x2.8, 8 > 2.2, 0 strands | x0.94 / x0.93 | x0.98 / x0.93 |
| r fwd 60 | x4.6, 16 > 2.2, 0 strands | x2.1, 0 > 2.2, 0 strands | x0.97 / x0.98 | x0.98 / x0.98 |
| r fwd 90 | x6.8, 59 > 2.2, 0 strands | x2.6, 4 > 2.2, 0 strands | x0.94 / x0.95 | x0.96 / x0.95 |
| r fwd 110 | x8.0, 104 > 2.2, 0 strands | x3.3, 18 > 2.2, 0 strands | x0.91 / x0.93 | x0.94 / x0.93 |
| r out 90 | x4.8, 20 > 2.2, 0 strands | x1.9, 0 > 2.2, 0 strands | x0.91 / x0.97 | x0.96 / x0.97 |
| r out 110 | x5.7, 46 > 2.2, 0 strands | x2.0, 0 > 2.2, 0 strands | x0.90 / x0.96 | x0.95 / x0.96 |
| r up 140 | x9.4, 144 > 2.2, 0 strands | x3.7, 28 > 2.2, 0 strands | x0.86 / x0.90 | x0.92 / x0.89 |
| r back 30 | x2.7, 1 > 2.2, 0 strands | x1.9, 0 > 2.2, 0 strands | x1.00 / x1.00 | x1.00 / x1.00 |
| r across 30 | x8.2, 93 > 2.2, 0 strands | x2.5, 10 > 2.2, 0 strands | x1.01 / x0.93 | x0.98 / x0.93 |
| l up 140 + r up 140 | x15.6, 269 > 2.2, 0 strands | x3.7, 52 > 2.2, 0 strands | - | - |
| l fwd 90 + r fwd 90 | x11.3, 115 > 2.2, 0 strands | x2.6, 8 > 2.2, 0 strands | - | - |
| l out 90 + r out 90 | x7.6, 40 > 2.2, 0 strands | x2.2, 0 > 2.2, 0 strands | - | - |

Sharp jumps (edges in the zone over x2.2 and over twice the median of the edges at their corners): c3 142 left / 141
right, c4 6 / 0, all x2.21-2.31 on 2-8 mm edges (the collar at (0.157, -0.03, 1.95) at 0-6% arm, the rip's back top,
one on the cap's rim). c4's highest stretch is on the trunk side of the rip's top front, (+-0.232, -0.067, 1.863),
and on the left collar. The cap sinks to x0.89 at raise 140 in both builds (c3 x0.896/0.898, c4 x0.891/0.894).

## Independent review
PENDING: one independent reviewer on the c4 sheets (`r2/pack/review_brief_r2.md`); main and the coordinator look next.

## Open faults and accepted minor
(c5: the left shin through the robe and the board panels below are fixed in build c5, see "Round c5" at the top;
the rest stands.)
On c4 (see "Gate A on c4: what was seen"): the left shin through the robe at hip forward 30 and the robe springs'
board panels are the ones to rule on first (game camera, within caps); the finger-curl tests, the thumb-web flap and
the wing lobes/web next. Carried from round 1 until re-judged: the folded wing root (0.45 m close-up only), the
thumb claw standing out from the haft (close-up), slight knuckle facets, robe front lag at hip forward 30 in the
gate (springs at rest), Tripo's texture specks, `wing_fore_r` spread lobe (front, eye level), `wing_prim3_l` web.
To judge at the game camera: c2/c3's small sawtooth on his side under a raised arm (the vest rim's dark faces), the
notch in the armpit groove at rest, the flat cream of the closed shirt wall.
Islands (`py/isl_check.py`) on c4: 18, the same pieces as c3, no unweighted vertex; the sleeve-root tubes now carry the sleeve's evened weights.
c3: 18 (round 1: 12). New: the two shirt walls (300 vertices each, the trunk's) and the
two inner tubes, each in two pieces after pruning (102 at the root, the arm's; 115 inside the sleeve, the arm's,
hidden), all inside the hull at rest.

## Mesh audit (`audit/audit.json`, handoff/tools/mesh_audit) and island check
`audit/` on c4 (rendered 03:25Z): the standin clip's armpit shows the flat shirt wall (close-up only); elbows and
forearms clean; full-body frames clean. Round 1's are in `round1/audit/`.

## Build
- Rig branch `c5-rig-gressil`: a239a141 (WIP: the rip re-make, rip_arm_near, the real aspergillum); c3 = that
  commit (built 2026-12-26 01:01Z, Blender at BelowNormal, peak 1.2 GB). c4 = 0091618b ("WIP: c4 weights, gate A sheets pending", rig_c5_gressil.py only; built 2026-12-26 03:09Z, gate A rendered 03:17-03:27Z in the same Blender hold, peak 3.1 GB; body glb b/c4/gressil_tripo.glb, 12610216 bytes, sha1 0cd1bd78d6fb, not tracked).
  Builds kept on the worker's disk: c1 (strands), c2 (0 strands), c3 (the fallback), c4.
- Blender runs at rank 3 under memcap 8 GB (c1 peak 3.4 GB); Python under memcap 4 GB; the parse check of the
  whole worktree (headless import, c5 APPDATA, Godot memcap 5 GB, peak 2.8 GB) was clean before the push.

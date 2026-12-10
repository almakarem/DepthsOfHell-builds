# Cerberus: his own rig, gate A (b12, rework of the b2 review)

The body is the M11 Tripo hound, about 13k vertices, on **Rig_Large** with 70 bones. The rigged glb is installed at `assets/characters/guardians/cerberus/cerberus_tripo.glb`; the mob_models tripo entry is unchanged (scale 0.55, offset -0.749).
Rig and gate: tripo-rigs-cerberus **69a816d** (build b12, installed).

The rig is built by `tools/character_fit/rig_cerberus.py` from the raw Tripo file. The sheets come from `gate_cerberus.py` and the spring proof from `swing_cerberus.py`. The only game-code change is additive: a new `collarchain` spring kind in `scripts/world/hero_springs.gd`.

## Rig

**The 34 old bones stay.** Every bone of cerberus.glb keeps its name, parent and rest turn; only its pivot moves. That way:
- his own clips (`own/*`, which key all 34) still retarget;
- QuadGait finds `fleg.*` and `head.*`;
- `Cerberus.sever` still shrinks `head.<s>`, together with the neck, skull, jaw, collar and chain under it.

The biped bones of the old rig are kept but don't deform.

**New bones and what they carry:**
- **Spine:** hips, back and front, with the tail plus `spring_tail_1..3`.
- **Forelegs (digitigrade):** `scapula.<s>` (on front), then `fleg.<s>` (shoulder), `fleg_fore` (elbow), `fleg_paw` (wrist/pastern) and `fleg_toes`.
- **Hind legs:** upperleg (hip), lowerleg (stifle), foot (hock) and toes.
- **Necks:** each of the three is `head.<s>` (the neck root, with the collar rigidly on it), then `neck.<s>`, `skull.<s>` and `jaw.<s>`.
- **Mane:** `spring_hair_manef_1..2` on head.m and `spring_hair_maneb_1..2` on the withers, on soft weights (at most 85 % share).
- **Chains:** one hanging spring bone per link, `spring_collarchain_<s>_<n>`: 6 links on m, 5 on l and 4 on r. Each link is rigid on its own bone, so the chain bends link by link.
  - They use the new HeroSprings kind `collarchain`: stiffness 0.8, drag 0.55, gravity 0.9, carry 0.8.
  - The carry means the chains sway with the necks instead of trailing back into the chest at a run.


**Weights:**
- bone heat on a voxel proxy, carried over to the real mesh;
- legs fade out toward the midline (the fade is wider for the forelegs);
- each neck family keeps to its own neck;
- the jaw follows the lip line;
- collars, studs and links are rigid;
- weights are averaged across welded seams and smoothed.

See `weights/wmap_sheet.jpg` for the weight map.

**Mouths (b12, rebuilt in this round):**
- Each mouth is slit on its lip line, and behind the slit sits a closed pocket: red-black gums at the lips, darkening to near black toward the throat (`cerberus_mouth`, `cerberus_mouth_mid`, `cerberus_mouth_deep`), a red tongue on the floor, and two upper and two lower ivory fangs. All matte and double-sided.
- **The lip line is raised 3.5 cm (rig) above the measured one** (`CB_LIPUP`). The measured line was the bottom edge of the upper flews, so the jaw was only a 5 cm strip and an open mouth read as a bib under a shut muzzle. Now the lower jaw takes the lower flews.
- The slit's zig-zag rim is pulled 70 % onto the straight lip line (`CB_RIMSNAP`), so the open lips have no sawtooth.
- The slit also runs along UV seams and rips vertices shared by both lips. Before, a single shared vertex on jaw r's front pulled the upper lip into a x6 spike. Every vertex in the lip band is wholly on its own lip.
- The r mouth corner moved 4 cm back (`CB_RCORNER` 0.13), so its open corner no longer hangs as a curtain.
- The fangs are longer and set further forward (`CB_FANG`). At rest they stay hidden inside the lips.

## Caps (stored in the glb as `joint_caps`; every sheet sweeps them)

| bone | cap |
|---|---|
| hips / back | pitch ±15, yaw ±15, roll ±10 |
| front | pitch ±15, yaw ±20, roll ±10 |
| tail | pitch −8..+45 (down only a little), yaw ±40 |
| spring_tail | swing ±40, fwd 10, back 40 |
| upperleg | flex −35..45, out −10..20 |
| lowerleg / foot / toes | −40..30 / −35..45 / −30..40 |
| scapula | ±15 |
| fleg (shoulder) | flex −40..50, out −10..20 |
| **fleg_fore (elbow)** | **−10..+90**: + swings the forearm forward and up, as a dog's elbow does |
| **fleg_paw (carpus)** | **−90..+10**: − folds the paw back, with the pads back and up |
| fleg_toes | ±30 |
| head.m / neck.m / skull.m | nod ±30 / ±25 / ±25; turn ±5 / ±15 / ±30; tilt ±5 / ±15 / ±15 |
| side necks (head / neck / skull) | nod up/down 10/20, 20/25, 25/25; turn out/in 20/0, 25/5, 30/25; tilt out/in 10/5, 15/10, 15/15 |
| jaw.* | open 0..35 |
| springs | ±40 per link, back 15 |

## IMPORTANT: every earlier sheet had a sweep bug

Before tripo-rigs-cerberus 08ea205, gate_cerberus.py bound each pose's lambda late, to the loop's last `lo` and `hi`. On every bone with more than one axis, the first columns swept the last axis's range instead of their own. That affects hips, back, front, tail, upperleg, fleg, head.m, neck.m and skull.m. For example, the earlier "tail down 8" really swung 40°, which was the old "tail under the belly" flag.

The earlier sheets and numbers (b7, b9, bdc088f) are not valid for those bones. **Every sheet here comes from the fixed gate on the final build, b12.** The head-clearance caps still stand, because they came from the separate clearance sweep, not from the sheets.

The gate also painted every mouth material one dark red, fangs and tongue included. Under the studio light that showed as a pale mauve slab. It now paints each mouth part in its own shipped base colour. The render itself is unchanged: studio light with specular.

## Gate A numbers (b12; `sheets/report.json` has every tile)

| check | result |
|---|---|
| Jaws open 35 | m x2.0, l x2.0, r x1.9, with **0 edges over x2.2**. Before (b9): x3.4 to x4.2 on 6–14 edges. Open 35 + turn 30: m x2.9 on 3 edges, l x2.5 on 2. |
| Howl / pounce / bite (combined) | x2.51 on 3 edges / x2.79 on 8 / x2.98 on 2. **The old howl x3.7 on 28 edges at the r jaw corner is gone.** What remains is at the l neck root (0.27, −1.75, 2.24) or the l armpit. |
| Neck roots | heads apart x3.44 on 3 edges; head.m nod up 30 x3.32 on 2; head.l nod down 20 x3.01 on 1. All at the l neck junction, with no tear, and not visible at zoom 8. |
| Run gather / stretch, crouch | x2.94 / x3.26 / x2.48 at the flank behind the stifle (0.32, −0.53, 1.36), on 6–7 edges. Fine at the game view. |
| upperleg fwd 45 / back 35 | l x2.99 / x3.01; r x2.66 / x2.72, on the same flank |
| fleg fwd 50 | l x3.10 on 2 edges; r x2.55 on 5, at the armpit |
| Forelegs fleg_fore / fleg_paw | ≤ x2.2 |
| Tail up 45 | x3.24 on 2 edges at the tail root |
| Mane back link 1 fwd 40 | x2.75 on 3 edges |
| Head clearance | Worst: a jaw or skull 0.8 game cm inside another neck (neck.m turn 15, heads together, and pounce at 0.7). That is under the 1 cm bar and not visible. |

**Worst overall: x3.44 on 3 edges** (heads apart, l neck junction).

## Jaw evidence

| file | what it shows |
|---|---|
| `jaw/jaw_closeups_b12_open35.jpg` | rows m, l, r. Columns: weights at rest (red jaw, green skull), rest, open 35 from the side, from the front and from high front. |
| `jaw/jaw_r_closeup_b12_open35.jpg` | close-up of the r head |
| `ingame/c12_howl_close.jpg` (+ `_crop`) | Godot under real game lighting: all three jaws open in the held howl (`Spellcast_Raise`, frac 0.5). Each reads as an open dog mouth with a dark inside, a red tongue and lip, and ivory fangs. |
| `ingame/c12_howl_z8.jpg` | the same at zoom 8 |
| `ingame/c12_maul_close.jpg` (+ `_crop`) | heads level, jaws part-open: dark mouths with red lips. No bib. |
| `ingame/c12_bite_*.jpg` | the bite at frac 0.4 |

## Tail (item 2 of the brief)

**The "pole with a pale claw tip" in the earlier in-game idle still was not the tail.** A crop of that still (`cb9_idle`) shows a raised dark sleeve with a pale hand: another character or prop behind him.

Bone dump at the still's frame in Godot (a temporary probe, not committed):
- the Idle clip turns `tail` about 20° sideways;
- `spring_tail_1..3` point straight down (+Y axis ≈ (−0.03, −1.0, −0.07)).

`ingame/c12_side.jpg`, `c12_side_idle_crop.jpg` and `c12_idle_z8.jpg` show the tail hanging and curving naturally. The springs and the clips need no change.

The forked Tripo tuft at the tip shows only when the tail is raised: tail up 45 on sheet 03, and the gate's pounce pose (tail 35°; the real Pounce clip uses 24°). **Accepted as minor.**

## Withers and nape seam (item 3)

The pale sawtooth band at yaw 135/180 appears only in the Workbench studio-specular renders (`42_zz_edge`).

In Godot from behind (`ingame/c12_back.jpg`, `c12_back135.jpg`, and `c12_back_crop.jpg` brightened ×2.6), there is no pale band and no sawtooth. There is only a faint midline line down the middle neck, which is the texture's mirror seam. **No change.**

## Springs (`swing/swing_proof.*`, `sheets/34`–`39`)

Every spring sheet column moves away from rest.

| spring | largest link-to-link bend | tip travel (game cm) |
|---|---|---|
| chain l | 3.8° | 14.5 |
| chain m | 6.6° | 14.1 |
| chain r | 6.9° | 13.6 |
| tail | 13° | 8 |
| mane front | 68° | 9 |
| mane back | 18° | 5 |

**Item 5 (mane and chain bends):** I tried a softer `collarchain` (stiffness 0.6 instead of 0.8). The bends got smaller (2.7–5.1°), so I reverted it. The front mane is a small crest with 1–4 cm of hide travel. Making it sway more would mean wider mane weights and a new spring kind, which is not cheap, so it stays a minor.

## Strut (`strut/`)

Yaw 0, ±45, ±70 and ±90 over every gate pose, with a 0.25 m limit: **0 fails.** Furthest off the body: tail 0.21 m, chain 0.20 m, head 0.12 m, collar 0.02 m.

## Metal (`metal/metal_check.txt`)

Unchanged: no texel is above 0.8 metallic. The collars read brown in game, so no `_tune_metal` key was added.

## Tests (b12 installed)

Run one at a time with `--retries 0`. All 11 groups passed, with 0 SCRIPT ERROR and 0 Parse Error: guardian_tripo, joint_lock, skinning, mob_models, guardian_death_props, own_clips_only, third_circle_mobs, third_circle_guardians, guardian_clips, third_circle_floors, spring_jumps.

## Game-code change

`scripts/main.gd` guardian_look gets a debug flag, `--spin=DEG`, which turns the shown Guardian about the floor's up. With `--spin=180` he is seen from behind. Nothing else in game code changed.

## Clip rules (for gate B)

`own_clip_ranges.txt` lists the largest turn per bone per clip. The clips were made for the old rig, and many keys are past these caps:
- Howl head.r 53°
- Breath jaw.l 52°
- Leap jaw.* 44°
- Maul fleg.l 83°
- Pounce lowerleg 50°

Gate B must bring every key inside the caps. In particular, the jaw must never open past 35°.

## Self-review (§13) and the independent reviewer

**My own pass, on the b12 sheets:**
- (a) **Head clearance:** worst 0.8 game cm.
- (b) **Holes:** none in the lower views. The mouth pocket is closed and double-sided in the glb.
- (c) **Springs:** every spring and chain column differs from rest. moved_cm: chains 4–38, tail 4–44, mane 1–7.
- (d) **Sawtooth:** the back band is studio specular only (Godot is clean).
- (e) No weapon.

**One independent reviewer** was given only the sheets and the checklist. Its flags, and what I found:

1. **"Open jaws read as a bib with the head level"** in sheets 25/29/33 and the high-front close-ups (must-fix).
   - Verified: the gate painted every mouth part, fangs included, one dark red that the studio light turned into a pale mauve slab. **Fixed in the gate:** each part now uses its own shipped colour (same light, same specular, same numbers).
   - In Godot the open jaws read as mouths: the howl close-up, and the maul with heads level. The reviewer agreed about the howl.
   - The level front tile still shows the tongue and floor brightly under studio light. Godot is the judge here.
2. **"Jaw r ragged edge; see-through behind the open lip; pale strip"** (must-fix).
   - Verified: the Workbench renders cull back faces globally, so the pocket's outward-facing walls vanish from the side.
   - The glb's mouth materials are double-sided (doubleSided: true), so Godot draws them. The pale strip is the upper fang row seen through that gap.
   - The jaw's stretch is ≤ x2.0 at open 35, and the corner spike is gone. **No mesh change.**
3. **jaw.m open 35 + turn 30** (x2.9, 3 edges). Minor; it only matters if a clip combines the two. It is listed under accepted minor.
4. **Forked tail tip, and the tail as a spike in the gate's pounce pose** (borderline).
   - It is Tripo's tuft. In game the tail hangs naturally, and the real Pounce raises it only 24°.
   - **Accepted as minor.** Gate B should keep the tail ≤ 25° up in pounce and leap.
5. **Back-mane spike at link 1 fwd 40** (x2.75). Only at that extreme test pose. Minor.
6. **Withers sawtooth.** Workbench only; clean in Godot. Agreed.
7. **Carpus shading step at fleg_paw back 90.** 3× crop only. Minor.
8. **head.m nod up 30: tall neck, flat chain.** Minor; it reads fine in the howl.
9. **Flank crease (upperleg fwd / back, run).** Not visible at zoom 8. Minor.
10. **Front mane barely moves.** Minor (see Springs).

**Checked clean by the reviewer:** forelegs dog-correct, chains bend link by link, no head through another, strut 0 fails.

## Accepted minor / worst spots
- l neck junction x3.0–3.4 (neck root nods, heads apart);
- run flank x3.3;
- armpit at fleg fwd 50 x3.1;
- tail root x3.2 at up 45, and the forked tuft;
- jaw.m open 35 + turn 30 x2.9;
- back mane x2.75 at link 1 fwd 40;
- the front mane's small sway.

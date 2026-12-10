# Cerberus: his own rig, gate A

The body is the M11 Tripo hound, about 13k vertices, on **Rig_Large** with 70 bones. The rigged glb is installed at `assets/characters/guardians/cerberus/cerberus_tripo.glb`; the mob_models tripo entry is unchanged (scale 0.55, offset -0.749).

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

**Mouths:** each is cut along the lip line, and a double-sided dark inner cavity (material `cerberus_mouth`) fills the gap when the jaw opens. Without it, the closed-mouth Tripo mesh stretched about x10.

**Weights:**
- bone heat on a voxel proxy, carried over to the real mesh;
- legs fade out toward the midline (the fade is wider for the forelegs);
- each neck family keeps to its own neck;
- the jaw follows the lip line;
- collars, studs and links are rigid;
- weights are averaged across welded seams and smoothed.

See `weights/wmap_sheet.jpg` for the weight map.

## Caps (stored in the glb as `joint_caps`; every sheet sweeps them)

**Spine and tail**

| bone | cap |
|---|---|
| hips / back | pitch ±15, yaw ±15, roll ±10 |
| front | pitch ±15, yaw ±20, roll ±10 |
| tail | pitch −30..+45, yaw ±40 |

**Hind leg**

| bone | cap |
|---|---|
| upperleg | flex −35..45, out −10..20 |
| lowerleg | −40..30 |
| foot | −35..45 |
| toes | −30..40 |

**Foreleg**

| bone | cap |
|---|---|
| scapula | ±15 |
| fleg | flex −40..50, out −10..20 |
| fleg_fore | −70..10 |
| fleg_paw | −10..80 |
| fleg_toes | ±30 |

**Middle neck**

| bone | cap |
|---|---|
| head.m | nod ±30, turn ±5, tilt ±5 |
| neck.m | nod ±25, turn ±15, tilt ±15 |
| skull.m | nod ±25, turn ±30, tilt ±15 |

**Side necks:** nod is given as up / down; turn and tilt as out / in.

| bone | nod | turn | tilt |
|---|---|---|---|
| head.l/r | 10 / 20 | 20 / **0** | 10 / 5 |
| neck.l/r | 20 / 25 | 25 / 5 | 15 / 10 |
| skull.l/r | 25 / 25 | 30 / 25 | 15 / 15 |

**Jaws and springs**

| bone | cap |
|---|---|
| jaw.* | open 0..35 |
| springs | ±40 per link, back 15 |

The neck caps come from a clearance sweep in 5° steps, which measured how deep each skull and jaw sits inside the other necks, heads and collars. The three necks are packed tight at their roots, so:
- the turn lives in the upper neck and the skull;
- the roots barely turn inward.

## Gate A numbers (b7; `sheets/report.json` has every tile)

| check | result |
|---|---|
| Spine, legs, scapulae | stretch ≤ x2.0 everywhere except the run flank (below). No belly tear and no legs through the belly. |
| Run gather / stretch, crouch | x2.9 / x3.3 / x2.5 at the flank behind the stifle (0.32, −0.53, 1.36). Six or seven edges; reads fine at the game view. |
| Tail up 45 | x3.0 on 2 edges at the tail root |
| Side neck roots | nod down 20: x3.0 (l) / x2.6 (r) at the neck base; turn out 20: x2.7 / x2.4. No tear. |
| Jaws open 35 | x3.4 (m), x4.2 (l, r) on 6–8 edges at the mouth corner. The cavity edges are excluded; the mouth reads as a dark opening. |
| Head clearance | no skull or jaw inside another neck, head or collar (0 cm) in any single-bone tile or combined pose. Pounce comes closest, with heads 2–4 game cm apart. |
| Mane back, link 1 fwd 40 | x2.8 on 3 edges |

## Springs (`swing/swing_proof.*`, `sheets/34`–`39`)

Every spring sheet column moves away from rest (the moved_cm label). The chains bend at each link in every column: fwd, side, curl and wave.

The swing proof steps the springs the way HeroSprings does, while the necks (within their caps) and the body move. Results:

| spring | largest link-to-link bend | tip travel (game cm) |
|---|---|---|
| chain l | 3.8° | 14.5 |
| chain m | 6.6° | 14.1 |
| chain r | 6.9° | 13.6 |
| tail | 13° | 8 |
| mane front | 68° | 9 |
| mane back | 18° | 5 |

## Edge-on (`sheets/41_zz_read`, `42_zz_edge`: zoom-8 game views at yaw 0, ±20, ±45, ±70, ±90, 135 and 180)

Ears, collar spikes, chain ends and mane tufts read as solid shapes at every yaw. Nothing reads as a blade or a pole.

The tail tip is Tripo's thin forked tuft. It is a small flag at zoom 8 and is accepted as minor.

## Strut (`strut/`)

Run at yaw 0, ±45, ±70 and ±90 over every gate pose, plus walk, run, bite, pounce, howl and crouch. The limit is 0.25 m off the body; **there are 0 fails.**

| part | furthest off the body |
|---|---|
| chain | 0.20 m |
| tail | 0.21 m |
| head | 0.11 m |
| collar | 0.02 m |
| mane | 0.00 m |

## Metal (`metal/metal_check.txt`)

Share of texels with metallic above 0.8 in the source ORM:

| part | share above 0.8 | mean metallic |
|---|---|---|
| collars and studs | 0.0 % | 0.02 |
| chains | 0.0 % | 0.03 |
| hide | 0.0 % | 0.02 |

The shipped material is matte, and the collars read brown, not black, in the zoom-8 still, so **no `_tune_metal` key was added**.

## In game (`ingame/`)

Taken with `guardian_look` on floor 12 at zoom 8, idle and attack. There are no SCRIPT ERRORs. He reads as a three-headed hound with collars and chains.

## Tests

Run one at a time, each with `--retries 0`. All passed with 0 SCRIPT ERROR or Parse Error in the logs:
- guardian_tripo
- joint_lock (includes "a severed head still shrinks away")
- skinning
- mob_models
- guardian_death_props
- own_clips_only
- third_circle_mobs (checks the QuadGait bones fleg.* and head.*)
- third_circle_guardians
- guardian_clips
- third_circle_floors
- spring_jumps

## Clip rules (for gate B)

The own clips still map and play, but many of them go past these caps. `own_clip_ranges.txt` lists the largest turn per bone per clip; the clips were made for the old rig. Gate B must bring each key inside the caps above. The worst offenders:

| clip | bone | turn |
|---|---|---|
| Howl | head.r | 53° |
| Death | head.r | 51° |
| Death | head.l | 45° |
| Breath | jaw.l | 52° |
| Leap | jaw.* | 44° |
| Maul | fleg.l | 83° |
| Leap | fleg.* | 55° |
| Pounce | lowerleg | 50° |
| Land | lowerleg | 48° |

Rules:
- Put head and neck motion mostly on `neck.*` and `skull.*`, not on the roots.
- The side roots never turn inward.
- If the two side heads turn in together, keep it to neck ≤ 5° and skull ≤ 20° each.
- Opening the jaw past 35° is not allowed.
- QuadGait's head snap is about 45° on `head.*`, but it only acts when a clip doesn't key the heads. His own clips key them.

## Self-review (lessons §13) and the independent reviewer

**My own pass:**
- **Found and fixed:**
  - heads together pushed 5 cm into the middle neck, so the inward turns of the side roots were capped at 0 and 5;
  - the tail spring bones had no weight, so they were added to the heat pass;
  - the swing proof drove the necks beyond their caps, so it now stays inside them;
  - the first cavity showed as pale shards and see-through strips, so it was rebuilt as double-sided twin-vertex quads.
- **Checked clean:**
  - (a) clearance: no skull, jaw or spike inside another (0 cm, by the sweep);
  - (c) every spring and chain sheet column differs from rest;
  - (e) heads read clearly at yaw 0 and ±20 at zoom 8.

**One independent reviewer subagent** was given only the checklist and the sheet paths. It flagged:
1. **"Jaws open into a flat, faceted pale grey slab" (blocker).** Real in the renders, but the cause was Workbench's studio specular on the dark cavity material, not the mesh. The sheets are now rendered matte, as the game material is, and the cavity reads dark red. **Fixed** (all sheets re-rendered).
2. **"Hard pale/dark seam down the back at yaw 135/180" (borderline).** Also specular, already present at rest. It is gone in the matte renders. **Fixed.**
3. **Tail tip is a forked flat fin.** This is Tripo geometry and small at zoom 8. **Accepted as minor.**
4. **The front mane moves only 1–4 cm.** It is a small crest on the middle neck and doesn't show at zoom 8. **Accepted as minor.**
5. **The right chain reads as a straight rod in the strut views; at fwd 40 a chain overlaps its neighbour.** The strut view paints each part as a flat silhouette, and the chain sheets show it bending. The overlap is close-up only, at the swing cap. **Accepted as minor.**
6. **On nod down the side head sinks into its collar.** The collar rides head.*, and there is no tear. **Accepted as minor.**
7. **Pounce heads only 2–4 cm apart.** They don't interpenetrate. **Accepted.**
8. **A crease on the upper foreleg at out 20, in the side view.** Close-up only. **Accepted as minor.**

## Accepted minor / worst spots
- the mouth corners when open at 35 (x4.2);
- the run flank (x3.3);
- the side neck roots at nod down 20 (x3.0);
- the forked tail tip;
- the front mane's small sway.

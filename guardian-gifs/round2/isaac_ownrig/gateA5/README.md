# Isaac, gate A round 5 (build p8; this top section supersedes everything below it)

Rig: `assets/characters/guardians/isaac/isaac_tripo.glb`, build p8 (n8 plus the elbow correctives). Every page in this folder is now from p8. I checked every tile named here at 3x (the close-up pages) or full size (the whole-body pages).

## What changed since n8

| change | where | what it does |
|---|---|---|
| The game drives pose correctives | new `scripts/world/pose_correctives.gd` (`PoseCorrectives`, a SkeletonModifier3D), attached last in `CharacterModel.setup` | No .gd read the glb's correctives before. The driver finds blend shapes named `corr_<joint>_<from>_<to>.<side>` and ramps each from 0 at `<from>` degrees to 1 at `<to>`, measuring the joint as `helpers_drive.measure` does (elbow; also shoulder_raise and shoulder_out, unused so far). A body without such shapes gets no driver (tested on Ajvar's body). |
| Elbow correctives on Isaac | `rig_a.make_correctives` takes a FEAT list; Isaac: `corr_elbow_70_112.l/.r` | Made last in the build, from the final mesh and weights. At the caps-page elbow 130 (measured bend 112) the sleeve round the elbow (15 cm, vertices mostly on the arm) is smoothed in the posed state (Taubin, 30 passes, girth kept) and carried back to rest space. New options: mask `arm`, mode `taubin:N`, the ramp ends at the measured angle, the shape's name carries the ramp, a near-singular inverse-skinning move is held to its posed length, the right side is made rolled 30 as the brim rule poses it. |
| Right elbow page rolls as the game does | `gate_a` elbow page | Past a page bend of 80 the staff hand's forearm rolls 30 (the brim rule), as in every clip. `NO_BRIM_ROLL=1` gives the old page. |
| Lining audit for a double-sided body | `gate_a` `FORCE_CULL=1`; scratch `sc/backaudit.py` | Isaac has no lining copy (every face is drawn from both sides), so the old marker audit finds nothing. The audit now renders the pages with back faces culled and diffs them against the game's two-sided render: every changed pixel is the cloth's inside drawn. |
| Framing | scratch `sc/final5.sh`, `sc/ba.py`, `sc/stow_page.py`, `sc/grip_page.py` | See item 8. |

Tried and dropped (each checked at 3x):
- Edge relaxing toward rest lengths as the elbow corrective (the old Lilith method): no visible change.
- Pushing each half of the bent sleeve out of the other's tube ("collide"): no visible change; right side stretch up to x16.
- Cutting every long edge in two near the elbow, the shoulder, the upper back and the ankle (bmesh subdivide, weights and uv interpolated; build p7). The left elbow ledge softened, but every cut region broke into dark triangle "confetti" (holes and flipped pieces) on the shoulders, the back, the ankles and the right crook. Not kept.

## Status of the open items (p8)

| # | item | status | proving tile(s) |
|---|---|---|---|
| 1 | Inner-elbow ledge at 120/130, both elbows; dark pinch at right 120 side | **BETTER, not fixed.** The game now drives correctives and Isaac carries one per elbow. Stretched edges (over x2.2) drop from 29/33 to 13/14 on the left at 120/130, and from 27/32 to 15/15 on the right; the crease is a little softer, but the step still shows at 3x. Cause found: Tripo spanned the sleeve from the elbow to mid-forearm with a few 12 cm triangles (about 15 vertices in that stretch, a radius profile in `sc/band.py`); the ledge is where they meet the dense ring 19-21 cm down the forearm. The weights either side of it are nearly the same, so no weight change can move it. A real fix needs that stretch of sleeve re-meshed by hand (an even ring every 2-3 cm); the automatic cut I tried broke the surface. The right 120 side pinch is unchanged. | `elbow_l_3x` r0c3, r0c4; `elbow_r_3x` r0c3, r0c4 (now rolled 30), r2c3 |
| 2 | Fold under the arm at out 90 | **NOT FIXED.** Same cause as item 1 (long edges: 447 edges over 3 cm within 20 cm of the shoulder). The cut was the try; it broke the surface. | `shoulder_l_3x` r0c5, r3c5; `shoulder_r_3x` r0c5 |
| 3 | Left capelet back pinch at 140, front spikes | **NOT FIXED.** The front spikes are the capelet's own torn edge (they are there at rest), not stretch. | `shoulder_l_3x` r1c4, r0c4 |
| 4 | Upper-back facets at bend forward 25; right back-30 fold | **NOT FIXED.** The coat's back is the coarsest part of the mesh (edges up to 19 cm round the spine); the facets are those triangles turning. | `trunk_2x` r1c1; `shoulder_r_3x` r1c9 |
| 5 | Trouser-cuff panel at toes down 35 | **NOT FIXED.** Long edges round the ankle (372 over 3 cm within 12 cm); the cut broke it. | `knee_ankle_l_3x` r0c6 |
| 6 | Torn flaps at the sleeve roots overhead; left raise-140 armpit and slits | **NOT FIXED.** | `93_necklace` r0c8; `95_capsarm_l` r0c1, r2c1 |
| 7 | Knee through the coat's torn hole at squat (past the hip caps) | **NOT FIXED, noted.** Squat is beyond the hip caps and the hole is in the model; not cheap. | `skirt_l_leg` r0c8 |
| 8a | Left-side robe view duplicating the right | **FIXED.** The robe pages now render lside and rside (the left sheet's "side" was its lside). No two rows match (least mean difference 10.5/255). | `94_robe_l` rows 2 and 3 |
| 8b | Hands cut off at arms up 140 | **FIXED.** Each before/after pose is framed on its own posed height. | `before_after_front` r0c6, r0c7 |
| 8c | Staff-head rows on the stow page | **FIXED.** The two staff rows are framed on the staff's own two ends, found from its posed mesh: the spiked head (upper end) and the lower end by his hips. Relabelled. | `stow_page` rows 9-17, columns 0-7 (the lower end lies on his back, so its front tile shows his front; its back, side and lside tiles show it) |
| 8d | Carry back view blocked by the coat | **FIXED.** The back view sees only what lies within 30 cm behind the hand. | `grip_3x_staff_right_fist` r1c1, `grip_3x_rosary_left_fist` r1c1 |
| 9 | Lining audit | **DONE.** `lining_audit_p8/`: 392 tiles. Outside the below rows (whose near clip cuts the coat open, so every cut shows its inside), the cloth's inside shows in 54 tiles over 500 px, 113k px in all. The largest are knee 100 front (16k px: the coat's slit beside the knee, past the knee cap of 60), the right sleeve's mouth seen from the game camera at across 15 and raise 90 (7k and 4k px: looking into the sleeve opening), and the knee 100 side. None is the inner face pushing through the outer one (the n8 shell weld holds). | `lining_audit_p8/back_00` to `back_11` |

## Checks (p8)

- Godot import, then the 9 test groups (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events): ALL TESTS PASSED. guardian_tripo has three new checks: no driver on a body without corrective shapes, Isaac gets the driver for both elbow shapes, and his elbow shape is off at rest and full past 112 (0.00 -> 1.00 at 118).
- Build: about 250 s, peak 1.42 GB. Full pages: 357 s.
- Commit ebd09dd on tripo-rigs-isaac (pushed). No .import files committed.

---

# Earlier: build n8 (kept for history)

Rig: `assets/characters/guardians/isaac/isaac_tripo.glb`, build n8. Every page in this folder is JPG q90 from n8.
I checked every tile named here at 3x (the close-up pages) or full size (the whole-body pages).

## What changed since m10

| change | where | what it does |
|---|---|---|
| Heel blocks on the foot | `rig_a.foot_strays` (FEAT `foot_strays` 0.10) | The heel block under each boot was outside the leg's mask, so it was weighted to the hips. That caused three faults: the triangle by the right boot at hip forward 30, the heel plates at ankle roll ±15, and the black voids at the heel (open_tears cut the heel loose). Each vertex below 0.10 m, off the middle, with less than half leg weight now takes the weights of the nearest vertex that is fully on the leg. 24 vertices are moved. open_tears no longer opens any face below z 0.47. |
| Loose pieces found by faces | `rig_a.hem_islands` | Pieces are now joined only through edges of faces. A piece cut loose by open_tears used to keep its bare edges and was never found as loose. |
| Coat shell welded | `rig_a.shell_weld` (FEAT box \|x\| < 0.30, z 0.30–1.85) | The coat is a leather shell, with an outer face and an inner face a few mm in that faces the other way. The two faces had different weights (outer: half on the legs; inner: all on the hips), so a bend pulled the inner face out through the outer one. Each face whose inward ray meets the other side within 3 cm now takes the mean of both sides (2 passes). |
| Front panels ride their own thigh | robe FEAT `leg_share` 0.85→0.95, new `mid_blend` 0.16→0.10 | Each front panel follows its own thigh more. fwd 30 bad edges: 69 → 27. |
| Left capelet rides the arm a little | FEAT `capelet_girdle_side` l: deltoid 0.75, upper arm 0.25 | The left capelet's front lip sits lower over the armpit than the right one. At forward 120/140 the sleeve came up through it. The right side keeps 0.8 deltoid and 0.2 collarbone. |
| Per-finger grip fitted to the prop | FEAT `grip_each` → rig `grip_each`; `gmoves.fingers` reads it | Fitted per hand by an offset and curl search (scratch `sc/gripopt2.py`, `sc/thumbopt.py`). Each finger segment is within ±0.3 cm of the haft or chain, and the palm is within 0.2 cm. The search used, and the rig now has: right index 40/20/30, middle 40/40/30, ring 30/30/30, pinky 0/40/40, thumb 50/20/20 with swing 40; left index 40/20/60, middle 40/40/40, ring 40/40/20, pinky 20/40/60, thumb 50/70/70 with swing 30. A rig without `grip_each` is unchanged. |
| Grip offsets refit | `data/mob_models.json` | Staff `pos` [0.027, 0, 0.02] → [0.007, -0.0013, 0.01], so the haft sits in the fist. Before, it ran through the finger roots. Rosary `pos` → [-0.0129, 0.0031, -0.01], so the chain sits in the fist. The stows are unchanged. |
| Thumb tip | `rig_a.finger_clean` (thumb against finger only), `rig_a.thumb_dome` (5 mm) | At rest the thumb's tip lies on the index root, and skin smoothing bled index_1 into it (about a third of its weight). Curled, the tip was pulled flat into the "sliced disc". The CC0 tip is also flat, so it is domed 5 mm. |
| Hands page curls as the clips close them | `gate_a.hand_profile` / `CURL_ONE` (`OLD_CURLS=1` gives the old page) | The fist is rig_a_grip.FIST. A single-finger curl is 60/70/35, not 75 at all three joints (that looped the finger back on itself). The thumb turns about the hinge the clips use (gmoves._finger_q), not its local X. |
| Gate pick tool | `gate_a.pick`: `PICK_BACK=1` takes the first face even if it faces away, and the line prints `ndot` | Lets a pick find back faces that show through the outer face. |

I tried four other fixes, checked each at 3x, and dropped them:
- Copying the right shoulder's weights onto the left (the mesh is not a mirror, and stretch went up to x20).
- Letting the capelet ray pass its own back face (it caught the sleeve too).
- A shell weld on the sleeves (no change at the elbow).
- An earlier mirror pass on capelet layers (no change).

## Coordinator's second list: checkpoint (n8 pages re-shot with the new framing)

| item | status | tile |
|---|---|---|
| 7 framing: right game rows | **FIXED.** A right-side sheet now sees the game camera from his right (the camera turns round him in play). The right shoulder and the right elbow are in frame, no longer hidden behind the hat brim and the chest. Isaac's pages only; `GAME_MIRROR=0` gives the old row. | `shoulder_r_3x` row 3, `elbow_r_3x` row 3 |
| 7 framing: below rows | **FIXED.** The below camera clips everything more than 0.35 m below the focus (`BELOW_REACH`), so the coat skirt no longer fills the tile. The armpit shows in every pose. Isaac only. | `shoulder_l_3x` row 4, `shoulder_r_3x` row 4 |
| 3 grey wedge at raise 90 | **No wedge visible** from the new right game angle. What shows is the lighter shading of the sleeve's top. | `shoulder_r_3x` r3c2 |
| 1 inner elbow ledge | **NOT FIXED.** I tried an elbow_h slide (helpers_drive, ±3 cm along each of its axes, ramped from 60 to 130 degrees). It made no visible difference at 3x, so it is not kept. Shape-key correctives are not an option yet: the game has no driver for them (no .gd reads the glb's "correctives"). | `elbow_l_3x` r0c4, `elbow_r_3x` r0c4 |
| 2, 4, 5, 6 | Not started in this pass. | |

Still to do: items 1, 2, 4, 5 and 6 from the second list (elbow ledge, out-90 fold, left capelet back pinch at 140, upper-back facets at bend 25 and the right back-30 fold, the cuff panel at toes down 35, the sleeve-root flaps overhead, the left raise-140 armpit and slits, the squat knee hole), and the lining audit.

## The items I was asked to close (n8)

| # | item | status | proving tile(s) |
|---|---|---|---|
| 1 | Capelet at forward 120/140, left shoulder | **BETTER, not clean.** Front: the wad of shards at the arm root is gone, and the lip is now a smooth fold. Small spikes remain on the capelet's torn edge (they are in the model). Back at 140: a folded panel with a small dark pinch where the lip tucks under. Right side unchanged and clean. | `shoulder_l_3x` r0c3, r0c4 (front), r1c3, r1c4 (back); right `shoulder_r_3x` r0c3, r0c4, r1c3, r1c4 |
| 2 | Hem triangle by the right boot, hip forward 30 | **FIXED.** It was not the hem: it was the boot's heel block, on the hips, left behind when the leg moved (heel foot_strays). | `skirt_r_leg` r4c1 (fwd 30, game), r4c2, r4c3 |
| 3 | Staff fingers 1–2 cm off the haft at rest | **FIXED.** The haft ran through the finger roots and the tips curled round air. The offset is refit and each finger has its own close. Every segment now lies on the haft; the thumb wraps the front of it. | `grip_3x_staff_right_fist` r0c0 (front), r0c2 (outside), r0c4 (below), r1c0, r1c3 (carry) |
| 4a | Rosary thumb not closing | **FIXED.** The thumb closes over the chain. Rest front: across the links. Carry inside: down on the link. | `grip_3x_rosary_left_fist` r0c0, r1c3, r1c4 |
| 4b | Curl pages: finger axes, sliced tips | **FIXED.** The single-finger curls are now hooks into the palm, not loops. The fist has its thumb over the fingers. The thumb's tip is round in every curl. | `hands_l_3x` r0c11–r0c16, `hands_r_3x` r0c11–r0c16, `hands_r_3x` r1c4 (extend 35, back) |
| 5a | Left inner-elbow step at 120/130 | **NOT FIXED.** Unchanged from m10. The right elbow has the same ledge at 130 (`elbow_r_3x` r0c4) and a dark pinch at 120 side (r2c3). | `elbow_l_3x` r0c3, r0c4, r2c4, r3c4 |
| 5b | Fold under the arm at out 90 | **NOT FIXED.** Faceted planes remain where the sleeve's underside meets his side, both arms. | `shoulder_l_3x` r0c5, r3c5; `shoulder_r_3x` r0c5 |
| 5c | Grey wedge under the arm at raise 90 | **NOT FIXED / not reviewable.** The right game row is still framed on the hat brim. The left game row (r3c2) shows no wedge. | `shoulder_l_3x` r3c2; `shoulder_r_3x` r3c2 |
| 5d | Right back-30 patch | **BETTER.** The hard pale facets and the dark notch are gone (shell weld). A soft pale fold remains under the capelet. | `shoulder_r_3x` r1c9 |
| 6a | Trunk blotch at bend back 15 | **FIXED.** It was the coat's inner face drawn out through the outer (shell weld). | `trunk_2x` r1c2 |
| 6b | Belt tear at bend 25 | **FIXED.** The crossing strap and the buckle stay whole. Soft facets remain on the upper back under the capelet. | `trunk_2x` r1c1 |
| 7 | Thighs through the coat at squat / kneel (past the hip caps) | **BETTER.** Squat back: no lining or buttocks through the back now, though a dark mark at the belt line remains. Kneel: the coat drapes over the raised thigh instead of being punched through, with some lining below it. Squat front: the knee still shows through the coat's torn hole at the knee. | `skirt_l_leg` r1c8 (squat back), r0c8 (front), r2c9 (kneel rside), r0c9 |
| 8 | Boot heel plates at ankle roll ±15 | **FIXED.** The heel is solid. The black heel voids at rest are gone too. A small step remains on the trouser cuff at roll 15. | `knee_ankle_l_3x` r1c4, r1c7, r1c8; `knee_ankle_r_3x` r1c4, r1c7, r1c8 |

## Every A4 reject (findings.json), n8

| finding | status | tile |
|---|---|---|
| 00 left notch at rest | BETTER (filled at m8, faint mark) | `elbow_l_3x` r0c0 |
| 01 left side slits | BETTER (m8) | `elbow_l_3x` r2c2 |
| 02 / 04 left inner elbow 120/130, game view planes | NOT FIXED | `elbow_l_3x` r0c4, r3c4 |
| 03 outer shards, back | BETTER (m8) | `elbow_l_3x` r1c2 |
| 05 / 06 right elbow ledge 130, pinch 120 side | NOT FIXED. The right elbow keeps cap 130 under the brim rule. | `elbow_r_3x` r0c4, r2c3 |
| 09 left capelet wad | BETTER (item 1) | `shoulder_l_3x` r0c4 |
| 10 / 17 out 90 facets | NOT FIXED (item 5b) | `shoulder_l_3x` r3c5, `shoulder_r_3x` r0c5 |
| 11 / 19 pale patches under capelet | BETTER (m8 leather) | `shoulder_l_3x` r3c1, `shoulder_r_3x` r3c2 |
| 12 / 22 out 120/140 fold | Beyond the out cap of 100; the page still shows out 120 | `shoulder_l_3x` r1c7 |
| 16 right capelet at forward | FIXED (m10) | `shoulder_r_3x` r0c4 |
| 18 right back 30 | BETTER (item 5d) | `shoulder_r_3x` r1c9 |
| 23 / 24 staff fingers, carry thumb | FIXED (item 3) | `grip_3x_staff_right_fist` r0c0, r1c3 |
| 27 rosary thumb | FIXED (item 4a) | `grip_3x_rosary_left_fist` r1c4 |
| 29 rosary cross buried | FIXED (m8) | `stow_page` r0c3 |
| 30 arms up 160 | Re-shot at the 140 cap (m10) | `stow_page` arms up rows |
| 35 / 39 fists | FIXED | `hands_l_3x` r0c11, `hands_r_3x` r0c11 |
| 36 thumb curl | FIXED | `hands_l_3x` r0c12 |
| 37 / 38 index curl tip, single-finger curls | FIXED | `hands_l_3x` r0c13–r0c16 |
| 43 toes down 35, panel on the trouser cuff | NOT FIXED (a small flat panel on the cuff over the laces) | `knee_ankle_l_3x` r0c6 |
| 44 heel plates | FIXED (item 8) | `knee_ankle_l_3x` r1c7, r1c8 |
| 48 collar at nod 25 / turn 45 | BETTER (m10) | `skull_2x` row 1 |
| 50 trunk blotch | FIXED | `trunk_2x` r1c2 |
| 51 bend forward 25 belt, back facets | Belt FIXED; soft facets remain | `trunk_2x` r1c1 |
| 56 hem triangle | FIXED | `skirt_r_leg` r4c1 |
| 57 back panel step at hip back 25 | NOT FIXED (25 is past the cap of 20) | `skirt_r_leg` r1c4 |
| 58 / 59 squat, kneel | BETTER (item 7) | `skirt_l_leg` r1c8, r2c9 |
| 62 old in-game take | Retired. The take will be redone with the new clips. | n/a |
| 63 both overhead | NOT FIXED: torn flaps at both sleeve roots and the coat's left ribs | `93_necklace` r0c8 |
| 65 necklace into the chest | FIXED (m10) | `14_spring_necklace_c_1` r0c1 |
| 67 / 68 capsarm left raise 140, front and side | NOT FIXED: torn flaps at the armpit and slits along the sleeve | `95_capsarm_l` r0c1, r2c1 |
| 69 / 70 staff through the brim | FIXED by the brim rule. With the refit grip, elbow 130 clears by 11.2 cm (`f5_main.log` BRIM capsarm.r). Only the plain bone pages beyond the cap (elbow 140) touch. | `97_capsarm_r` r0c5 |

The minor findings (framing of the game and below rows, the 94_robe_l lside duplicate, the hat brim notch, the cuff hole) are not addressed in this round.

## Checks (n8)

- All 9 test groups pass with n8 in the game.
- Build: about 220 s, peak 1.42 GB.
- Commit 86d03e7 on tripo-rigs-isaac (pushed).
- I did not run the lining audit, because the lining (its faces, uv and the exclude list) did not change; only weights changed.

---

# Earlier notes (m8, m10), kept for history

Rig: `assets/characters/guardians/isaac/isaac_tripo.glb`, build m8. All pages here are JPG q90 from m8.

The A4 review listed 41 rejects. Below, each one has a status (FIXED, BETTER, NOT FIXED) and the tile that shows it. I checked every tile named here at 3x (the close-up pages) or at full size (the whole-body pages).

## Caps

| joint | A4 | A5 | why |
|---|---|---|---|
| shoulder forward raise | 140 | 140 | |
| shoulder out | (shared with forward) | **100** | New separate cap (`shoulder_out`, measured by helpers_drive). |
| elbow | 130 | 130 left, **100 right** | The right hand holds the staff in every move but ring and brimstone. Above 100 the haft goes through the hat brim. |
| all others | | unchanged | |

## The two items the reviewer checked themselves

### 1. Staff through the hat brim

**FIXED by a clip rule: right elbow cap 100.**
- New gate check `BRIM_CHECK`: the staff mesh's least distance to the hat, printed per pose in the gate log.
- Right elbow with the staff in hand, from the caps-page pose:

| elbow | clearance to the hat |
|---|---|
| 90 | 19.3 cm |
| 100 | 7.9 cm |
| 110 | 1.0 cm |
| 120 | 1.7 cm |
| 130 | 0.9 cm |

- Tilting the grip ±15° about any axis changes elbow 130 by less than 1 cm, so a grip angle alone cannot fix it.
- With the cap at 100, `97_capsarm_r` (elbow 100, staff in hand) clears by 7.9 cm. Check it front, side and game.
- `99_zz_combined` twist + reach: more than 19 cm in every m8 pose. Only the plain bone pages, which go past the cap to elbow 140 by design, still touch.

### 2. Necklace sinking into the chest

**NOT FIXED.** The cross still goes into his chest at the forced spring swing forward 30 (`14_spring_necklace_c_1`).
- In the game a chest collision sphere holds the chain off him, but the gate page forces the bone and does not model that sphere.
- What's missing: give the cross's spring bones a hard angle limit toward the body, in both the game and the gate, like the Lazarus noose.
- Stowed rosary: its stow moved 6 cm out from his hip, to [0.36, 0.15, -0.07]. See `stow_page` lside and back.

## Rejects by page

### Elbows

| reject | status | detail |
|---|---|---|
| Left notch at rest | BETTER | It was a 42 cm crescent-shaped hole on the inside of each sleeve, every corner on the arm. It is now filled with triangles between its own edges (`hole_max_arm`), plus `unfold` at reach 0.40. A faint mark remains. Tile: `elbow_l_3x` r0c0. |
| Left side slits | BETTER | They were folded-back faces (normals more than about 105° from a neighbour). They now become small marks. Tile: `elbow_l_3x` r2c*. |
| Inner-elbow faceted ledge at 120/130 | NOT FIXED, left side | The right side is now capped at 100. Tiles: `elbow_l_3x` r0c4, r2c3, r3c4. |
| Outer pale shards (back view) | BETTER | Tile: `elbow_l_3x` r1c*. |

### Shoulders

| reject | status | detail |
|---|---|---|
| Capelet wad at forward 120/140 | NOT FIXED | Tile: `shoulder_l_3x` r0c3, r0c4. |
| Pale faceted planes under the arm at out 90 | BETTER | The holes filled with fans were flat shaded; fans and every face are now smooth (`fill_smooth`). The facets remain. Tile: `shoulder_l_3x` out columns. |
| Pale patches under the capelet | BETTER | 184 faces take the sleeve's leather. Repainting every face hidden in the armpit made things worse (pale streaks), so it is not used. |
| Right back 30 patch | NOT FIXED | |

### Hands and grip

| reject | status | detail |
|---|---|---|
| Staff fingers in the air at rest; carry thumb | BETTER | The thumb swings across the palm to the haft (`thumb_grip`, `thumb_swing`). The rest-pose fingers still stand off the haft by 1-2 cm. Tile: `grip_3x_staff_right_fist`. |
| Rosary thumb | NOT FIXED | |
| Fist pages, single-finger curl axis, sliced tips | NOT FIXED | These are the CC0 hand's own curls in `hands_*_3x`. |

### Legs and coat

| reject | status | detail |
|---|---|---|
| Toes down 35, front panel; heel plates at roll ±15 | BETTER for the hem | The ankle band is wider (±7 cm). The heel plates remain. |
| Right knee crease at hip forward 30 | BETTER | The coat panel follows the leg more (leg share 0.85, smooth 60). |
| Hem triangle by the right boot at hip forward 30 | NOT FIXED | |
| Back panel step at hip back 25 | NOT FIXED | 25 is above the 20 cap. |
| Squat and kneel thighs through the coat | NOT FIXED | |

### Trunk and head

| reject | status |
|---|---|
| Collar tearing at nod 25 / turn 45 | NOT FIXED |
| Trunk pale blotch at bend back 15 | NOT FIXED |
| Belt tearing at bend 25 | NOT FIXED |

### Stow page

| reject | status | detail |
|---|---|---|
| Rosary cross buried | FIXED at rest | Stow moved out 6 cm; the whole cross hangs clear of the coat (stow_page r0c3 lside). |
| Staff loops 12 cm off his back | FIXED | Each loop has its own bone. While the staff is in hand the game squashes the bones flat along the tab (`HeldStow.STRAP_FLAT`), and the gate pages do the same. |
| Arms up 160: black hole and blade spike | NOT FIXED | 160 is above the 140 cap. |

### Old in-game take

Staff through the torso: retired. The take will be redone with his new clips. `--yaw` was added for it.

## Shared files changed (all gated to Isaac)

- **`helpers_drive.py`:** measures `shoulder_out`. A rig without that cap is unchanged.
- **`gate_a.py`:**
  - out poses at the new cap, and `OUT_ANGLES` for sweeps;
  - `BRIM_CHECK`;
  - `CAPS_OVERRIDE` for trials;
  - in-hand strap loops drawn flat.
- **`held_stow.gd` and `mob_models.gd`:** flatten the loop bones of an item that is in the hand. An item with no loop bones is untouched.
- **`main.gd`:** `--pitch` and `--yaw`.
- **`rig_a.py`:** Isaac's FEAT entries, plus the env overrides `ISAAC_FEAT` and `ISAAC_COATPIT`, which are read only for Isaac.

## Checks and timing (m8)

- Tests: all 9 groups pass with m8 in the game.
- Build: 202 s, peak 1.19 GB.
- All pages: 260 s.
- `BRIM_CHECK` (in `f5_main.log` of the scratch folder): capsarm.r elbow 100 is 7.9 cm clear of the hat. Only the plain lowerarm.r page and zz_combined "elbows 140", which go past the cap by design, touch it.

## Update: build m10 (supersedes the m8 notes above)

### Caps

- Right elbow cap is back to **130**. The staff now stays off the brim by a clip rule instead of a cap cut.
- The rule (`brim_rule`, written on the rig and enforced by `helpers_drive.check` as cap `brim_rule: 0`):
  - applies to the staff hand (right);
  - past a measured bend of 80 (about 100 on the caps page), the forearm must be rolled at least 30°, so the haft leans away from the hat.
- `BRIM_CHECK` with the rule in force:

| caps-page elbow, roll 30 | clearance to the hat |
|---|---|
| 100 | 31.6 cm |
| 110 | 23.7 cm |
| 120 | 16.7 cm |
| 130 | 11.9 cm |

- For comparison: elbow 130 rolled the other way (-30) clears 0.5 cm, and with no roll 0.9 cm.
- Proof tiles: `97_capsarm_r` elbow 130, front, side and game.

### Status changes since m8

| reject | status | detail |
|---|---|---|
| Necklace into the chest | FIXED | A hard limit in the game (`HeroSprings.NecklaceLimit`, a SkeletonModifier3D that runs after the springs) and the same rule in the gate (`necklace_limit`): each necklace bone swings in toward the chest no more than 2° past its rest, about the chest's x axis. Swinging away stays free. Tile: `14_spring_necklace_c_1` swing fwd 30, front/side/game: the cross lies on the chest as at rest. Swing back 30 still swings out. |
| Capelet wad at forward 120/140 | BETTER, right side clean | The capelet rides the deltoid helper more (`CAPELET_GIRDLE` 0.8). Tile: `shoulder_r_3x` r0c3, r0c4, r1c3, r1c4. |
| Collar at nod 25 / turn 45 | BETTER | The collar's weights are smoothed over 16 cm round the neck joint. The necklace's spring pieces are left out. Tile: `skull_2x` row 1. |
| Stow page arms up | RE-SHOT AT THE CAP | It now shows "arms up 140 (cap)" instead of 160. |
| Hem triangle by the right boot | NOT FIXED | It is not a loose piece (the loose-piece pass found 0 below 0.9 m), so it is a fold of the hem panel itself. |
| Fingers off the haft at rest | NOT FIXED | Fingers close 8° more (`finger_grip` 58/50/54); the gap is unchanged. Tile: `grip_3x_staff_right_fist` r0c0. |
| Boot heel at roll ±15 | NOT CHECKED YET | The ankle band no longer reaches down into the boot heel (+7/-3 cm). |

### Still open after m10

- Left inner-elbow step at 120/130.
- Fold under the arm at out 90.
- Grey wedge under the arm.
- Right back-30 patch.
- Rosary thumb.
- Curl-page finger axes and sliced tips.
- Trunk blotch at bend back 15; belt tear at bend 25.
- Hem triangle.
- Thighs through the coat at squat and kneel (beyond the hip caps).

### Timing and checks

- m10 build: 158 s, peak 1.42 GB.
- All pages: 217 s.
- All 9 test groups pass with m10.

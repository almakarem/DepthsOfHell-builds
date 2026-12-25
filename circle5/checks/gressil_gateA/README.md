# Gressil (P5, the Stain): gate A

Circle 5, 5-6 The Mire. Prince of Thrones: a tall, thin Throne (2.35 m to the crown in rig units, matted wings
to 2.34 m and 1.85 m across at rest) in once-white robes soaked black from the hem up, a cracked porcelain face.
Rig built by `tools/character_fit/rig_a.py` from `tripo-models/characters/c5_gressil_clean.glb` with his own
steps in `tools/character_fit/rig_c5_gressil.py` (branch `c5-rig-gressil`). Gate A only: no clips are keyed.

STATUS: gate A pack from build b6. The independent review FAILED it on the shoulders; that fault is
real and still open (see Open faults, first item). Everything else is fixed, or listed with its clip
rule or as accepted minor.

## Mesh surgery (before rigging)
- Raw `c5_gressil.glb` (meshopt, 15 loose pieces) is untouched; the clean copy `c5_gressil_clean.glb` drops the
  three floating tar drops (82 vertices each, 6.0-7.7 cm off the body, `mesh/islands_close.jpg` #6-#8). Every
  piece was checked in that picture: the body hull, the head, two legs, two eyes, and six feather scraps that
  touch the wings (0.3 cm) are kept; the scraps and eyes ride the vertex they sit by.
- Audit of the raw body (`mesh/`): the hands are five long separate clawed fingers and a short thumb (rigged as
  his own bony fingers); the legs under the robe are their own pieces, modelled up to 0.90 m only and coarse (6 cm faces at
  the knee; hidden, the hem is at 0.33 m); the wings are one hull with his back, joined along the spine; the joint rings
  at the shoulder, armpit and elbow are about 2.6 cm (fine); the wing root and wing elbow were 4-6 cm and are
  cut finer before weighting.
- Inside the robe Tripo closed the bell with a cone of 31 big faces (0.45 m2) from a ring on the robe's wall at
  0.48 m up to a point at his crotch. When a leg moved it stretched out through the robe as pale sheets and
  holes (b2). It is removed at the end of the build (`robe_cone`, final hook), after the weights: removed
  before them (b3), the heat solve's voxel proxy lost the closed volume round his legs and gave his shins
  and feet almost nothing. The shipped robe is an open bell over his legs, as cloth is. The robe's faces were up to 5 cm across; every robe face over 8 cm2 is cut in four
  (`robe_fine`), so the leg blend has vertices to bend through.

## The rig
- KayKit Rig_Medium skeleton fitted to his own joints (measured from cross-sections of the mesh, `mesh/`):
  shoulder (0.235, 0, 1.84), elbow (0.325, 0.012, 1.475), wrist (0.452, -0.035, 1.19), hip (0.12, 0, 1.10),
  knee (0.138, -0.01, 0.66), ankle (0.148, 0.018, 0.11) (rig units, he is 2.35 tall, faces -Y). Clavicles
  (`shoulder.*`) run from the collar to the shoulder cap; the upper arm's head sits in the deltoid.
- Helpers driven by the game's helpers_drive: deltoid, pit, elbow_h, upper-arm and forearm twist, knee_h, thigh twist.
- Hands: his own five long clawed fingers (Tripo made them separate pieces) rigged as `bony` fingers, three
  bones each and the thumb; the phalanges are blended across their joints (not rigid). His thumb parts from
  the palm at a shorter cut than the four fingers, so rig_a's bony_fingers got an optional `bony_thumb_cut`.
- Wings: his own chain on each side, parented to the chest: `wing` (humerus, from the shoulder blade),
  `wing_fore` (forearm), `wing_hand`, and four feather-spread bones (`wing_sec` on the forearm, `wing_prim3/2/1`
  on the hand). Weights by distance to the bone lines (nearest two), smoothed over the wing; the forearm/hand/
  feather shares ease in from the wing's seam with the back and from the spine, so the root follows `wing` and
  the chest. Six small feather scraps and the drips on the feathers ride the vertex they sit by (rigid on their
  bone).
  Tripo fused the feathers into one hull (the primaries' tips, the secondaries over the humerus' inner
  wing), so the wing bones' shares are evened by distance over the wing (0.07 m, 8 passes, faded in from
  0.22 to 0.34 m out from the spine) and 24 more passes in the lower wing (below 1.75 m, in full below
  1.45 m), where the feather groups' levers are 0.9 m long. The feather groups ripple (spread 10, curl 8);
  the wing's big moves are `wing`, `wing_fore` and `wing_hand`.
- Arms: the shirt's sleeve was sewn to its side under the vest's armhole (a raised arm drew a sheet from the
  armpit): rig_a's `armpit_cut` opens that crease and keeps its faces as a piece on the chest, with the
  armpit backing behind it. The elbow's back is blended over a band (no hard crease at 140). The forearm's
  skin is graded from the lower arm's swing at the elbow to `forearm_tw`'s whole roll at the wrist
  (b2 twisted the whole roll into a band at the wrist).
- Robe: the long closed robe rides the hips and thighs (rig_a's robe "legs" mode, the floor-length method of
  Lilith, the Abbess and Madame Usury), front and sides on the thighs, the hem over the knees on the shins; its
  low half also lags on the four `spring_robe_fl/fr/bl/br_1..3` chains (robe_swing: two hinges and more down each
  of four panels round the bell). Hinged panels (rig_a's panels mode) were not used: they cut the closed robe
  into boards at the seams. His legs are their own pieces inside the robe (never sewn to it), so rig_a's leg-cap
  tears are off (`no_leg_tears`; with them on, b2 cut the backs of both heels away).
  Below 0.55 m each leg piece rides only its own leg's bones (`legs_own`: the heat solve left 0.3-0.4 of
  the hips' weight on his heels, which drew back as a thigh swung, b4), and the tar drips at the hem
  ride the robe just above them (`hem_drips`: one hung half on a shin, x20, b4).
- Aspergillum: in `handslot.r`, solved against the closed fist by fit_grip (grip angles in data/grips.json,
  embedded in the glb). PLACEHOLDER: `assets/models/guardian_weapons/fifth/gressil_aspergillum_ph.glb`
  (0.72 m: rod, grip wrap, collar, pierced ball; props convention, origin at the grip, held scale 0.979) until
  the props worker delivers the Filth Aspergillum; data/mob_models.json's "gressil" entry points at it.

## Shared tools touched (minimal, each says why in its commit)
- `rig_a.py`: `BONY_THUMB_CUT` (FEAT `bony_thumb_cut`), off unless a body sets it.
- `gate_a.py`: wing_hand ranges from the glb's caps (defaults unchanged); sheets for `wing_fore`, `wing_sec`,
  `wing_prim*`; for rigs with a full wing (a `wing_fore` bone) "beat up" and "curl fwd" take the sense that
  lifts / brings forward the bone's tail (by the side's sign alone his wings drooped at "beat up").
- `gate_a.py`: a `gressil` entry in GRIPS (his right fist closes on the aspergillum on the pages; without
  it the gate never closed his hand on the prop). No other body changes.

## Bones and caps
Every bone a clip keys has its own sheet in `gate/` (the fifteen finger bones of a hand share
`07/11_fingers_*`; `90/91_wrist_*` the wrist). The helpers (`deltoid`, `pit`, `upperarm_tw`, `elbow_h`,
`forearm_tw`, `thigh_tw`, `knee_h`) are driven by the game's helpers_drive and show on their parent's
sheet; `spring_robe_*_1` are the robe chains' roots (no weight); sockets carry no weight. The caps are
written in the glb's joint_caps.

| bone | parent | vertices (weight > 0.05) |
|---|---|---|
| root | Rig_Medium | - (helper / socket) |
| hips | root | 1770 |
| spine | hips | 1594 |
| chest | spine | 5638 |
| head | chest | 5192 |
| shoulder.l | chest | - (helper / socket) |
| deltoid.l | shoulder.l | 354 |
| pit.l | shoulder.l | 12 |
| upperarm.l | shoulder.l | 830 |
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
| upperarm_tw.l | upperarm.l | 400 |
| shoulder.r | chest | - (helper / socket) |
| deltoid.r | shoulder.r | 362 |
| pit.r | shoulder.r | 12 |
| upperarm.r | shoulder.r | 836 |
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
| upperarm_tw.r | upperarm.r | 392 |
| wing.l | chest | 4316 |
| wing_fore.l | wing.l | 3056 |
| wing_hand.l | wing_fore.l | 4115 |
| wing_prim1.l | wing_hand.l | 545 |
| wing_prim2.l | wing_hand.l | 1453 |
| wing_prim3.l | wing_hand.l | 3424 |
| wing_sec.l | wing_fore.l | 3621 |
| wing.r | chest | 4163 |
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
| knee | 60.0 |
| shoulder_back | 30.0 |
| shoulder_raise | 140.0 |
| wing_fold | 20.0 |
| wing_fore_twist | 15.0 |
| wing_hand_curl | 20.0 |
| wing_hand_fold | 12.0 |
| wing_hand_spread | 15.0 |
| wing_spread | 30.0 |
| wrist | 35.0 |

## Clip rules (what the caps alone do not stop)
- Legs: he glides and walks inside a floor-length closed robe. Clips stay in the gait page's range: hip
  forward 25 / back 15, knee 30 (`gate/97_zz_gait.jpg`: glide steps, walk contact and passing).
  The caps (hip forward 30, back 20, out 25, knee 60) stop a clip short of the worst faults seen in b5: at hip
  forward 45 the shin comes out through the robe's front, at knee 100 the shin and foot through its back.
  Knee 60 still puts the right calf through the robe's back (see Open faults): clips keep the knee at 30.
  In game the clips key the four `spring_robe_*` chains with the stride (the gate leaves them at rest, so
  the sheets show the robe's front lagging the thigh more than it will in a clip).
- The aspergillum (right hand, `pages/props_head_clearance.jpg`), the generic rules of the props page:
  1. elbow low: with the upper arm 20 forward or less, keep the elbow under 100;
  2. past elbow 100 roll the prop forearm -90 (-120 past 125);
  3. both arms up and in at once is never keyed;
  4. raised and bent: roll -90.
  Within those rules the rod keeps 18 cm or more from his head (smallest: elbow aimed 157, measured 135,
  roll -120: 18.1 cm; elbow 150 roll -90: 28 cm; up 110 bent 70 roll -90: 43.9 cm; up 140: 47.8 cm; out 110:
  93.7 cm; the gait 86-100 cm; the combined poses 66-99 cm). The poses marked "never keyed" on the page (rule
  2 or 4 broken) reach 0-14 cm.
- Wings: the folded pose is `wing_fold` 20 / `wing_hand_fold` 12 with the wing swept back 20; the full
  spread is `wing_spread` 30 / `wing_hand_spread` 15; Tar Wings is the wind-up (swept back 30, beat up 25)
  and the fling (swept forward 20, beat down 20, curl forward 15), `pages/wings_combined.jpg`.

## Godot takes
- None in this pack: gate A is Blender sheets only (Blender Workbench, matte, by gate_a.py). Any later
  Godot shot is rendered with `--rendering-method forward_plus --rendering-driver d3d12`.

## Self-review (section 13) and what it fixed
- (a) Props vs head: the aspergillum keeps 18 cm or more from his head within the caps and the props rules
  (the gait 86-100 cm); see Clip rules.
- (b) Holes and dark wedges:
  - b2: the robe's inner cone stretched out through the robe as pale sheets and holes when a leg moved:
    the cone is removed after the weights (b4-on; removing it earlier broke the legs, b3).
  - b2: a raised arm drew a sheet from the armpit (shirt sewn to its side): armpit_cut + backing.
  - b4: under a raised arm (up 140, out 110) the opened crease showed Tripo's blocky white-and-black texels
    at the game camera: crease_uv (b6) gives the crease piece the shirt's UVs round it.
  - b5: at hip forward 45 the shin comes out through the robe's front, at knee 100 the shin and foot
    through its back: the leg caps are now 30 / 60 and the clip rule keeps his legs to the gait.
- Independent review (one Opus reviewer, pictures only): FAIL. Its flags, as I checked them myself:
  - the shoulder tear: real, see Open faults;
  - the right calf through the robe at knee 60: real, clip rule knee 30;
  - the shin through the robe front at fwd 30: the robe's modelled front slit;
  - elbow 140 touching his jaw: past the elbow cap 130, against props rule 2;
  - the robe's lagging front: the spring chains are left at rest in the gate;
  - the wing_fore spread lobe, the prim3 web, the folded root, the fingers through the rod with an open
    hand and the hip speck: accepted minor, listed below.
- (c) Every spring sheet differs from rest: the four `spring_robe_*_2/_3` sheets swing the robe's low half
  forward, back and to each side (`gate/26`-`33`); `*_1` are the chains' roots (helpers, no sheet).
- (d) Faceted / sawtooth / hard-edged patches:
  - b3: the wing's fused primaries showed a dark smeared flap when the feathers spread or curled (x3.2):
    geo smoothing in the lower wing and the feather caps 10 / 8 (b4: 2.7 or less).
  - b4: the legs smeared and the heels drew back under the robe (x15-35): legs_own and hem_drips (b5:
    5.4-9.6, gait 2.9-8.9, the remaining stretch is in the robe's lagging front, see Clip rules).
  - b2: the forearm twisted its whole roll into a band at the wrist: the roll is graded elbow to wrist.
- (e) The aspergillum reads as a full shape (rod, grip, collar, ball) at yaw 0 and +-20 (`pages/
  props_head_clearance.jpg`, `pages/hands_r_3x.jpg`); it is the placeholder until the props worker delivers.

## Open faults and accepted minor
- OPEN, MAIN FAULT, shoulders (both sides). In the side and front views at fwd 60 / 90 / 110 and raise
  110-140 (`gate/04_upperarm_l.jpg`, `gate/08_upperarm_r.jpg`, side and front rows; `pages/shoulder_*_3x.jpg`;
  `gate/99_zz_combined.jpg` both overhead / both fwd 90, side) the sleeve's root opens:
  - armpit_cut opens the crease between his sleeve and his side, from 1.62 up to 1.80;
  - the tar-marked top of the sleeve rides the deltoid (half the arm's turn), so the arm swings out from
    under it;
  - through the opening you see the inside of the hollow sleeve: black-backed shards at the arm's root,
    and a ragged tube rim in the front views at raise 110-140.
  - Below it, the side of his chest shows Tripo's blocky white-and-grey texels (never painted, covered at
    rest).
  In the game rows it shows small: a pale or dark jagged notch at the arm's root (`04` fwd 90 / 110 game,
  `08` out 90 game). At full-body game framing the wings mostly hide it. Trials that did not fix it:
  - b7 `hidden_uv`: re-mapped the shut-in faces' UVs; the blocks stayed.
  - b8: cut only below 1.71. The tear went, but the sleeve stayed sewn to his side above the cut and drew
    x60-115 sheets at every raise (x30 even at back 30).
  - offline: the crease pieces riding the deltoid only added loose fragments.
  This pack is b6 (cut to 1.80). The shoulder needs its own round: the sleeve separated from the vest
  along the armhole edge with a closed inner shoulder (or a re-made shoulder from Tripo).
- Side view under a raised arm (`gate/08_upperarm_r.jpg` and `04_upperarm_l.jpg`, out 110 / up 140, side
  row; `pages/shoulder_*_3x.jpg`): Tripo's blocky white-and-grey texels on the side of his chest and the
  inside of the upper arm. The arm covers that strip at rest, so the texture there was never painted.
  The game row does not show it. One try (b7, `hidden_uv`: 1233 faces shut in at rest, 632 cm2, given
  the open shirt's UVs) left the blocks as they were and roughened the armpit in the game row, so it was
  reverted. Accepted minor for the rig. Painting those texels is a texture job.
- Folded wing root, 0.45 m close-up only (`pages/wing_roots.jpg`, folded, back): a hard-edged dark fold
  where the tar-dark lower feathers turn over the fold's crease (x2.0-2.2 at the wing / wing_sec seam).
  At the body framing (`pages/wings_combined.jpg`, folded, back) it reads as tar-dark feathers.
- Grip, close-up only (`pages/hands_r_3x.jpg`): the thumb's claw stands out sideways from the haft.
- Fist, 3x page only: slight facets over the knuckles.
- Knee, right leg: with the thigh still, knee 60 puts the right calf out through the robe's back
  (`gate/39_lowerleg_r.jpg` knee 60, back; offline at knee 40 too). The glb's knee cap is still 60:
  clip rule knee 30 or less (the gait's); the next build should lower the cap to 30.
- Robe on the thigh: the gate leaves the four robe spring chains at rest, so at hip forward 30 the
  robe's front lags the thigh (x6, a soft crease above the knee). In clips the chains swing with the
  stride. Past the caps (labelled `[past cap]` on the tiles: hip forward 45, back 25, knee 100) the leg
  comes through the robe; the caps stop there.
- Small dark texture specks on the upper arms and the vest are in Tripo's texture at rest (not the rig).
- A small black square on the robe at his left hip (side views) is in the model at rest (not the rig).
- `wing_fore_r` spread 30, front view at eye level: a pale, smooth lobe hangs under the wing's elbow, where
  the secondaries' underside stretches (x4.9). Not in the game row (38 degrees down) or the back view.
- `wing_prim3_l` close 10 / curl back 8, front, close framing: the fused primaries' web shows a pale smooth
  patch and a hard-edged dark band (x2.2 / x1.7; b3's x3 was lowered by the feather caps 10 / 8).
- `gate/09_lowerarm_r` elbow 140: the tile is past his elbow cap 130 (the sheet's label does not say so)
  and holds the prop with no roll, against props rule 2. The ball reaches his jaw there.
- Robe front at hip forward 25-30 (gait walk contact, `34/38` fwd 30): the shin shows through the robe's
  front slit, which is modelled (open at the hem at rest) and opens higher as the thigh advances. Pale
  slivers and faceted streaks on the robe over the advancing thigh in the side views (x6) are the robe's
  front lagging, as above.
- `gate/11_fingers_r` open / single-finger tiles: with the prop in hand the straightened fingers pass
  through the rod. Clip rule: while the aspergillum is held the right hand stays at its grip
  (data/grips.json); only the fist sheet applies to the held hand.
- The aspergillum is the 0.72 m PLACEHOLDER until the props worker delivers the Filth Aspergillum.

## Mesh audit (`audit/audit.json`, handoff/tools/mesh_audit)
- Alignment to the raw body 1.61 mm mean; 41830 raw tris, 75044 rigged (the joint and robe cuts).
- `raw_removed_total_cm2` 3694.6: all in clusters at 0.68-0.73 m (rig units) inside the robe, which is the
  robe's inner cone (see Mesh surgery). Nothing is removed from the arms or the contact zones (0 cm2).
- `noncc0_past_wrist_cm2` 803.9 per hand: his five fingers are separate pieces (bony fingers, by design).

## Build
- Rig branch `c5-rig-gressil`, commit 888e2769 (build b6; Blender peak 2.9 GB of the 8 GB cap).
- `gate/` one sheet per deforming bone (gate_a.py), `97_zz_gait`, `99_zz_combined`; `pages/` close-ups;
  `audit/` the mesh audit pictures and json; `mesh/` the raw mesh audit pictures from before rigging.

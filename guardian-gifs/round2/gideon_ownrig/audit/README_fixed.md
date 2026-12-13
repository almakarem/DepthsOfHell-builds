# Gideon (fight 1) FIXED mesh: after stills

Model: assets/characters/guardians/gideon/gideon_tripo.glb md5 96e80001 (was rig19 3066fadf). Nodes, skins, inverse bind
matrices, the 76 animations and the body primitive are byte-identical to rig19 (checked): NO bone rest changed (lessons §20).
The fix adds 2 primitives and edits the hand primitive: 56,809 -> 59,941 verts, 62,746 -> 66,929 tris.

## What was done (scripts/)
1. `restore.py`: the raw Tripo arm shells that rig_a.replace_hands deleted (mail sleeve, elbow, forearm under the vambrace,
   the inner vambrace plates), cut 3 cm past the wrist (the kept cuff hides it). Raw UVs on the same atlas (the shipped colour
   map is the raw one, downsized), raw normals. Skin: k-NN (8, inverse distance squared) of the kept arm vertices of that side,
   then 6 smoothing passes over the shell. 983 tris / 1,448 verts for both arms.
2. `sleeve.py`: a CLOSED inner sleeve per arm, from the shoulder (t .10) through the elbow to 1.5 cm past the wrist, rings every
   1.5 cm x 20 segments, the radius per ring/angle fitted 5 mm inside the innermost arm-shell surface; open sides (no shell)
   interpolated round the ring, then min-smoothed so it stays inside. End caps. Its own material `gideon_sleeve`: a tiling dark
   iron mail texture (near-black backing, his chain grey 0.36 on the ring highlights). Skin: k-NN (12) of the arm verts + ring
   smoothing. 1,684 verts / 3,200 tris.
3. `gauntlet.py`: the CC0 hands (finger rig unchanged) plated as steel gauntlets: on the back of the hand and the fingers, outward
   lame steps (1.8 mm + a 2.2 mm sawtooth per phalanx, 3 lames across the hand back), normals recomputed; texture repainted:
   steel with dark lame gaps on the back, dark leather palm. Material `gideon_gauntlet` (metal .45, rough .55).
   The Tripo gauntlet itself was NOT reused: it is fused in a half-closed pose that does not match the CC0 finger bones
   (it cannot take the finger rig without a re-model), so the grips would break.

## Results
- Sections (`fixed_arm_sections_raw_current_fixed.jpg`), right arm closed area / coverage:
  upper arm t .30 0/64 % -> 103/100 %, t .50 0/8 % -> 101/100 %, t .65 1/57 % -> 237/94 %; forearm t .20 0/53 % -> 115/100 %,
  t .40 0/67 % -> 177/100 %, t .60 0/69 % -> 99/100 %. (Raw Tripo: upper arm t .30/.50 open, 69/83 %.)
- Raw surface still missing per arm: 1,041 cm2 of the arm island (the raw gauntlet hand past the wrist, replaced on purpose)
  + 678 cm2 of gauntlet cuff/finger pieces; the rest of the arm (2,900 cm2 per arm) is back.
- Forearm volume (skin21.py, LBS radius kept, every frame of every clip, body + restored shell + sleeve): right twist (mid) band
  98.8 %, wrist band 99.9 % (>= 92 %); the elbow band 84.1 % is the flex crease (rig19 was 84.6 %).
- Stress poses (`fixed_stress_poses_cull*.jpg`): bend 90/130, bend 90 + twist +-30, raise 140: no plate gaps, the sleeve stays
  inside the plates, no see-through limb.
- In engine (floor 12, seed 52; idle 0.5 and oath 0.58 at the game camera facing / FL / FR, + the close-up): a full arm in
  plate, mail at the elbow, a steel gauntlet.

## Gauntlet v2 (3D plates, after the coordinator's review): model md5 88da5695
`gauntlet3d.py` (replaces gauntlet.py, built on the restored+sleeve mesh):
- Real plates: offset shells (an outer and an inner skin plus side walls) of the CC0 hand's back surface.
- 3 lames per finger and 3 on the thumb, each RIGID on its own finger bone. A distal lame starts 40 % of the proximal bone back, under the proximal lame (offsets 3.6/2.9/2.2 mm), so they overlap.
- A domed metacarpal plate on the hand bone, with 4 knuckle studs (geometry).
- A flared 4-ring cuff over the vambrace end, with 7 rivets.
- The leather palm is thickened by 2 mm.
- Plates are textured from a brushed-steel strip in the gauntlet texture (his armour's 0.56 grey). 6,382 verts / 12,364 tris (both hands).
Check: `gauntlet3d_open_fist_grip_cull{ON,OFF}.jpg` (open hand, sword fist, shield grip from 6 sides) and the in-game oath 0.58.
KNOWN, not finished (budget): the plate edges follow the CC0 triangles (stair-stepped at 3x crops), there are small dark gaps between some lames on the open hand, and it is plainer than the raw Tripo gauntlet.

## Gauntlet v3 (2026-12-13, game 8150e4e9, model md5 e5a2bd9a)
Rebuilt from scratch: no plate is cut out of the hand surface any more.
- Each plate is a clean lofted shell: rings x angles fitted outside the CC0 finger/hand, 1.6 mm thick, a rolled bead on every border, smooth normals.
- Per finger (and thumb): 3 segment lames wrapping ~236 deg of the back and sides, rigid on their own bone; the last closes over the tip.
- Over every finger joint (knuckle, PIP, DIP) an articulation lame weighted 50/50 to the two bones, riding over the segment lames, so a bent joint stays covered.
- Domed metacarpal plate (glove k-NN skin, wrist blend), raised knuckle ridge with 4 domed studs, 2-band flared cuff with 8 rivets under the vambrace lip.
- The CC0 hand is a dark leather under-glove (repainted), its back pulled 2-3.5 mm in under the steel. Palm = dark leather.
- Steel colour = the median of his atlas under the vambrace; world-scale UVs, no strip texture.
- Also: the sleeve's flat shoulder caps are coned into the torso (the cap seen inside the open pauldron).
- Nodes, skins, IBMs, animations, the body and the restored-shell primitives are byte-identical to fix3/v2 (verify3.py).
Stills:
- `gauntlet_v3_raw_v2_v3.jpg`: RAW Tripo | v2 | v3, open hand, 4 views.
- `gauntlet_v3_open_fist_sword_shield_cull{ON,OFF}.jpg`: open, fist, and the gideon_idle frame with the REAL sword and shield on the slots, 6 views.
- `gauntlet_v3_arm_stress_cullON.jpg`: arm bend 90/130, twist +-30, raise 140.
- `gauntlet_v3_ingame_oath058_idle05_facing_FL_FR_elbow.jpg`: in game, z8 facing/FL/FR + the elbow close-up.
Known: a full 80-deg fist shows dark leather between lames on the finger sides (palm side open by design); the sword-grip
fingers sink ~4 mm deeper into the hilt than the bare glove did (glove already 6 mm in from the clip pose); the shield-hand
penetration (13 mm, hand.l) is the clip pose, unchanged by v3.
Tests (gideon): 1 FAIL, Dawn Arc ribbon 17.5 deg; with rig19 + k19f10 clips ALL PASS (3.8 deg). The bones are byte-identical,
so it is the k20c5 Dawn Arc clip (raw blade path 140.8 deg turn), k20 motion work.

## Elbow + forearm twist (fix7, game WIP f9e16e44, model md5 73e51556)
- Built (tools/character_fit/gideon_mesh_fix/elbow.py; verify4.py PASS: bones/skins/IBMs/clips and all old geometry byte-identical, weights changed only on right-forearm verts):
  a filler ring lame inside the upper-arm plates (fills the mail gaps between the upper band and the V lame; rolled lower edge that arches up at the inner elbow),
  a couter cup on the elbow point + fluted wing on the outer side (rigid elbow_h, fitted outside the plates at bends 0-130), an inner-elbow mail gusset
  (upper arm -> elbow_h -> forearm), on his own plate material (the game's steel pass covers it).
- Twist (right): roll share 0/.34/.66/.92 at s 0/.33/.66/.9 (was 0/.47/.84/.99). Left unchanged (clips never roll forearm_tw.l; a spread cost volume).
- Volume (skin21, all clips): right mid 99.0 %, wrist 99.8 %, elbow crease 84.3 % (was 98.8/99.9/84.1).
- Stills: elbow_grid_0_90_130_twist_cull_on/off.jpg (rows e0/e90/e130/twist +30/-30, cols FL/facing/FR), elbow_before_after_blender.jpg,
  elbow_clip_sweep_FL_FR.jpg, elbow_ingame_closeup_amsa_vs_fix7.jpg.
- OPEN: the in-game close-up does NOT yet match AMSA's framing (idle arm hangs, elbow at the HUD edge), and it shows mail plus flat plate pieces on the
  upper arm under the pauldron in game; needs a review before this is called fixed. At e0 a 2-3 cm mail band (the crease) still shows at the inner elbow.
  The couter apex has a pinched highlight; the wing reads as a plain disc; raw shards at the elbow back still show at 130 deg. Gauntlet polish not done.

## Elbow round 2 + gauntlet polish (fix8, game WIP 17a86031, model md5 063063ca)
- Round-1 culprit (in game, elbow2_culprit_fix6_vs_fix7.jpg, same frame/camera): the round-1 filler ring sat INSIDE the raw Tripo mail patch in the
  rerebrace gap, so the ragged mail poked through it, and its UVs ping-ponged inside one 0.023-UV clean atlas patch, so it read as a flat grey slab.
  Not the restored shells or the sleeve.
- Built (elbow2.py on gauntlet_v4 output; verify5 PASS: nodes/skins/IBMs/clips byte-identical; prims 0/2 keep positions/UVs, only whole raw islands
  dropped: 1445 of 49554 tris in prim 0, 77 of 983 in prim 2 (the ragged gap mail + the raw couter/wing islands under the new couter); weights changed
  only on right-forearm verts): two shingled rerebrace lames from the elbow up under the strap (rolled beads), a round domed couter (no pole pinch) with a
  medial ridge and flared rolled rim, a heart-shaped wing with 5 radiating flutes and a rolled edge, the inner-elbow gusset; own material gideon_elbow
  with a generated steel texture (his atlas plate colour through the game's steel-pass transform, mottle, scratches, grime).
- Gauntlet v4: 8 mm domed knuckle studs, 2 dorsal cuff rivets, fingertip dome caps, texture wear (grime, more scratches, worn flecks).
- Checks: volume (skin21, all clips) r mid 99.0 / wrist 99.8, l 96.1 / 99.7, elbow crease 84.3 %; elbow grid e0/90/130 + twist +-30 x facing/FL/FR,
  culling on/off (elbow2_grid_cull_on/off.jpg): no holes; clip sweep 6 clips x 3 frames x FL/FR: no new poke-through; whole-body gate A (gate_a.py) ran.
- In game (elbow2_ingame_idle_fix6_fix7_fix8.jpg): the upper arm under the pauldron now reads as plate down to the elbow; a sliver of mail stays at
  the torso side.
- OPEN: in Blender (no steel pass) the new plates look greener than the raw atlas (the steel-pass tint baked in); the wing reads a bit clover-like;
  the middle finger-lame tubes are still open seen end-on in a fist (only the tips are capped); a 2-3 cm mail band at the joint at e0; raw shards remain
  outside the couter cone; the stagger close-up crops the elbow at the frame edge (HUD can't be hidden in guardian_look without a code change).

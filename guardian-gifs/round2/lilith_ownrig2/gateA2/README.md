# Lilith, gate A2 (rig r63; r64 is the same rig with the left raise cap at 85), before any clip

The sheets are laid out as in gate A: one per bone, rest first, then each pose. The rows are front, back, side and game camera, 700 px a tile.

New in A2:
- Every sheet is posed with her hands as the clips will hold the props. The right hand is closed round the staff. The left holds the book by the spine, thumb on one cover and fingers on the other. Only the `fingers` sheets show open hands.
- The `upperleg` sheets gain a fwd 30 pose.
- The numbers on each tile (worst edge stretch, edges past 2.2x) still only point at where to look.

Each `before_after_N_*.jpg` page has rig r41 (gate A) on the top row and rig r63 below, in the same pose and camera per column.

## The coordinator's five points

### 1. Wrists, hands and props (`before_after_1_wrists_hands_props.jpg`)

**(a) Wraps.** `_wrap_conform` builds each wrap from her own wrist, sector by sector and along the band, sitting 2–6 mm over the skin. It closes onto the skin at both ends, so there is no rim to look into. Its span now covers the join (-7.5 cm to +3 cm).
- r41: the wrap stood 2.5 cm off a 2.8 cm wrist.

**(b) Flaps.** The flaps were the old wrist's flared skin, plus the old hand's base past the wrap. Both are cut away: 54–55 vertices a side, and the bare-wrist cut is now 1.2 cm.

**(c) Hose bend.** The left forearm carried up to 72 % of the hand's weight 9 cm above the wrist. `limb_core` now ends the hand's weight at the wrist; what the trunk held goes to the arm's own bones, never the hand.
- Columns 4 vs 4 (extend 35 front): the bend is at the wrist.

**(d) Book.** `fit_book.py` solves the book's slot from the hand itself:
- spine across the palm, at the web of the hand;
- thumb on the far cover, fingers on the near cover;
- finger curl 0.50 and thumb curl 1.20, with the pads 8.8 cm apart round a 7.8 cm book.

The grip is `rig_a_grip.BOOK` (`gmoves.book_hold`). mob_models now reads: book pos [0.0069, 0.0259, -0.0146], rot [-7.39, 103.24, 3.05].

**(d) Staff.** The right hand is closed (`gmoves.fingers` 1.0) round the shaft in every sheet.

### 2. Left shoulder (`before_after_2_left_shoulder.jpg`)

The pink patch was the shoulder's own skin dome rising through a still mantle. Three changes:
- `mantle_on_shoulders` (left side): the mantle over the shoulder takes the weights of the arm's skin under it, shoulder dome included, eased in from the neck. Its rim is eased into the bodice, while the mantle on the shoulder stays.
- `sleeve_geo`: the sleeve's head rides the shoulder skin (deltoid and collarbone), not the whole upper arm.
- `paint_lining`: on the sleeved side, the skin under the sleeve and mantle is painted the robe's shadowed purple. Where a gap opens it reads as the inside of her clothes.

Left raise cap: **85**, per the coordinator. The sheet under the sleeve still shows from fwd 90 (side row, fwd 90 / fwd 110 / up 140).

### 3. Right armhole (`before_after_3_right_armhole.jpg`)

The cavity was a concave pocket of the robe, baked beige. Its trunk vertices (not the arm's) are pushed out onto a convex side of her ribs: an ellipsoid round her chest (`LINING["ribs"]`). The pocket is painted in her own skin tone, so the opening shows a body side.

Still visible:
- the pocket's rim as a darker edge;
- some of the old dark texture strokes, which read as rib shading.

The cap's torn strips now hang from the rim on a drape bone, `capdrape.r` (helpers_drive turns it 80 % of the way toward the ground, at most 120°). Where a strip is sewn to the robe below, the droop fades out over 5 rings of edges.

### 4. Underskirt and legs (`before_after_4_underskirt_legs.jpg`)

**(a) Flat rectangles.** These were a few huge flat quads, 15x the median face. Every face over 0.0025 between heights 0.15 and 1.25 is cut in four, twice (`subdivide_big_faces`), and the rectangles are gone.

**(b) Leg through the skirt.**
- The gown follows the legs more: leg share 0.75, shin share 0.55 (was 0.65 / 0.30).
- At hip forward 30 the leg stays under the underskirt.
- At hip forward 45 the shin still comes through the front.
- Cap: **hip forward 30**.
- The page's last pair is r41 fwd 45 against r63 fwd 30.

### 5. Caps

Head turn 25 and left forearm roll 60 are kept, as accepted.

## Sheet by sheet: what I looked at in each row

- **00_hips, 01_spine, 02_chest**
  - Front: belt, herbs and pouch stay on the belt.
  - Side: the robe's back follows the bend.
  - Game: shoulders and bodice.
  - Chest twist ±25 numbers point to the front of the right armpit (x20 on a 4 mm edge). In the front and game rows I see no tear there; the bodice folds.
- **03_head**
  - Front: nod and up keep the hood on the head.
  - At turn 45 the hair lying on her chest stays put and strands cross the cheek (cap 25).
  - Back: the hood's back follows.
- **04_shoulder_l, 09_shoulder_r**
  - Front and back: the mantle rises with the collarbone's lift.
  - Side: no gap at the top of the shoulder.
- **05_upperarm_l**
  - Front: the sleeve rises with the arm and its hanging cloth stays under the arm.
  - Side and game, fwd 60 / fwd 90 / out 90: no pink patch. Small shadowed gaps at the front of the shoulder show as dark cloth.
  - Side, fwd 90 and above: the seam under the sleeve draws a sheet down to her side (cap 85).
- **10_upperarm_r**
  - Front, fwd 60 to 110: round shoulder cap, armpit valley, chest and bodice still (as accepted in gate A).
  - Side: her rib-side skin fills the armhole, and the cap's strips hang down.
  - Back: one strip hangs from the cap's back.
- **06_lowerarm_l**
  - Elbow 90/140: the sleeve's back panel hangs under the raised forearm.
  - Roll ±80: the wrist opening of the sleeve tears (cap 60).
- **11_lowerarm_r, 12_hand_r**
  - Front and side: the forearm keeps its girth.
  - The wrap sits on the wrist, closed at both ends.
  - The hand is closed round the staff.
- **07_hand_l**
  - Front: the book in the hand, thumb across the far cover.
  - Side: fingers on the near cover.
  - Game: hand round the spine.
  - Flex and extend bend at the wrist.
- **08_fingers_l, 13_fingers_r**
  - Each finger curls on its own three joints, and the thumb crosses the palm.
  - Numbers x9–10 are the short fingertip edges.
- **14_upperleg_l, 18_upperleg_r**
  - Front and side: at fwd 30 the leg stays under the gown.
  - At fwd 45 the shin comes through the front (cap 30).
  - Back 25 and out 25: no rectangles.
- **15/19_lowerleg, 16/20_foot, 17/21_toes**
  - Knee 60/100: the gown swings with the shin (light grey is the underskirt's own texture, also at rest).
  - Feet and toes move alone.
- **99_zz_combined**
  - Both arms overhead and up-and-in are beyond the caps; the left sleeve sheet shows there.
  - Both fwd 90 is at the left's limit.
  - Squat: the gown folds over the knees.

## Caps in the rig (r64 joint_caps; r64 is r63 rebuilt with the left cap 85, the mesh and weights the same)

- shoulder raise: 115 right, **85 left**
- shoulder back: 30
- elbow: 140
- forearm roll: 80 right, 60 left
- wrist: 35
- hip forward: **30**
- hip back: 25
- hip out: 25
- knee: 100
- arm in: 30
- arm across: 0
- head turn: 25

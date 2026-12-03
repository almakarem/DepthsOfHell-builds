# Lilith gate A5, shoulder round 3 (r110)

shoulder_field "l" is kept unchanged. Everything below is on tripo-rigs and merged into lilith-short-sleeve.
The pictures are LIL_SHORT unless a file says otherwise.

## 1. Sleeve-tube lining by the elbow (`1_elbow_lining_marked.jpg`)

- New switch `cuff_lining` (rig_a inner_lining). The sleeve's tube from the elbow down used to be lined whole. Now only
  the tube faces you can see from the cuff are lined whole. A face counts as seen when a straight line from a ring of
  points in the cuff's mouth (round the wrist, between forearm and sleeve) reaches its inside unblocked.
  - Seen-from-cuff faces: 558 on the long sleeve, 385 on the short one.
  - The rest of the tube follows the normal lining rules and the audit's list.
- `lining_audit.py`: the left cuff's opening box now reaches up to the elbow (z < 1.56 instead of 1.49).
- The page shows the lining in marker green (gate LINING_MARK), top r104, bottom r107. The specks at the back of the
  elbow at elbow 90 and 140 are gone. The green left at the cuff is the opening, as intended.
- Getting the count to 0 also took three faces round the collar (item 2) and two rounds of merging the remaining marked
  faces into `lilith_lining_exclude.json` (217 -> 284 faces, four rounds). Most of those faces were already showing in r101. They are
  the inner robe on her chest front by the hair lock, seen at the sleeve page's across 30 and up 85.

Lining audit, px outside openings (views front, back, side, lside, game, top; the elbow is now part of the cuff's opening):

| | r101 | r104 | r110 (final) |
|---|---|---|---|
| long, full gate set | 753 | 557 | 1 |
| long, shoulder + sleeve pages | 247 | 220 | 1 |
| short, full gate set | | | 0 |
| short, shoulder + sleeve pages | | | 0 |

The long sleeve's last two single pixels are both on the trunk (one face per pixel):
- (0.013, 0.097, 1.908), at the back of her neck;
- (-0.094, -0.057, 1.877), on her right collar.

Each round of merging uncovers the next face behind the one excluded. I stopped at 1 px, because the long sleeve is
parked unless AMSA picks it. The final glbs are r110 (long, in assets) and r110s. The pictures were rendered on r107 and
r107s, which have the same weights; r110 differs from them only in the faces on the audit's list.

## 2. Hood rim at the front hair lock (`2_hood_rim_fwd90_3x.jpg`)

What pulled it: a few small pieces of the hood's rim by the hair lock. rigid_bits pins each small piece whole to its
nearest big vertex. Here that vertex was the shoulder skin under the hood, so the pieces carried 41-45 % deltoid, 8-9 %
each of the upper arm and its twist, and 5 % collarbone. This was the same in r101. It was not the field's edge, and not
the hair lock's root.

The fix is `collar_free`, part of the shoulder_field switch and run after the twigs are re-pinned. The hood's rim and the
collar above 10 cm over the joint, medial of the cap, and not sleeve or arm now carry head, neck and chest only. That
moved 45.5 arm weight off 292 vertices.

That cloth had been left unlined as the arm's, so it stays unlined (`f.no_lining`). Lined, it showed past the cap's top.

- Worst stretched edge near the shoulder at fwd 90: r104 x27.8 at (0.202, -0.079, 1.93); r107 x18.6.
- The new worst is a 0.6 mm edge in the hair lock's root at (0.178, -0.108, 1.861), which moves 1 cm.
- On the page, the 3x crops are centred on the rim point: front, side and game at fwd 90, r104 on top.
  - Front: the rim is hidden behind the book.
  - Game: the spike at the rim becomes a small notch.

## 3. The dark bits on the short r104 row

- **fwd 90 front (`3a_fwd90_front_dark_bits.jpg`).** I could not match the given tile pixels exactly: at
  x 330-350, y 300-330 of the 700 px tile there is only the book. These are the dark pieces I found in that tile, with
  PICK:
  - **A, the grey sheet under the forearm:** the sleeve's back panel by the elbow. Its rest position is (0.25-0.26,
    0.08-0.11, 1.47-1.49), with about 90 % lower arm from sleeve_geo. It lies outside the field (0.33 m from the joint)
    and is unchanged. It comes forward with the forearm.
  - **B, the dark marks low on her chest:** the robe's own painted tears. They carry chest and spine only, so they
    barely move.
- **out 85 front wedge and out 85 game upper-sleeve patch (`3b_out85_painted_tear_rest_vs_pose.jpg`).** This is one
  painted dark tear in Tripo's texture, on the mantle at the front of the armpit, rest position (0.24, -0.09, 1.64). It
  is dark at rest and is only stretched in the pose.
  - PICK: the faces under the circles share vertex 11911 at rest and in the pose (front: faces 21193 and 21196; game:
    faces 14129 and 18129).
  - The page shows the rest tile beside the pose tile, from the front and from the game camera.

## Also checked

- **out 85 side, a dark dot at the hood's base:** PICK hits hood cloth (face 17401, chest 0.8, head 0.2), not the void.
  It is a dark texel, not a hole.
- **Armhole near-black in the side tiles, r104 -> r107 (short):** across 30 183 -> 164, out 85 2892 (same), and the
  rest unchanged (0 / 68 / 0 / 54).
- **Tests:** guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians,
  guardian_clips and clip_events all pass with the long r110 in assets.

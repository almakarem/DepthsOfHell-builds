# Malakar's own rig, proof 4 (after review 3)

No clips are installed. The two re-keyed clips exist only in the tool: `gmoves_c1.py`.

## Hands

**Source mesh**
- The CC0 "Hand - Realistic" by Dan Ulrich, from Blender Studio's Human Base Meshes bundle v1.4.1. Downloaded with AMSA's OK.
- The licence text is in `tools/character_fit/assets/hand_realistic_cc0.LICENSE.txt` and in `packaging/CREDITS.txt`.

**Fit**
- Cut at the wrist; the cuff hides the join.
- Scaled 1.62× to the size of his own Tripo hands: wrist to middle fingertip is 0.325 rig units.
- Thickened 12% across and 18% through the palm for his build.
- The left hand is the right one mirrored.

**Texture**
- The median colour of his own forearm skin.
- Multiplied by an ambient-occlusion bake of the hand (knuckles, creases, webbing).
- Nails mixed paler.

**Bones** (`.l` and `.r`): `index_1..3`, `middle_1..3`, `ring_1..3`, `pinky_1..3`, `thumb_1..3`.
- Each bone's local Z points out of the palm, so a turn about +X closes the finger.
- With these names the game's HandGrip does not attach. His clips key the fingers themselves: `gmoves.fingers`, angles in `rig_a_grip.py`.

**Grip**
- Fingers 72/95/55, thumb 70/40/30.
- The haft passes through the closed fist's hollow, across the palm at the base of the fingers (`rig_a.slot_fist`).

## Re-keyed clips

Both are inside every cap (`keys/angles.txt`).

**Shoulder-carry idle**
- The axe rests on his right shoulder, his fist closed round the haft.
- Right wrist 18°, roll 26°.

**Chop**
- The wind-up and the top frame carry the axe over his right shoulder, both fists by his right ear, elbows out, face clear from the game camera.
- No edge roll on the wind-up; forearm roll is held under 80 by `gmoves.limit_roll`.
- The blow's stance is shortened to his leg caps.
- Top frame: shoulder raise 88°, wrist 7°.

## Fixes

- **Cuffs:** their modelled lids are opened, so each is an open ring with his wrist running through it.
- **Skin shading:** the Tripo custom split normals are cleared, so skin shades smooth.
- **Knee rod:** faces drawn past 3x at the leg caps are opened.

## Files

- `hands/hand_<side>_<open|closed>_<view>.jpg`: each hand open, and closed on a haft of the axe's radius. Views: along the haft, back of hand, fingertips, palm side. 700 px.
- `keys/`: the idle (`malakar_idle__0.0`) and the chop top (`malakar_chop__0.29`). Front, back, side and game camera, 700 px:
  - the right shoulder and armpit: `<key>__<view>.jpg`;
  - each hand on the haft: `<key>__hand_<side>__<view>.jpg`;
  - `angles.txt`.
- `cuffs/`: each cuff at rest, looking down the forearm and from the side and front.
- `walk/`: stride extremes at the leg caps. Front, back, side and game camera.

## Known

- The cuff band is now a thin ring: its thickness was part of the removed lid. A few stud stumps remain on the band's rim.
- A thin dark line shows where the kept wrist skin meets the cuff, on the back of the hand.
- At the chop top the left arm reaches across his chest to the haft. The face stays clear from the game camera.

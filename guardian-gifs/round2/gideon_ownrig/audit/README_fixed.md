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

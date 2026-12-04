Lilith r144 (build r159.glb, scratchpad ls/w9/r159.glb)
=======================================================
Installed as `assets/characters/guardians/lilith/lilith_tripo.glb`.

Folder
------
- `sheets/`: all 27 gate A sheets of r159 (JPG q90); `png/`: the same as PNG, with report.json and report_pages.json.
- `diff/`: tile-by-tile diffs against r143 (gateA9_r143/png), with `changed_tiles.json`.
- `crops_rig/`: every changed region at full size, r143 | r144.
  - A separate full-size pass covered every page (`crops_rig_review.json`). It was run on r156, the build before the hem-slit fix; see item 1.
- `death/`: the NEW death clip (lc/final.glb, lilith-clips 192f227), f85/90/95/100/110/125/143, front, side, back and game at 3x (ortho 0.77, on the right thigh), r143 and r144.
- `knees/`: the knee check on lc/final.glb, with `README.md`, `review.json` and the 3x pages.
- `la159.json`, `la159p.json`: the lining audit data.

1. Death f90 bare thighs
------------------------
Her robe has no hinged panels and no kilt bones. Her robe is `robe_on_legs`: each robe vertex is shared between the hips and the legs by weight. So `helpers_drive.kilt` does not touch her, and nothing was changed there.

What the "bare thighs" are:
- On the new death she lies on her side. The world side camera then looks at her body from in front and below, the direction (0.07, 0.74, 0.67) in her hips' frame.
- So it looks up under the robe's front, which hung back with the hips, and sees the thighs' undersides.
- Front, side and back views in her body's own frame show the robe covering her (w10/d2.jpg).

Change (rig_a.py `robe_on_legs`, FEAT kilt `front_leg` = (0.0, 0.08, 0.97, 0.85, 0.85)):
- The robe's front rides the thighs: its share of the legs rises from 0.75 to 0.97 in front of the hips' line.
- The front hem over the knees takes the shins (0.85), so it folds down round them.
- The back's hem rides the shins too (0.85). Her calf no longer comes out past the robe's back edge at twigs f67.
  - This share is kept off the back's middle, between the legs. There the two shins had pulled the back apart, and open_tears cut a slit up it (r156's slit; fixed from r157 on).

Result (`death/death_f85-143_r144_3x.jpg` against `_r143_3x.jpg`):
- f95 to f143 from the side: the thighs are covered by the robe's front. Only the knees and shins show below its hem.
- f85 is mid-fall. The robe's side flap still lifts off part of the thigh.

2. Knee check on the new clips
------------------------------
See `knees/README.md`.

3. Minors
---------
Done:
- Rubber-hose right elbow: FEAT `elbow_band` {"r": 0.045}, the elbow blend narrowed from +/-8 cm to +/-4.5 cm on the bare right arm. The bent elbow keeps a point (11_lowerarm_r elbow 90/140 side; 10_upperarm_r).
- Dark block in the right palm: FEAT `thumb_web` {"r": 0.5}.
  - Cause: 59 palm vertices by the thumb's root carried up to 0.25 of thumb_2, so the staff grip's thumb curl folded the palm in.
  - Change: their thumb_2 share now goes half to thumb_1 and half to the hand.
  - Result: the block is lighter or gone (91_wrist_r rest/flex front). A smaller jagged crease stays at the thumb's root in the game views.

Not done in r144:
- the left cuff pinch at wrist flex 35;
- the chest-bend sleeve slivers;
- the toe facets and the ankle seam;
- the facets under the left arm at fwd 80;
- the faint sleeve shard by the left forearm in the death.

New minor in r144: at knee 60 (15/19 lowerleg c2 side), a dark hem tatter now lies stretched flat across the shin where the skin used to show in front of the skirt.

4. Checks
---------
See the end of this file.

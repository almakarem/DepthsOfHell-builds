# Whole Knight run 3: gauntlets, couter audit, elbow rim, laces, option (d)

Build b20g = rig_a mob_wk -> sleeve.py -> tools/mob_tripo/wk_cuff_to_forearm.py -> gauntlet_v4.py (STEEL_PRIM=0 SLEEVE_PRIM=2, hands.png from the glb).
Tris: 105,086 = body 54k + CC0 glove 8k + sleeves 3.2k + gauntlet plates 39.9k. The plates are Gideon's gauntlet_v4 as it is; they cost as much as the whole decimated body. To get the mob back near 65k, the lame rings/angles in gauntlet_v4 need thinning.

- gauntlets/: gauntlet_v4 steel plates on the CC0 hands. These are lofted lames, rigid per finger bone; the CC0 hand is repainted as a dark leather glove underneath.
  - At the game camera they read as steel gauntlets (flail_options, all four).
  - Close-up only: in the fist the knuckle/back-of-hand plates crumple into flaps (fist_closeup.jpg). I made the articulation lames rigid instead of 50/50 and it changed nothing, so I left it at Gideon's v4. A single-finger middle or ring curl makes a hollow loop (same x6.4 as before the gauntlets).
  - Wrist/finger gate: hand flex/extend 35 max x5.5 (3 edges), fist x4.2, fingers x6.4. No gap between cuff and vambrace.
- Cuff bits: no body or sleeve vertices sat on the right hand. The right vambrace's long cuff is on wrist.r, which is the forearm's roll carrier; the hand bends below it, so the cuff already stays rigid. The left side had 52 body + 74 sleeve vertices on the hand; they moved to forearm_tw.l (wk_cuff_to_forearm.py). The audit's noncc0_past_wrist now counts the gauntlet plates as non-CC0, which is an artefact of the audit.
- Audit "about 115 cm2 per upper arm": real. rig_a's contact_cut had opened 39 faces of the couter domes (8 cm triangles), each 3 cm off the raw (couter_raw_vs_b18s.jpg). Gideon's audit found the same, so it is now off for the WK.
  - Right couter: fixed.
  - Left couter: 137 cm2 still 2.5-3.5 cm flatter than the raw on its back face, by the cloak. Something else does this on the left only; not found. Close-up only (couter_raw_vs_b20g.jpg).
  - The audit's new 203 / 379 cm2 on the pauldron island is the trimmed hidden rerebrace run (next item), by design.
- Elbow "cut rims": the reviewer's open dark tube under the couter at elbow 90-140 was the rerebrace (dark upper-arm tube). It ran on inside the vambrace to 15-16 cm below the elbow, all of it on the upper arm.
  - rig_a trim_upper_tubes drops that hidden run (35 / 30 vertices). See elbow_before_trim_b19.jpg vs elbow_after_trim_b20g.jpg.
  - A small mail strip still shows under the couter at elbow 90-140; it reads as mail.
  - The open vambrace rim shows only at elbow 140, past the 130 cap.
- Laces: every seam lace now rides the cloak's spring bones (cloak_riders box).
- gateA_run3/: full gate A on b20g with sword right + mace left; report.json. Caps unchanged.
  - Reviewer (independent): gauntlets fail close-up (the fist flaps above). The calf still shows through the cloak at spring swing-back 30, as before.
  - Inside the caps: no prop-to-helm hits, no cut tube ends, laces stay on.

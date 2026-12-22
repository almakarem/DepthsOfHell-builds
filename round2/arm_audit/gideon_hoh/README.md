# Arm audit, phase 1: gideon_hoh

**Verdict: REFERENCE (calibration) + 2 findings**

Known-good reference used to calibrate these tools. Reproduced: right-arm wrist gate (wj2) groundstorm 73 frames (the documented exemption) and 0 in every other clip; elbow_gate PASS; snaps 0 over the limits with event windows. New, because the left arm was never gated before: rapture L total 112 / joint 39 (71f), shieldthrow L 1f. New CAP metric: swordcombo R is inverted for 34 frames (f55-73).

## Fix plan (phase 2; nothing is re-keyed in phase 1)

- swordcombo R f52-75: with the holy sword, the arm folds across the chest on an inverted hinge. At az 45 the couter/pauldron crumples at f58-63; at az 0 it reads as an arm across the chest. Upper-arm roll / elbow re-key (strip: gideon_hoh_swordcombo_r_strip_f052-073.jpg).
- rapture L f95-125: the shield is held out with the wrist turned 112. The gauntlet cuff narrows at close-up; at the game camera it reads as a raised shield. Re-key the shield hand (k19 regrip) or run a forearm_twist pass on L.
- walk/run/thunderstep R cap 60-64 at flex 133-145 reads natural: about 60 is the visual threshold, which is why CAP is reported and not gated.

## Limits used

- Elbow (§18), at flex>110: wrap-minus-idle <=60, forearm own roll <=60, no band flip >15/frame. CAP (new, reported, not gated):
  the angle of the elbow's bend plane from the rest hinge about the upper arm (0 natural, 180 inverted/hyperextended);
  flagged at |cap|>60 with flex>110, and counted as inverted when |cap|>120 with flex>30.
- Wrist (§19), only while the hand holds a prop: total pronation <=85, joint roll <=30, flex <=40, deviation <=25.
  A hand is empty once its slot is scaled away, or once a death clip's drop starts (whichever of the drop event or the slot leaving the hand comes first).
- Hand snaps: hand-vs-forearm turn per 60 fps frame <=15 outside strike windows, <=30 inside ([hit-0.20, hit+0.10], [whoosh-0.10, +0.10]), never >45.
- Every frame of every clip at 60 fps. The rests of the clips and the rig are identical, so the FK is what the game plays.

## Sheets

Each sheet shows: top, close-ups at 1024 px (along the elbow bend axis; from the game camera direction), with yellow bones, a green natural elbow apex and a red actual apex;
bottom, the game camera (ortho, 38 deg pitch, z8 scale) at az 0 and az 45 toward the arm, as in-game pixels x2.8. `*_contact.jpg` has every shot in one image; `*_strip_*.jpg` are frame-by-frame strips.

- [gideon_hoh_groundstorm_r_f104.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon_hoh/gideon_hoh_groundstorm_r_f104.jpg)
- [gideon_hoh_rapture_contact.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon_hoh/gideon_hoh_rapture_contact.jpg)
- [gideon_hoh_rapture_l_f100.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon_hoh/gideon_hoh_rapture_l_f100.jpg)
- [gideon_hoh_rapture_l_f120.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon_hoh/gideon_hoh_rapture_l_f120.jpg)
- [gideon_hoh_swordcombo_r_f058.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon_hoh/gideon_hoh_swordcombo_r_f058.jpg)
- [gideon_hoh_swordcombo_r_f063.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon_hoh/gideon_hoh_swordcombo_r_f063.jpg)
- [gideon_hoh_swordcombo_r_strip_f052-073.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon_hoh/gideon_hoh_swordcombo_r_strip_f052-073.jpg)
- [gideon_hoh_walk_r_f036.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon_hoh/gideon_hoh_walk_r_f036.jpg)

## Flagged rows

```
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
gideon_hoh_groundstorm       r    98    0 |    38    -7     0     0    0    0 |    56   117    38    29   73 |    30    0    0    0 | WRIST 73f
gideon_hoh_javelin           r    84    0 |    20    -7     0     0    0    1 |    25    72    38    23    0 |    28    0    0    0 | CAP 0/1
gideon_hoh_rapture           l    92    0 |    30    -2     0     0    0    0 |    39   112    21    32   71 |     6    0    0    0 | WRIST 71f
gideon_hoh_run               r   136   22 |     2     2     1     0   64    0 |    11    29     8    14    0 |     6    0    0    0 | CAP 16/0
gideon_hoh_shieldthrow       l    93    0 |    24    -2     0     0    0    0 |    32    66    39    20    1 |    12    0    0    0 | WRIST 1f
gideon_hoh_swordcombo        r   127    2 |    16     5     8     0    9   34 |    28    80    38    23    0 |    29    0    0    0 | CAP 0/34
gideon_hoh_thunderstep       r   145   67 |     7     7    10     0   62    0 |    17    49    20    18    0 |    14    0    0    0 | CAP 3/0
gideon_hoh_walk              r   133   29 |     2     2     1     0   60    0 |    12    30     9    16    0 |     1    0    0    0 | CAP 1/0
```

## Full table (every clip and arm)

```
== gideon_hoh  sides ['l', 'r']  held {'r': ['gideon_hoh_hammer.glb', 'gideon_hoh_sword.glb', 'gideon_hoh_spear.glb'], 'l': ['gideon_hoh_shield.glb']}  idle wrap base {'l': 2.1, 'r': 7.1}  clip/rig rest diffs 0
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
gideon_hoh_catch             l    60    0 |     5    -2     0     0    0    0 |     8    23     6    18    0 |     6    0    0    0 | PASS
gideon_hoh_catch             r   111    2 |    22    18     8     0    4    0 |    28    80    38    23    0 |    12    0    0    0 | PASS
gideon_hoh_combo             l    57    0 |    14    -2     0     0    0    0 |    20    57    14    18    0 |    15    0    0    0 | PASS
gideon_hoh_combo             r    97    0 |    18    -7     0     0    0    0 |    28    80    38    23    0 |    12    0    0    0 | PASS
gideon_hoh_death             l    43    0 |    -0    -2     0     0    0    0 |     2     7     6    15    0 |     1    0    0    0 | PASS
gideon_hoh_death             r    88    0 |    -2    -7     0     0    0    0 |     7    19     7    14    0 |     1    0    0    0 | PASS
gideon_hoh_empty             l     5    0 |    -2    -2     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | PASS
gideon_hoh_empty             r     5    0 |    -7    -7     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | PASS
gideon_hoh_groundstorm       l    99    0 |    -0    -2     0     0    0    0 |     3     7     7    16    0 |     4    0    0    0 | PASS
gideon_hoh_groundstorm       r    98    0 |    38    -7     0     0    0    0 |    56   117    38    29   73 |    30    0    0    0 | WRIST 73f
gideon_hoh_heaven            l    53    0 |     2    -2     0     0    0    0 |     5    15    15    18    0 |     5    0    0    0 | PASS
gideon_hoh_heaven            r   137   99 |    18    18     8     0   54    0 |    28    80    38    23    0 |    27    0    0    0 | PASS
gideon_hoh_hit               l    86    0 |     2    -2     0     0    0    0 |     5    14    13    14    0 |     5    0    0    0 | PASS
gideon_hoh_hit               r    88    0 |    11    -7     0     0    0    0 |    23    64    21    16    0 |     7    0    0    0 | PASS
gideon_hoh_idle              l    43    0 |     0    -2     0     0    0    0 |     3     7     7    15    0 |     0    0    0    0 | PASS
gideon_hoh_idle              r    86    0 |     0    -7     0     0    0    0 |     9    23     5    15    0 |     0    0    0    0 | PASS
gideon_hoh_javelin           l    78    0 |     6    -2     0     0    0    0 |    10    29     8    17    0 |     4    0    0    0 | PASS
gideon_hoh_javelin           r    84    0 |    20    -7     0     0    0    1 |    25    72    38    23    0 |    28    0    0    0 | CAP 0/1
gideon_hoh_lunge             l    88    0 |     3    -2     0     0    0    0 |     6    16    11    20    0 |     6    0    0    0 | PASS
gideon_hoh_lunge             r    57    0 |     0    -7     0     0    0    0 |     6    16    34    19    0 |    13    0    0    0 | PASS
gideon_hoh_parry             l    53    0 |     4    -2     0     0    0    0 |     7    20     5    17    0 |     4    0    0    0 | PASS
gideon_hoh_parry             r    30    0 |    -3    -7     0     0    0    0 |     5    14     8    14    0 |     0    0    0    0 | PASS
gideon_hoh_prayer            l    85    0 |     0    -2     0     0    0    0 |     3     8     7    19    0 |     5    0    0    0 | PASS
gideon_hoh_prayer            r   107    0 |    15    -7     0     0    0    0 |    22    64    30    19    0 |    13    0    0    0 | PASS
gideon_hoh_rain              l    97    0 |    21    -2     0     0    0    0 |    29    83    21    18    0 |     9    0    0    0 | PASS
gideon_hoh_rain              r   112    3 |    15     6     8     0   51    0 |    28    80    38    19    0 |    13    0    0    0 | PASS
gideon_hoh_rapture           l    92    0 |    30    -2     0     0    0    0 |    39   112    21    32   71 |     6    0    0    0 | WRIST 71f
gideon_hoh_rapture           r    97    0 |    15    -7     0     0    0    0 |    28    80    25    17    0 |     3    0    0    0 | PASS
gideon_hoh_run               l    88    0 |     1    -2     0     0    0    0 |     4    10     5    15    0 |     3    0    0    0 | PASS
gideon_hoh_run               r   136   22 |     2     2     1     0   64    0 |    11    29     8    14    0 |     6    0    0    0 | CAP 16/0
gideon_hoh_shieldthrow       l    93    0 |    24    -2     0     0    0    0 |    32    66    39    20    1 |    12    0    0    0 | WRIST 1f
gideon_hoh_shieldthrow       r   127   23 |    14     1     8     0   59    0 |    22    64    22    19    0 |    13    0    0    0 | PASS
gideon_hoh_stagger           l    61    0 |    14    -2     0     0    0    0 |    20    58    11    19    0 |    11    0    0    0 | PASS
gideon_hoh_stagger           r   139   34 |     7     7     8     0   41    0 |    17    48    34    23    0 |    12    0    0    0 | PASS
gideon_hoh_swordcombo        l    83    0 |    16    -2     0     0    0    0 |    22    64    14    18    0 |    10    0    0    0 | PASS
gideon_hoh_swordcombo        r   127    2 |    16     5     8     0    9   34 |    28    80    38    23    0 |    29    0    0    0 | CAP 0/34
gideon_hoh_throw             l    62    0 |     3    -2     0     0    0    0 |     6    18    21    18    0 |     7    0    0    0 | PASS
gideon_hoh_throw             r   150   34 |    13    11     6     0   58    0 |    25    71    25    17    0 |    13    0    0    0 | PASS
gideon_hoh_thunderstep       l    65    0 |     7    -2     0     0    0    0 |    11    32    12    18    0 |     8    0    0    0 | PASS
gideon_hoh_thunderstep       r   145   67 |     7     7    10     0   62    0 |    17    49    20    18    0 |    14    0    0    0 | CAP 3/0
gideon_hoh_walk              l    75    0 |     1    -2     0     0    0    0 |     3     9     6    15    0 |     2    0    0    0 | PASS
gideon_hoh_walk              r   133   29 |     2     2     1     0   60    0 |    12    30     9    16    0 |     1    0    0    0 | CAP 1/0
```

Columns: flex = max elbow flex; n110 = frames at flex>110; wrap / w110 = wrap minus idle (max / at flex>110); flip = band step; own = forearm roll;
cap = max |cap| at flex>110; inv = inverted frames; joint / total / wflex / wdev = max wrist values while held; nWf = wrist-failing frames;
snap = max hand turn per frame; nO / nI = frames over the limit outside / inside strike windows; n45 = frames >45.

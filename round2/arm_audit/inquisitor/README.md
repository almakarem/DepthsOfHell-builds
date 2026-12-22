# Arm audit, phase 1: inquisitor

**Verdict: MINOR (widest spread; the idle grip fails)**

Brand R, shackle L; L is clean. The brand hand carries a deviation of about 34 even in idle (limit 25), so every brand clip fails deviation: idle 192f, walk 84f, run 48f, shackle 90f and more. That is a grip offset, not an animation fault. Larger: verdict R total 131 / joint 52 (139f), where the wrist between the cuff and the hand looks thin and twisted at close-up; roar R total 107 (130f); brand R 97 (51f); chains R inverted for 97 frames (cap 138) with joint 45. At the game camera the brand reads as held; the hand is small.

## Fix plan (phase 2; nothing is re-keyed in phase 1)

- One k19-style regrip for all R clips: rotate the hand about 10-15 deg radially and counter-rotate handslot.r so the brand keeps its line. This clears the idle/walk/run deviation in one change.
- forearm_twist pass (forearm_tw unkeyed) for verdict R (joint 52), chains R (45), roar R (28 / total 107).
- chains R CAP (97 inverted frames, arms raised): upper-arm roll re-key, or exemption after a strip check. chains L: 17 inverted frames.
- Snaps: confess R 37 inside a window (f58-60); roar R 30 at f1-2 (crossfade); pyre R f139-143 and verdict R f89-93 are sustained 16-20/frame swings (ease, or add whoosh windows).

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

- [inquisitor_brand_r_f030.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_brand_r_f030.jpg)
- [inquisitor_chains_l_f089.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_chains_l_f089.jpg)
- [inquisitor_chains_r_f103.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_chains_r_f103.jpg)
- [inquisitor_confess_r_f059.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_confess_r_f059.jpg)
- [inquisitor_confess_r_f156.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_confess_r_f156.jpg)
- [inquisitor_contact_0.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_contact_0.jpg)
- [inquisitor_contact_1.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_contact_1.jpg)
- [inquisitor_death_r_f013.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_death_r_f013.jpg)
- [inquisitor_heat_r_f042.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_heat_r_f042.jpg)
- [inquisitor_hit_r_f009.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_hit_r_f009.jpg)
- [inquisitor_idle_r_f067.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_idle_r_f067.jpg)
- [inquisitor_pyre_r_f037.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_pyre_r_f037.jpg)
- [inquisitor_pyre_r_f141.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_pyre_r_f141.jpg)
- [inquisitor_roar_r_f002.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_roar_r_f002.jpg)
- [inquisitor_roar_r_f102.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_roar_r_f102.jpg)
- [inquisitor_run_r_f005.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_run_r_f005.jpg)
- [inquisitor_shackle_r_f043.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_shackle_r_f043.jpg)
- [inquisitor_splash_r_f076.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_splash_r_f076.jpg)
- [inquisitor_verdict_r_f085.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_verdict_r_f085.jpg)
- [inquisitor_verdict_r_f091.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_verdict_r_f091.jpg)
- [inquisitor_walk_r_f047.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/inquisitor/inquisitor_walk_r_f047.jpg)

## Flagged rows

```
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
inquisitor_brand             r    74    0 |    41   -25     0     0    0    0 |    18    97    25    36   51 |    17    0    0    0 | WRIST 51f
inquisitor_chains            l   120   27 |    12    12     2     0  124   17 |     0    21    20    10    0 |     5    0    0    0 | CAP 27/17
inquisitor_chains            r   123   90 |    40    40     6     0  138   97 |    45    70     4    38   93 |    10    0    0    0 | CAP 90/97 WRIST 93f
inquisitor_confess           r    46    0 |    23   -25     0     0    0    0 |    12    69    10    34   53 |    37    0    2    0 | WRIST 53f SNAP
inquisitor_death             r    31    0 |     1   -25     0     0    0    0 |    12    42     0    34    9 |     4    0    0    0 | WRIST 9f
inquisitor_heat              r    41    0 |    36   -25     0     0    0    0 |    12    86    10    34   25 |     5    0    0    0 | WRIST 25f
inquisitor_hit               r    30    0 |    -0   -25     0     0    0    0 |    12    42     1    35   31 |     5    0    0    0 | WRIST 31f
inquisitor_idle              r    32    0 |     0   -25     0     0    0    0 |    12    42     0    34  192 |     0    0    0    0 | WRIST 192f
inquisitor_pyre              r    84    0 |    31   -25     0     0    0    0 |    16    83    37    44   78 |    20    2    0    0 | WRIST 78f SNAP
inquisitor_roar              r    41    0 |    40   -25     0     0    0    0 |    28   107    42    41  130 |    30    2    0    0 | WRIST 130f SNAP
inquisitor_run               r    42    0 |     0   -25     0     0    0    0 |    12    42     3    35   48 |     0    0    0    0 | WRIST 48f
inquisitor_shackle           r    40    0 |     0   -25     0     0    0    0 |    13    43     9    37   90 |     8    0    0    0 | WRIST 90f
inquisitor_splash            r    67    0 |     5   -25     0     0    0    0 |    16    42    27    35   42 |     9    0    0    0 | WRIST 42f
inquisitor_verdict           r    30    0 |    40   -25     0     0    0    0 |    52   131     9    39  139 |    20    1    0    0 | WRIST 139f SNAP
inquisitor_walk              r    32    0 |    -0   -25     0     0    0    0 |    12    42     0    33   84 |     0    0    0    0 | WRIST 84f
```

## Full table (every clip and arm)

```
== inquisitor  sides ['l', 'r']  held {'r': ['inquisitor_brand.glb'], 'l': ['inquisitor_shackle.glb']}  idle wrap base {'l': 4.4, 'r': 24.5}  clip/rig rest diffs 0
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
inquisitor_brand             l    43    0 |    -0    -4     0     0    0    0 |     0     5    20    10    0 |     5    0    0    0 | PASS
inquisitor_brand             r    74    0 |    41   -25     0     0    0    0 |    18    97    25    36   51 |    17    0    0    0 | WRIST 51f
inquisitor_chains            l   120   27 |    12    12     2     0  124   17 |     0    21    20    10    0 |     5    0    0    0 | CAP 27/17
inquisitor_chains            r   123   90 |    40    40     6     0  138   97 |    45    70     4    38   93 |    10    0    0    0 | CAP 90/97 WRIST 93f
inquisitor_confess           l    77    0 |    -0    -4     0     0    0    0 |     0     5    20    10    0 |     5    0    0    0 | PASS
inquisitor_confess           r    46    0 |    23   -25     0     0    0    0 |    12    69    10    34   53 |    37    0    2    0 | WRIST 53f SNAP
inquisitor_death             l    45    0 |     4    -4     0     0    0    0 |     2     5    21    18    0 |     2    0    0    0 | PASS
inquisitor_death             r    31    0 |     1   -25     0     0    0    0 |    12    42     0    34    9 |     4    0    0    0 | WRIST 9f
inquisitor_heat              l    43    0 |    -0    -4     0     0    0    0 |     0     5    20    10    0 |     5    0    0    0 | PASS
inquisitor_heat              r    41    0 |    36   -25     0     0    0    0 |    12    86    10    34   25 |     5    0    0    0 | WRIST 25f
inquisitor_hit               l    58    0 |    -0    -4     0     0    0    0 |     0     5    20    10    0 |     0    0    0    0 | PASS
inquisitor_hit               r    30    0 |    -0   -25     0     0    0    0 |    12    42     1    35   31 |     5    0    0    0 | WRIST 31f
inquisitor_idle              l    49    0 |     0    -4     0     0    0    0 |     0     5    20    10    0 |     0    0    0    0 | PASS
inquisitor_idle              r    32    0 |     0   -25     0     0    0    0 |    12    42     0    34  192 |     0    0    0    0 | WRIST 192f
inquisitor_pyre              l    73    0 |     4    -4     0     0    0    0 |     0    10    20    10    0 |     5    0    0    0 | PASS
inquisitor_pyre              r    84    0 |    31   -25     0     0    0    0 |    16    83    37    44   78 |    20    2    0    0 | WRIST 78f SNAP
inquisitor_roar              l    43    0 |    -0    -4     0     0    0    0 |     0     5    20    10    0 |     5    0    0    0 | PASS
inquisitor_roar              r    41    0 |    40   -25     0     0    0    0 |    28   107    42    41  130 |    30    2    0    0 | WRIST 130f SNAP
inquisitor_run               l    68    0 |    -1    -4     0     0    0    0 |     0     5    20    10    0 |     1    0    0    0 | PASS
inquisitor_run               r    42    0 |     0   -25     0     0    0    0 |    12    42     3    35   48 |     0    0    0    0 | WRIST 48f
inquisitor_shackle           l    57    0 |    -0    -4     0     0    0    0 |     0     5    20    10    0 |     1    0    0    0 | PASS
inquisitor_shackle           r    40    0 |     0   -25     0     0    0    0 |    13    43     9    37   90 |     8    0    0    0 | WRIST 90f
inquisitor_splash            l    54    0 |    -0    -4     0     0    0    0 |     0     5    20    10    0 |     5    0    0    0 | PASS
inquisitor_splash            r    67    0 |     5   -25     0     0    0    0 |    16    42    27    35   42 |     9    0    0    0 | WRIST 42f
inquisitor_verdict           l    81    0 |     1    -4     0     0    0    0 |     0     6    20    10    0 |     5    0    0    0 | PASS
inquisitor_verdict           r    30    0 |    40   -25     0     0    0    0 |    52   131     9    39  139 |    20    1    0    0 | WRIST 139f SNAP
inquisitor_walk              l    54    0 |     0    -4     0     0    0    0 |     0     6    20    10    0 |     1    0    0    0 | PASS
inquisitor_walk              r    32    0 |    -0   -25     0     0    0    0 |    12    42     0    33   84 |     0    0    0    0 | WRIST 84f
```

Columns: flex = max elbow flex; n110 = frames at flex>110; wrap / w110 = wrap minus idle (max / at flex>110); flip = band step; own = forearm roll;
cap = max |cap| at flex>110; inv = inverted frames; joint / total / wflex / wdev = max wrist values while held; nWf = wrist-failing frames;
snap = max hand turn per frame; nO / nI = frames over the limit outside / inside strike windows; n45 = frames >45.

# Arm audit, phase 1: abbess

**Verdict: MINOR (close-up only)**

The crozier is in the right hand and the bell in the left. The elbows are clean except bell L, which is inverted for 29 frames (cap -164 at flex 47); the raised bell arm is in a sleeve and reads natural at the game camera. The wrist fails are mostly deviation on the crozier hand. At the game camera the crozier sits in the hand and the sleeves hide the forearms. hook R f44 (total 99) shows an open, splayed hand on the overhead shaft; that reads at close-up only.

## Fix plan (phase 2; nothing is re-keyed in phase 1)

- Crozier hand re-key (k19-style regrip; straighten the wrist, keep the shaft line): sink R (dev 48, 84 frames, total 83), flood R (dev 37, 21f), hook R (total 99, 13f; close the fingers on the shaft at f40-50), baptism R (dev 26, 6f), vespers R (dev 26, 12f).
- Bell hand: small deviation re-key, vespers L (dev 30, 33f) and bellall L (flex/dev 28, 10f).
- hook R hand turn of 29 deg/frame outside a window (3 frames, f51-53). In world space it is a sustained 24-37 deg/frame swing over 7 frames, not a pop: add a whoosh event or ease it.
- bell L CAP inverted (29f): exemption candidate (in a sleeve, reads natural).
- forearm_twist pass: not needed for the look (sleeves). forearm_tw is unkeyed; idle wrap base R 12.

## Notes

- Death clips are excluded: both props leave the hands at t=0.08 / 0.20 s (slot keys), before the drop events at 0.48 / 0.53 s.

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

- [abbess_baptism_r_f066.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/abbess/abbess_baptism_r_f066.jpg)
- [abbess_bell_l_f023.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/abbess/abbess_bell_l_f023.jpg)
- [abbess_bellall_l_f049.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/abbess/abbess_bellall_l_f049.jpg)
- [abbess_contact.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/abbess/abbess_contact.jpg)
- [abbess_flood_r_f093.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/abbess/abbess_flood_r_f093.jpg)
- [abbess_hook_r_f044.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/abbess/abbess_hook_r_f044.jpg)
- [abbess_hook_r_f053.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/abbess/abbess_hook_r_f053.jpg)
- [abbess_sink_r_f016.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/abbess/abbess_sink_r_f016.jpg)
- [abbess_vespers_l_f079.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/abbess/abbess_vespers_l_f079.jpg)
- [abbess_vespers_r_f103.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/abbess/abbess_vespers_r_f103.jpg)

## Flagged rows

```
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
abbess_baptism               r    68    0 |    -0   -12     0     0    0    0 |     5    49    19    26    6 |     4    0    0    0 | WRIST 6f
abbess_bell                  l    69    0 |     3    -0     0     0    0   29 |     3     5    19    19    0 |     3    0    0    0 | CAP 0/29
abbess_bellall               l    69    0 |     7    -0     0     0    0    0 |     8     8    28    28   10 |     6    0    0    0 | WRIST 10f
abbess_flood                 r    68    0 |     4   -12     0     0    0    0 |    10    70    18    37   21 |     8    0    0    0 | WRIST 21f
abbess_hook                  r    79    0 |    15   -12     0     0    0    0 |    21    99    20    23   13 |    29    3    0    0 | WRIST 13f SNAP
abbess_sink                  r    68    0 |     7   -12     0     0    0    0 |     7    83    18    48   84 |     4    0    0    0 | WRIST 84f
abbess_vespers               l    69    0 |     7    -0     0     0    0    0 |     8     8    26    30   33 |     7    0    0    0 | WRIST 33f
abbess_vespers               r    68    0 |     1   -12     0     0    0    0 |    17    49    18    26   12 |     1    0    0    0 | WRIST 12f
```

## Full table (every clip and arm)

```
== abbess  sides ['l', 'r']  held {'r': ['abbess_crozier.glb'], 'l': ['abbess_bell.glb']}  idle wrap base {'l': 0.0, 'r': 12.3}  clip/rig rest diffs 0
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
abbess_baptism               l    69    0 |     2    -0     0     0    0    0 |     2     2    21    23    0 |     3    0    0    0 | PASS
abbess_baptism               r    68    0 |    -0   -12     0     0    0    0 |     5    49    19    26    6 |     4    0    0    0 | WRIST 6f
abbess_bell                  l    69    0 |     3    -0     0     0    0   29 |     3     5    19    19    0 |     3    0    0    0 | CAP 0/29
abbess_bell                  r    68    0 |    -0   -12     0     0    0    0 |     1    49    18    12    0 |     0    0    0    0 | PASS
abbess_bellall               l    69    0 |     7    -0     0     0    0    0 |     8     8    28    28   10 |     6    0    0    0 | WRIST 10f
abbess_bellall               r    68    0 |    -0   -12     0     0    0    0 |     1    49    18    14    0 |     2    0    0    0 | PASS
abbess_death                 l    73    0 |     6    -0     0     0    0    0 |     0     0    18    14    0 |     4    0    0    0 | PASS
abbess_death                 r    72    0 |     1   -12     0     0    0    0 |     1    49    17     6    0 |     5    0    0    0 | PASS
abbess_flood                 l    71    0 |     4    -0     0     0    0    0 |     5     5    21    25    0 |     4    0    0    0 | PASS
abbess_flood                 r    68    0 |     4   -12     0     0    0    0 |    10    70    18    37   21 |     8    0    0    0 | WRIST 21f
abbess_hit                   l    69    0 |     0    -0     0     0    0    0 |     0     0    18    14    0 |     0    0    0    0 | PASS
abbess_hit                   r    68    0 |    -0   -12     0     0    0    0 |     1    49    18    14    0 |     7    0    0    0 | PASS
abbess_hook                  l    69    0 |     0    -0     0     0    0    0 |     0     0    18    14    0 |     0    0    0    0 | PASS
abbess_hook                  r    79    0 |    15   -12     0     0    0    0 |    21    99    20    23   13 |    29    3    0    0 | WRIST 13f SNAP
abbess_idle                  l    72    0 |     0    -0     0     0    0    0 |     0     0    18    14    0 |     0    0    0    0 | PASS
abbess_idle                  r    69    0 |     0   -12     0     0    0    0 |     1    49    17     7    0 |     0    0    0    0 | PASS
abbess_rise                  l    71    0 |     2    -0     0     0    0    0 |     2     2    21    15    0 |     1    0    0    0 | PASS
abbess_rise                  r    68    0 |     5   -12     0     0    0    0 |     5    67    18    23    0 |     6    0    0    0 | PASS
abbess_roar                  l    69    0 |     3    -0     0     0    0    0 |     3     3    24    16    0 |     3    0    0    0 | PASS
abbess_roar                  r    68    0 |    -0   -12     0     0    0    0 |     1    49    18    15    0 |     2    0    0    0 | PASS
abbess_run                   l    73    0 |    -0    -0     0     0    0    0 |     0     0    18    14    0 |     0    0    0    0 | PASS
abbess_run                   r    65    0 |    -0   -12     0     0    0    0 |     1    49    18    13    0 |     0    0    0    0 | PASS
abbess_sink                  l    69    0 |     3    -0     0     0    0    0 |     3     3    20    20    0 |     3    0    0    0 | PASS
abbess_sink                  r    68    0 |     7   -12     0     0    0    0 |     7    83    18    48   84 |     4    0    0    0 | WRIST 84f
abbess_splash                l    69    0 |     0    -0     0     0    0    0 |     0     0    18    14    0 |     0    0    0    0 | PASS
abbess_splash                r    68    0 |     6   -12     0     0    0    0 |     6    72    18    25    0 |     9    0    0    0 | PASS
abbess_vespers               l    69    0 |     7    -0     0     0    0    0 |     8     8    26    30   33 |     7    0    0    0 | WRIST 33f
abbess_vespers               r    68    0 |     1   -12     0     0    0    0 |    17    49    18    26   12 |     1    0    0    0 | WRIST 12f
abbess_walk                  l    73    0 |     0    -0     0     0    0    0 |     0     0    18    14    0 |     0    0    0    0 | PASS
abbess_walk                  r    70    0 |    -0   -12     0     0    0    0 |     1    50    17     7    0 |     0    0    0    0 | PASS
```

Columns: flex = max elbow flex; n110 = frames at flex>110; wrap / w110 = wrap minus idle (max / at flex>110); flip = band step; own = forearm roll;
cap = max |cap| at flex>110; inv = inverted frames; joint / total / wflex / wdev = max wrist values while held; nWf = wrist-failing frames;
snap = max hand turn per frame; nO / nI = frames over the limit outside / inside strike windows; n45 = frames >45.

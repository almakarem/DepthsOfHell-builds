# Arm audit, phase 1: aria

**Verdict: CLEAN**

Both hands are empty, so the wrist is reported but not gated. One elbow flag: claws R, cap 76 at flex 126 for 17 frames. The render shows a raised clawing hand with the elbow out to the side; it is natural at close-up and at the game camera.

## Fix plan (phase 2; nothing is re-keyed in phase 1)

- None. claws R CAP is an exemption candidate.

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

- [aria_claws_r_f019.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/aria/aria_claws_r_f019.jpg)
- [aria_contact.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/aria/aria_contact.jpg)

## Flagged rows

```
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
aria_claws                   r   126   17 |     5     5     1     0   76    0 |    11    11    17    40   22 |     6    0    0    0 | (empty) CAP 17/0
```

## Full table (every clip and arm)

```
== aria  sides ['l', 'r']  held {}  idle wrap base {'l': 4.7, 'r': 4.5}  clip/rig rest diffs 0
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
aria_charm                   l   125   49 |     1     1     1     0   25    0 |     7     7    16     9    0 |     5    0    0    0 | (empty) PASS
aria_charm                   r   125   45 |     2     2     1     0   24    0 |     8     8    17     9    0 |     3    0    0    0 | (empty) PASS
aria_claws                   l    97    0 |     1    -5     0     0    0    0 |     6     6    16    31   16 |     6    0    0    0 | (empty) PASS
aria_claws                   r   126   17 |     5     5     1     0   76    0 |    11    11    17    40   22 |     6    0    0    0 | (empty) CAP 17/0
aria_death                   l    78    0 |    -1    -5     0     0    0    0 |     5     5    16     5    0 |     3    0    0    0 | (empty) PASS
aria_death                   r   114   28 |     2     2     0     0   35    0 |     7     7    16     5    0 |     3    0    0    0 | (empty) PASS
aria_gust                    l   125   20 |     1     1     0     0   35    0 |     7     7    32    29   24 |     5    0    0    0 | (empty) PASS
aria_gust                    r   122   25 |     1     1     0     0   33    0 |     7     7    34    28   15 |     5    0    0    0 | (empty) PASS
aria_heartbreak              l    98    0 |     1    -5     0     0    0    0 |     7     7    15     5    0 |     5    0    0    0 | (empty) PASS
aria_heartbreak              r    89    0 |    -1    -4     0     0    0    0 |     5     5    23    19    0 |     2    0    0    0 | (empty) PASS
aria_hit                     l   112    8 |     1     1     0     0    5    0 |     6     6    15     5    0 |     0    0    0    0 | (empty) PASS
aria_hit                     r   111    3 |    -1    -1     0     0    1    0 |     5     5    15     5    0 |     0    0    0    0 | (empty) PASS
aria_idle                    l    81    0 |     0    -5     0     0    0    0 |     5     5    15     5    0 |     0    0    0    0 | (empty) PASS
aria_idle                    r    87    0 |     0    -4     0     0    0    0 |     5     5    15     5    0 |     0    0    0    0 | (empty) PASS
aria_kiss                    l    82    0 |    -0    -5     0     0    0    0 |     5     5    15     5    0 |     5    0    0    0 | (empty) PASS
aria_kiss                    r   115   13 |    -1    -2     0     0   22    0 |     5     5    19    31   23 |     4    0    0    0 | (empty) PASS
aria_masquerade              l    91    0 |     3    -5     0     0    0    0 |     9     9    16    36   68 |    12    0    0    0 | (empty) PASS
aria_masquerade              r    91    0 |     3    -4     0     0    0    0 |     8     8    17    35   45 |     4    0    0    0 | (empty) PASS
aria_mirror                  l   117   18 |     3     3     2     0   39    0 |     9     9    16    39   41 |     8    0    0    0 | (empty) PASS
aria_mirror                  r   122   26 |     5     5     1     0   34    0 |    11    11    16    39   34 |     5    0    0    0 | (empty) PASS
aria_roar                    l   103    0 |     1    -5     0     0    0    0 |     7     7    15     5    0 |     5    0    0    0 | (empty) PASS
aria_roar                    r   103    0 |     2    -4     0     0    0    0 |     7     7    15     5    0 |     1    0    0    0 | (empty) PASS
aria_run                     l    88    0 |    -1    -5     0     0    0    0 |     4     4    15     5    0 |     0    0    0    0 | (empty) PASS
aria_run                     r    88    0 |    -1    -4     0     0    0    0 |     4     4    15     5    0 |     0    0    0    0 | (empty) PASS
aria_tail                    l    96    0 |    -1    -5     0     0    0    0 |     5     5    15     5    0 |     5    0    0    0 | (empty) PASS
aria_tail                    r    94    0 |     1    -4     0     0    0    0 |     6     6    15     5    0 |     0    0    0    0 | (empty) PASS
aria_walk                    l    78    0 |    -1    -5     0     0    0    0 |     5     5    15     5    0 |     0    0    0    0 | (empty) PASS
aria_walk                    r    78    0 |    -0    -4     0     0    0    0 |     5     5    15     5    0 |     0    0    0    0 | (empty) PASS
```

Columns: flex = max elbow flex; n110 = frames at flex>110; wrap / w110 = wrap minus idle (max / at flex>110); flip = band step; own = forearm roll;
cap = max |cap| at flex>110; inv = inverted frames; joint / total / wflex / wdev = max wrist values while held; nWf = wrist-failing frames;
snap = max hand turn per frame; nO / nI = frames over the limit outside / inside strike windows; n45 = frames >45.

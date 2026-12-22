# Arm audit, phase 1: gideon

**Verdict: CLEAN (sword R) / MINOR (shield L, hidden)**

Fight 1. The sword arm passes every gate in every clip (cap 0). Shield L: wrist joint 48 in lastrites (35 frames) and 66 in oath (25 frames). In both the hand is behind the shield at the game camera.

## Fix plan (phase 2; nothing is re-keyed in phase 1)

- Shield L: exemption candidate (hidden). Otherwise a forearm_twist pass on L for lastrites and oath.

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

- [gideon_contact.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon/gideon_contact.jpg)
- [gideon_lastrites_l_f039.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon/gideon_lastrites_l_f039.jpg)
- [gideon_oath_l_f128.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gideon/gideon_oath_l_f128.jpg)

## Flagged rows

```
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
gideon_lastrites             l    88    0 |    30    -2     0     0    0    0 |    48    28    39    24   35 |    10    0    0    0 | WRIST 35f
gideon_oath                  l    79    0 |    42    -2     0     0    0    0 |    66    29    20    24   25 |    11    0    0    0 | WRIST 25f
```

## Full table (every clip and arm)

```
== gideon  sides ['l', 'r']  held {'r': ['gideon_sword.glb'], 'l': ['gideon_shield.glb']}  idle wrap base {'l': 1.7, 'r': 0.9}  clip/rig rest diffs 0
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
gideon_block                 l    57    0 |    -1    -2     0     0    0    0 |     1     4     7    15    0 |     1    0    0    0 | PASS
gideon_block                 r    80    0 |    -0    -1     0     0    0    0 |     0     2    15    15    0 |     0    0    0    0 | PASS
gideon_charge                l    61    0 |     2    -2     0     0    0    0 |     5    13     7     8    0 |     2    0    0    0 | PASS
gideon_charge                r   114   38 |     3     3     0     0    0    0 |     0    15    15    15    0 |     0    0    0    0 | PASS
gideon_charge_hit            l    75    0 |     2    -2     0     0    0    0 |     6    16    10    20    0 |     4    0    0    0 | PASS
gideon_charge_hit            r   119   49 |     3     3     2     0    0    0 |     0    15    15    16    0 |     4    0    0    0 | PASS
gideon_consecrate            l   109    0 |     8    -2     0     0    0    0 |     0    29    39    23    0 |    10    0    0    0 | PASS
gideon_consecrate            r   112    4 |     7     7     0     0    0    0 |     0    29    38    24    0 |    10    0    0    0 | PASS
gideon_dawnarc               l    71    0 |     4    -2     0     0    0    0 |     9    25     8    16    0 |     3    0    0    0 | PASS
gideon_dawnarc               r   131   23 |     3     3     0     0    0    0 |     0    15    15    15    0 |     8    0    0    0 | PASS
gideon_fj_plant              l    65    0 |     2    -2     0     0    0    0 |     0    12    36    24    0 |     7    0    0    0 | PASS
gideon_fj_plant              r    99    0 |     6    -1     0     0    0    0 |     0    26    30    22    0 |     3    0    0    0 | PASS
gideon_hit                   l    65    0 |    -0    -2     0     0    0    0 |     2     4     5    14    0 |     1    0    0    0 | PASS
gideon_hit                   r    99    0 |     1    -1     0     0    0    0 |     0     8    12    15    0 |     1    0    0    0 | PASS
gideon_idle                  l    64    0 |     0    -2     0     0    0    0 |     3     5     4    11    0 |     0    0    0    0 | PASS
gideon_idle                  r    79    0 |     0    -1     0     0    0    0 |     0     3    15    15    0 |     0    0    0    0 | PASS
gideon_judgement             l    69    0 |    17    -2     0     0    0    0 |    28    28     8    24    0 |     6    0    0    0 | PASS
gideon_judgement             r   103    0 |     5    -1     0     0    0    0 |     0    22    15    21    0 |     6    0    0    0 | PASS
gideon_kneel                 l    92    0 |    18    -2     0     0    0    0 |    30    29    29    24    0 |    14    0    0    0 | PASS
gideon_kneel                 r   113    6 |     3     2     1     0    0    0 |     0    15    15    15    0 |     6    0    0    0 | PASS
gideon_lance                 l    73    0 |    13    -2     0     0    0    0 |    17    28    18    22    0 |     5    0    0    0 | PASS
gideon_lance                 r   123   49 |     5     4     1     0    0    0 |     0    23    18    15    0 |     5    0    0    0 | PASS
gideon_lastrites             l    88    0 |    30    -2     0     0    0    0 |    48    28    39    24   35 |    10    0    0    0 | WRIST 35f
gideon_lastrites             r   120   30 |     7     3     5     0    0    0 |     0    28    37    24    0 |     9    0    0    0 | PASS
gideon_leap                  l    64    0 |     5    -2     0     0    0    0 |     2    20     7    24    0 |     7    0    0    0 | PASS
gideon_leap                  r   138   45 |     7     7     7     0    0    0 |     0    29    39    24    0 |    13    0    0    0 | PASS
gideon_oath                  l    79    0 |    42    -2     0     0    0    0 |    66    29    20    24   25 |    11    0    0    0 | WRIST 25f
gideon_oath                  r   133   38 |     5     3     5     0    0    0 |     0    22    25    24    0 |    13    0    0    0 | PASS
gideon_parry                 l    62    0 |     6    -2     0     0    0    0 |     8    28    10    19    0 |     6    0    0    0 | PASS
gideon_parry                 r   108    0 |     3    -1     0     0    0    0 |     0    15    15    15    0 |     8    0    0    0 | PASS
gideon_riposte               l    66    0 |    11    -2     0     0    0    0 |    11    29     6    17    0 |     3    0    0    0 | PASS
gideon_riposte               r   121    4 |     3    -0     2     0    0    0 |     0    15    17    16    0 |     8    0    0    0 | PASS
gideon_riposte2              l    70    0 |     7    -2     0     0    0    0 |     0    26    18    24    0 |     3    0    0    0 | PASS
gideon_riposte2              r   153   28 |     7     7     3     0    0    0 |     0    29    36    24    0 |    10    0    0    0 | PASS
gideon_riposte_stance        l    18    0 |     4    -2     0     0    0    0 |     0    18     9    24    0 |     0    0    0    0 | PASS
gideon_riposte_stance        r   156   97 |     7     7     1     0    0    0 |     0    29    38    24    0 |     6    0    0    0 | PASS
gideon_risingdawn            l    65    0 |     7    -2     0     0    0    0 |     2    26    33    24    0 |     9    0    0    0 | PASS
gideon_risingdawn            r    95    0 |     7    -1     0     0    0    0 |     0    28    37    24    0 |    11    0    0    0 | PASS
gideon_run                   l    71    0 |    -1    -2     0     0    0    0 |     1     4     6    12    0 |     2    0    0    0 | PASS
gideon_run                   r    80    0 |     0    -1     0     0    0    0 |     0     4    15    15    0 |     1    0    0    0 | PASS
gideon_shieldwall            l    63    0 |    -1    -2     0     0    0    0 |     0     2     4     8    0 |     0    0    0    0 | PASS
gideon_shieldwall            r    81    0 |     7    -1     0     0    0    0 |     0    27    36    24    0 |     0    0    0    0 | PASS
gideon_shieldwall_bash       l    63    0 |     0    -2     0     0    0    0 |     0     6     7    10    0 |     1    0    0    0 | PASS
gideon_shieldwall_bash       r   145   25 |     7     7     5     0    0    0 |     0    29    39    24    0 |    13    0    0    0 | PASS
gideon_stagger               l    82    0 |     8    -2     0     0    0    0 |    10    28     9    24    0 |     5    0    0    0 | PASS
gideon_stagger               r    88    0 |     3    -1     0     0    0    0 |     0    15    15    15    0 |     6    0    0    0 | PASS
gideon_sunbrand              l    75    0 |     4    -2     0     0    0    0 |     2    16    23    24    0 |     3    0    0    0 | PASS
gideon_sunbrand              r   127   14 |     7     7     1     0    0    0 |     0    29    39    24    0 |     9    0    0    0 | PASS
gideon_sweep                 l    63    0 |     1    -2     0     0    0    0 |     2     8     4    11    0 |     1    0    0    0 | PASS
gideon_sweep                 r   115    9 |     7     7     2     0    0    0 |     0    29    38    24    0 |    13    0    0    0 | PASS
gideon_thrust                l    74    0 |     6    -2     0     0    0    0 |     2    22    37    24    0 |     6    0    0    0 | PASS
gideon_thrust                r   133   30 |     7     7     8     0    0    0 |     0    28    36    23    0 |    13    0    0    0 | PASS
gideon_turn                  l    62    0 |    -0    -2     0     0    0    0 |     2     4     4    12    0 |     0    0    0    0 | PASS
gideon_turn                  r    80    0 |    -1    -1     0     0    0    0 |     0     1    15    15    0 |     0    0    0    0 | PASS
gideon_vigil                 l   128    9 |     7     3     7     0    0    0 |     0    25    31    24    0 |    11    0    0    0 | PASS
gideon_vigil                 r   109    0 |     7    -1     0     0    0    0 |     0    26    15    22    0 |     9    0    0    0 | PASS
gideon_walk                  l    64    0 |     0    -2     0     0    0    0 |     3     5     4    12    0 |     1    0    0    0 | PASS
gideon_walk                  r    79    0 |     0    -1     0     0    0    0 |     0     3    15    15    0 |     0    0    0    0 | PASS
```

Columns: flex = max elbow flex; n110 = frames at flex>110; wrap / w110 = wrap minus idle (max / at flex>110); flip = band step; own = forearm roll;
cap = max |cap| at flex>110; inv = inverted frames; joint / total / wflex / wdev = max wrist values while held; nWf = wrist-failing frames;
snap = max hand turn per frame; nO / nI = frames over the limit outside / inside strike windows; n45 = frames >45.

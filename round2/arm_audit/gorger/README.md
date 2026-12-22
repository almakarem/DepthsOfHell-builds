# Arm audit, phase 1: gorger

**Verdict: MINOR**

Cleaver R, meat L. The left (meat) hand turns 30 + 30 deg at f5-7 in 9 attack clips (the same lead-in in each; inside the game's 0.15 s crossfade). roar R does the same at f0-1. forks R f90-91: snap 40 inside a strike window and a 1-frame band flip of 22. Wrist: belly R flex 41 / total 86 (6f), devour R dev 26 (11f). rats R is inverted for 27 frames with the cleaver raised; it reads natural.

## Fix plan (phase 2; nothing is re-keyed in phase 1)

- Meat hand lead-in (L, f4-8, 9 clips): re-key the shared lead-in to ease over 8+ frames. Cheap; mostly hidden by the crossfade.
- forks R f88-92: ease the hand turn (40 deg/frame) and the band step.
- belly R, devour R: small hand re-key (minor).
- rats R CAP: exemption candidate.
- Idle wrap base is about 25 (forearm_tw unkeyed); no wrap fail.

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

- [gorger_belly_l_f006.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_belly_l_f006.jpg)
- [gorger_belly_r_f063.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_belly_r_f063.jpg)
- [gorger_chop_l_f006.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_chop_l_f006.jpg)
- [gorger_club_l_f006.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_club_l_f006.jpg)
- [gorger_contact.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_contact.jpg)
- [gorger_devour_l_f006.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_devour_l_f006.jpg)
- [gorger_devour_r_f090.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_devour_r_f090.jpg)
- [gorger_feast_l_f006.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_feast_l_f006.jpg)
- [gorger_forks_l_f006.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_forks_l_f006.jpg)
- [gorger_forks_r_f090.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_forks_r_f090.jpg)
- [gorger_rats_l_f006.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_rats_l_f006.jpg)
- [gorger_rats_r_f122.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_rats_r_f122.jpg)
- [gorger_retch_l_f006.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_retch_l_f006.jpg)
- [gorger_roar_l_f006.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_roar_l_f006.jpg)
- [gorger_roar_r_f001.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/gorger/gorger_roar_r_f001.jpg)

## Flagged rows

```
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
gorger_belly                 l    71    0 |     2   -25     0     0    0    0 |     0    32    11     7    0 |    30    2    0    0 | SNAP
gorger_belly                 r    71    0 |    40   -25     0     0    0    0 |     8    86    41    12    6 |    11    0    0    0 | WRIST 6f
gorger_chop                  l    95    0 |     2   -25     0     0    0    0 |     0    32    11     7    0 |    30    2    0    0 | SNAP
gorger_club                  l    90    0 |     2   -25     0     0    0    0 |     0    32    11     7    0 |    30    2    0    0 | SNAP
gorger_devour                l    86    0 |     1   -25     0     0    0    0 |     0    31    11     7    0 |    30    2    0    0 | SNAP
gorger_devour                r    98    0 |    34   -25     0     0    0    0 |     7    71    28    26   11 |     8    0    0    0 | WRIST 11f
gorger_feast                 l    81    0 |     1   -25     0     0    0    0 |     0    31    11     7    0 |    30    2    0    0 | SNAP
gorger_forks                 l   111   10 |     1     1     1     0   18    0 |     0    31    11     7    0 |    30    2    0    0 | SNAP
gorger_forks                 r   121   57 |    31    14    22     0   15    0 |     0    68    11     7    0 |    40    0    2    0 | ELBOW[flip] 1f SNAP
gorger_rats                  l    84    0 |     2   -25     0     0    0    0 |     2    32    14    19    0 |    30    2    0    0 | SNAP
gorger_rats                  r   101    0 |    11   -25     0     0    0   27 |     1    43    12    11    0 |     8    0    0    0 | CAP 0/27
gorger_retch                 l    88    0 |     2   -25     0     0    0    0 |     0    32    11     7    0 |    30    2    0    0 | SNAP
gorger_roar                  l   101    0 |    29   -25     0     0    0    0 |     0    65    11     7    0 |    30    2    0    0 | SNAP
gorger_roar                  r    97    0 |    10   -25     0     0    0    0 |     1    41    14    16    0 |    30    2    0    0 | SNAP
```

## Full table (every clip and arm)

```
== gorger  sides ['l', 'r']  held {'r': ['gorger_cleaver.glb'], 'l': ['gorger_meat.glb']}  idle wrap base {'l': 24.7, 'r': 24.6}  clip/rig rest diffs 0
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
gorger_belly                 l    71    0 |     2   -25     0     0    0    0 |     0    32    11     7    0 |    30    2    0    0 | SNAP
gorger_belly                 r    71    0 |    40   -25     0     0    0    0 |     8    86    41    12    6 |    11    0    0    0 | WRIST 6f
gorger_brace                 l    56    0 |    -8   -25     0     0    0    0 |     0    20    11     7    0 |     0    0    0    0 | PASS
gorger_brace                 r    79    0 |     8   -25     0     0    0    0 |     1    39    14    13    0 |     0    0    0    0 | PASS
gorger_charge                l    80    0 |     0   -25     0     0    0    0 |     0    30    11     7    0 |     0    0    0    0 | PASS
gorger_charge                r    36    0 |    25   -25     0     0    0    0 |     0    60    11     7    0 |     0    0    0    0 | PASS
gorger_chop                  l    95    0 |     2   -25     0     0    0    0 |     0    32    11     7    0 |    30    2    0    0 | SNAP
gorger_chop                  r    70    0 |    27   -25     0     0    0    0 |     5    62    13    23    0 |    29    0    0    0 | PASS
gorger_club                  l    90    0 |     2   -25     0     0    0    0 |     0    32    11     7    0 |    30    2    0    0 | SNAP
gorger_club                  r    78    0 |    38   -25     0     0    0    0 |     1    77    21    13    0 |     6    0    0    0 | PASS
gorger_death                 l    74    0 |     2   -25     0     0    0    0 |     0    32    12     8    0 |     4    0    0    0 | PASS
gorger_death                 r    74    0 |     2   -25     0     0    0    0 |     0    31    11     8    0 |     4    0    0    0 | PASS
gorger_devour                l    86    0 |     1   -25     0     0    0    0 |     0    31    11     7    0 |    30    2    0    0 | SNAP
gorger_devour                r    98    0 |    34   -25     0     0    0    0 |     7    71    28    26   11 |     8    0    0    0 | WRIST 11f
gorger_feast                 l    81    0 |     1   -25     0     0    0    0 |     0    31    11     7    0 |    30    2    0    0 | SNAP
gorger_feast                 r    70    0 |     1   -25     0     0    0    0 |     0    32    11     7    0 |     3    0    0    0 | PASS
gorger_forks                 l   111   10 |     1     1     1     0   18    0 |     0    31    11     7    0 |    30    2    0    0 | SNAP
gorger_forks                 r   121   57 |    31    14    22     0   15    0 |     0    68    11     7    0 |    40    0    2    0 | ELBOW[flip] 1f SNAP
gorger_hit                   l    70    0 |    -0   -25     0     0    0    0 |     0    30    11     7    0 |     8    0    0    0 | PASS
gorger_hit                   r    70    0 |    38   -25     0     0    0    0 |     0    76    11     7    0 |    12    0    0    0 | PASS
gorger_idle                  l    95    0 |     0   -25     0     0    0    0 |     0    30    11     7    0 |     0    0    0    0 | PASS
gorger_idle                  r    73    0 |     0   -25     0     0    0    0 |     0    30    11     7    0 |     0    0    0    0 | PASS
gorger_rats                  l    84    0 |     2   -25     0     0    0    0 |     2    32    14    19    0 |    30    2    0    0 | SNAP
gorger_rats                  r   101    0 |    11   -25     0     0    0   27 |     1    43    12    11    0 |     8    0    0    0 | CAP 0/27
gorger_retch                 l    88    0 |     2   -25     0     0    0    0 |     0    32    11     7    0 |    30    2    0    0 | SNAP
gorger_retch                 r    88    0 |    18   -25     0     0    0    0 |     0    51    11     7    0 |     2    0    0    0 | PASS
gorger_roar                  l   101    0 |    29   -25     0     0    0    0 |     0    65    11     7    0 |    30    2    0    0 | SNAP
gorger_roar                  r    97    0 |    10   -25     0     0    0    0 |     1    41    14    16    0 |    30    2    0    0 | SNAP
gorger_walk                  l    76    0 |     0   -25     0     0    0    0 |     0    30    11     7    0 |     0    0    0    0 | PASS
gorger_walk                  r    78    0 |     5   -25     0     0    0    0 |     0    36    11     7    0 |     0    0    0    0 | PASS
```

Columns: flex = max elbow flex; n110 = frames at flex>110; wrap / w110 = wrap minus idle (max / at flex>110); flip = band step; own = forearm roll;
cap = max |cap| at flex>110; inv = inverted frames; joint / total / wflex / wdev = max wrist values while held; nWf = wrist-failing frames;
snap = max hand turn per frame; nO / nI = frames over the limit outside / inside strike windows; n45 = frames >45.

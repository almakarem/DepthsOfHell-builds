# Arm audit, phase 1: cerberus

**Verdict: MINOR**

Hound. Measured on the front-leg chain fleg -> fleg_fore -> fleg_paw -> fleg_toes; the upperarm/lowerarm chain is an unkeyed KayKit leftover. No props, so the paws are 'empty'. Elbow and wrap are clean (flex <=129, cap <=6). The only faults are paw snaps.

## Fix plan (phase 2; nothing is re-keyed in phase 1)

- Paw re-key (fleg_paw):
-   - run L f33-36 and rush L f35-38: a 2-frame paw curl at the loop end (world 75/8/74 and 90/0/68 deg);
-   - run R and rush R at f4-5: one 63-67 deg step;
-   - lap R f1-2: 45 deg.
-   run and rush loop, so this repeats every cycle. Strip: cerberus_run_l_strip_f032-036.jpg. At the game camera the paw is a few pixels, so this is minor; it is still the cheapest fix on the list.
- Smaller (15-31 deg/frame): maul L f12-13 (26/28), lap L f23 (31), hit R f0-2 and three L f5-7 (inside the 0.1-0.2 s crossfade), roar L f60, death R f21.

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

- [cerberus_contact.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_contact.jpg)
- [cerberus_death_r_f021.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_death_r_f021.jpg)
- [cerberus_hit_r_f001.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_hit_r_f001.jpg)
- [cerberus_lap_l_f024.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_lap_l_f024.jpg)
- [cerberus_lap_r_f002.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_lap_r_f002.jpg)
- [cerberus_maul_l_f013.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_maul_l_f013.jpg)
- [cerberus_roar_l_f061.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_roar_l_f061.jpg)
- [cerberus_run_l_f032.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_run_l_f032.jpg)
- [cerberus_run_l_f033.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_run_l_f033.jpg)
- [cerberus_run_l_f034.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_run_l_f034.jpg)
- [cerberus_run_l_f035.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_run_l_f035.jpg)
- [cerberus_run_l_f036.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_run_l_f036.jpg)
- [cerberus_run_l_strip_f032-036.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_run_l_strip_f032-036.jpg)
- [cerberus_run_r_f005.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_run_r_f005.jpg)
- [cerberus_rush_l_f038.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_rush_l_f038.jpg)
- [cerberus_rush_r_f005.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_rush_r_f005.jpg)
- [cerberus_three_l_f006.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/cerberus/cerberus_three_l_f006.jpg)

## Flagged rows

```
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
cerberus_death               r   119    6 |     1     1     0     1    5    0 |     0     1    60     0  101 |    15    1    0    0 | (empty) SNAP
cerberus_hit                 r    96    0 |     1    -0     0     0    0    0 |     0     1    55     0   11 |    18    3    0    0 | (empty) SNAP
cerberus_lap                 l   129   11 |     1     1     1     2    6    0 |     0     1    66     1   11 |    17    1    0    0 | (empty) SNAP
cerberus_lap                 r   129   12 |     1     1     1     2    6    0 |     0     1    62     1    9 |    47    1    1    1 | (empty) SNAP
cerberus_maul                l   110    0 |     1    -0     0     0    0    0 |     0     1    70     1   21 |    26    2    0    0 | (empty) SNAP
cerberus_roar                l    85    0 |     1    -0     0     0    0    0 |     0     1    55     0   15 |    17    3    0    0 | (empty) SNAP
cerberus_run                 l   129   15 |     1     1     1     2    6    0 |     0     1    68     1   12 |    75    2    0    1 | (empty) SNAP
cerberus_run                 r   129   15 |     1     1     1     2    6    0 |     0     1    65     1   10 |    65    2    0    1 | (empty) SNAP
cerberus_rush                l   129   15 |     1     1     1     2    6    0 |     0     1    66     1   13 |    74    2    0    1 | (empty) SNAP
cerberus_rush                r   129   15 |     1     1     1     2    6    0 |     0     1    63     1   11 |    61    2    0    1 | (empty) SNAP
cerberus_three               l    89    0 |     1    -0     0     0    0    0 |     0     1    55     0   14 |    16    1    0    0 | (empty) SNAP
```

## Full table (every clip and arm)

```
== cerberus  sides ['l', 'r']  held {}  idle wrap base {'l': 0.0, 'r': 0.0}  clip/rig rest diffs 0
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
cerberus_air                 l    43    0 |     0    -0     0     0    0    0 |     0     0    12     0    0 |     0    0    0    0 | (empty) PASS
cerberus_air                 r    43    0 |     0    -0     0     0    0    0 |     0     0    12     0    0 |     0    0    0    0 | (empty) PASS
cerberus_brace               l    91    0 |     0    -0     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | (empty) PASS
cerberus_brace               r    91    0 |     0    -0     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | (empty) PASS
cerberus_breath              l    88    0 |     1    -0     0     0    0    0 |     0     1    55     0   13 |    13    0    0    0 | (empty) PASS
cerberus_breath              r    73    0 |     0    -0     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | (empty) PASS
cerberus_death               l   129   91 |     1     1     0     2    6    0 |     0     1    60     0   93 |     4    0    0    0 | (empty) PASS
cerberus_death               r   119    6 |     1     1     0     1    5    0 |     0     1    60     0  101 |    15    1    0    0 | (empty) SNAP
cerberus_hit                 l   129   11 |     1     1     0     2    6    0 |     0     1    64     1   14 |    14    0    0    0 | (empty) PASS
cerberus_hit                 r    96    0 |     1    -0     0     0    0    0 |     0     1    55     0   11 |    18    3    0    0 | (empty) SNAP
cerberus_howl                l    75    0 |     0    -0     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | (empty) PASS
cerberus_howl                r    75    0 |     0    -0     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | (empty) PASS
cerberus_idle                l    58    0 |     0    -0     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | (empty) PASS
cerberus_idle                r    57    0 |     0    -0     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | (empty) PASS
cerberus_land                l   115   10 |     0     0     0     1    5    0 |     0     0    12     0    0 |     5    0    0    0 | (empty) PASS
cerberus_land                r   115   10 |     0     0     0     1    5    0 |     0     0    12     0    0 |     5    0    0    0 | (empty) PASS
cerberus_lap                 l   129   11 |     1     1     1     2    6    0 |     0     1    66     1   11 |    17    1    0    0 | (empty) SNAP
cerberus_lap                 r   129   12 |     1     1     1     2    6    0 |     0     1    62     1    9 |    47    1    1    1 | (empty) SNAP
cerberus_leap                l    89    0 |     0    -0     0     0    0    0 |     0     0    12     0    0 |     3    0    0    0 | (empty) PASS
cerberus_leap                r    89    0 |     0    -0     0     0    0    0 |     0     0    12     0    0 |     3    0    0    0 | (empty) PASS
cerberus_maul                l   110    0 |     1    -0     0     0    0    0 |     0     1    70     1   21 |    26    2    0    0 | (empty) SNAP
cerberus_maul                r    73    0 |     0    -0     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | (empty) PASS
cerberus_pounce              l   115   10 |     0     0     0     1    5    0 |     0     0    12     0    0 |     5    0    0    0 | (empty) PASS
cerberus_pounce              r   115   10 |     0     0     0     1    5    0 |     0     0    12     0    0 |     5    0    0    0 | (empty) PASS
cerberus_roar                l    85    0 |     1    -0     0     0    0    0 |     0     1    55     0   15 |    17    3    0    0 | (empty) SNAP
cerberus_roar                r    85    0 |     1    -0     0     0    0    0 |     0     1    55     0   15 |    14    0    0    0 | (empty) PASS
cerberus_run                 l   129   15 |     1     1     1     2    6    0 |     0     1    68     1   12 |    75    2    0    1 | (empty) SNAP
cerberus_run                 r   129   15 |     1     1     1     2    6    0 |     0     1    65     1   10 |    65    2    0    1 | (empty) SNAP
cerberus_rush                l   129   15 |     1     1     1     2    6    0 |     0     1    66     1   13 |    74    2    0    1 | (empty) SNAP
cerberus_rush                r   129   15 |     1     1     1     2    6    0 |     0     1    63     1   11 |    61    2    0    1 | (empty) SNAP
cerberus_snap                l    90    0 |     1    -0     0     0    0    0 |     0     1    55     0   14 |    14    0    0    0 | (empty) PASS
cerberus_snap                r    86    0 |     0    -0     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | (empty) PASS
cerberus_three               l    89    0 |     1    -0     0     0    0    0 |     0     1    55     0   14 |    16    1    0    0 | (empty) SNAP
cerberus_three               r    63    0 |     0    -0     0     0    0    0 |     0     0     0     0    0 |     0    0    0    0 | (empty) PASS
cerberus_walk                l   106    0 |     1    -0     0     0    0    0 |     0     1    55     0   13 |     6    0    0    0 | (empty) PASS
cerberus_walk                r    99    0 |     1    -0     0     0    0    0 |     0     1    55     0   13 |     6    0    0    0 | (empty) PASS
```

Columns: flex = max elbow flex; n110 = frames at flex>110; wrap / w110 = wrap minus idle (max / at flex>110); flip = band step; own = forearm roll;
cap = max |cap| at flex>110; inv = inverted frames; joint / total / wflex / wdev = max wrist values while held; nWf = wrist-failing frames;
snap = max hand turn per frame; nO / nI = frames over the limit outside / inside strike windows; n45 = frames >45.

# Arm audit, phase 1: evelyn_judged

**Verdict: MINOR, with one borderline pop (verdict R f63-65)**

Sword R, shield L. verdict R f63-65: the sword whips from behind the leg into the vertical plant in 2 frames (hand world turn 39 + 50; the elbow passes through the inverted hinge, cap -153 -> +155). At the game camera it reads as a fast plant (strip: evelyn_judged_verdict_r_strip_f061-066.jpg). Wrist totals of 95-116 (joint up to 38) are under the armour. The shield L CAP of 60-88 at flex 110 (most clips) is the shield brace with the elbow out: natural, and behind the shield.

## Fix plan (phase 2; nothing is re-keyed in phase 1)

- verdict R f58-70: re-key the swing into the plant over 6+ frames, with the elbow on its natural hinge (65 inverted frames).
- twohand R: 83 inverted frames, cap up to 173, snap 33 at f104. bound R: 34 inverted. lunge R: 34. sealslam R: 20. Upper-arm roll re-key, or exemption (armour) after a look at the strip.
- forearm_twist pass for the wrist totals: verdict R 116 (75f), roar R 109 (30f), twohand R 109 (21f), bound R 108 (25f), scales R 95 (31f).
- Shield L CAP: exemption (natural brace, hidden by the shield).
- Queued mesh fix (all_guardians_mesh_audit_plan): inner-elbow gusset, shared with Evelyn.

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

- [evelyn_judged_bound_l_f097.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_bound_l_f097.jpg)
- [evelyn_judged_bound_r_f025.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_bound_r_f025.jpg)
- [evelyn_judged_bound_r_f039.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_bound_r_f039.jpg)
- [evelyn_judged_contact_0.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_contact_0.jpg)
- [evelyn_judged_contact_1.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_contact_1.jpg)
- [evelyn_judged_crownbash_l_f030.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_crownbash_l_f030.jpg)
- [evelyn_judged_lunge_l_f089.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_lunge_l_f089.jpg)
- [evelyn_judged_lunge_r_f064.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_lunge_r_f064.jpg)
- [evelyn_judged_roar_l_f013.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_roar_l_f013.jpg)
- [evelyn_judged_roar_r_f031.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_roar_r_f031.jpg)
- [evelyn_judged_run_l_f011.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_run_l_f011.jpg)
- [evelyn_judged_rush_l_f020.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_rush_l_f020.jpg)
- [evelyn_judged_scales_l_f010.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_scales_l_f010.jpg)
- [evelyn_judged_scales_r_f073.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_scales_r_f073.jpg)
- [evelyn_judged_sealslam_l_f010.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_sealslam_l_f010.jpg)
- [evelyn_judged_sealslam_r_f058.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_sealslam_r_f058.jpg)
- [evelyn_judged_twohand_l_f078.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_twohand_l_f078.jpg)
- [evelyn_judged_twohand_r_f019.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_twohand_r_f019.jpg)
- [evelyn_judged_twohand_r_f092.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_twohand_r_f092.jpg)
- [evelyn_judged_twohand_r_f104.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_twohand_r_f104.jpg)
- [evelyn_judged_verdict_l_f146.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_verdict_l_f146.jpg)
- [evelyn_judged_verdict_r_f046.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_verdict_r_f046.jpg)
- [evelyn_judged_verdict_r_f061.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_verdict_r_f061.jpg)
- [evelyn_judged_verdict_r_f062.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_verdict_r_f062.jpg)
- [evelyn_judged_verdict_r_f063.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_verdict_r_f063.jpg)
- [evelyn_judged_verdict_r_f064.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_verdict_r_f064.jpg)
- [evelyn_judged_verdict_r_f065.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_verdict_r_f065.jpg)
- [evelyn_judged_verdict_r_f066.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_verdict_r_f066.jpg)
- [evelyn_judged_verdict_r_f122.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_verdict_r_f122.jpg)
- [evelyn_judged_verdict_r_strip_f061-066.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_verdict_r_strip_f061-066.jpg)
- [evelyn_judged_walk_l_f050.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn_judged/evelyn_judged_walk_l_f050.jpg)

## Flagged rows

```
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
evelyn_judged_bound          l   134   57 |     2     2     8     0   60    0 |     4    22    11     2    0 |     8    0    0    0 | CAP 1/0
evelyn_judged_bound          r   114   16 |    27    27     8     0   84   34 |    30   108    10    15   25 |    14    0    0    0 | CAP 16/34 WRIST 25f
evelyn_judged_crownbash      l   132   40 |     8     8    11     0   88    0 |     8    45    14     2    0 |    11    0    0    0 | CAP 23/0
evelyn_judged_lunge          l   133   55 |     1     1     6     0   71    0 |     4    19    11     2    0 |     6    0    0    0 | CAP 11/0
evelyn_judged_lunge          r    84    0 |    -0    -8     0     0    0   34 |     3    20    10    14    0 |     4    0    0    0 | CAP 0/34
evelyn_judged_roar           l   123  105 |     3     3     2     0   66    0 |     4    25    11     1    0 |     2    0    0    0 | CAP 5/0
evelyn_judged_roar           r   137   33 |    27    27     5     0   40    0 |    29   109    12    13   30 |     5    0    0    0 | WRIST 30f
evelyn_judged_run            l   112   27 |     2     1     1     0   72    0 |     4    23    11     2    0 |     2    0    0    0 | CAP 27/0
evelyn_judged_rush           l   118   37 |    -3    -3     0     0   71    0 |     1     6    12     2    0 |     0    0    0    0 | CAP 37/0
evelyn_judged_scales         l   132  125 |    -0    -1     1     0   77    0 |     3    14    11     1    0 |     1    0    0    0 | CAP 125/0
evelyn_judged_scales         r   115   29 |    27    27     5     0  116    0 |    15    95    10    10   31 |    25    0    0    0 | CAP 29/0 WRIST 31f
evelyn_judged_sealslam       l   134   48 |     9     9     7     0   70    0 |     8    47    15     2    0 |     7    0    0    0 | CAP 6/0
evelyn_judged_sealslam       r    89    0 |    21    -8     0     0    0   20 |    13    79    10    10    0 |     5    0    0    0 | CAP 0/20
evelyn_judged_twohand        l   131   46 |     3    -1     5     0   68    0 |     4    27    13     3    0 |     5    0    0    0 | CAP 2/0
evelyn_judged_twohand        r   150   53 |    26    26    14     0  173   83 |    32   109    11    13   21 |    33    2    1    0 | CAP 47/83 WRIST 21f SNAP
evelyn_judged_verdict        l   132   65 |    -0    -0     5     0   61    0 |     3    15    11     1    0 |     5    0    0    0 | CAP 1/0
evelyn_judged_verdict        r   139   98 |    26    26    12     0  150   65 |    38   116    11    11   75 |    50    0    2    1 | CAP 57/65 WRIST 75f SNAP
evelyn_judged_walk           l   111    8 |    -0    -3     1     0   72    0 |     2    15    11     1    0 |     2    0    0    0 | CAP 8/0
```

## Full table (every clip and arm)

```
== evelyn_judged  sides ['l', 'r']  held {'r': ['evelyn_sword.glb'], 'l': ['evelyn_judged_shield.glb']}  idle wrap base {'l': 4.7, 'r': 8.1}  clip/rig rest diffs 0
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
evelyn_judged_block          l   103    0 |     2    -5     0     0    0    0 |     3    21    13     1    0 |     1    0    0    0 | PASS
evelyn_judged_block          r   106    0 |     1    -8     0     0    0    0 |     4    24    12    19    0 |     2    0    0    0 | PASS
evelyn_judged_bound          l   134   57 |     2     2     8     0   60    0 |     4    22    11     2    0 |     8    0    0    0 | CAP 1/0
evelyn_judged_bound          r   114   16 |    27    27     8     0   84   34 |    30   108    10    15   25 |    14    0    0    0 | CAP 16/34 WRIST 25f
evelyn_judged_brace          l   105    0 |     1    -5     0     0    0    0 |     3    20    12     2    0 |     0    0    0    0 | PASS
evelyn_judged_brace          r    63    0 |     2    -8     0     0    0    0 |     3    26     9     6    0 |     0    0    0    0 | PASS
evelyn_judged_crownbash      l   132   40 |     8     8    11     0   88    0 |     8    45    14     2    0 |    11    0    0    0 | CAP 23/0
evelyn_judged_crownbash      r    96    0 |     2    -8     0     0    0    0 |     5    28    10    10    0 |     1    0    0    0 | PASS
evelyn_judged_death          l   107    0 |    -0    -5     0     0    0    0 |     2    15    12     1    0 |     2    0    0    0 | PASS
evelyn_judged_death          r    71    0 |    -0    -8     0     0    0    0 |     3    20    10    10    0 |     3    0    0    0 | PASS
evelyn_judged_hit            l   105    0 |     0    -5     0     0    0    0 |     2    16    11     1    0 |     0    0    0    0 | PASS
evelyn_judged_hit            r    96    0 |     4    -8     0     0    0    0 |     5    33    25    14    0 |     3    0    0    0 | PASS
evelyn_judged_idle           l   104    0 |     0    -5     0     0    0    0 |     3    16    11     1    0 |     0    0    0    0 | PASS
evelyn_judged_idle           r    73    0 |     0    -8     0     0    0    0 |     3    21    12    13    0 |     0    0    0    0 | PASS
evelyn_judged_listen         l   109    0 |    -0    -5     0     0    0    0 |     2    14    11     1    0 |     0    0    0    0 | PASS
evelyn_judged_listen         r    69    0 |    18    -8     0     0    0    0 |    11    71    10    10    0 |     5    0    0    0 | PASS
evelyn_judged_lunge          l   133   55 |     1     1     6     0   71    0 |     4    19    11     2    0 |     6    0    0    0 | CAP 11/0
evelyn_judged_lunge          r    84    0 |    -0    -8     0     0    0   34 |     3    20    10    14    0 |     4    0    0    0 | CAP 0/34
evelyn_judged_roar           l   123  105 |     3     3     2     0   66    0 |     4    25    11     1    0 |     2    0    0    0 | CAP 5/0
evelyn_judged_roar           r   137   33 |    27    27     5     0   40    0 |    29   109    12    13   30 |     5    0    0    0 | WRIST 30f
evelyn_judged_run            l   112   27 |     2     1     1     0   72    0 |     4    23    11     2    0 |     2    0    0    0 | CAP 27/0
evelyn_judged_run            r    85    0 |     2    -8     0     0    0    0 |     4    27     5     3    0 |     2    0    0    0 | PASS
evelyn_judged_rush           l   118   37 |    -3    -3     0     0   71    0 |     1     6    12     2    0 |     0    0    0    0 | CAP 37/0
evelyn_judged_rush           r    87    0 |     2    -8     0     0    0    0 |     4    28     1     0    0 |     0    0    0    0 | PASS
evelyn_judged_scales         l   132  125 |    -0    -1     1     0   77    0 |     3    14    11     1    0 |     1    0    0    0 | CAP 125/0
evelyn_judged_scales         r   115   29 |    27    27     5     0  116    0 |    15    95    10    10   31 |    25    0    0    0 | CAP 29/0 WRIST 31f
evelyn_judged_sealslam       l   134   48 |     9     9     7     0   70    0 |     8    47    15     2    0 |     7    0    0    0 | CAP 6/0
evelyn_judged_sealslam       r    89    0 |    21    -8     0     0    0   20 |    13    79    10    10    0 |     5    0    0    0 | CAP 0/20
evelyn_judged_twohand        l   131   46 |     3    -1     5     0   68    0 |     4    27    13     3    0 |     5    0    0    0 | CAP 2/0
evelyn_judged_twohand        r   150   53 |    26    26    14     0  173   83 |    32   109    11    13   21 |    33    2    1    0 | CAP 47/83 WRIST 21f SNAP
evelyn_judged_verdict        l   132   65 |    -0    -0     5     0   61    0 |     3    15    11     1    0 |     5    0    0    0 | CAP 1/0
evelyn_judged_verdict        r   139   98 |    26    26    12     0  150   65 |    38   116    11    11   75 |    50    0    2    1 | CAP 57/65 WRIST 75f SNAP
evelyn_judged_walk           l   111    8 |    -0    -3     1     0   72    0 |     2    15    11     1    0 |     2    0    0    0 | CAP 8/0
evelyn_judged_walk           r    71    0 |    -0    -8     0     0    0    0 |     3    21    12    13    0 |     0    0    0    0 | PASS
```

Columns: flex = max elbow flex; n110 = frames at flex>110; wrap / w110 = wrap minus idle (max / at flex>110); flip = band step; own = forearm roll;
cap = max |cap| at flex>110; inv = inverted frames; joint / total / wflex / wdev = max wrist values while held; nWf = wrist-failing frames;
snap = max hand turn per frame; nO / nI = frames over the limit outside / inside strike windows; n45 = frames >45.

# Arm audit, phase 1: evelyn

**Verdict: VISIBLE (combo R f48-49); MINOR elsewhere**

Sword R, shield L. combo R f48-50: the sword hand turns 112 then 125 deg in world space in 2 frames (local 52/54 per frame, 2 frames >45). The elbow flips through the inverted hinge (cap -165 -> -2), and the sword jumps from her right to her left and back. This reads at the game camera (strip: evelyn_combo_r_strip_f046-051.jpg). The other fails are wrist totals of 108-127 (joint 31-48) with the sword raised (leap, plant, wings, roar, combo). The armour hides the forearm, so these read as a raised sword at the game camera.

## Fix plan (phase 2; nothing is re-keyed in phase 1)

- combo R f44-56: re-key the hand and forearm (k19-style regrip through the turn, elbow kept on its natural hinge) so the sword crosses in 6-8 frames, not 2. In the same re-key, fix the sword fist that passes in front of her visor/face at f50 (a §21 face-crossing).
- forearm_twist pass (forearm_tw is unkeyed) for the wrist totals: leap R 125 (62f), plant R 124 (76f), wings R 127 (26f), roar R 108 (30f), combo R 108 (26f). Or regrip these as reverse-grip moments by hand slot.
- CAP inverted: riposte R 24f, roar R 13f, combo R 44f. These go with the combo re-key; riposte and roar are exemption candidates (armour).
- block R dev 28 (11f): minor.
- Queued mesh fix (all_guardians_mesh_audit_plan): inner-elbow gusset, shared with Evelyn judged.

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

- [evelyn_block_r_f020.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_block_r_f020.jpg)
- [evelyn_combo_r_f036.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_combo_r_f036.jpg)
- [evelyn_combo_r_f046.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_combo_r_f046.jpg)
- [evelyn_combo_r_f047.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_combo_r_f047.jpg)
- [evelyn_combo_r_f048.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_combo_r_f048.jpg)
- [evelyn_combo_r_f049.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_combo_r_f049.jpg)
- [evelyn_combo_r_f050.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_combo_r_f050.jpg)
- [evelyn_combo_r_f051.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_combo_r_f051.jpg)
- [evelyn_combo_r_f055.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_combo_r_f055.jpg)
- [evelyn_combo_r_strip_f046-051.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_combo_r_strip_f046-051.jpg)
- [evelyn_contact.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_contact.jpg)
- [evelyn_leap_r_f020.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_leap_r_f020.jpg)
- [evelyn_plant_r_f079.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_plant_r_f079.jpg)
- [evelyn_riposte_r_f022.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_riposte_r_f022.jpg)
- [evelyn_roar_r_f038.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_roar_r_f038.jpg)
- [evelyn_roar_r_f062.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_roar_r_f062.jpg)
- [evelyn_wings_l_f060.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_wings_l_f060.jpg)
- [evelyn_wings_r_f033.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/evelyn/evelyn_wings_r_f033.jpg)

## Flagged rows

```
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
evelyn_block                 r    99    0 |     4   -13     0     0    0    0 |     4    28    19    28   11 |     5    0    0    0 | WRIST 11f
evelyn_combo                 r   173   53 |    43    43    53     0  179   44 |    37   108    18    18   26 |    54    0    2    2 | ELBOW[flip(hand snaps)] 16f CAP 49/44 WRIST 26f SNAP
evelyn_leap                  r   144   60 |    43    43     6     0  119    0 |    48   125    19    19   62 |     7    0    0    0 | CAP 11/0 WRIST 62f
evelyn_plant                 r   133   76 |    44    44     5     0   15    0 |    43   124    18    18   76 |     6    0    0    0 | WRIST 76f
evelyn_riposte               r    80    0 |    -1   -13     0     0    0   24 |     3    19    18    18    0 |     2    0    0    0 | CAP 0/24
evelyn_roar                  r   146   61 |    41    41     6     0  124   13 |    31   108    18    18   30 |     6    0    0    0 | CAP 26/13 WRIST 30f
evelyn_wings                 l   127   74 |    -1    -6     4     0   66    0 |     5    35     8     2    0 |     4    0    0    0 | CAP 13/0
evelyn_wings                 r   142   41 |    43    43    10     0   36    0 |    47   127    18    18   26 |    11    0    0    0 | WRIST 26f
```

## Full table (every clip and arm)

```
== evelyn  sides ['l', 'r']  held {'r': ['evelyn_sword.glb'], 'l': ['evelyn_shield.glb']}  idle wrap base {'l': 23.1, 'r': 12.7}  clip/rig rest diffs 0
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
evelyn_bash                  l   113    6 |     1   -18     4     0   35    0 |     5    38    11     3    0 |     8    0    0    0 | PASS
evelyn_bash                  r    79    0 |     7   -13     0     0    0    0 |     5    33    18    18    0 |     3    0    0    0 | PASS
evelyn_block                 l   100    0 |    -1   -23     0     0    0    0 |     5    35    11     2    0 |     1    0    0    0 | PASS
evelyn_block                 r    99    0 |     4   -13     0     0    0    0 |     4    28    19    28   11 |     5    0    0    0 | WRIST 11f
evelyn_brace                 l    94    0 |    -0   -23     0     0    0    0 |     5    35    10     3    0 |     0    0    0    0 | PASS
evelyn_brace                 r   106    0 |     2   -13     0     0    0    0 |     5    27    12     6    0 |     0    0    0    0 | PASS
evelyn_combo                 l   124   10 |     5   -12     6     0   34    0 |     6    44    11     3    0 |     6    0    0    0 | PASS
evelyn_combo                 r   173   53 |    43    43    53     0  179   44 |    37   108    18    18   26 |    54    0    2    2 | ELBOW[flip(hand snaps)] 16f CAP 49/44 WRIST 26f SNAP
evelyn_death                 l    98    0 |     0   -23     0     0    0    0 |     5    36     8     2    0 |     2    0    0    0 | PASS
evelyn_death                 r    71    0 |    -1   -13     0     0    0    0 |     3    19    18    18    0 |     2    0    0    0 | PASS
evelyn_hit                   l   102    0 |    -1   -23     0     0    0    0 |     5    35     8     2    0 |     2    0    0    0 | PASS
evelyn_hit                   r    94    0 |     7   -13     0     0    0    0 |     4    31    33    18    0 |     3    0    0    0 | PASS
evelyn_idle                  l    96    0 |     0   -23     0     0    0    0 |     5    36     8     2    0 |     0    0    0    0 | PASS
evelyn_idle                  r    72    0 |     0   -13     0     0    0    0 |     3    21    22    19    0 |     0    0    0    0 | PASS
evelyn_leap                  l   119   15 |     7   -16     8     0   51    0 |     8    48     9     2    0 |    10    0    0    0 | PASS
evelyn_leap                  r   144   60 |    43    43     6     0  119    0 |    48   125    19    19   62 |     7    0    0    0 | CAP 11/0 WRIST 62f
evelyn_parry                 l    97    0 |    -3   -23     0     0    0    0 |     4    32    12     2    0 |     0    0    0    0 | PASS
evelyn_parry                 r    67    0 |    -3   -13     0     0    0    0 |     3    16     5     5    0 |     0    0    0    0 | PASS
evelyn_plant                 l   111    6 |     1   -19     0     0   29    0 |     7    39     8     2    0 |     6    0    0    0 | PASS
evelyn_plant                 r   133   76 |    44    44     5     0   15    0 |    43   124    18    18   76 |     6    0    0    0 | WRIST 76f
evelyn_riposte               l   100    0 |    -1   -23     0     0    0    0 |     5    35    12     2    0 |     1    0    0    0 | PASS
evelyn_riposte               r    80    0 |    -1   -13     0     0    0   24 |     3    19    18    18    0 |     2    0    0    0 | CAP 0/24
evelyn_roar                  l   113   34 |    -0    -2     2     0   59    0 |     5    35     9     2    0 |     3    0    0    0 | PASS
evelyn_roar                  r   146   61 |    41    41     6     0  124   13 |    31   108    18    18   30 |     6    0    0    0 | CAP 26/13 WRIST 30f
evelyn_run                   l    94    0 |     7   -23     0     0    0    0 |     7    47     9     3    0 |     3    0    0    0 | PASS
evelyn_run                   r    84    0 |     3   -13     0     0    0    0 |     4    27     7    13    0 |     5    0    0    0 | PASS
evelyn_rush                  l    91    0 |     2   -23     0     0    0    0 |     6    39    10     3    0 |     0    0    0    0 | PASS
evelyn_rush                  r    83    0 |   -11   -13     0     0    0    0 |     0     2     1     2    0 |     0    0    0    0 | PASS
evelyn_walk                  l    96    0 |    -1   -23     0     0    0    0 |     5    35     8     2    0 |     0    0    0    0 | PASS
evelyn_walk                  r    71    0 |    -0   -13     0     0    0    0 |     3    21    22    19    0 |     0    0    0    0 | PASS
evelyn_wings                 l   127   74 |    -1    -6     4     0   66    0 |     5    35     8     2    0 |     4    0    0    0 | CAP 13/0
evelyn_wings                 r   142   41 |    43    43    10     0   36    0 |    47   127    18    18   26 |    11    0    0    0 | WRIST 26f
```

Columns: flex = max elbow flex; n110 = frames at flex>110; wrap / w110 = wrap minus idle (max / at flex>110); flip = band step; own = forearm roll;
cap = max |cap| at flex>110; inv = inverted frames; joint / total / wflex / wdev = max wrist values while held; nWf = wrist-failing frames;
snap = max hand turn per frame; nO / nI = frames over the limit outside / inside strike windows; n45 = frames >45.

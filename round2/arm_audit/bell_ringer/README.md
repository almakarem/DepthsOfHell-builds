# Arm audit, phase 1: bell_ringer

**Verdict: CLEAN (bell hand) / MINOR (lash L)**

The bell is in R and every bell clip passes. lash L (an empty hand) is inverted for 23 frames (f31-53, cap -164 at flex ~100): the left forearm reaches forward with an open hand. The rope-wrapped forearm reads fine at close-up and natural at the game camera.

## Fix plan (phase 2; nothing is re-keyed in phase 1)

- lash L: exemption candidate. Otherwise a lash L upper-arm roll re-key over f30-55 (about 160 deg about the upper arm axis, so the hinge matches the rest).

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

- [bell_ringer_contact.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/bell_ringer/bell_ringer_contact.jpg)
- [bell_ringer_lash_l_f048.jpg](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/bell_ringer/bell_ringer_lash_l_f048.jpg)

## Flagged rows

```
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
bell_ringer_lash             l   107    0 |     3    -2     0     0    0   23 |     0     8    16    12    0 |     3    0    0    0 | (empty) CAP 0/23
```

## Full table (every clip and arm)

```
== bell_ringer  sides ['l', 'r']  held {'r': ['bell_ringer_bell.glb']}  idle wrap base {'l': 1.7, 'r': 0.0}  clip/rig rest diffs 0
clip                         a  flex n110 |  wrap  w110  flip   own  cap  inv | joint total wflex  wdev  nWf |  snap   nO   nI  n45 | verdict
bell_ringer_choir            l    93    0 |     1    -2     0     0    0    0 |     0     6    16    12    0 |     2    0    0    0 | (empty) PASS
bell_ringer_choir            r    88    0 |     3    -0     0     0    0    0 |     4     3    17    19    0 |     2    0    0    0 | PASS
bell_ringer_climb            l    95    0 |     1    -2     0     0    0    0 |     0     5    16    12    0 |     0    0    0    0 | (empty) PASS
bell_ringer_climb            r    86    0 |     0    -0     0     0    0    0 |     0     0    16    12    0 |     0    0    0    0 | PASS
bell_ringer_death            l    60    0 |     5    -2     0     0    0    0 |     1    12    16    13    0 |     3    0    0    0 | (empty) PASS
bell_ringer_death            r    90    0 |     4    -0     0     0    0    0 |     0     0    16    12    0 |     3    0    0    0 | PASS
bell_ringer_drop             l   123    5 |    -0    -1     0     0   32    0 |     0     2    16    12    0 |     0    0    0    0 | (empty) PASS
bell_ringer_drop             r    86    0 |     1    -0     0     0    0    0 |     2     2    23    12    0 |     1    0    0    0 | PASS
bell_ringer_hit              l    76    0 |    -0    -2     0     0    0    0 |     0     2    16    12    0 |     1    0    0    0 | (empty) PASS
bell_ringer_hit              r    86    0 |     0    -0     0     0    0    0 |     0     1    16    12    0 |     0    0    0    0 | PASS
bell_ringer_idle             l    60    0 |     0    -2     0     0    0    0 |     0     3    16    12    0 |     0    0    0    0 | (empty) PASS
bell_ringer_idle             r    86    0 |     0    -0     0     0    0    0 |     0     0    16    12    0 |     0    0    0    0 | PASS
bell_ringer_knell            l   109    0 |     2    -2     0     0    0    0 |     0     7    16    12    0 |     2    0    0    0 | (empty) PASS
bell_ringer_knell            r    86    0 |     0    -0     0     0    0    0 |     0     0    19    14    0 |     1    0    0    0 | PASS
bell_ringer_lash             l   107    0 |     3    -2     0     0    0   23 |     0     8    16    12    0 |     3    0    0    0 | (empty) CAP 0/23
bell_ringer_lash             r    86    0 |     3    -0     0     0    0    0 |     3     3    17    23    0 |     1    0    0    0 | PASS
bell_ringer_roar             l    57    0 |     1    -2     0     0    0    0 |     0     6    16    12    0 |     2    0    0    0 | (empty) PASS
bell_ringer_roar             r    86    0 |     0    -0     0     0    0    0 |     0     0    16    12    0 |     1    0    0    0 | PASS
bell_ringer_run              l    80    0 |    -1    -2     0     0    0    0 |     0     2    16    12    0 |     0    0    0    0 | (empty) PASS
bell_ringer_run              r    90    0 |    -0    -0     0     0    0    0 |     0     0    16    12    0 |     0    0    0    0 | PASS
bell_ringer_slam             l    57    0 |    -0    -2     0     0    0    0 |     0     2    16    12    0 |     2    0    0    0 | (empty) PASS
bell_ringer_slam             r    86    0 |     2    -0     0     0    0    0 |     2     3    20    15    0 |     2    0    0    0 | PASS
bell_ringer_spin             l    94    0 |    -1    -2     0     0    0    0 |     0     1    16    12    0 |     0    0    0    0 | (empty) PASS
bell_ringer_spin             r     4    0 |     0    -0     0     0    0    0 |     0     0    15    10    0 |     0    0    0    0 | PASS
bell_ringer_swing            l    90    0 |     1    -2     0     0    0    0 |     0     5    16    12    0 |     2    0    0    0 | (empty) PASS
bell_ringer_swing            r    86    0 |     0    -0     0     0    0    0 |     0     0    16    12    0 |     0    0    0    0 | PASS
bell_ringer_toll             l   101    0 |     0    -2     0     0    0    0 |     0     4    16    12    0 |     2    0    0    0 | (empty) PASS
bell_ringer_toll             r    86    0 |     2    -0     0     0    0    0 |     2     2    16    12    0 |     2    0    0    0 | PASS
bell_ringer_trap             l   101    0 |     0    -2     0     0    0    0 |     0     3    16    12    0 |     2    0    0    0 | (empty) PASS
bell_ringer_trap             r    86    0 |     1    -0     0     0    0    0 |     2     2    16    12    0 |     1    0    0    0 | PASS
bell_ringer_walk             l    61    0 |    -0    -2     0     0    0    0 |     0     2    16    12    0 |     0    0    0    0 | (empty) PASS
bell_ringer_walk             r    86    0 |    -0    -0     0     0    0    0 |     0     0    16    12    0 |     0    0    0    0 | PASS
```

Columns: flex = max elbow flex; n110 = frames at flex>110; wrap / w110 = wrap minus idle (max / at flex>110); flip = band step; own = forearm roll;
cap = max |cap| at flex>110; inv = inverted frames; joint / total / wflex / wdev = max wrist values while held; nWf = wrist-failing frames;
snap = max hand turn per frame; nO / nI = frames over the limit outside / inside strike windows; n45 = frames >45.

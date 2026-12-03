# Lilith, gate A5 progress (rig r101). This is not a pass request.

## 2. Lining showing on the outside: done

**Audit method:**
- The lining is drawn in flat marker green (`gate_a.py` `LINING_MARK=1`).
- I rendered every bone sheet and the combined sheet: 936 tiles, from the front, back, both sides, the game camera and the top.
- `MARK_DUMP` and `lining_audit.py` then trace every green pixel to its lining face.
- Each pixel is classed by what lies within 4 cm behind that face:
  - **over her body**: her own body is behind it. Lining seen from outside.
  - **in an opening**: nothing is behind it. The lining fills a hole.
- Every lining face seen over her body outside the openings is unlined, and the rig is rebuilt. I repeated this until the count was 0.

**Openings that stay lined on purpose:**
- the left cuff and sleeve tube below the elbow;
- both armholes.

Unlining the armholes brought the black back (263 black pixels at fwd 60), so I restored their lining.

**Two other rules:**
- Faces within 2 rings of a torn edge stay one-sided.
- So do small loose pieces of under 400 faces: leaves, cords, twigs and scraps.

**Final numbers:**

| Measure | Pixels |
|---|---|
| Lining seen over her body, outside the openings | **0** |
| Lining in the left cuff and the armholes | about 32,000 (the view into those openings) |
| Near-black in the six armhole side tiles | 0, 0, 0, 0, 0, 0 |

The audit's exclude list is `tools/character_fit/lilith_lining_exclude.json` (217 faces).

## 1. Left sleeve hem: not fixed

What I changed:
- The hem's drape bone now turns only as the forearm rises above level. It starts at 0 when the forearm is level and is fully turned at 60° up, with at most a 60° turn.
- Drape cloth is left out of the floor solve.
- The drape fades out in the death.
- The sleeve tube is lined whole.

The new sleeve page, `95_sleevepage_l_r101.jpg`, is still bad. The rows are front, back, side and game. The columns are rest, elbow 45, 90, 120 and 140, out 85, across 30, fwd 60 with elbow 90 (reading), and up 85 with elbow 90. Next to it is `95_sleevepage_l_r74.jpg`, the same poses on r74.

What I see, in plain words:

| Pose | What it looks like |
|---|---|
| Rest, elbow 45 | Fine, as r74. |
| Elbow 90, front | The hem under the forearm shows as broken grey and dark pieces (the hem's inside, partly seen). |
| Across 30, front | A dark plank still lies diagonally across her chest. r74 has a smaller version of it too: the long hanging part of the sleeve stays with the upper arm while the forearm swings away, and the edge between them stretches up to x18. |
| Reading pose, front | A dark torn sheet hangs under the forearm. |
| Up 85 with elbow 90, side | Large sheets and shards stand out behind the raised forearm. Worst edge x35 to x58. |
| Elbow 140, side | The hem falls back, but a tall thin sheet stands behind the arm. |

**Why:** the sleeve is a very long, wide hanging sleeve, reaching to her waist. Its lower half is one large flap of cloth. A single hinge, whether at the elbow or on the forearm, cannot keep that flap on the arm when the forearm is level or raised. Whichever way the flap is weighted, the faces joining it to the sleeve tube get pulled into sheets.

**What I propose, your choice:**
1. **Shorten the hanging part.** Cut the long flap off at about a hand's width below the forearm, as a torn edge, and line what is left. The sleeve then stays a loose torn sleeve on the forearm in every pose. This changes her model, so it needs AMSA's OK.
2. **Make the flap a short cloth chain.** Give it two or three hinge bones along its length, each sagging toward the ground by the forearm's angle, with a stretch limit. This is more work and less certain at up 85.

Until you choose, no clip with the left forearm level or raised can pass, and her book poses all use one.

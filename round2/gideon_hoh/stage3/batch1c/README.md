# Gideon HoH stage 3 batch 1c (installed on tripo-rigs-hoh)

## Sheets
- `silhouette_sheet.png`: the game camera. NEW 1c is on the left; the 1b install is on the right, in grey.
- `throw_vs_javelin.png`: throw and javelin from the game, fl, fr and gamef (facing, 38 deg down) views.
- `visor_views.png`: release moments from fl, fr, front and gamef.

## Gates (logs here; the 1b logs are in before_1b/)

| Clip | visor (fl/fr/front/game) | game2d | wrist: hand vs lowerarm >30 (max) | wrist joint after twist >30 (max) | elbow bad frames |
|---|---|---|---|---|---|
| throw | 0 crossings (1b: fl 5 frames, -0.152) | 0 | 58 frames (max 71) (1b: 60, max 164) | 0 (max 25) (1b: 51, max 131) | 2 |
| javelin | fl 2 frames -0.043 (1b 0) | 5 frames -0.030 (1b: 38 frames, -0.152) | 40 (max 67) (1b: 27, max 115) | 0 (max 23) (1b: 22, max 89) | 0 |
| shieldthrow | shield fr -0.087 (1b -0.065) | 0 | 32 (max 84) (1b: 15, max 75) | 7 (max 44) (1b: 1, max 38) | 1 |
| swordcombo | fl 2 frames -0.010 (1b: 1 frame, -0.028) | 0 | 152 (max 176) — OPEN | 137 (max 157) — OPEN | 1 |

- Clearance min 0.118. Shield vs legs: throw 0.14, javelin 0.139, swordcombo 0.090, shieldthrow 0.308.
- Probe PASS (0.00 cm, at most 0.35 deg); rests identical; tests ALL PASSED.
- Lengths and hit times are unchanged (throw 0.933; javelin 0.9; shieldthrow 0.683; swordcombo 0.683 / 1.25 / 1.917).

## Notes
- The shieldthrow HELM line in helm.log comes from the hammer, which is hidden in that clip; helm.py does not apply the hide.
- Shield-at-FR overlaps are the shield in his guard hand. The idle level is about -0.06.

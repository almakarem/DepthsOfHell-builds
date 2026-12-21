# Gideon HoH, stage 3 batch 1b (installed on tripo-rigs-hoh)

Clips: throw, swordcombo, javelin, shieldthrow. Rebaked to the coordinator's 1b steering, run through the elbow pass
(k19, props kept exact) and spliced into gideon_hoh_clips.glb (fps 60, optimizer off; the other 17 clips are byte-equal).

## Sheets
- silhouette_sheet.png: all four at the game camera, key times.
- throw_vs_javelin.png: throw (overhead, vertical, square-on) vs javelin (side-on, level) from the game, gamef and side views.
- visor_views.png: hit frames from FL, FR, game and front; includes the throw's one FL spike frame (0.317 s).
- throw_fl_spike_keys.png: throw keys around that frame.

## Gates (installed glb)
- Head/halo clearance 0.175 m minimum (rule >= 0.08). Shield vs legs: throw 0.12, swordcombo 0.09, javelin 0.139, shieldthrow 0.308.
- Visor, every frame, from fl/fr/game/front:
  - spear and shieldthrow: no weapon crossings;
  - swordcombo: 1 sword frame at fl (-0.028);
  - throw: 5 hammer frames at fl in the wind-up, worst f19 (0.317 s, -0.152); f47 and f56-57 are small.
  - The shield crosses only at FR, at about the frozen idle's own level (-0.05 to -0.066).
- Elbow rule: 1 bad frame each on swordcombo and javelin, 0 on throw and shieldthrow.
- Wrist gate (wg20): javelin 28, shieldthrow 15, throw 61, swordcombo 154. This is a known, systemic issue in the
  parked solver.
- In game (probe_ingame.log): PROBE_CMP PASS, max 0.01 cm / 0.36 deg; rests identical; lengths 2.0 / 2.6 / 1.8 / 1.8.
- Tests (--only=gideon): ALL TESTS PASSED. A first-form Gideon test failed once and passed on the rerun.

## Events
Regenerated for these four clips only. The lengths are now true 60 fps (swordcombo 2.6, javelin 1.8; they were 2.583 and
1.792). Hits: throw 0.933; swordcombo 0.683 / 1.25 / 1.917; javelin 0.9; shieldthrow 0.683.

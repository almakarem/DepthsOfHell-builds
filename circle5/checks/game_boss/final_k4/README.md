# Gressil, final retakes k4 (c5boss2, 12-28)

Take tree 8fd633ea (LOCAL c5g-boss-take: c5g-boss + origin/next-build 4d444db1). It has the light the coordinator
passed at bl 0, with the back light removed. The clips are b8: gressil_clips.glb md5 7220c19e401639c6e1cc6c13bf0f01bf
(see md5.txt). Forward+ D3D12, --fixed-fps 60, 1280x720.

tools/gressil_takes.gd --only=fight: his own AI fights a hero walking a loop. Phase 2 starts at 30%, phase 3 at 55%,
and the kill comes at 85%. Video frame = log frame f + 151 (VIDEO_T0).

## Gate k4a (same tree)
- import: rc 0, 0 crash lines, 0 errors.
- PARSE_ALL: 509 scripts, 0 failed.
- Tests: ok 733, FAIL 1, SCRIPT ERROR 0. Groups: the 16 gressil groups, fifth_circle_mire, the C4 non-co-op groups
  (fourth_circle_*, olivier_floor), and the death/respawn and light groups (hub_death, death_talk,
  story_mercy_death, guardian_death_props, wk_revive, wk_restart, moon_haze, court_light, fourth_light, graphics_option).
- The one FAIL is death_talk: next-build wants a wake line for every mob, and the C5 roster has none. That is the
  story worker's (coordinator).

## Light (passed 18:27Z at bl 0; see ../light/README.md)
- light_01_before.jpg / light_02_after.jpg. after: Ajvar 38.2, Gressil 36.5, clean 164.2, fouled 16.7, mud 34.1.
- light_03_contact.jpg + light_03_contact_feet.png: a fighter 1.4 m from the brazier nearest the hero, with the
  camera on the hero.
  - His brazier holds Lighting's shadow slot #1 of 8 (16 torch_lights; the 8 slots are 3 braziers and 5
    wall/level torches). The contact shadow falls away from the fire, and the bowl casts no disc.
  - Lighting.gd is unchanged.

## Retakes (local mp4s at E:/doh_work/c5/c5boss2/takes/k4, not pushed: 55-97 MB each at crf 20)
- game: 110 s, the whole fight at the game camera.
  - `stride/fight_NN.jpg`: one full frame every 8 s from video t 2.5 s.
  - `look/run_*`, `look/swing_*`, `look/death_*`: full frames at those moments.
  - `look/*_sheet.png`: 2-2.5x crops of the same frames.
- q, side, back: events only (`*.events.txt`: CLIP, ST, VOICE, FOOT once a second, FOOTCLIP per clip).
- All 4 takes: rc 0, TAKES DONE, 0 SCRIPT ERROR.
- Looked at full size in the game take:
  - Run, swing and death read at the game camera.
  - The pale wing parts from the brown mud.
  - The robe hides his feet at this camera.
  - The death plays to the fall with wings spread, the drops, and the curse light.

### Foot metric (per toe, planted only: toe < 5 cm and vertically still on 2 frames; max per clip, m/s)
The metric is in world space, so it also counts his body's own turn and drift while a toe is down. A per-clip max
is one frame's worst value. Snapping round to face the hero swings a toe by metres a second, so the
maxes are spikes, not a steady glide. The game-camera frames show no visible foot slide (the robe hides the feet).

| cam | clip | max L | max R | planted frames |
|---|---|---|---|---|
| game | gressil_roar | 2.77 | 1.60 | 156 |
| game | (blend) | 0.13 | 0.08 | 644 |
| game | gressil_run | 5.84 | 5.86 | 88 |
| game | gressil_sprinkle | 14.36 | 11.82 | 483 |
| game | gressil_idle | 2.19 | 0.04 | 857 |
| game | gressil_spray | 7.94 | 6.61 | 1062 |
| game | gressil_swing | 19.33 | 18.89 | 452 |
| game | gressil_tide | 29.14 | 3.65 | 1387 |
| game | gressil_fouling | 17.33 | 9.14 | 859 |
| game | gressil_phase | 0.01 | 0.00 | 164 |
| game | gressil_rush | 16.54 | 3.51 | 552 |
| game | gressil_baptism | 11.85 | 0.52 | 1067 |
| game | gressil_wings | 13.28 | 0.01 | 335 |
| game | gressil_drown | 1.65 | 0.02 | 290 |
| game | gressil_sink | 0.00 | 0.00 | 0 |
| game | gressil_rise | 0.00 | 0.00 | 0 |
| game | gressil_death | 0.00 | 0.00 | 2 |
| q | gressil_roar | 2.77 | 1.60 | 156 |
| q | (blend) | 0.13 | 0.08 | 644 |
| q | gressil_run | 10.53 | 5.85 | 40 |
| q | gressil_tide | 19.75 | 0.01 | 927 |
| q | gressil_idle | 2.19 | 0.04 | 667 |
| q | gressil_spray | 51.25 | 0.02 | 734 |
| q | gressil_fouling | 14.77 | 10.93 | 878 |
| q | gressil_sprinkle | 9.00 | 9.00 | 162 |
| q | gressil_swing | 13.86 | 11.58 | 269 |
| q | gressil_phase | 6.08 | 6.08 | 262 |
| q | gressil_baptism | 1.76 | 0.01 | 655 |
| q | gressil_rush | 1.65 | 0.02 | 306 |
| q | gressil_sink | 0.00 | 0.00 | 0 |
| q | gressil_rise | 0.00 | 0.00 | 0 |
| q | gressil_drown | 31.82 | 18.55 | 98 |
| q | gressil_death | 0.00 | 0.00 | 2 |
| side | gressil_roar | 2.77 | 1.60 | 156 |
| side | (blend) | 0.13 | 0.08 | 430 |
| side | gressil_run | 5.85 | 5.85 | 20 |
| side | gressil_spray | 17.28 | 10.01 | 876 |
| side | gressil_idle | 2.19 | 0.52 | 531 |
| side | gressil_tide | 21.61 | 6.04 | 704 |
| side | gressil_fouling | 14.62 | 9.96 | 582 |
| side | gressil_swing | 21.54 | 12.39 | 944 |
| side | gressil_sprinkle | 28.54 | 16.68 | 963 |
| side | gressil_touch | 32.42 | 18.90 | 265 |
| side | gressil_phase | 9.00 | 9.00 | 146 |
| side | gressil_baptism | 1.76 | 0.01 | 339 |
| side | gressil_rush | 1.65 | 0.51 | 266 |
| side | gressil_wings | 6.88 | 6.88 | 326 |
| side | gressil_drown | 5.20 | 0.01 | 154 |
| side | gressil_death | 0.65 | 0.01 | 2 |
| back | gressil_roar | 2.77 | 1.60 | 156 |
| back | (blend) | 0.13 | 0.08 | 430 |
| back | gressil_run | 6.58 | 5.85 | 24 |
| back | gressil_tide | 7.29 | 0.01 | 1261 |
| back | gressil_idle | 2.19 | 0.04 | 773 |
| back | gressil_spray | 28.81 | 0.02 | 1022 |
| back | gressil_fouling | 15.63 | 12.78 | 587 |
| back | gressil_sprinkle | 9.00 | 9.00 | 162 |
| back | gressil_swing | 9.23 | 5.51 | 160 |
| back | gressil_phase | 0.01 | 0.00 | 260 |
| back | gressil_baptism | 4.14 | 0.01 | 713 |
| back | gressil_rush | 1.65 | 0.02 | 266 |
| back | gressil_wings | 1.64 | 0.01 | 163 |
| back | gressil_sink | 5.23 | 0.00 | 5 |
| back | gressil_rise | 0.00 | 0.00 | 0 |
| back | gressil_drown | 1.65 | 0.01 | 145 |
| back | gressil_death | 0.65 | 0.01 | 2 |

## Open minors (kept)
- Phase-3 voice lines can overlap.
- The strafe was not seen in the takes.
- New, the lit arena shows two things:
  - His baptism filth puddles (DamageZone plain, 1.5 m, 8 s) read as flat dark ellipses with hard edges
    (`look/g_08_zoom.png`, f 5620). In the dark arena they were not noticeable. This is a VFX/material item, not the light.
  - The kill's flash lights him and the ground for a moment (death_f5620). It is the existing Guardian death burst
    (miniboss), and it is transient.

## Co-op (k4c)
Pending: the 6 C5 co-op probe groups run as one job once 8 GB are free (outside any slot). The result is added here.

# Ravus: easing off the dash (count fix), 2026-12-09

AMSA's note: "after dashing or between dashed there should be an animation of him easing off the dashing stance, and dash again, he looks stuck in the dash stance the entire time which looks unnatural."

Code: tripo-rigs-ravus dc12451 (on 4098b7c). Bake k8: rig b12, k7 high guard kept. The other 15 clips are unchanged frame for frame against k7.

## Files
- `ravus_count_before_after.mp4`: the count in game, zoom 8, with sound. BEFORE (4098b7c) plays first, then AFTER.
- `ravus_phase_before_after.mp4`: a single phase_dash, set up the same way.
- `ingame_count_{before,after}_sheet.jpg`: frames at 8 fps across the count's gaps (game camera).
- `gateB/`: gate B pages for every 60 fps frame of the two new clips. Each page shows the game camera at zoom 12 and 8, plus upper- and lower-body close-ups from the front, the game camera, the side and the back.

## New clips
- **ravus_dash_recover** (0.33 s, 20 frames):
  - 0.0: dash pose, trailing foot set down.
  - 0.22: the weight checks onto the front foot.
  - 0.55: the rise. The trailing foot has stepped in under him.
  - 1.0: the front foot steps back into his stance, and the sabre is carried up into the high guard (idle frame 0).
  - Sound: a coat swish (gd_coat_swish, -11 dB) as he checks out of the dash, plus his ghost-boot step.
- **ravus_dash_wind** (0.25 s, 15 frames): from the rise he sinks, draws the point back along his right side (phase gather, shortened), the left hand marks the foe, and he throws into the dash pose. The dash loop takes over from there.

## Sequence (scripts/enemies/ravus.gd)
- **count:** salute (ravus_count), then the first dash. After each later dash: recover to its rise (0.55 of the clip, 0.18 s), then wind (0.25 s), then the next dash. After the last dash: the whole recover, then idle.
- **phase_dash** (and the wanted dash): dash, then the whole recover, then idle.
- **Turning:** while he winds, he turns toward the next dash's line. Before, he snapped round as the dash began.

## Timing (from the takes' FIGHTLOG; before and after are identical)
| count step | before (4098b7c) | after |
|---|---|---|
| windup (salute) | 0.68 s | 0.68 s |
| salute to first dash | 0.47 s | 0.47 s |
| dash 1 | 0.45 s, ravus_dash | 0.45 s, ravus_dash |
| gap 1 | 0.45 s, held in ravus_dash | 0.45 s: recover to rise 0.18 + wind 0.27 |
| dash 2 | 0.45 s | 0.45 s |
| gap 2 | 0.45 s, held in ravus_dash | 0.45 s: recover to rise 0.18 + wind 0.27 |
| dash 3 | 0.45 s | 0.45 s |
| recover state | 0.90 s idle | 0.33 s full recover + 0.55 s idle |

| phase_dash step | before | after |
|---|---|---|
| windup | 0.83 s | 0.83 s |
| dash | 0.45 s | 0.45 s |
| recover state | 0.68 s idle | 0.33 s full recover + 0.35 s idle |

- The count already had a 0.45 s gap between dashes, so no gap was opened.
- The rise plus the wind take 0.43 s, so they play at their own pace (rate 1.0).
- No damage, speed or timing values were changed.

## Gates (new clips; all 17 clips for the prop gate)
- **Caps:** CAPWARN 0.
- **Prop gate:** 0 crossings in all 17 clips at 60 fps. FLOOR_TOTAL 0.
- **Sabre:**
  - The recover ends in the high guard: blade 65 deg above level, tip 0.84 m above the hand.
  - Range across the recover: 48 to 65 deg.
  - The wind's draw-back bottoms at 19 deg, tip still 0.30 m above the hand.
  - The tip never points toward the floor in either clip.
- **Feet:** foot slide 0.0 cm/frame. Steps are planned by the stance plan: in the recover, the left foot steps in, then the right foot steps back. The wind keeps both feet planted.
- **Spikes:** av.py found 0 jerk flags. Max right elbow 103 deg (recover) and 109 deg (wind).
- **Gate B:** every frame of both clips at zoom 12 and 8, plus close-ups (gateB/). Nothing through the body, the sabre is up, the coat is clean.
- **Accepted minor:** in the recover, the stance plan moves the hips up to about 6 cm sideways during the left step to keep the right hip under its cap. The game's blends cover it, and it can't be seen at the game camera.

## Tests
guardian_tripo, own_clips_only, guardian_clips, clip_events, guardian_death_props, second_circle_guardians, second_circle_movesets, vfx_ravus: ALL TESTS PASSED, 0 SCRIPT ERROR.
- New check: a dash ends in his recover, and the count's rise plus wind fit inside "between".
- New check: the swish in ravus_dash_recover is voiced.
- The phase and count effects (wake, phase_end, the telegraph line) are untouched. In the takes they sit along his line through the recover.

# fps60: Guardian clip glbs imported at 60 fps, Godot's keyframe optimizer off (worker g_fps60, 2026-12-16)

Game branch `tripo-rigs-fps60` (from tripo-rigs 7e41a688), commit 72490930. Not merged into tripo-rigs.

## What changed
The 18 `assets/characters/guardians/*/*_clips.glb.import` files (every Guardian clip set, Gideon's HoH form, Evelyn judged
and Lazarus chained included). Two settings each, nothing else:
- `animation/fps=30` -> `60`. Our Blender exports key every 60 fps frame; Godot re-bakes every track at this rate, so 30 dropped every other pose.
- `_subresources={"nodes": {"PATH:AnimationPlayer": {"optimizer/enabled": false}}}`. This is the second cause (below).

Not changed: the *_tripo.glb imports (the six that carry animations hold only 24 fps stock library clips), `hero_boss_clips.glb`,
and Ajvar. Ajvar's `ajvar.glb` comes from a different export path (tools/character_fit/clips_ajvar.py, scene at 24 fps: all 128
clips, his own AJ_* clips included, are keyed every 2.5 frames at 60), so 60 would add nothing there. No bone rests, clips or glbs touched.
Plus one game-code fix that the suite turned up: `scripts/world/dropped_props.gd`. 60 fps exposed a cache bug that made
Lazarus's dropped axe ride along with his hand as he rises (see Tests).

## The second cause: Godot's import keyframe optimizer
Godot 4.7 runs `Animation.optimize(0.01, 0.01, 3)` on every imported clip by default (the AnimationPlayer node's
`optimizer/*` import options). It drops keys it judges redundant within those tolerances. The error stacks down long chains,
so the fingers, the kilt tip bones, toes and the spring chains drift by up to 0.16 rig units.
How the probes split it (tools/probe/clip_probe.gd, every bone at every 60 fps frame vs Blender's evaluated pose of the same glb):
- The same glb baked at 60 at run time (GLTFDocument, no import post-steps) matches Blender at 0.000 on every clip where that
  path is clean. A Python FK of the raw glTF data agrees at 0.000.
- That runtime bake plus `Animation.optimize(0.01, 0.01, 3)` reproduces the 60 fps import's residual to the third decimal on
  all six (Malakar sweep 0.161, Gideon stagger 0.115, HoH heaven 0.086, Bell Ringer death 0.084, Evelyn judged bound 0.084, Lazarus run 0.092).
- With the optimizer off, every clip of all 18 glbs is 0.000. The one exception is Gideon HoH at 0.007.
So the cause is on the import side, and it is fixed in the import settings. Nothing on the Blender side causes the residual.
Clip-side notes (reported only; no re-bake):
- `gideon_hoh_clips.glb` is keyed at 24 fps (every 2.5 frames at 60), unlike every other Guardian clip glb (60).
  Its 0.007 left at 60 comes from interpolating between those keys: Godot slerps, Blender's probe interpolates the quaternion
  components. That is invisible. A 60 fps re-export would remove it, but that is AMSA's call, not done here.
- Cerberus death's 1.27 at 30 is a one-frame front-paw flip in the clip itself, at 0.83-0.85 s: the paw goes from knuckled
  under to flat in one 60 fps frame. The 30 fps import spread it over two frames. At 60 it plays as authored in Blender.

## Probe numbers (rig units; worst bone-origin distance over every bone and 60 fps frame; full data probe_30_vs_60.json)
| clips glb | worst @30 (clip, bone, t) | worst @60 + Godot optimizer (clip, bone, t) | worst @60, optimizer off = branch |
|---|---|---|---|
| abbess | 0.158 (death, handslot.r, 0.08s) | 0.028 (death, handslot.r, 1.75s) | 0.000 (baptism, thumb_2.r, 1.67s) |
| aria | 0.135 (tail, spring_tail_c_4, 0.58s) | 0.011 (kiss, toes.l, 0.72s) | 0.000 (charm, index_2.r, 0.22s) |
| **bell_ringer** | 0.163 (trap, spring_chain_ra_3, 1.08s) | 0.084 (death, spring_chain_rb_3, 1.98s) | 0.000 (choir, forearm_tw.r, 0.28s) |
| cerberus | 1.274 (death, fleg_toes.r, 0.85s) | 0.029 (roar, fleg_toes.r, 1.93s) | 0.000 (air, fleg_paw.l, 0.08s) |
| evelyn | 0.178 (death, foot.l, 0.52s) | 0.016 (combo, toes.l, 0.73s) | 0.000 (bash, knee_h.l, 0.38s) |
| **evelyn_judged** | 0.161 (verdict, pinky_2.r, 1.08s) | 0.084 (bound, toes.l, 0.78s) | 0.000 (block, hand.r, 0.53s) |
| **gideon** | 0.175 (oath, index_1.r, 0.75s) | 0.115 (stagger, toes.l, 0.25s) | 0.000 (block, pinky_1.r, 0.77s) |
| **gideon_hoh** | 0.141 (swordcombo, index_3.r, 0.58s) | 0.086 (heaven, index_2.r, 3.17s) | 0.007 (swordcombo, index_3.r, 0.63s) |
| gorger | 0.153 (rats, pinky_2.l, 1.55s) | 0.015 (rats, middle_2.l, 2.08s) | 0.000 (belly, ring_2.r, 0.73s) |
| inquisitor | 0.195 (verdict, spring_chain_cl_3, 1.38s) | 0.029 (pyre, middle_2.l, 2.13s) | 0.000 (brand, elbow_h.r, 1.57s) |
| isaac | 0.130 (pages, pinky_3.l, 0.55s) | 0.043 (ray, toes.l, 0.22s) | 0.000 (block, index_2.l, 0.10s) |
| **lazarus** | 0.411 (charge, kilt_fr_lo_lo_lo_lo, 0.18s) | 0.092 (run, kilt_bl_lo_lo_lo_lo, 0.30s) | 0.000 (block, middle_1.r, 0.03s) |
| lazarus_chained | 0.292 (cyclone, spring_chain_wr_3, 0.45s) | 0.072 (cross, kilt_l_lo_lo_lo_lo, 0.93s) | 0.000 (block, wrist.l, 0.08s) |
| lilith | 0.104 (death, handslot.l, 1.12s) | 0.024 (walk, toes.r, 0.50s) | 0.000 (ashstep, handslot.l, 0.88s) |
| lucia | 0.154 (starfall, middle_3.l, 0.82s) | 0.017 (starfall, index_2.r, 0.90s) | 0.000 (constellation, pinky_3.l, 1.82s) |
| **malakar** | 0.459 (block, pinky_1.l, 0.05s) | 0.161 (sweep, pinky_2.r, 1.63s) | 0.000 (block, thumb_2.r, 0.15s) |
| olivier | 0.110 (ledger, handslot.l, 2.45s) | 0.025 (slam, handslot.l, 1.48s) | 0.000 (audit, index_2.r, 1.03s) |
| ravus | 0.098 (death, handslot.r, 0.38s) | 0.038 (mist, toes.r, 0.83s) | 0.000 (count, pinky_2.l, 0.58s) |

Every clip of the six (bold above):

| clip | @30 | @60+opt | @60 opt off |
|---|---|---|---|
| malakar_block | 0.459 | 0.003 | 0.000 |
| malakar_brace | 0.031 | 0.003 | 0.000 |
| malakar_chains | 0.058 | 0.042 | 0.000 |
| malakar_charge | 0.057 | 0.008 | 0.000 |
| malakar_chop | 0.259 | 0.004 | 0.000 |
| malakar_death | 0.171 | 0.009 | 0.000 |
| malakar_execute | 0.184 | 0.032 | 0.000 |
| malakar_hit | 0.027 | 0.002 | 0.000 |
| malakar_idle | 0.004 | 0.003 | 0.000 |
| malakar_lash | 0.061 | 0.061 | 0.000 |
| malakar_march | 0.354 | 0.009 | 0.000 |
| malakar_roar | 0.023 | 0.004 | 0.000 |
| malakar_run | 0.216 | 0.004 | 0.000 |
| malakar_shackle | 0.075 | 0.004 | 0.000 |
| malakar_sweep | 0.235 | 0.161 | 0.000 |
| malakar_walk | 0.025 | 0.014 | 0.000 |
| gideon_block | 0.021 | 0.002 | 0.000 |
| gideon_charge | 0.023 | 0.002 | 0.000 |
| gideon_charge_hit | 0.048 | 0.005 | 0.000 |
| gideon_consecrate | 0.050 | 0.014 | 0.000 |
| gideon_dawnarc | 0.040 | 0.045 | 0.000 |
| gideon_fj_plant | 0.154 | 0.002 | 0.000 |
| gideon_hit | 0.006 | 0.002 | 0.000 |
| gideon_idle | 0.003 | 0.003 | 0.000 |
| gideon_judgement | 0.043 | 0.003 | 0.000 |
| gideon_kneel | 0.141 | 0.011 | 0.000 |
| gideon_lance | 0.054 | 0.002 | 0.000 |
| gideon_lastrites | 0.050 | 0.006 | 0.000 |
| gideon_leap | 0.145 | 0.022 | 0.000 |
| gideon_oath | 0.175 | 0.040 | 0.000 |
| gideon_parry | 0.023 | 0.004 | 0.000 |
| gideon_riposte | 0.141 | 0.050 | 0.000 |
| gideon_riposte2 | 0.075 | 0.005 | 0.000 |
| gideon_riposte_stance | 0.019 | 0.003 | 0.000 |
| gideon_risingdawn | 0.050 | 0.008 | 0.000 |
| gideon_run | 0.034 | 0.004 | 0.000 |
| gideon_shieldwall | 0.005 | 0.001 | 0.000 |
| gideon_shieldwall_bash | 0.106 | 0.005 | 0.000 |
| gideon_stagger | 0.075 | 0.115 | 0.000 |
| gideon_sunbrand | 0.084 | 0.004 | 0.000 |
| gideon_sweep | 0.046 | 0.009 | 0.000 |
| gideon_thrust | 0.154 | 0.006 | 0.000 |
| gideon_turn | 0.005 | 0.003 | 0.000 |
| gideon_vigil | 0.089 | 0.005 | 0.000 |
| gideon_walk | 0.009 | 0.004 | 0.000 |
| gideon_hoh_catch | 0.043 | 0.007 | 0.000 |
| gideon_hoh_combo | 0.117 | 0.009 | 0.002 |
| gideon_hoh_death | 0.070 | 0.011 | 0.003 |
| gideon_hoh_empty | 0.004 | 0.004 | 0.000 |
| gideon_hoh_groundstorm | 0.052 | 0.009 | 0.002 |
| gideon_hoh_heaven | 0.127 | 0.086 | 0.000 |
| gideon_hoh_hit | 0.011 | 0.002 | 0.000 |
| gideon_hoh_idle | 0.004 | 0.003 | 0.000 |
| gideon_hoh_javelin | 0.070 | 0.016 | 0.001 |
| gideon_hoh_lunge | 0.052 | 0.005 | 0.001 |
| gideon_hoh_parry | 0.012 | 0.006 | 0.000 |
| gideon_hoh_prayer | 0.020 | 0.003 | 0.000 |
| gideon_hoh_rain | 0.010 | 0.004 | 0.000 |
| gideon_hoh_rapture | 0.007 | 0.004 | 0.000 |
| gideon_hoh_run | 0.038 | 0.004 | 0.000 |
| gideon_hoh_shieldthrow | 0.054 | 0.028 | 0.002 |
| gideon_hoh_stagger | 0.040 | 0.003 | 0.000 |
| gideon_hoh_swordcombo | 0.141 | 0.009 | 0.007 |
| gideon_hoh_throw | 0.091 | 0.009 | 0.003 |
| gideon_hoh_thunderstep | 0.027 | 0.002 | 0.000 |
| gideon_hoh_walk | 0.005 | 0.004 | 0.000 |
| bell_ringer_choir | 0.086 | 0.023 | 0.000 |
| bell_ringer_climb | 0.071 | 0.010 | 0.000 |
| bell_ringer_death | 0.145 | 0.084 | 0.000 |
| bell_ringer_drop | 0.149 | 0.017 | 0.000 |
| bell_ringer_hit | 0.065 | 0.001 | 0.000 |
| bell_ringer_idle | 0.019 | 0.003 | 0.000 |
| bell_ringer_knell | 0.091 | 0.014 | 0.000 |
| bell_ringer_lash | 0.132 | 0.009 | 0.000 |
| bell_ringer_roar | 0.077 | 0.007 | 0.000 |
| bell_ringer_run | 0.047 | 0.002 | 0.000 |
| bell_ringer_slam | 0.078 | 0.003 | 0.000 |
| bell_ringer_spin | 0.036 | 0.028 | 0.000 |
| bell_ringer_swing | 0.077 | 0.004 | 0.000 |
| bell_ringer_toll | 0.099 | 0.003 | 0.000 |
| bell_ringer_trap | 0.163 | 0.006 | 0.000 |
| bell_ringer_walk | 0.055 | 0.004 | 0.000 |
| evelyn_judged_block | 0.009 | 0.002 | 0.000 |
| evelyn_judged_bound | 0.071 | 0.084 | 0.000 |
| evelyn_judged_brace | 0.002 | 0.002 | 0.000 |
| evelyn_judged_crownbash | 0.040 | 0.003 | 0.000 |
| evelyn_judged_death | 0.063 | 0.010 | 0.000 |
| evelyn_judged_hit | 0.009 | 0.002 | 0.000 |
| evelyn_judged_idle | 0.004 | 0.003 | 0.000 |
| evelyn_judged_listen | 0.004 | 0.005 | 0.000 |
| evelyn_judged_lunge | 0.063 | 0.072 | 0.000 |
| evelyn_judged_roar | 0.036 | 0.004 | 0.000 |
| evelyn_judged_run | 0.044 | 0.003 | 0.000 |
| evelyn_judged_rush | 0.026 | 0.002 | 0.000 |
| evelyn_judged_scales | 0.018 | 0.004 | 0.000 |
| evelyn_judged_sealslam | 0.028 | 0.003 | 0.000 |
| evelyn_judged_twohand | 0.085 | 0.006 | 0.000 |
| evelyn_judged_verdict | 0.161 | 0.003 | 0.000 |
| evelyn_judged_walk | 0.010 | 0.005 | 0.000 |
| lazarus_block | 0.013 | 0.013 | 0.000 |
| lazarus_brace | 0.002 | 0.002 | 0.000 |
| lazarus_burrow | 0.008 | 0.002 | 0.000 |
| lazarus_charge | 0.411 | 0.040 | 0.000 |
| lazarus_chop | 0.195 | 0.022 | 0.000 |
| lazarus_death | 0.166 | 0.018 | 0.000 |
| lazarus_emerge | 0.046 | 0.004 | 0.000 |
| lazarus_graves | 0.098 | 0.014 | 0.000 |
| lazarus_guard | 0.019 | 0.017 | 0.000 |
| lazarus_hit | 0.015 | 0.005 | 0.000 |
| lazarus_idle | 0.002 | 0.002 | 0.000 |
| lazarus_rise | 0.148 | 0.046 | 0.000 |
| lazarus_roar | 0.020 | 0.019 | 0.000 |
| lazarus_roots | 0.151 | 0.029 | 0.000 |
| lazarus_run | 0.317 | 0.092 | 0.000 |
| lazarus_toss | 0.084 | 0.028 | 0.000 |
| lazarus_walk | 0.036 | 0.006 | 0.000 |
| lazarus_whirl | 0.109 | 0.013 | 0.000 |


Headline: Cerberus death 1.274 -> 0.021 (60 + optimizer) -> 0.000; Lazarus charge 0.411 -> 0.040 -> 0.000.

## Cost
Imported Guardian clip data (.godot/imported, the 18 clips .scn): 10.7 MB at 30, 17.5 MB at 60 with the optimizer, 34.3 MB at
60 with it off (every bone track keeps every frame). One Guardian's clips are 0.7-3.6 MB, and one Guardian is loaded at a time.
If that is too much, a tighter optimizer (for example 0.001/0.001) would be the middle road. It is not measured here.

## Before/after takes (AMSA-approved motion changes, so look)
`<guardian>/<guardian>_30_vs_60.mp4`: left = baseline import (30 fps, 7e41a688), right = this branch. Same frames, 60 fps.
Rendered with tools/probe/clip_take.tscn, which builds the Guardian the way the game does (Enemy.create: model, own clips via
GuardianClips, held props, springs, joint locks). It uses the game camera (orthographic, pitch 38, yaw 45, zoom 8) over a
0.5 m checker floor, so slides show. AI and physics are off; only the clip, the springs and the game's skeleton layers run.
No room was needed for a clip comparison; the same scene was used for both sides.
Clips: Cerberus death, Lazarus charge + run, and for each of the six both its worst clip at 30 and its worst at 60 with the optimizer:
Malakar block + sweep, Gideon oath + stagger, HoH swordcombo + heaven, Bell Ringer trap + death, Evelyn judged verdict + bound.
- `<clip>_sheet.jpg`: 8 even frames, plus the 4 frames where before and after differ most (top row before, bottom row after).
- `<clip>_worst_p30.jpg` / `_worst_p60_opt.jpg`: 5 frames, 2 apart, around the probe's worst frame, cropped large.
- `pops.txt`: clips where the full 60 fps data has bigger frame-to-frame jumps than the 30 fps import showed. These are motion
  in the Blender clips that 30 fps halved. They are listed so they can be looked at; they are not caused by this change.

## Visual check (I looked at every sheet and worst-frame strip)
Nothing reads worse at the game camera. Weapons and shields stay in the same hands at the same angles, the hands stay on the
hafts, the feet plant on the same squares, and the loop seams are unchanged (pose-at-end vs pose-at-start is identical at 30 and 60
for every idle/walk/run/march/rush). The differences, one by one:
- **Cerberus death:** 0.80-0.90 s, the front paw (fleg_toes.r). In the clip it goes from knuckled under to flat in one 60 fps
  frame. The 30 fps import showed a halfway pose for one frame; now it snaps as authored. You can only see it in a close crop;
  at z8 the body hides it as he goes down. Clip-side; a fix would be a re-key of that paw.
- **Lazarus charge / run:** no visible change from the front (the shield covers the kilt). The probe shows the kilt tip
  bones (kilt_*_lo_lo_lo_lo) jump 0.41 (charge) and 0.32 (run) in one frame at 0.20 s, about twice what 30 fps showed.
  From the side or back that could read as a kilt flick. Clip-side.
- **Malakar block / sweep, Gideon oath / stagger, Evelyn judged verdict / bound:** the same read before and after, apart from
  finger curl and toe angle that you only see in a crop.
- **Gideon HoH heaven:** at 3.17-3.23 s the sword hand turns the blade about 10 deg further down. That is the clip as authored
  (the optimizer had removed those finger and hand keys). The blade pointing down in that recovery is the same in both.
- **Bell Ringer trap / death:** the rope ends (spring_chain_ra/rb) take slightly different shapes around 1.1 s (trap) and
  2.0 s (death). These are the clip's own keyed rope bones; the game's springs run on top the same way. The bell stays in hand.
- Larger 60 fps jumps worth a look in other clips (pops.txt, clip-side, not in these takes): gideon_kneel handslot.l
  0.21/frame at 1.27 s, abbess_death handslot.r 0.30 at 0.07 s, lazarus_chained_cyclone chain 0.32, gideon_fj_plant cape 0.30,
  lucia_death toes 0.24 at 1.75 s.

## Tests
Full suite on the branch, compared with the 7e41a688 baseline (5138 ok / 26 known fails):
- Final run (with the DroppedProps fix): **5135 ok / 28 fail, 0 parse or compile errors**. The two SCRIPT ERRORs are
  serial_gate's (in the baseline too) and one in the co-op test code (the baseline had one in net_session instead).
- The new group `guardian_clip_import` passes: all 18 Guardian clip imports at fps 60 with the optimizer off, and
  malakar_sweep keeps a key on every 60 fps frame (121 keys over 2.00 s).
- Every failure outside the baseline list was re-run on its own, on the branch and on 7e41a688:
  - co-op/net (coop_play, coop_sync, net_lobby, net_session): pass and fail in turn on both trees.
  - crash_reports: also passes on the branch alone. Its trail file lives in user://, which every Godot run of the project on
    this PC shares.
  - swing_poses "the killing blow turns the body to fall away from it": the floor seed is random each run. Re-run with a
    fixed seed on both trees: seed 52 passes on both, and seed 7 fails on both with the same position and the same turned
    fall (1.83 rad). So it comes from the layout, not this change.
  - olivier_garnish and vfx_abbess: these fail on 7e41a688 alone too.
- **One real regression, found by the suite and fixed:** guardian_death_props "lazarus: they are handed back to the clip
  smoothly" failed at 0.529 m a frame (baseline 0.023).
  - The cause is DroppedProps (scripts/world/dropped_props.gd). Its "same pose as the frame before" cache compared the
    prop slot's world transform, but it replayed the slot's local pose relative to its parent.
  - Lazarus's rise holds the axe still on the floor for its first 0.17 s while the hand above it moves. Now that every 60 fps
    frame is an exact key, that world transform repeats exactly, so the cache hit. The stale local pose then carried the axe
    0.44 m along with the hand, and it snapped back when the clip lifted it.
  - At 30 fps the interpolated in-between frames never repeated exactly, so the cache never hit there. This was checked with
    debug prints on both trees.
  - Fix: the settled place is now kept in the skeleton's frame and put back under the parent's current pose. With it, the
    check reads 0.030 m a frame, inside its `< 0.03` limit. The leftover over the baseline's 0.023 is the clip's sharper lift
    at 0.18 s, which is the real 60 fps data.
  - In the game, this would have shown as Lazarus's axe sliding across the floor as he rises.

## Follow-up (2026-12-16 evening): branch commit d9ffd831

### `fps60_before_after.mp4` (for AMSA)
Game camera (orthographic, pitch 38, zoom 8). Left: tripo-rigs 7e41a688, clips imported at 30 fps. Right: tripo-rigs-fps60 d9ffd831.
Lazarus charge, then Cerberus death, each at full speed and then at half speed.
At this camera the two look the same. Lazarus's front kilt is behind his shield, and Cerberus's paw snap at 0.80-0.90 s is too
small to see at z8. The gain is in the data (the numbers above), not in anything you can see at the game zoom.

### Optimizer middle road: tried, rejected, optimizer stays OFF
Every clip of all 18 glbs was probed against Blender for each setting. "Clip data" is the imported .scn total.
| setting (velocity/angular/precision) | clip data | worst error | clips over 0.01 (of 313) |
|---|---|---|---|
| off | 34.3 MB | 0.0072 | 0 |
| 0.001/0.001/1 | 2.3 MB | 1.8648 | 313 |
| 0.0005/0.0005/1 | 2.3 MB | 1.8705 | 313 |
| 0.001/0.001/3 | 18.0 MB | 0.0922 | 32 |
| 0.001/0.001/4 | 21.1 MB | 0.0918 | 30 |
| 0.0005/0.0005/5 | 21.6 MB | 0.0614 | 25 |


- Precision 1 rounds the keys away (about 1.9 rig units off).
- With precision 3-5, tighter velocity and angular errors barely help. The same kilt, finger and toe errors (0.03-0.09) stay
  whatever the tolerance. The optimizer drops the last held key before the kilt's 2-frame stride jumps, so the jump starts early.
- No setting meets both conditions: <= 0.01 on every clip, and much smaller than 34.3 MB. So the branch keeps the optimizer
  off (34.3 MB).
- Per-glb worst errors for each setting are in `optimizer_table.md`.

### Three authored pops eased in the clips
These are glb edits made with `tools/probe/smooth_pops.py`. Only the named bones' keys inside the window move; every other key,
bone and clip, and the glb's JSON, stay byte-identical. No rests changed. The edits must be re-applied if these clips are
re-exported from Blender.

Each entry: frames (60 fps), bones, then the clip's largest frame-to-frame step (rig units, relative to the hips), before -> after.
- **lazarus_charge**
  - Frames 9..14 and 27..32, the front kilt (kilt_f, kilt_fl and kilt_fr chains).
  - Step 0.412 -> 0.210.
  - All three front panels jump together in 2-frame stride bursts at 0.20 s and 0.50 s, so all three chains are eased.
    Easing kilt_fr alone would tear the panels apart.
- **lazarus_run**
  - Frames 11..16 and 32..37, the front kilt as above.
  - Step 0.322 -> 0.243.
  - What is left (0.24 at 0.30 s, 0.23 at 0.65 s) is smaller kilt steps outside the bursts.
- **lazarus_chained_cyclone**
  - Frames 26..28 and 30..33, spring_chain_wr_1 (drives wr_2 and wr_3).
  - Chain step 0.316 -> 0.194.
  - Frame 27 was a lone off-path key, and the chain also jumped 78 deg after a 4-frame hold.
  - The clip's max stays 0.310: the back kilt (kilt_b, kilt_bl, kilt_lb) has its own 2-frame burst at 0.45 s. That was not in
    scope and is left as is.
- **gideon_kneel**
  - Frames 75..79, upperarm.l and hand.l.
  - handslot.l step 0.208 -> 0.065; the clip's max step is 0.118 (right fingers, unchanged).
  - The arm snapped 24 deg in one frame. handslot.l's own track was already smooth and is untouched, so the prop stays in the
    hand. The hand moves at most 2.4 cm off its old path over 3 frames.

Checks:
- Feet, toes, hips, the right hand and the first and last frame of every clip (loop seams) are unchanged.
- Only the listed clips changed.
- The Godot import of the edited glbs matches the edited data to 0.0000. Every other clip in those glbs still matches Blender
  to 0.000.
- Gideon's cape springs and the death toes were left as they are.
- Tests: guardian_clip_import, guardian_death_props, own_clips_only, vfx_lazarus, vfx_lazchained, vfx_gideon, gideon_kit,
  gideon_r2_attacks, gideon_handoff, gideon_r2_looks and gideon_transition all pass (491 ok, 0 fail, 0 script errors). The import
  setting did not change, so the full suite was not re-run.

# Inquisitor arm fix (round 2), 2026-12-23

Branch `arm-fix-inquisitor` (from tripo-rigs ec8a6c43), commits f601cd62, 7a40df4f, d0d56e9f, 4251fc82 (tip 4251fc82). **Nothing is merged.**
Changed: `assets/characters/guardians/inquisitor/inquisitor_clips.glb`. Tools: `tools/character_fit/inquisitor_armfix/`. `run.sh` rebuilds the clips from ec8a6c43; a rerun matched the shipped file exactly (chdiff: no changed nodes).

## What was fixed
Only arm bones were changed: upperarm / lowerarm / wrist / hand / handslot .r, forearm_tw.r, and the helpers upperarm_tw / elbow_h / deltoid. chains L also changed the .l upper arm, lowerarm, wrist and helpers, plus handslot.l on f69–f71 (fix 5); hand.l is unchanged. Rests, nodes and skins are byte-identical. All 14 clip lengths and event times are unchanged.

1. **Brand grip (every R clip).** One regrip: the hand is turned 14° about the palm normal and handslot.r is counter-rotated, so the iron keeps its exact world rotation.
   - Idle wrist deviation went from 34 to 20.
   - The fist moves about 1 cm on the haft. That is the only change to the iron in the loco and idle clips.
2. **Pronation of verdict, roar and brand R.** The upper arm is rolled per frame with the elbow kept on its hinge, then a forearm_twist pass runs at share 0.85 (forearm_tw takes 0.40, wrist 0.84). Small grip trims around the haft were added in splash, pyre, roar and verdict.
   - verdict: total 131 → 81, joint 52 → 13.
   - roar: 107 → 81.
   - brand: 97 → 81.
   - confess, pyre and heat were brought inside the limits the same way.
3. **chains R inverted elbow.** The upper-arm roll needed about 80°, and this brings CAP from 138 to 57. Rolling the arm that far would leave the wrist at about −125 total, so the fist is also rolled around the haft (up to about 50°).
   - The iron's rotation stays exact. It moves up to 6.8 cm over those frames; main accepted this.
   - chains L: upper-arm roll only, CAP 124 → 54. The shackle fist is unchanged (0.000 mm).
4. **roar f1 source bug, fixed.** The source had a one-frame 30° wrist.r key pop at f1: only wrist.r popped, and it flicked the iron head 37 cm for one frame. It was removed by slerping the hand between its neighbours. This is the only frame where the iron's world rotation differs from the source (motion.txt: roar ironR 30.00, which is the pop itself).
5. **chains L shackle flick, source, fixed (the §22 world-turn gate's SPIKE).** At f69 the source's per-frame handslot.l keys flick the shackle's line 21° out and bring it back within 3 frames (33° out at f70, within 7.6° again by f72).
   - The shackle's rotation in the chest frame is now slerped from f68 to f72, and handslot.l is re-solved under the unchanged hand (`wspike.py`).
   - Only handslot.l rotation changed, on f69–f71 (up to 30.7°). The shackle's world position is unchanged (0.000 mm).

## Gates, every frame, before → after

**Arm audit A** (`handoff/tools/arm_audit/arm_audit.py`): 15 FAIL rows → **28/28 PASS, 0 FAIL**.
**arm_b B** (`arm_b/arm_audit.py`): 15/28 clip-arms failing → **0/28**.
**elbow_gate §18:** PASS → PASS.

The A table lists the R arm of every clip plus chains L. Columns:
- CAP is the bend plane vs the natural hinge at flex > 110 (limit 60). Inverted means 120.
- joint ≤ 30, total ≤ 85, wrist flex ≤ 40, dev ≤ 25.
- hand turn ≤ 15 per frame (30 in strike windows, never 45).

| clip | arm | CAP (flex>110) | joint | total | wrist flex | dev | hand turn | verdict |
|---|---|---|---|---|---|---|---|---|
| brand | R | 0 | 18 → 13 | 97 → 81 | 25 | 36 → 20 | 17 | WRIST 51f → PASS |
| chains | L | 124 → 54 | 0 | 21 → 34 | 20 | 10 | 5 | CAP 27/17 → PASS |
| chains | R | 138 → 57 | 45 → 13 | 70 → 82 | 4 → 17 | 38 → 22 | 10 → 13 | CAP 90/97 WRIST 93f → PASS |
| confess | R | 0 | 12 → 19 | 69 → 65 | 10 | 34 → 21 | 37 → 25 | WRIST 53f SNAP → PASS |
| death | R | 0 | 12 → 7 | 42 | 0 | 34 → 20 | 4 | WRIST 9f → PASS |
| heat | R | 0 | 12 → 13 | 86 → 81 | 10 | 34 → 21 | 5 | WRIST 25f → PASS |
| hit | R | 0 | 12 → 7 | 42 | 1 | 35 → 21 | 5 | WRIST 31f → PASS |
| idle | R | 0 | 12 → 7 | 42 | 0 | 34 → 20 | 0 | WRIST 192f → PASS |
| pyre | R | 0 | 16 → 12 | 83 → 78 | 37 → 34 | 44 → 24 | 20 → 18 | WRIST 78f SNAP → PASS |
| roar | R | 0 | 28 → 13 | 107 → 81 | 42 → 36 | 41 → 22 | 30 → 8 | WRIST 130f SNAP → PASS |
| run | R | 0 | 12 → 7 | 42 | 3 → 2 | 35 → 21 | 0 → 1 | WRIST 48f → PASS |
| shackle | R | 0 | 13 → 7 | 43 | 9 | 37 → 20 | 8 | WRIST 90f → PASS |
| splash | R | 0 | 16 → 7 | 42 | 27 | 35 → 22 | 9 → 7 | WRIST 42f → PASS |
| verdict | R | 0 | 52 → 13 | 131 → 81 | 9 | 39 → 21 | 20 → 18 | WRIST 139f SNAP → PASS |
| walk | R | 0 | 12 → 7 | 42 | 0 | 33 → 19 | 0 | WRIST 84f → PASS |

The B rows all PASS after. B elbow az > 90 at flex > 60 (the second inverted-elbow definition): chains R went from 100 frames to 0 and chains L from 36 to 0. Both definitions now pass. The "az45" counts that remain are B's info rule, not a failure: chains R 100, chains L 44, pyre R 62.

### §22 world-turn gate, exact rule (`tables/world_turn_before.txt`, `world_turn_after.txt`, `wturn_iq.py`)
The gate is a copy of armfix_gideon_hoh's `b2/wturn.py`, with the same maths. It measures the upper arm, forearm, hand and prop line (handslot +Y), each against the chest, on every 60 fps frame.
- OVER: more than 45° in one frame.
- FAST: more than 30° in one frame outside the strike windows (hit −0.2/+0.1 s, whoosh ±0.1 s).
- SPIKE: a step over 20° that comes back within 1–3 frames to within half of that turn.

**Strike windows: the shackle clip's `chain` event counts as one (coordinator, 2026-12-23).** In the shackle clip the `chain` event at 1.417 s is the shackle yank's action beat, so the gate gives it ±0.1 s like a whoosh (f79–f91). This is the `BEAT` entry in `wturn_iq.py`.
- The yank there turns the shackle's line up to 37.8°/frame (f85; the upper arm 29.3°). That is under the 45° cap and does not reverse.
- The source has the same turns: this arm was not changed (0 tracks).
- See `inquisitor_shackle_l_f080_090_strip.jpg`, every frame f80–f90.

The table gives the largest per-frame turn of each segment, before → after.

| clip | arm | upper arm | forearm | hand | prop line | OVER / FAST / SPIKE | verdict |
|---|---|---|---|---|---|---|---|
| brand | L | 11.1 | 11.1 | 11.1 | 10.4 | 0/0/0 | PASS |
| brand | R | 5.1 → 6.8 | 5.2 → 5.1 | 12.6 | 12.5 | 0/0/0 | PASS |
| chains | L | 12.1 → 12.0 | 22.6 → 21.3 | 21.8 | 21.0 → 19.2 | 0/0/1 → 0/0/0 | FAIL  frames f69* → PASS |
| chains | R | 1.3 → 8.1 | 16.5 → 17.7 | 22.0 → 19.5 | 17.8 | 0/0/0 | PASS |
| confess | L | 10.0 | 11.5 | 11.4 | 7.2 | 0/0/0 | PASS |
| confess | R | 13.5 → 19.3 | 23.0 → 24.2 | 41.4 → 40.6 | 39.1 | 0/0/0 | PASS |
| death | L | 3.4 | 2.3 | 3.3 | 8.1 | 0/0/0 | PASS |
| death | R | 5.8 | 4.0 | 4.3 | 7.4 | 0/0/0 | PASS |
| heat | L | 4.4 | 2.9 | 5.4 | 5.4 | 0/0/0 | PASS |
| heat | R | 3.5 | 3.0 | 4.8 → 4.7 | 2.7 | 0/0/0 | PASS |
| hit | L | 5.6 | 6.2 | 6.4 | 5.6 | 0/0/0 | PASS |
| hit | R | 0.8 | 4.2 | 6.0 | 6.0 | 0/0/0 | PASS |
| idle | L | 0.2 | 0.2 | 0.2 | 0.2 | 0/0/0 | PASS |
| idle | R | 0.0 | 0.1 | 0.0 → 0.1 | 0.0 → 0.1 | 0/0/0 | PASS |
| pyre | L | 28.2 | 25.7 | 25.7 | 30.7 | 0/0/0 | PASS |
| pyre | R | 22.7 → 21.0 | 24.8 → 22.9 | 28.2 → 24.8 | 21.6 | 0/0/0 | PASS |
| roar | L | 5.9 | 8.0 | 7.9 | 7.5 | 0/0/0 | PASS |
| roar | R | 3.5 → 4.7 | 7.0 → 7.6 | 30.0 → 13.6 | 27.0 → 11.1 | 0/1/1 → 0/0/0 | FAIL  frames f1* f2 → PASS |
| run | L | 6.5 | 12.9 | 12.8 | 11.7 | 0/0/0 | PASS |
| run | R | 1.1 | 1.1 | 1.0 → 1.2 | 1.0 | 0/0/0 | PASS |
| shackle | L | 29.3 | 19.7 | 19.6 | 37.8 | 0/0/0 | PASS |
| shackle | R | 4.5 | 3.6 | 8.4 → 8.2 | 5.7 | 0/0/0 | PASS |
| splash | L | 1.6 | 2.1 | 5.8 | 5.7 | 0/0/0 | PASS |
| splash | R | 5.6 | 13.5 | 20.8 → 18.5 | 20.6 | 0/0/0 | PASS |
| verdict | L | 12.5 | 12.4 | 12.5 | 15.0 | 0/0/0 | PASS |
| verdict | R | 8.3 → 12.2 | 8.5 → 11.7 | 22.0 → 21.3 | 21.9 | 0/0/0 | PASS |
| walk | L | 3.3 | 4.6 | 4.5 | 4.0 | 0/0/0 | PASS |
| walk | R | 0.1 | 0.4 | 0.4 | 0.3 | 0/0/0 | PASS |

**WORLD PASS after, on every clip and both arms.**
- roar R fails before (the f1 pop) and passes after.
- chains L fails before (the shackle flick, fix 5 above) and passes after.

Also from `tables/world_flips.txt` (the earlier >45° check): 0 frames after. Shackle fist + hand.l world position, after vs before: 0.000 mm in every clip.

### What moved in the world (`tables/motion.txt`)
Shoulder, elbow and wrist positions are unchanged (0.00 mm in every clip). The iron's world rotation is unchanged everywhere except roar f1 (see 4.). The shackle's world rotation is unchanged except chains f69–f71 (see 5.; motion.txt chains L 30.67), and its position is unchanged everywhere. The iron's world translation changed by at most:

| clip | iron moved (max) |
|---|---|
| chains | 6.81 cm (the fist roll around the haft, accepted) |
| splash | 3.55 cm |
| roar | 3.09 cm |
| pyre | 2.67 cm |
| verdict | 1.85 cm |
| brand, run, shackle | 1.20 cm |
| others | 0.99 cm |

Iron head at the hit and contact events: brand 0.99 cm, chains 4.85 cm, confess 0.94 cm, heat 0.79 cm, pyre 1.61 cm, splash 2.49 / 2.56 cm, verdict 1.44 cm, shackle 1.20 cm, death drop/floor 0.

### chains: chain attachment and contact
- **Chain links.** No chain link attaches to the iron. The chains clip's chain FX (`Chains.burst`) rise from the floor. The shackle chain hangs from handslot.l, which is unchanged (0.000 mm). The belt chains are spring bones on the hips, which are untouched.
- **Iron-anchored FX.** The glow, heat, streak and verdict chains decal follow the iron mesh or `iron_head()`, so they move with it, at most the distances above.
- **Hit point.** At the chains hit the iron head is 4.85 cm off, with the same rotation. In the game camera view the hit reads the same; see `inquisitor_chains_r_strip.jpg` and `inquisitor_chains_r_before_after.gif` at the game camera and in close-up.

### Face and ≥ 8 cm clearance
**Face-only silhouette.** The gate counts how many frames the brand crosses the face silhouette, per view:
- fl, fr and front;
- the game camera at az45, plus its 2D projection;
- az0, plus its 2D projection.

The 3D clearance is measured from the brand and from the shackle to the head mesh.

| clip | fl | fr | front | game | game2d | gamef | gamef2d | brand clear min (cm) | shackle clear min (cm) | frames < 8 cm |
|---|---|---|---|---|---|---|---|---|---|---|
| brand | 14 → 13 | 0 | 11 | 0 | 0 | 0 | 0 | 53.7 → 54.3 | 73.7 | 0 → 0 |
| chains | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 52.2 → 55.8 | 31.3 | 0 → 0 |
| confess | 38 → 35 | 0 | 0 | 0 | 15 → 14 | 0 | 0 | 53.9 → 54.9 | 69.7 | 0 → 0 |
| death | 0 | 0 | 0 | 0 | 8 | 0 | 7 | 78.2 → 78.8 | 83.1 | 0 → 0 |
| heat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 35.4 | 36.5 | 0 → 0 |
| hit | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 78.3 → 78.9 | 82.3 | 0 → 0 |
| idle | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 77.3 → 78.0 | 82.2 | 0 → 0 |
| pyre | 15 → 14 | 0 | 7 | 0 | 0 | 7 → 6 | 7 → 6 | 26.0 → 25.9 | 10.4 | 0 → 0 |
| roar | 13 | 0 | 0 | 0 | 2 | 0 | 0 | 50.4 → 51.6 | 76.1 | 0 → 0 |
| run | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 68.7 → 69.4 | 74.8 | 0 → 0 |
| shackle | 45 → 44 | 0 | 0 | 0 | 0 | 0 | 0 | 75.8 → 76.4 | 44.4 | 0 → 0 |
| splash | 9 | 0 | 25 | 0 | 0 | 28 → 27 | 28 → 27 | 18.1 → 17.8 | 83.8 | 0 → 0 |
| verdict | 7 | 0 | 0 | 0 | 1 | 0 | 0 | 42.0 → 42.2 | 43.3 | 0 → 0 |
| walk | 17 → 16 | 0 | 0 | 0 | 0 | 0 | 0 | 78.6 → 79.2 | 80.5 | 0 → 0 |

Head + hat silhouette (the wide brim), crossing frames that changed:
- brand brand/head:fl: 24 → 23 (worst gap -0.194 → -0.193 m)
- brand brand/head:front: 17 → 16 (worst gap -0.195 → -0.196 m)
- chains brand/head:fl: 10 → 9 (worst gap -0.078 → -0.081 m)
- chains brand/head:game2d: 0 → 1 (worst gap 0.008 → -0.001 m)
- confess brand/head:fl: 97 → 94 (worst gap -0.112 → -0.108 m)
- heat brand/head:fl: 61 → 58 (worst gap -0.052 → -0.061 m)
- idle brand/head:fl: 160 → 150 (worst gap -0.057 → -0.050 m)
- pyre brand/head:fr: 4 → 2 (worst gap -0.031 → -0.028 m)
- pyre brand/head:game: 60 → 61 (worst gap -0.134 → -0.135 m)
- pyre brand/head:game2d: 60 → 61 (worst gap -0.134 → -0.135 m)
- roar brand/head:fl: 46 → 44 (worst gap -0.158 → -0.152 m)
- splash brand/head:fl: 17 → 18 (worst gap -0.192 → -0.192 m)
- splash brand/head:front: 37 → 38 (worst gap -0.114 → -0.118 m)
- verdict brand/head:fl: 70 → 65 (worst gap -0.191 → -0.188 m)
- verdict brand/head:game2d: 16 → 28 (worst gap -0.202 → -0.207 m)
- walk brand/head:fl: 44 → 41 (worst gap -0.046 → -0.039 m)

**Shackle vs the face, unchanged.** The source's shackle crossings are the same before and after: chains fr 1 / front 3 frames (f46–f57), pyre front 7, game 1, game az0 8.

**Re-checked after fix 5.** The chains face and clearance gate was re-run on the final clips (`tables/face_clear_after_chains_final.log`). Every view and both clearances came out identical: shackle min 31.3 cm (f47), brand 55.7 cm, 0 frames under 8 cm.

**The fix adds no face crossings.** Every face-only count is the same or lower. The crossings that remain come from the source's authored paths: the brand passes over the face from fl / front in many clips, and splash also crosses at game az0 (28 → 27 frames).

**The fix adds no clearance failures.** No frame is under 8 cm, before or after. The closest point is the shackle at 10.4 cm in pyre, which is unchanged. The brand's closest is 17.8 cm in splash.

**Head + hat silhouette changes.** This silhouette includes the wide hat brim, so it crosses nearly everywhere in the source.
- verdict game2d, 16 → 28: in the 2D projection the iron sits behind the brim. The 3D in-front game view stays at 0.
- The other changes are ±1 frame (chains game2d 0 → 1 at −1 mm).

## In-game probe
**probe_cmp PASS**, twice: with the game layers on, and bare. The run was a Godot 4.7.2 import of the branch, then `probe_iq.tscn` played every clip at 60 fps in game. `probe_cmp_iq.py` compared every arm bone and both prop mounts against Blender FK of the shipped glb (`tables/probe_cmp_layers_on.txt`, `probe_cmp_bare.txt`). The limit is 1 cm / 1°.
- All 14 clips match to 0.000 cm / ≤ 0.041°, bones and props.
- The one exception is walk's last frame (f83): 0.365 cm / 0.78° on lowerarm.l. That is the loop wrap to f0, and it is on an arm the fix did not change.

## Self-review (§13) and independent reviewer
**Self-review findings, all fixed before the review:**
- skip-unchanged used too coarse a threshold;
- the visor gate first counted the hat brim;
- a rate cap on roll changes in the strike windows;
- the roar f1 pop.

**One independent reviewer** received the sheets and the checklist, not my conclusions. Verdict: **pass for every clip.** Its flags:
- **chains R, elbow (should-fix or accept).** In the close-ups at f12–f104 (worst f20–f36), dark shards of the sleeve's torn inner edge show around the elbow. The source's inverted elbow hid them.
  - I checked by restoring each helper track to the source: upperarm_tw, elbow_h, forearm_tw and deltoid. The shards stay in every case (`inquisitor_chains_r_elbow_helper_test.jpg`). This is mesh: Tripo's flat sleeve triangles at a 123° bend.
  - It matches guardian_lessons §4 (the death sleeve shards): no change to elbow angle, forearm roll or twist hides these; only re-meshing or moving the whole arm would. Neither is in scope.
  - At in-game pixels the elbow reads as a closed, rounded sleeve in both, with the cuff line intact (`inquisitor_chains_r_elbow_gamepx.jpg`, f20 / f28 / f36 at az0 and az45). **Left as is**, under the game-camera bar. A sleeve re-mesh (like gideon_mesh_fix/sleeve.py) is the follow-up if it should go in the close-ups too.
- **Minor, all within limits:**
  - chains R total now sits at −80 to −82 (it was −39 to −70; limit 85), with no cuff twist;
  - roar f98 wrist flex 35, pyre f134 flex 34 (limit 40);
  - pyre f113 hand turn 14 (limit 15);
  - chains L cuff texture slits come into view;
  - a small cuff spike at heat f42 / f63, close-up only.
- **Already in the source and not touched (arm-only scope):**
  - splash f60: the iron block overlaps the hat and face on screen at the game cameras. It is 17.8 cm clear in 3D.
  - the haft over the hat in pyre f48–f113;
  - an open hand at the brand hit (f45 / f60), pyre, roar and splash;
  - the fist inside the cuff in confess;
  - the iron head in the robe at confess f66.
- **Confirmed by the reviewer:**
  - no inverted elbow in any AFTER frame;
  - forearm roll at most 23 at flex > 110;
  - the fist holds the same place on the haft;
  - the iron looks the same from the game camera;
  - the roar pop is gone;
  - the free left arm is unchanged;
  - the regrip reads better seated.

## Sheets
- `inquisitor_<clip>_r_strip.jpg`: before above after, the same 6 frames. Rows: a close-up from the game camera direction with bones and elbow arrows, then the game camera at az0 and az45. Strips exist for verdict, roar, brand, chains_r, chains_l, confess, pyre, splash and heat, plus `inquisitor_regrip_r_strip.jpg` (idle, walk, run, hit, shackle and death at one frame each).
- `inquisitor_<clip>_r_before_after.gif`: the movie, before | after, at the game camera (game pixel density) and a close-up following the R forearm.
- `worst_total/`: full-size forearm and wrist sheets at each clip's worst-TOTAL frame, before and after (both the before-worst and the after-worst frame).
- `inquisitor_chains_l_spike_strip.jpg`: chains L f66 and f68–f72, before above after: the shackle flick (fix 5).
- `inquisitor_shackle_l_f080_090_strip.jpg`: shackle L, every frame f80–f90 (the yank at the `chain` beat; this arm is unchanged).
- `inquisitor_chains_r_elbow_gamepx.jpg` and `inquisitor_chains_r_elbow_helper_test.jpg`: the chains R elbow check described above.
- `tables/`: A and B audits before and after, elbow_gate, the §22 world-turn gate before and after, world flips, motion, channels changed, and the face / clearance logs.

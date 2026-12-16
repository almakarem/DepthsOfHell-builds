# MB2 robed man (tripo-mobs), base rig + clips, round 2

Serves: cultist (dagger R + open book L), druid (staff R), candle_bearer (taper pole R), confessor (cross rod R),
drowned_monk (censer not built yet, see below). Game size 1.8 m (scale 0.766). Branch `tripo-mobs-mb2`.

## Rig
- rig_a `mob_mb2`: CC0 cuff hands (the Tripo hands and forearms were separate islands about 1.2 cm off the sleeves),
  bell sleeves riding the arm (bell_sleeve + body_part + sleeve_drape), the robe on the legs in kilt "legs" mode,
  remeshed robe and sleeves (L 0.035), robe springs off.
- Caps: shoulder_raise 130, shoulder_back 30, elbow 130, forearm_roll 80, wrist 35, hip_forward 30, hip_back 25,
  hip_out 30, knee 60, shin_back 40, head_turn 30.
- Triangles: 18,000 (budget 8-20k). This round was 45.9k: the remeshed robe plus 13k in the CC0 hands.
  - The robe remesh is now off. The body is collapse-decimated by tools/mob_tripo/decimate_rig.py. The 5
    corrective shape keys are carried over through a Surface Deform, and the bone rests are unchanged (0.000 move).
  - Decimating the remeshed robe smeared its texture at the UV seams; the Tripo robe decimates cleanly.
- See-through, backfaces from 6 views at rest (closeups/seethru.jpg): game 3/4 0.10 %, worst view 0.35 %
  (right side). The limit is 1 %.
- The body glb no longer carries the stock Rig_Medium actions. With them, Godot gave the model its own
  AnimationPlayer, and every own/ track ("Skeleton3D:<bone>") failed to resolve in the tests.

## Gate A (gateA/)
- Every bone swept through its range, plus the combined, gait and weapon pages, and report.json.
- Clean at the game camera within the caps.
- At the back of the armpit (-0.28, 0.12, 1.46) report.json shows a stretch ratio of x8 to x27 even in idle. Those
  edges are tiny at rest; it is not visible in any view.
- The squat and the "both up and in" poses go past the caps and are never keyed.
- Mesh audit (closeups/audit.json): the raw model has 0% see-through. The forearm and hand removed on each arm
  (about 950 + 710 cm2) is the Tripo forearm/hand island, replaced by the CC0 cuff hand. Sleeve to hand has no gap.

## Gate B (gateB/), every 60 fps frame
| clip | frames | past cap | roll rule fails | forearm roll max L/R | wrist max L/R | hand snaps >15/frame | planted-foot slide cm/frame L/R |
|---|---|---|---|---|---|---|---|
| cast_long | 145 | 0 | 0 | 16.6 / 17.8 | 18.8 / 15.0 | 0 | 0.0 / 0.0 |
| cast_raise | 85 | 0 | 0 | 79.5 / 76.7 | 21.8 / 9.0 | 0 | 0.0 / 0.0 |
| cast_shoot | 67 | 0 | 0 | 12.8 / 18.4 | 32.3 / 3.8 | 2 (15.x deg, f25-26 L) | 0.0 / 0.0 |
| chop | 61 | 0 | 0 | 21.7 / 79.8 | 7.6 / 11.9 | 0 | 0.0 / 0.0 |
| death | 145 | 0 | 0 | 80.1 / 63.2 | 10.3 / 27.3 | 0 | 0.0 / 0.0 |
| hit | 31 | 0 | 0 | 9.2 / 17.8 | 30.7 / 8.9 | 0 | 0.0 / 0.0 |
| idle | 193 | 0 | 0 | 9.8 / 18.0 | 8.1 / 2.2 | 0 | 0.0 / 0.0 |
| run | 49 | 0 | 0 | 14.9 / 19.4 | 7.4 / 6.3 | 0 | 3.6 / 0.0 (in place: ground speed) |
| stab | 55 | 0 | 0 | 20.0 / 17.8 | 7.6 / 12.1 | 0 | 0.0 / 0.0 |
| walk | 79 | 0 | 0 | 13.0 / 18.0 | 9.5 / 4.1 | 0 | 1.3 / 0.0 (in place: ground speed) |

- Roll rule: elbow over 110 needs roll within +-60. The highest elbow flex in any clip is 98, so the rule never
  triggers. No roll flips.
- Wrist: never over 33 (gate 40).
- Prop gate, per variant on the clips that variant plays (prop_gate_*.json): 0 face crossings, 0 frames under the
  floor.
  - cultist: idle, walk, run, hit, death, cast_shoot, cast_raise, stab.
  - druid: + cast_raise, cast_long.
  - candle_bearer: + cast_raise, chop.
  - confessor: + cast_long, chop.
- Death: the feet stay planted on the stance until the body tips (pitch_forward over the toes). He lies face down,
  and the pole/staff lies along the floor.
- Clips in mb2_clips.glb: Idle, Walk, Run, Hit, Death, CastShoot, CastRaise, CastLong, Chop, Stab.

## Self-review and the independent reviewer
- Fixed after the manager's review lessons:
  - Hit is now a recoil: chest back, head whipped, the book clutched in and the prop hand drawn in, then a short
    recovery.
  - cast_long gathers at the chest, then pushes both fists forward at the target (it was arms out to the sides).
  - The death's last pose drifts (a slow settle) instead of holding.
- Fixed:
  - cast_shoot read weakly against idle: the book is now thrust high at arm's length, the body leans in and the
    prop arm swings.
  - Before review, the prop gate drove these fixes:
    - Pole butt through the robe: the poles are shorter below the grip and the poses keep the butt out past the hip.
    - Book through the forearm: smaller book, further out over the fingers.
    - Sandal soles 2.2 cm under the floor at rest: each frame is lifted onto the floor.
    - Death book and pole under the floor.
- Checked and not changed:
  - Reviewer flagged staff butt or head possibly in the robe or hood (chop and stab side views, death).
  - The geometric prop gate shows 0 crossings for every variant on the clips it plays.
  - stab with the pole is not a served combination: only the cultist stabs, with the dagger.
  - The side-view overlaps are depth in projection.
- Accepted minors:
  - Raised bell sleeves show a dark interior at the cuff mouth (cast_raise, chop wind-up). It is small at z8; there
    is no gap to the hand.
  - Armpit texture streaks and inner-sleeve backface lines in extreme crops only.
  - Run reads close to a fast walk.
  - The death tips fairly stiff.
  - cast_shoot has 2 hand-snap frames at 15.x deg/frame.

## Not done / for the manager
- Drowned Monk censer on a chain is not built. It needs chain segment bones like Olivier's balance. The drowned_monk
  variant holds nothing and its 2H chop plays Chop.
- Done: tripo-mobs merged in; tripo sub-entries for the 5 mobs are in data/mob_models.json. Tests
  (guardian_tripo, mob_models, own_clips_only, third_circle_mobs): ALL TESTS PASSED, 0 SCRIPT ERROR.
- Done since (part 2): the in-game takes and the Godot bone/prop probe, see "In game" below. The candle_bearer's
  taper flames had an emissive material: now albedo paint only (no emissiveFactor / KHR_materials_emissive_strength in any
  MB2 glb; same geometry).

## In game (`ingame/`)
- Branch tripo-mobs-mb2 with origin/tripo-mobs merged in (e621eff9). Mob look New, floor 1, seed 52, `main.gd`
  guardian_look `--mobs=cultist,druid,candle_bearer,confessor,drowned_monk --gap=2.2`; `--rise` (new flag) brings up the
  Drowned Monk, which otherwise lies sunk until the hero comes near.
- Left to right: cultist, druid, candle_bearer, confessor, drowned_monk. At z8 the drowned_monk is under the minimap
  (it is in the z12 shots).
  - `idle_z12_full.jpg` + `idle_z12_crop3x.jpg`: idle. Props are in the right hands (book L + dagger R, staff, taper
    pole, cross rod; the monk is empty-handed). The robes are solid, and the mob stands about as tall as the hero.
  - `attack_z12_full.jpg` + `attack_z12_crop3x.jpg`, `attack_z8_full.jpg` + `attack_z8_crop2x.jpg`: each mob's first
    attack held at 57 % (`--pose=attack`), the peak of the strike.
  - `clips_z8_full.jpg` + `clips_z8_crop2x.jpg`: CastShoot, CastRaise, CastLong, Chop held at 55 %.
  - `idle_z8_full.jpg` and `back_z8_full.jpg` (seen from behind): no see-through.
- Godot bone/prop probe (lessons 20): `tools/probe/mob_probe.gd` (Godot) vs `tools/probe/mob_probe_blender.py`. Both
  use the same body and clips, every 5th frame of all 10 clips, and the bones hips, head, hand.r/l and handslot.r/l. They
  also sample the point 0.5 m along each socket's +Y: the props hang on the sockets with a zero offset, so this point
  is the prop's shaft. Numbers per clip are in `probe_vs_blender.json`.
  - Worst difference over all frames: Idle 0.22 cm, Walk 0.29, Run 0.26, Hit 1.0, Death 0.53, CastShoot 0.73,
    CastRaise 0.59, CastLong 0.43, Chop 3.08, Stab 2.09.
  - At the attack peaks (the frame where the right socket reaches farthest forward), the hands and sockets differ by
    0.04-0.4 cm and Stab's by 1.0-2.1 cm.
  - The larger numbers fall only on the fastest swing frames (5-10 cm per frame). There they are 0.2-0.6 of one
    frame's travel: Godot interpolates between the keys differently from Blender. This is not a rest or retarget
    offset, because the rest/idle matches within 0.2 cm.
  - All 10 clips load into "own"; Idle, Walk and Run loop.
- Tests (`--only=guardian_tripo,mob_models,own_clips_only,second_circle_mobs,third_circle_mobs`): ALL TESTS PASSED,
  0 SCRIPT ERROR, "couldn't resolve track" 0.
- For the manager to judge: at the game camera, CastRaise (druid, candle_bearer, drowned_monk "drown") lifts both
  fists out wide at head height. This is the invoke-from-above pose, as in the stock Spellcast_Raise. The forward
  release is CastShoot (cultist) and CastLong.


## CastRaise re-key (manager review, 2026-12-16): a high, narrow V (`castraise/`)
- The clip is re-keyed in `gmoves_mobs.py` cr_gather / cr_up (clips k16):
  - **Gather (16-36 %).** The body bows over both hands, which are drawn in low before the belly. The prop is held
    upright and out at his right, so its butt stays clear of the robe.
  - **Peak (50-74 %).** Both hands thrust up, close together, with the elbows forward. The left hand is open. The prop
    goes up high and upright in the right fist beside it (the staff or pole lifted high). The chest lifts and the
    head tips back.
- How high the hands go is set by the proven shoulder_raise cap (130). At 146 the clip fails its caps. The hands reach
  just above the crown seen from the front (`cast_raise_closeup_front_game.jpg`). From the game's high camera they
  read in front of the brow.
- Gate B, CastRaise: 0 past cap, 0 roll, 0 flips, wrist max 15.7/17.8. There are 3 hand snaps over 15 deg/frame (left
  hand, 16-18, frames 38-40): the thrust itself. The other clips are unchanged (`gate_b_numbers.json`).
- Prop gate, CastRaise, every frame: druid (staff), candle_bearer (taper pole) and cultist (dagger + book) have 0
  crossings and 0 floor. The drowned_monk holds no rigid prop.
- Godot probe (druid entry) vs Blender, CastRaise: worst 0.91 cm. At the frame of greatest reach the hands and sockets
  differ by 0.56-0.67 cm (`probe_vs_blender.json`).
- Tests (guardian_tripo, mob_models, own_clips_only, second_circle_mobs, third_circle_mobs): ALL TESTS PASSED,
  "couldn't resolve track" 0.
- In-game shots, CastRaise held, left to right cultist, druid, candle_bearer, drowned_monk:
  - `raise_z8_peak_full.jpg` + `_crop2x`: 58 %, the peak.
  - `raise_z8_gather_full.jpg` + `_crop2x`: 30 %, the gather.
  - `raise_z12_peak_full.jpg`.
- Blender sheets: `cast_raise_frames_druid.jpg` (game, front and side views, frames 0-84) and
  `cast_raise_closeup_front_game.jpg` (gather and peak).
- Accepted minor: the raised right bell sleeve shows its dark inside at the cuff in the close-up. As before, it is not
  visible at z8.

## Round 2 review: sleeves with the arms up, variants, face occlusion (2026-12-16, `sleeves_r2/`)
Branch `tripo-mobs-mb2` (tripo-mobs merged in at 2e7e9638). Clips k25, body b7L.

### Sleeves
The old CastRaise f49 showed each wide sleeve as a hollow tube standing round the raised forearm (see-through, pale cuff ring).
Now, as the forearm rises past 60 deg, the sleeve.l/r bone (hinged at the elbow) slides the whole sleeve 0.22 m back along the
forearm and swings its hem 70 deg toward gravity: the cloth gathers and hangs at the elbow and the forearm reads bare.
- `tools/mob_tripo/sleeve_lining.py` (new step after decimate): a dark, matte, single-sided lining 4 mm inside the sleeve cloth
  (1708 faces) and a skin forearm tube per arm (72 faces, the hands' own median skin texel, lowerarm -> forearm_tw -> wrist
  weights), so no forearm is missing under the slid sleeve. Body 17995 tris, 3 materials, no emissive.
- rig_a.py bell_sleeve "slide" drape + rig prop `sleeve_drive`; helpers_drive.sleeve reads it; clips.py keys sleeve.* location;
  **scripts/world/mob_models.gd own_clips keeps sleeve.* position tracks** (without it the game dropped the slide: the probe was
  22 cm off on sleeve.r at the CastRaise peak).
- `f49_before_after.jpg` (top before b6, bottom after; front / FL / FR / game), `armsup_all_views.jpg` (cast_raise 40/49/62/70,
  chop 6/12, hit 5/12), `variants_sheet.jpg` (the five looks, idle and CastRaise peak).

### Face occlusion (coordinator add-on; `face_occlusion/`)
`table.md`: worst covered % of the head box per clip, before (k21) and after (k25), every variant, and whether that variant
plays the clip. **Every clip a variant plays now passes (15 %).** Fixed: druid idle/walk/run/cast_raise/cast_long/death,
candle_bearer chop (23 -> 14) and death (24 -> 14), Drowned Monk CastRaise (censer 19.7 -> 10.8). Still over 15 % only in clips
that variant never plays: base/candle_bearer cast_shoot and stab, druid cast_shoot, censer_swing and stab.
- How: rest/walk/run carry the prop out at his side (upright, top leaning out); CastRaise's prop fist goes out beside the head
  with the elbow back (the staff stands 15 deg off upright, was 31 deg before); the gather a little wider; chop, cast_shoot and
  death keep the pole's top out to his right; the dead pole lies out to his right. The druid grips his staff 12 cm lower.
- `face_occ_<variant>_before_after.jpg`: the fixed frames, front / FL / FR / game, k21 left, k25 right (the censer is drawn
  in game only, see `ingame/`). The check models the Drowned Monk's censer as a plumb pot on its 0.25 m chain (patch in
  handoff/mob_mb2_face_occlusion_censer.patch for the tool).

### Gates (k25)
- Gate A (`gateA/`, all pages): combined 1208 bad edges, max stretch 15.09 (was 41.77).
- Gate B (`gate_b_numbers.json`, every 60 fps frame, 11 clips): 0 past cap, 0 roll fails, 0 flips, 0 wrist > 40. cast_shoot:
  2 frames at exactly 15 deg on the left hand (f25/26, unchanged from the shipped clip). Shoulder raise max 122 (CastRaise) and
  124 (Death), cap 130.
- Prop gate (`prop_gate_*.json`): cultist, confessor clean; druid and candle_bearer only in Stab / CenserSwing, which they never
  play (their stock Stab maps to own/Chop).
- Hang gate (`hang_gate_drowned_monk.json`, censer chain 0.25, game scale 0.766): CastRaise +11.4 cm, Hit +2.4, Run +5.0, Walk
  +6.7, Idle +10.3, CenserSwing +11.4, Death +6.1; CastLong -0.5 cm on 2 frames (was -0.9 with the same settings; the monk
  never plays it). Chop/Stab negative, unplayed.
- Godot probe (`probe_vs_blender.json`, druid, sleeves included, clips imported at 60 fps): worst 0.77 cm.
- Tests (guardian_tripo, mob_models, own_clips_only, first_circle, second_circle_mobs, third_circle_mobs): ALL TESTS PASSED,
  0 SCRIPT ERROR / Parse Error, 0 "couldn't resolve track". mb2_clips.glb.import is tracked at animation/fps=60.
- See-through audit at z8 (`audit/`): no hole.

### In game (`ingame/`)
- `raise_z8_peak` (+`_crop2x`): cultist, druid, candle_bearer, drowned_monk held at the CastRaise peak (58 %), z8; the high game
  camera foreshortens the raised arms. `raise_z8_attack`: the same through their own first attack.
- `variants_z8` (+`_crop2x`): cultist, druid, candle_bearer, confessor, drowned_monk side by side, z8.
- `f49_closeup_druid`, `_turn40`: the CastRaise peak close up (z3.5): bare forearms, the sleeves gathered at the elbows.
- `robe_closeup_candle` (z3.5) and `robe_z8_candle`: faceting check; the robe reads soft, no facets at either zoom.
- `censer_strike_z5`, `censer_windup_z5_turn60`: the Drowned Monk's CenserSwing; `monk_raise_censer_z4_fr`: his CastRaise from
  the front-right, the censer hanging beside his head, clear of the face. `druid_idle_z4_fr`: the staff beside him, off his face.
- `hit_chop_z8`: druid Hit, candle_bearer and confessor Chop.

### Independent reviewer and fixes
- Drowned Monk read as plain olive, close to the Druid -> repainted cold blue-grey with slimy green weed strands. FIXED.
- Forearm more saturated than the hands -> the tube takes the hands' median skin texel. FIXED.
- Mid-raise the dark lining shows as a dark bell round the forearm (transitional frames); the gathered sleeve reads jagged (the
  Tripo robe's own torn hem, bunched). Accepted at the game camera.
- A thin dark slit on the right chest with the right arm raised: identical in the shipped b6 (a notch in the Tripo robe). Minor.
- Shoulder sheet stretch only in gate A poses past the caps. Cultist's face shadowed by the raised book at the peak. Accepted.
- Drowned Monk hood pushed back: not a modest edit (no head modelled under the hood), left up.

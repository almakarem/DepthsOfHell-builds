# Gideon, Hand of Heaven: round 2 arm fix

Branch `arm-fix-gideon_hoh` at `f55d3a702737576fcceb31480cb470af5dade6c0` (base ec8a6c43). Nothing merges without AMSA's yes.
Clips: `assets/characters/guardians/gideon_hoh/gideon_hoh_clips.glb`, rebuilt byte-identical by `tools/character_fit/gideon_hoh_loco/b2/armfix_hoh.sh`.

## What changed and how it was checked (from the branch README): Round 2 arm fix (2026-12-23, handoff/arm_fix_20261223.md item 2): swordcombo R elbow + flips, rapture/shieldthrow L wrist, R-arm spikes
- Arm-chain + helper tracks only (`b2/trackdiff.py`: 0 non-arm tracks, 0 rest changes, same clip lengths and key counts; hit and
  event times untouched). Hand POSITIONS are exact on every frame (0.00 mm); the solver turns the upper arm about the
  shoulder-hand line (swivel) and re-rolls the upper arm, the forearm follows on its hinge.
- Rebuild from the batch-2 clips: `PY=<python with numpy> b2/armfix_hoh.sh SOURCE.glb OUT.glb [TMPDIR]` (byte-identical output).
  Its last step, `b2/gcompact.py IN OUT`, drops the bufferViews the track rewrites left unreferenced (gl.G.set_output appends
  a new view per rewritten track; 120 views, 270 KB here) and checks every accessor reads the same bytes.
- swordcombo R: the source's per-frame IK picked another branch on single frames (f19-22, 33-37, 53-58, 67-74, 122-123,
  138-151): the whole arm, hand and blade turned 75-170 deg in ONE 60 fps frame vs the chest (the engine plays it: probe
  41-84 deg per half frame). 34 frames had the elbow inverted (|cap|>120 at flex>30, clip-wide, not only f52-75).
  - `b2/anchors.py` picks candidate frames to re-key (the longest run of frames whose chest-frame hand turn is <= RATE/frame).
    DROP frames get the chest-frame slerp of the hand between the kept frames. WARP a-b:k1..kn re-times the hand over a..b
    along the SOURCE's own path through the sane source frames k1..kn, spaced evenly by angle (a slerp a->b would take the
    short way, which may be another arc; WARPIN weights frames inside strike windows). Windows (`b2/armfix_hoh.sh` has the
    exact settings):
    - f5-42, the wind-up and the hit-1 cut. The wind-up (source f10-26, through its flip at f19-21) is re-timed over f10-26
      through 10,12-15,20,23,26 (24.7 deg/frame): f11 is a forearm flick that reverses; f20, the blade low behind him, is
      kept as a via frame because a straight slerp f17->f23 swung the blade up in front of the face. A 3-frame hold f26-29
      stays. The hit-1 cut (source f32-37: a 142 deg jump at f33-34, low across his front) is spread along its own arc over
      f29-39 (32.6 deg/frame, inside the strike window). The hand-vs-forearm limit there uses arm_b's snap windows
      (`SNAPWIN=hit`), and the wrist budget is total 80 / flex 36 / dev 22 (the gate is 85/40/25).
    - f50-80: DROP slerps over the f53-58 and f67-73 flips. Cost: the blade tilts up to 15 deg on kept frames in the f58-66
      hold and the hit-2 approach (f72-76), where the straightened wrist needed it for dev <= 25. The f67-71 excursion of
      the blade to his left and back is gone.
    - f78-108: hand and blade exact. Any hand tilt there put the blade into the helm silhouette at f93 from the front-left
      game camera. The elbow sits 65-83 deg off its hinge at f92-97 (flex 50; not inverted by either definition, the source
      had 150+). The source's own 49 deg/frame hand turn at f91 is re-timed along its own path over f88-94 (28 deg/frame).
    - f112-156: the f119-123 flick and flip re-timed through 116,118,119,124,126; DROP slerps over the f138-141 and f145-153
      flips.
  - `b2/elbfix3.py IN OUT CLIP SIDE F0 F1` (env options in its header): Viterbi over (swivel, upper-arm roll) per frame for
    a natural hinge (cap), the humeral-twist envelope (HUM), the wrist caps, the hand-vs-forearm turn limit and the body
    distance, path smoothed in geometry (elbow point + humeral twist); then a DP over beta (hand + prop turned about the prop
    line) and gamma (hand tilt about its ZH axis, GMAX) for the wrist; then forearm_tw/wrist re-split (XF/XW of the roll)
    and the helpers re-driven by their formulas, keeping the source's own deviation from them.
- rapture L (shield, total 112 over 71 frames): upper-arm roll + swivel over f20-225, the shield exact (0.0 cm, 0 deg); the
  window runs 15 frames past the last wrist fix so the arm eases back onto the source (max 5.6 deg/frame vs the chest; a
  window ending at f210 left a 10 deg one-frame step). shieldthrow L f41 (joint 32): the roll re-split only, arm and
  shield exact.
- shieldthrow R (the hammer arm; found by the §22 world gate, not in the audit): the f37-41 strike turned the forearm 53 and
  the hand 51 deg in one frame (over the 45 cap) after a reversing spike at f37. `b2/rtime.py IN OUT CLIP SIDE A-B` re-times
  the arm's own local tracks (upperarm, upperarm_tw, lowerarm, elbow_h, forearm_tw, wrist, hand, deltoid, pit) over f31-41,
  resampled evenly by the arm's largest per-frame turn vs the chest: 24 deg/frame, the hit frame f41 and the hammer's path
  are the source's; body, clavicle, fingers and handslot untouched.
- Reversing spikes the world gate found in the source, checked every 60 fps frame at the game camera and in close-up (round 2
  publish, `spikes_*`, `catch_r_*`, `javelin_r_*`), all fixed (guardian_lessons §23: a known close-up flaw ships fixed):
  - heaven R f161-163 (the hand rolls 27 deg about the grip and back on alternate frames: the guard flickers) and throw R f54
    (the blade tips 22 deg and back in one frame): re-keyed as the chest-frame slerp of the hand between its neighbours, the
    arm exact.
  - catch R f29-41: an IK flail after the catch (the elbow pumps 110 -> 36 -> 110 -> 37 deg in 12 frames, the forearm 35
    deg/frame out and back): `b2/poseblend.py IN OUT CLIP SIDE A-B` blends the arm's own local pose at f29 smoothly into its
    pose at f41 (one extension, max 12 deg/frame); body, clavicle, fingers and handslot untouched.
  - javelin R f55: the one-frame hand flick at the release re-keyed the same way; and f3-40, where the elbow was off its
    hinge (cap -123 at f10, inverted by the arm_audit CAP; -90..-111 over f9-29), put back on it (max 62) with elbfix3, the
    hand exact (arm_audit javelin R CAP 0/1 -> PASS).
  - catch and javelin at the face gate (visor_gp, source -> fix): the spear and hammer stay clear at every game-pitch
    view (javelin spear gp_fr2d -0.002 on f46 only in the any-depth 2D test, the same in the source, so behind the helm;
    eye-level front-left javelin f8 -0.068 -> -0.057); clear.py hammer > head 0.141 m (catch), spear > head 0.513 m.
- run R (16 frames), walk R (1), thunderstep R (3) keep their arm_audit CAP rows (unchanged clips): the elbow is 60-63 deg off
  its hinge at flex > 110 against a 60 limit. Close-ups at the worst CAP frame next to a neighbour under 60 (round 2 publish,
  `run_r_cap_*`, `walk_r_cap_*`, `thunderstep_r_cap_*`): run f22 (cap 62) and f14 (59), walk f36 (60) and f30 (58) show the
  same arm; thunderstep f63 (62) is the spear held across the body with the elbow tucked at his side, not bent back.
- Left-arm wrist gate: `k20lib.Arm(g, side)`, `wj2.py glb clips [r|l|lr]` (WJ2L lines; frames whose handslot is scaled away
  do not count), `snaps2.py glb clip WIN [side]`.
- Face gate that follows his facing: `visor_gp.py <rig.glb> <clips.glb> <out.json> [clips] [step]` (blender -b, from visor.py).
  visor.py's fl/fr/front/game cameras are fixed world directions; his hips yaw up to 14 deg in swordcombo. visor_gp turns the
  cameras with the hips every frame (fw = the hips' rest-forward turned by the hips' world rotation, base = atan2(fw.x, -fw.y)):
  game pitch 38 deg at facing, -45 and +45 (gp_face/gp_fl/gp_fr), eye level at the same (eye_*), each also in 2D (any depth),
  plus the fixed game/game2d. VDBG=1 lists the crossing frames. This is the sword gate for this fix.
  - Sword after the fix: every game-pitch view clear (front-left min 0.086 m at f94; the source had 0.013 at f93). Eye level
    only: front-left f38 (-0.139), f40 and f41 (-0.007, -0.005; the source had f40), from the hit-1 cut spread along its arc;
    exempt under guardian_lessons §22: every game-pitch view clear and the 3D clearance sword > head >= 0.183 m all clip.
  - Shield (left arm, unchanged): rapture and swordcombo clear at every game-pitch view; eye-level front-right crossings
    exempt (§22). shieldthrow front-left game pitch, 2D only: -0.082 on 10 frames (f21-37, worst f28): the shield is BEHIND
    the helm (the head hides the shield, not a face crossing; coordinator ruling, passes §22). Still in the publish.
- World-space gate `b2/wturn.py GLB [clips]` (guardian_lessons §22; reuse it for any clip): per frame, the turn of the upper
  arm, forearm, hand and prop line, each in the CHEST's frame. OVER = any > 45 deg/frame (WMAX); FAST = > 30 deg/frame
  outside the strike windows (WOUT; [hit-0.20, +0.10], [whoosh+-0.10]); SPIKE = a step > 20 deg (WSPK) that comes back
  within 1-3 frames to within half that turn of where it was. EVENTS = the events json. The local gates (hand vs forearm)
  can not see a whole-arm flip. Source: swordcombo R FAIL (169 deg/frame), shieldthrow R FAIL (53), spikes in catch R,
  heaven R, javelin R, throw R. After the fix: every clip and arm PASS (swordcombo R max 28.7 outside the windows, 33 inside).
- In-game probe (Godot 4.7.2 headless, `probe.tscn`, every half frame over the changed windows; `probe_cmp.py` vs numpy FK):
  PASS on fix_all13, RESTS_DIFFER 0 on all 7 changed clips (5598 bone samples; the throw f40-64 every half frame), max
  0.06 cm and 0.40 deg; engine blade turn max 17.8 deg per half frame (swordcombo f38, the hit-1 cut), 14.0 javelin (after
  the release), <= 9.2 in the others.
- Grip: no handslot track changes in any clip; the hand and the prop turn together, so the hilt stays centred in the fist.
- Throw R wind-up re-authored (D, coordinator ruling under §23): the source hammer crossed the helm IN FRONT at the
  front-left game pitch on f46-56 (worst -0.156 m at f51-52): its overhand whip line leans the head 19-36 deg to his left,
  across the face. D turns the whole arm about the shoulder (`b2/swivel.py` with AXIS, one axis fixed in the chest's frame,
  94% his right axis: more lay-back) up to 27 deg at the release f56, eased in over f42-47 and out over f56-61 (<= 6.8
  deg/frame); elbow, wrist and grip angles are the source's. The hammer passes behind and beside the helm at every
  game-pitch view; the release frame, hit time and clip length are unchanged. The fist is 13 cm off the source at f56; the
  game throws the hammer from the attached prop's transform (`gideon_hoh_fx.gd` fly/prop_xf), so it leaves from the fist
  with no jump and no code change. Searched in numpy on the Blender helm and hammer geometry (`vD`, `vchk` in the publish).
  - Face gate, every frame f36-64 (numpy, the dumped Blender hammer moved by each frame's hand transform; the views follow
    his facing as visor_gp): no frame under 3 cm at gp_face, gp_fl, gp_fr, the fixed game view or game2d. Front-left game
    pitch -0.156 m (source, f51-52) -> +0.045 m (f52); game2d +0.033 (f44); eye-level front-left -0.007 -> +0.016 (f46);
    3D hammer > helm >= 0.126 m. Fist off the source: f46 2.0, f50 2.7, f52 5.1, f54 8.5, f56 13.3, f57 8.5 cm.
  - The same in Blender on fix_all13 (`visor_gp.py`, `clear.py`, `visor.py`, every frame of the throw; fix_all12 -> 13):
    front-left game pitch hammer -0.156 m (10 crossing frames) -> +0.017 (none); eye-level front-left -0.008 -> +0.016;
    visor.py fl 0.007 -> 0.035; clear.py hammer > head 0.124 m, > halo 0.121 m (rule >= 0.08). Unchanged and not the
    right arm's: the eye-level front-right silhouette -0.099 (8 frames; 3D gap 0.513 m) and the shield's fr -0.070.
  - Every other gate on fix_all13: arm_audit, arm_b, wj2, elbow_gate, snaps and wturn unchanged from fix_all12 (throw R
    world-turn maxima unchanged), trackdiff NON-ARM none.
  - In game (`throw_take.tscn`, Godot 4.7.2): him spawned as the game does, the throw clip frame by frame at the game's
    rate, the hammer thrown at the strike (clip 0.94 s) by the game's own `GideonHohFx.throw`, his props handled every
    frame as his physics frame does (restore_props, slot_scale, _watch_props); the game camera's angle at the corner where
    the source crossed, plus a fixed close-up; A (the shipped before, `--before=1`) and D. The flying hammer starts where
    the hammer in his fist is (jump 0.0000 m, A and D); the fist leads it by the grip (0.22 m). A: the hammer head over
    the visor and hood f52-56; D: beside and above the helm, the visor clear on every frame.
  - One prop at a time (script fix, `scripts/enemies/gideon_hoh.gd` only): the clips only shrink his hand slot over the
    frames after the strike (throw hammer 0.68 at the strike, 0.26 at f57, 0 from f58; javelin spear 0.80 then 0.23;
    shield throw shield 0.65, 0.29, 0.15), so the hand's copy showed beside the thrown one for a frame or two. GideonHoh
    now keeps the flyer of each prop he throws (`_flew`, called in `_strike` right after `GideonHohFx.throw` (via
    `_throw`), `javelin` and `shield_skim`) and `slot_scale` hides the hand's copy while that flyer exists, from the
    physics frame it is thrown (before it is ever drawn). The flyer's own exit from the world (`tree_exiting`) gives the
    slot back: a prop that landed (spear, shield) to his clip's size at once; one that flew home (the hammer) is caught
    at full size, as the flyer was, held until his catch clip's own key on the slot reaches full (it only grows the slot
    in over its catch: 0.17 at the moment the hammer arrives); the exit runs in the scene tree's delete pass, after the
    frame's transforms went to the renderer, so the slots' transforms are pushed at once (`force_update_transform`), or
    that frame is drawn with neither. The clips also start the shrink a frame or two before the strike (shield throw keys
    1.0 at f39, 0.998 at f40, 0.29 at f41, strike 0.684; hammer 1.0 at f55, 0.97 at f56, strike 0.940), so the frame
    before the shield left showed a small shield, then the full-size flyer: in his windup of a throw move, from the clip's last full key on that slot
    before the strike until the strike, the prop stays at full size (`_pre_hold`); a stagger or another move ends it on
    the next physics frame, death at once (`_drop_pre_hold`). Test `gideon_hoh_thrown_props` (his own `_strike` with the
    move as his current one; hammer, spear and shield: in hand at the strike; full size on the last frame before it in
    his windup, his clip's size again once a stagger, another move or death cuts it; hidden on the strike's frame; hand empty every frame the flyer
    lives, though the clip is held where it shows the prop; back the moment the flyer leaves: the hammer at full size,
    the hold ending when the catch clip's slot is full, the others at the clip's size). Takes (`--move=throw|javelin|
    shieldthrow`, through `_strike`; `--catch=1` runs the throw live from the strike to the catch): `TAKE_DOUBLES` 0;
    the frame drawn right after the throw (f56s, f54s, f41s) shows only the flyer, the frames before it the prop at full
    size in his fist (f41/f41r shield, f56/f56r hammer: 1.00); the catch drawn with the hammer in
    his fist at full size on the frame the flyer goes (`TAKE_NONE` counts node state; the drawn frames are the proof).
    Reviewed by the independent reviewer (PASS: frame order, flyer lookup, prop match, leaks, test, scope).
- World-flip scan (`handoff/tools/arm_audit/flipscan.py`, every clip, both arms, every frame): source swordcombo R 37 flagged
  frames (1 FLIP, 4 CHATTER, 1 SNAP, 1 HOLD, 1 SWING; 169 deg/frame at f72) and shieldthrow R 2 (SNAP f40); after: 0 flagged
  on all 42 clip-arms.
  - B (not shipped, `THROW_SWIVEL=1`): the arm turned about the shoulder->hand line, hand path exact, up to 39 deg: clears
    the face but the hammer stands upright like a torch with no lay-back or whip.
  - C (not feasible): the release launch point kept exact. A whole-arm turn needs 26 deg and moves the fist 14-22 cm at the
    release anyway; a turn about the fist needs 22-24 deg on axes that change every frame (no single axis <= 34 deg).
- Self-review (guardian_lessons §13) and ONE independent reviewer (the sheets and gate files, not the author's notes). Found
  and fixed:
  - Re-reading the residual list (§23): the catch R flail and the javelin R elbow, both fixed above.
  - The before-renders of throw (sword), catch and the CAP pairs (spear) showed the wrong weapon: the shot tool attached one
    right-hand prop per render batch. Re-rendered per weapon (hammer by default; sword in swordcombo/heaven, spear in
    lunge/javelin, as data/mob_models.json). The gates were not affected (visor_gp and clear.py pick the prop per clip).
  - swordcombo R f146-154 reads differently after the fix (the blade stays across the body): the source swings the whole
    arm 80-124 deg per frame over f145-151 (and 38-96 over f137-142), an IK branch spin, not a designed recovery; after
    the fix <= 15 deg/frame.
  - The right fist and hilt look close to the shield at f58/f63 in the bend-axis close-up: depth only; the sword mesh is
    >= 0.44 m from the shield mesh over f50-70 (measured from the render's prop matrices).
  - Missing every-frame ranges and the §19 worst-TOTAL close-ups added: swordcombo R f2-4, 43-49, 77-87, 99-109, 127-135,
    155-156; worst-TOTAL swordcombo R f109, rapture L f120, shieldthrow L f40, shieldthrow R f6, heaven R f122, throw R
    f51, catch R f29, javelin R f54.
  - 120 unreferenced bufferViews (270 KB) left by the track rewrites: dropped by `b2/gcompact.py`.
  - Not changed: the shieldthrow L wind-up shield over the crown at the front-left game pitch, 2D only (behind the helm,
    ruled above).


## Gate tables, before (source) and after (final clips)

### arm_audit (verdict column; full rows in the sheets README of round2/arm_audit)

| clip arm | before | after |
|---|---|---|
| swordcombo R | CAP 0/34 | PASS |
| rapture L | WRIST 71f | PASS |
| shieldthrow L | WRIST 1f | PASS |
| shieldthrow R | PASS | PASS |
| heaven R | PASS | PASS |
| throw R | PASS | PASS |
| catch R | PASS | PASS |
| javelin R | CAP 0/1 | PASS |

Other rows unchanged: groundstorm R WRIST 73f (exempt), run R CAP 16/0, thunderstep R CAP 3/0, walk R CAP 1/0.

### arm_b

before: `clip-arms failing: 2 / 42`, after: `clip-arms failing: 0 / 42`

### World-space turn vs the chest (guardian_lessons §22, `b2/wturn.py`): max deg/frame upper arm / forearm / hand / prop | OVER FAST SPIKE

| clip arm | before | after |
|---|---|---|
| swordcombo R | 169.1 @f72  160.0 @f72  160.0 @f72  146.3 @f72 | 33  26  18 | FAIL frames f11* f12* f14 f19 f20 f21 f33 f34 f35 f36 f37 f53* f54* f56* f57 f58* f67 f68 f69* f71 f72* f73* f74 f90 f91 f92 f120* f121* f122* f123 | 28.7 @f20  32.9 @f11  33.3 @f111  32.9 @f34 | 0  0   0 | PASS |
| rapture L | 3.3 @f59   3.6 @f28   6.1 @f59   6.0 @f59 | 0  0   0 | PASS | 5.6 @f27   3.9 @f20   6.1 @f59   6.0 @f59 | 0  0   0 | PASS |
| shieldthrow L | 24.9 @f44  24.8 @f45  20.5 @f21  15.2 @f21 | 0  0   0 | PASS | 24.9 @f44  24.8 @f45  20.5 @f21  15.2 @f21 | 0  0   0 | PASS |
| shieldthrow R | 41.2 @f40  53.3 @f40  50.9 @f40  11.4 @f3 | 2  0   1 | FAIL frames f37* f39 f40 | 23.7 @f34  25.1 @f39  25.5 @f14  11.4 @f3 | 0  0   0 | PASS |
| heaven R | 11.1 @f189  15.1 @f140  27.9 @f163  32.5 @f148 | 0  0   3 | FAIL frames f161* f162* f163* | 11.1 @f189  15.1 @f140  27.2 @f155  32.5 @f148 | 0  0   0 | PASS |
| throw R | 16.2 @f9   34.8 @f48  38.4 @f48  22.4 @f54 | 0  0   1 | FAIL frames f54* | 16.2 @f9   34.8 @f48  38.4 @f48  21.8 @f53 | 0  0   0 | PASS |
| catch R | 6.5 @f27  35.1 @f31  33.4 @f31  22.2 @f30 | 0  0   2 | FAIL frames f31* f35* | 6.5 @f27  24.9 @f27  24.4 @f27  16.4 @f27 | 0  0   0 | PASS |
| javelin R | 22.2 @f53  13.5 @f8   32.3 @f45  26.7 @f54 | 0  0   1 | FAIL frames f55* | 22.2 @f53  12.8 @f9   32.3 @f45  26.7 @f54 | 0  0   0 | PASS |

### Wrist gate (§19, `b2/wj2.py`, both arms)

before (changed clips):
```
WJ2L gideon_hoh_catch         fail_frames   0  joint>30   0 (max   8)  total>85   0 (max  23 @ 0.650s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_heaven        fail_frames   0  joint>30   0 (max   5)  total>85   0 (max  15 @ 0.967s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_javelin       fail_frames   0  joint>30   0 (max  10)  total>85   0 (max  29 @ 0.600s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_rapture       fail_frames  71  joint>30  68 (max  39)  total>85  71 (max 112 @ 2.000s)  flex>40 0  dev>25 30
WJ2L gideon_hoh_shieldthrow   fail_frames   0  joint>30   0 (max  30)  total>85   0 (max  62 @ 0.667s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_swordcombo    fail_frames   0  joint>30   0 (max  22)  total>85   0 (max  64 @ 2.150s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_throw         fail_frames   0  joint>30   0 (max   6)  total>85   0 (max  18 @ 0.367s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_catch         fail_frames   0  joint>30   0 (max  28)  total>85   0 (max  80 @ 0.483s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_heaven        fail_frames   0  joint>30   0 (max  28)  total>85   0 (max  80 @ 2.033s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_javelin       fail_frames   0  joint>30   0 (max  25)  total>85   0 (max  72 @ 0.900s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_rapture       fail_frames   0  joint>30   0 (max  28)  total>85   0 (max  80 @ 2.000s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_shieldthrow   fail_frames   0  joint>30   0 (max  17)  total>85   0 (max  48 @ 0.100s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_swordcombo    fail_frames   0  joint>30   0 (max  28)  total>85   0 (max  80 @ 1.700s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_throw         fail_frames   0  joint>30   0 (max  25)  total>85   0 (max  71 @ 0.850s)  flex>40 0  dev>25 0
```
after:
```
WJ2L gideon_hoh_catch         fail_frames   0  joint>30   0 (max   8)  total>85   0 (max  23 @ 0.650s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_heaven        fail_frames   0  joint>30   0 (max   5)  total>85   0 (max  15 @ 0.967s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_javelin       fail_frames   0  joint>30   0 (max  10)  total>85   0 (max  29 @ 0.600s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_rapture       fail_frames   0  joint>30   0 (max  27)  total>85   0 (max  78 @ 2.000s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_shieldthrow   fail_frames   0  joint>30   0 (max  22)  total>85   0 (max  62 @ 0.667s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_swordcombo    fail_frames   0  joint>30   0 (max  22)  total>85   0 (max  64 @ 2.150s)  flex>40 0  dev>25 0
WJ2L gideon_hoh_throw         fail_frames   0  joint>30   0 (max   6)  total>85   0 (max  18 @ 0.367s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_catch         fail_frames   0  joint>30   0 (max  28)  total>85   0 (max  80 @ 0.483s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_heaven        fail_frames   0  joint>30   0 (max  28)  total>85   0 (max  80 @ 2.033s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_javelin       fail_frames   0  joint>30   0 (max  25)  total>85   0 (max  72 @ 0.900s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_rapture       fail_frames   0  joint>30   0 (max  28)  total>85   0 (max  80 @ 2.000s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_shieldthrow   fail_frames   0  joint>30   0 (max  17)  total>85   0 (max  48 @ 0.100s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_swordcombo    fail_frames   0  joint>30   0 (max  28)  total>85   0 (max  80 @ 1.817s)  flex>40 0  dev>25 0
WJ2 gideon_hoh_throw         fail_frames   0  joint>30   0 (max  25)  total>85   0 (max  71 @ 0.850s)  flex>40 0  dev>25 0
```

### World-flip scan (`handoff/tools/arm_audit/flipscan.py`, every frame, both arms): flagged frames and events | largest steps

| clip arm | before | after |
|---|---|---|
| swordcombo R | flag 37 FLIP 1 CHATTER 4 SNAP 1 HOLD 1 SWING 1 | upper 169.1@f72 fore 160.0@f72 hand 160.0@f72 prop 146.3@f72 pole 25.3@f20 az 172.8@f122 | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper 28.7@f20 fore 32.9@f11 hand 33.3@f111 prop 32.9@f34 pole 29.4@f20 az 25.7@f143 |
| rapture L | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper  3.3@f59 fore  3.6@f28 hand  6.1@f59 prop  6.0@f59 pole  4.3@f59 az  3.1@f59 | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper  5.6@f27 fore  3.9@f20 hand  6.1@f59 prop  6.0@f59 pole  6.7@f226 az  6.1@f226 |
| shieldthrow L | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper 24.9@f44 fore 24.8@f45 hand 20.5@f21 prop 15.2@f21 pole 13.0@f22 az 21.0@f44 | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper 24.9@f44 fore 24.8@f45 hand 20.5@f21 prop 15.2@f21 pole 13.0@f22 az 21.0@f44 |
| shieldthrow R | flag  2 FLIP 0 CHATTER 0 SNAP 1 HOLD 0 SWING 0 | upper 41.2@f40 fore 53.3@f40 hand 50.9@f40 prop 11.4@f3  pole 55.1@f39 az 17.1@f15 | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper 23.7@f34 fore 25.1@f39 hand 25.5@f14 prop 11.4@f3  pole 36.8@f33 az 20.0@f33 |
| heaven R | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper 11.1@f189 fore 15.1@f140 hand 27.9@f163 prop 32.5@f148 pole 18.4@f189 az 17.3@f189 | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper 11.1@f189 fore 15.1@f140 hand 27.2@f155 prop 32.5@f148 pole 18.4@f189 az 17.3@f189 |
| throw R | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper 16.2@f9  fore 34.8@f48 hand 38.4@f48 prop 22.4@f54 pole 22.9@f48 az 19.1@f56 | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper 16.2@f9  fore 34.8@f48 hand 38.4@f48 prop 21.8@f53 pole 22.9@f48 az 19.1@f56 |
| catch R | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper  6.5@f27 fore 35.1@f31 hand 33.4@f31 prop 22.2@f30 pole 17.3@f31 az 12.6@f27 | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper  6.5@f27 fore 24.9@f27 hand 24.4@f27 prop 16.4@f27 pole 15.1@f27 az 12.6@f27 |
| javelin R | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper 22.2@f53 fore 13.5@f8  hand 32.3@f45 prop 26.7@f54 pole 26.4@f44 az 26.1@f44 | flag  0 FLIP 0 CHATTER 0 SNAP 0 HOLD 0 SWING 0 | upper 22.2@f53 fore 12.8@f9  hand 32.3@f45 prop 26.7@f54 pole 26.4@f44 az 26.1@f44 |

After: 0 of 42 clip-arms flagged (every clip, both arms).


## In game: one prop at a time (gideon_hoh.gd, Godot 4.7.2 takes and test)

- The thrown prop leaves his hand on the strike's frame and is never drawn twice: `TAKE_DOUBLES` 0 on the hammer throw (A and D), the javelin and the shield throw; the frame drawn right after each throw (f56s, f54s, f41s) shows only the flyer.
- The hammer comes home to his fist at full size on the frame its flyer goes (`throw_r_ingame_catch_L64-79.jpg`, the live game from the strike to the catch): no empty frame, no small hammer.
- Pre-strike hold (90d611be): his throw clips shrink the prop's slot a frame or two before the strike (shield 0.998 at f40, 0.29 at f41, strike 0.684; hammer 0.97 at f56), so the frame before the shield left showed a small shield (`shieldthrow_r_ingame_f39-42_before_hold_game.jpg`, f41). Now it is full size in his fist until the strike (`shieldthrow_r_ingame_f39-42_prestrike_hold_*.jpg`, `throw_r_ingame_f54-57_prestrike_hold_*.jpg`: 1.00 on f39-f41r and f54-f56r); a stagger, another move or death gives it back to his clip at once.
- Test `gideon_hoh_thrown_props`: 23 checks, all pass (hold window from the glb's keys, every release path, the flight, the catch).
- Reviewed by one independent reviewer: PASS on frame order, flyer lookup, prop match, leaks, test and scope (e369fdef); on the hold: window, release paths, interplay with the flyer hide / catch / flashes, scope and typing PASS, the test gaps it found fixed.
- Final review (same reviewer, game camera, full-size every-frame sheets): PASS on the test fixes, the in-game takes (S f39-42, D f54-57), the Blender every-frame sheets on fix_all13 (no elbow inversion, no couter crush, no candy-wrap, the fist on the grip every held frame) and every gate number (visor_gp hammer gp_fl -0.156 -> +0.017, visor fl 0.007 -> 0.035, clear hammer > head 0.124 m, > halo 0.121 m).

## Notes

- Not this branch (the fx, `gideon_hoh_fx.gd`): the held shield lies over his forearm and its flyer starts upright facing the camera (it turns over on release); the hammer flyer's first drawn frame is already at his waist, head down; on the catch the flyer's last frame is about 0.6 m short of his fist.
- The hero's horn look test (`Gideon horns: let out ... < 0.6 m tall`) measures the horns' world box at whatever head pose is current (0.32-0.61 m across runs): it failed once at 0.61 m, unrelated to this branch.
- Left as they were, on clips this fix does not touch (same in the source): groundstorm R wrist 73 frames (exempt), run / thunderstep / walk R CAP; the throw's shield (left arm) crossings eye_fr -0.081 and gp_fl2d -0.147.


## Files

- [catch_r_everyframe_f026-034_before_after.jpg](catch_r_everyframe_f026-034_before_after.jpg)
- [catch_r_everyframe_f035-043_before_after.jpg](catch_r_everyframe_f035-043_before_after.jpg)
- [catch_r_everyframe_f044-056_before_after.jpg](catch_r_everyframe_f044-056_before_after.jpg)
- [catch_r_f024-056_close.mp4](catch_r_f024-056_close.mp4)
- [catch_r_f024-056_close_slow.mp4](catch_r_f024-056_close_slow.mp4)
- [catch_r_f024-056_game.mp4](catch_r_f024-056_game.mp4)
- [catch_r_f024-056_game_slow.mp4](catch_r_f024-056_game_slow.mp4)
- [catch_r_f029_worst_total_closeup_before_after.jpg](catch_r_f029_worst_total_closeup_before_after.jpg)
- [heaven_r_everyframe_f156-168_before_after.jpg](heaven_r_everyframe_f156-168_before_after.jpg)
- [heaven_r_f122_worst_total_closeup.jpg](heaven_r_f122_worst_total_closeup.jpg)
- [heaven_r_f156-168_close.mp4](heaven_r_f156-168_close.mp4)
- [heaven_r_f156-168_close_slow.mp4](heaven_r_f156-168_close_slow.mp4)
- [heaven_r_f156-168_game.mp4](heaven_r_f156-168_game.mp4)
- [heaven_r_f156-168_game_slow.mp4](heaven_r_f156-168_game_slow.mp4)
- [javelin_r_everyframe_f002-015_before_after.jpg](javelin_r_everyframe_f002-015_before_after.jpg)
- [javelin_r_everyframe_f016-028_before_after.jpg](javelin_r_everyframe_f016-028_before_after.jpg)
- [javelin_r_everyframe_f029-040_before_after.jpg](javelin_r_everyframe_f029-040_before_after.jpg)
- [javelin_r_everyframe_f041-050_before_after.jpg](javelin_r_everyframe_f041-050_before_after.jpg)
- [javelin_r_everyframe_f050-060_before_after.jpg](javelin_r_everyframe_f050-060_before_after.jpg)
- [javelin_r_f002-062_close.mp4](javelin_r_f002-062_close.mp4)
- [javelin_r_f002-062_close_slow.mp4](javelin_r_f002-062_close_slow.mp4)
- [javelin_r_f002-062_game.mp4](javelin_r_f002-062_game.mp4)
- [javelin_r_f002-062_game_slow.mp4](javelin_r_f002-062_game_slow.mp4)
- [javelin_r_f054_worst_total_closeup_before_after.jpg](javelin_r_f054_worst_total_closeup_before_after.jpg)
- [javelin_r_ingame_f52-58_spear_thrown.jpg](javelin_r_ingame_f52-58_spear_thrown.jpg)
- [rapture_l_6frames_before_after.jpg](rapture_l_6frames_before_after.jpg)
- [rapture_l_f090-135_close.mp4](rapture_l_f090-135_close.mp4)
- [rapture_l_f090-135_close_slow.mp4](rapture_l_f090-135_close_slow.mp4)
- [rapture_l_f090-135_game.mp4](rapture_l_f090-135_game.mp4)
- [rapture_l_f090-135_game_slow.mp4](rapture_l_f090-135_game_slow.mp4)
- [rapture_l_f120_closeup_before_after.jpg](rapture_l_f120_closeup_before_after.jpg)
- [run_r_cap_f014_cap59_vs_f022_cap62.jpg](run_r_cap_f014_cap59_vs_f022_cap62.jpg)
- [shieldthrow_l_6frames_before_after.jpg](shieldthrow_l_6frames_before_after.jpg)
- [shieldthrow_l_f028_frontleft_gamepitch.png](shieldthrow_l_f028_frontleft_gamepitch.png)
- [shieldthrow_l_f028_frontleft_gamepitch_head.png](shieldthrow_l_f028_frontleft_gamepitch_head.png)
- [shieldthrow_l_f033-050_close.mp4](shieldthrow_l_f033-050_close.mp4)
- [shieldthrow_l_f033-050_close_slow.mp4](shieldthrow_l_f033-050_close_slow.mp4)
- [shieldthrow_l_f033-050_game.mp4](shieldthrow_l_f033-050_game.mp4)
- [shieldthrow_l_f033-050_game_slow.mp4](shieldthrow_l_f033-050_game_slow.mp4)
- [shieldthrow_l_f040_worst_total_closeup_before_after.jpg](shieldthrow_l_f040_worst_total_closeup_before_after.jpg)
- [shieldthrow_l_f041_closeup_before_after.jpg](shieldthrow_l_f041_closeup_before_after.jpg)
- [shieldthrow_r_everyframe_f031-042_before_after.jpg](shieldthrow_r_everyframe_f031-042_before_after.jpg)
- [shieldthrow_r_f006_worst_total_closeup.jpg](shieldthrow_r_f006_worst_total_closeup.jpg)
- [shieldthrow_r_f030-048_close.mp4](shieldthrow_r_f030-048_close.mp4)
- [shieldthrow_r_f030-048_close_slow.mp4](shieldthrow_r_f030-048_close_slow.mp4)
- [shieldthrow_r_f030-048_game.mp4](shieldthrow_r_f030-048_game.mp4)
- [shieldthrow_r_f030-048_game_slow.mp4](shieldthrow_r_f030-048_game_slow.mp4)
- [shieldthrow_r_ingame_f39-42_before_hold_game.jpg](shieldthrow_r_ingame_f39-42_before_hold_game.jpg)
- [shieldthrow_r_ingame_f39-42_prestrike_hold_close.jpg](shieldthrow_r_ingame_f39-42_prestrike_hold_close.jpg)
- [shieldthrow_r_ingame_f39-42_prestrike_hold_game.jpg](shieldthrow_r_ingame_f39-42_prestrike_hold_game.jpg)
- [swordcombo_r_6frames_before_after.jpg](swordcombo_r_6frames_before_after.jpg)
- [swordcombo_r_everyframe_f002-004_before_after.jpg](swordcombo_r_everyframe_f002-004_before_after.jpg)
- [swordcombo_r_everyframe_f005-015_before_after.jpg](swordcombo_r_everyframe_f005-015_before_after.jpg)
- [swordcombo_r_everyframe_f016-026_before_after.jpg](swordcombo_r_everyframe_f016-026_before_after.jpg)
- [swordcombo_r_everyframe_f026-034_before_after.jpg](swordcombo_r_everyframe_f026-034_before_after.jpg)
- [swordcombo_r_everyframe_f035-042_before_after.jpg](swordcombo_r_everyframe_f035-042_before_after.jpg)
- [swordcombo_r_everyframe_f043-049_before_after.jpg](swordcombo_r_everyframe_f043-049_before_after.jpg)
- [swordcombo_r_everyframe_f050-058_before_after.jpg](swordcombo_r_everyframe_f050-058_before_after.jpg)
- [swordcombo_r_everyframe_f058-066_before_after.jpg](swordcombo_r_everyframe_f058-066_before_after.jpg)
- [swordcombo_r_everyframe_f066-076_before_after.jpg](swordcombo_r_everyframe_f066-076_before_after.jpg)
- [swordcombo_r_everyframe_f077-087_before_after.jpg](swordcombo_r_everyframe_f077-087_before_after.jpg)
- [swordcombo_r_everyframe_f088-098_before_after.jpg](swordcombo_r_everyframe_f088-098_before_after.jpg)
- [swordcombo_r_everyframe_f099-109_before_after.jpg](swordcombo_r_everyframe_f099-109_before_after.jpg)
- [swordcombo_r_everyframe_f110-118_before_after.jpg](swordcombo_r_everyframe_f110-118_before_after.jpg)
- [swordcombo_r_everyframe_f119-126_before_after.jpg](swordcombo_r_everyframe_f119-126_before_after.jpg)
- [swordcombo_r_everyframe_f127-135_before_after.jpg](swordcombo_r_everyframe_f127-135_before_after.jpg)
- [swordcombo_r_everyframe_f136-145_before_after.jpg](swordcombo_r_everyframe_f136-145_before_after.jpg)
- [swordcombo_r_everyframe_f146-154_before_after.jpg](swordcombo_r_everyframe_f146-154_before_after.jpg)
- [swordcombo_r_everyframe_f155-156_before_after.jpg](swordcombo_r_everyframe_f155-156_before_after.jpg)
- [swordcombo_r_f002-156_close.mp4](swordcombo_r_f002-156_close.mp4)
- [swordcombo_r_f002-156_close_slow.mp4](swordcombo_r_f002-156_close_slow.mp4)
- [swordcombo_r_f002-156_game.mp4](swordcombo_r_f002-156_game.mp4)
- [swordcombo_r_f002-156_game_slow.mp4](swordcombo_r_f002-156_game_slow.mp4)
- [swordcombo_r_f038_frontleft_gamepitch_before_after.jpg](swordcombo_r_f038_frontleft_gamepitch_before_after.jpg)
- [swordcombo_r_f038_frontleft_gamepitch_head_before_after.jpg](swordcombo_r_f038_frontleft_gamepitch_head_before_after.jpg)
- [swordcombo_r_f058_closeup_before_after.jpg](swordcombo_r_f058_closeup_before_after.jpg)
- [swordcombo_r_f063_closeup_before_after.jpg](swordcombo_r_f063_closeup_before_after.jpg)
- [swordcombo_r_f093_closeup_before_after.jpg](swordcombo_r_f093_closeup_before_after.jpg)
- [swordcombo_r_f093_frontleft_gamepitch_before_after.jpg](swordcombo_r_f093_frontleft_gamepitch_before_after.jpg)
- [swordcombo_r_f093_frontleft_gamepitch_head_before_after.jpg](swordcombo_r_f093_frontleft_gamepitch_head_before_after.jpg)
- [swordcombo_r_f096_closeup_before_after.jpg](swordcombo_r_f096_closeup_before_after.jpg)
- [swordcombo_r_f109_worst_total_closeup_before_after.jpg](swordcombo_r_f109_worst_total_closeup_before_after.jpg)
- [throw_r_everyframe_f042-049_A_vs_D.jpg](throw_r_everyframe_f042-049_A_vs_D.jpg)
- [throw_r_everyframe_f049-059_before_after.jpg](throw_r_everyframe_f049-059_before_after.jpg)
- [throw_r_everyframe_f050-056_A_vs_D.jpg](throw_r_everyframe_f050-056_A_vs_D.jpg)
- [throw_r_everyframe_f057-062_A_vs_D.jpg](throw_r_everyframe_f057-062_A_vs_D.jpg)
- [throw_r_f042-062_A_vs_D_close.mp4](throw_r_f042-062_A_vs_D_close.mp4)
- [throw_r_f042-062_A_vs_D_close_slow.mp4](throw_r_f042-062_A_vs_D_close_slow.mp4)
- [throw_r_f042-062_A_vs_D_game.mp4](throw_r_f042-062_A_vs_D_game.mp4)
- [throw_r_f042-062_A_vs_D_game_slow.mp4](throw_r_f042-062_A_vs_D_game_slow.mp4)
- [throw_r_f048_gp-45_A_vs_D.jpg](throw_r_f048_gp-45_A_vs_D.jpg)
- [throw_r_f048_gp-45_head_A_vs_D.jpg](throw_r_f048_gp-45_head_A_vs_D.jpg)
- [throw_r_f051_worst_total_closeup_before_after.jpg](throw_r_f051_worst_total_closeup_before_after.jpg)
- [throw_r_f052_gp-45_A_vs_D.jpg](throw_r_f052_gp-45_A_vs_D.jpg)
- [throw_r_f052_gp-45_head_A_vs_D.jpg](throw_r_f052_gp-45_head_A_vs_D.jpg)
- [throw_r_f054_gp-45_D.png](throw_r_f054_gp-45_D.png)
- [throw_r_f054_gp-45_head_D.png](throw_r_f054_gp-45_head_D.png)
- [throw_r_f056_gp-45_D.png](throw_r_f056_gp-45_D.png)
- [throw_r_f056_gp-45_head_D.png](throw_r_f056_gp-45_head_D.png)
- [throw_r_ingame_catch_L64-79.jpg](throw_r_ingame_catch_L64-79.jpg)
- [throw_r_ingame_close_f56-58_A_vs_D.jpg](throw_r_ingame_close_f56-58_A_vs_D.jpg)
- [throw_r_ingame_f54-57_prestrike_hold_close.jpg](throw_r_ingame_f54-57_prestrike_hold_close.jpg)
- [throw_r_ingame_f54-57_prestrike_hold_game.jpg](throw_r_ingame_f54-57_prestrike_hold_game.jpg)
- [thunderstep_r_cap_f058_cap44_vs_f063_cap62.jpg](thunderstep_r_cap_f058_cap44_vs_f063_cap62.jpg)
- [walk_r_cap_f030_cap58_vs_f036_cap60.jpg](walk_r_cap_f030_cap58_vs_f036_cap60.jpg)

`tools/`: tables.py, take_vid.py, vD.py, vchk.py, visor_gp.py, vtilt.py, wturn.py

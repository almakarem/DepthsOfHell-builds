raw/ : every gate output for this version (after) and the source ec8a6c43 (before). Clip frames are 60 fps.

arm_audit_{before,after}.txt      handoff tools/arm_audit: per clip and arm, flex, wrap, CAP / inverted frames, wrist joint/total/flex/dev, snaps
arm_b_{before,after}.txt          arm_b: inverted elbow (abs az > 90 at flex > 60, az jumps), wrist, hand-turn snaps in/out of strike windows
flipscan_{before,after}.txt       world-space flip / chatter / snap scan per arm
elbow_gate_{before,after}.txt     s18 elbow gate
world_turn_{before,after}.txt     s22 world turn: upper arm, forearm, hand and prop against the chest, per frame
per_frame_<clip>.txt              ev.py, every frame of the R arm: flex, cap, az, wrist total / joint, hand turn, humeral twist, elbow and slot moves
trackdiff.txt                     which node channels differ from the source, per clip (rests and the other 12 clips identical)
trackdiff_vs_a168a394.txt         the same against a168a394 (round 5): only twohand differs
trackdiff_vs_6a7755fe.txt         the same against 6a7755fe (before the finger fix): only twohand's 15 R finger / thumb rotations
torso_depth.txt                   how deep the R arm goes into the body, per frame, source / a168a394 / this version
shield_gap.txt                    the R arm's mesh against the L shield, closest per clip
grip_in_fist.txt                  how far the handle is turned out of the fist's line, per frame; the grip-turn spans
twohand_turns.txt                 twohand's grip turns: sword path against the source and a168a394, crotch contact, wrist per frame, hand gap
twohand_palm.txt                  twohand f0-132, per frame: hand verts inside the sword and the deepest, by palm / fingers / thumb / wrist
                                  (regrip_clear.py); line for line the same as 6a7755fe's
fingclear.txt                     the finger fix (fingclear.py) on twohand f4-24 and f63-85: per frame and finger the curl, 6a7755fe's
                                  curl, and the least clearance from the handle's swept path (mm)
finger_wrap.txt                   twohand f0-132: how far round the handle the fingers reach, and the nearest finger (fistwrap.py):
                                  a168a394 / 6a7755fe / this version
twohand_hits.txt                  every hit, hit-3..hit+2: finger and thumb closure, grip angle and its turn per frame, seat, finger depth
twohand_blade_path.txt            twohand f84-121: the sword against option A (r9k), a168a394 and the source (tip / handle centre cm, blade deg)
twohand_plant_attempts.txt        the arm-only tries on option A's arc for twohand's second plant, every failing frame, and r9fb (kept)
twohand_strict_cap60_scan.txt     round 5's feasibility scan behind the approved CAP<=85 hold in twohand's raised guard
r8_palm_in_hilt.txt               verdict and bound kept turns: palm / finger / thumb depth per frame (a168a394 = this version)
turn_attempts_verdict_bound.txt   the verdict and bound turn tries (r9h, r9h0, r9j, r9k) against the kept a168a394
twohand_elbow_swing.txt           twohand f7-21's elbow swing for the vambrace: the solver report, hand / grip moves (0.000 cm), elbow vs r10
vambrace_patch.txt                the black patch at the top of the right vambrace (vambrace.py's count), per frame: source / a168a394 / r10 /
                                  this version's clips without the cover / with the cover
vambrace_cover.txt                the vambrace cover (mesh): what it covers, the build report, the patch per frame without / with it,
                                  poke-through on every frame of all 17 clips, and the view check (4 facings, every 2nd frame)
vambrace_cover_view_worst.png     the view check's three worst frames (numpy, 1.5 mm): before / after / the flagged cells in red
visor_before_after.txt            Blender visor gate: every held prop against the helm silhouette, 5 views, source / this version
probe_cmp.txt, probe_godot.log    Godot's own pose of the committed glb against numpy FK, 11 times per clip
probe_godot_glb.txt               md5 of the glb Godot loaded
bsaudit.txt                       s24 static audit: meshes whose primitives carry different morph-target counts (0 fails; her mesh has none)
surfcheck.txt                     s24 surfcheck.gd: Godot's imported surfaces / blend shapes per mesh (0 fails; her mesh: 3 primitives, 3 surfaces)
flex_under30.txt                  the only frames under the 30 deg elbow-flex floor (twohand f5-7, verdict f131-134) against the
                                  source on the same frames: under 30 there too, and this version is never straighter
rebuild_check.txt                 run.sh rebuilt in a scratch dir: both glbs byte for byte; the clips glb filmed and gated
                                  (6052db54) against the committed one (5bb2916d): every channel bit for bit equal

# Arm audit, phase 1: worker arm_a

Guardians: abbess, aria, bell_ringer, cerberus, evelyn, evelyn_judged, gideon (fight 1), gorger, inquisitor. gideon_hoh is the calibration reference.
Phase 1 is read-only; nothing has been re-keyed. Every frame of every clip is measured at 60 fps.
The tools are in handoff/tools/arm_audit/ (arm_audit.py, shots.py, render_arm.py, compose.py, contact.py, strip.py, snapworld.py).

| Guardian | Verdict | Worst |
|---|---|---|
| evelyn | VISIBLE (combo R) | combo R f48-49: sword hand turns 112+125 deg (world) in 2 frames, elbow flips; sword fist crosses the visor at f50 |
| evelyn_judged | MINOR, borderline pop | verdict R f63-65: sword whips from behind the leg into the plant (39+50 deg), 65 inverted-elbow frames |
| inquisitor | MINOR (widest) | brand hand dev ~34 in idle, so every R clip fails dev; verdict R total 131 / joint 52 |
| abbess | MINOR | sink R dev 48 (84f); hook R total 99 with an open hand on the crozier |
| cerberus | MINOR | 2-frame paw curl at the run/rush loop end (75/74 deg) |
| gorger | MINOR | meat-hand lead-in 30+30 at f5-7 in 9 clips (inside the crossfade); forks R snap 40 |
| gideon | CLEAN / MINOR | shield L wrist joint 48/66, hidden behind the shield |
| bell_ringer | CLEAN / MINOR | lash L (empty hand) 23 inverted frames; reads natural |
| aria | CLEAN | claws R cap 76 at flex 126 (17f); reads natural |
| gideon_hoh (ref) | 2 findings | swordcombo R inverted elbow 34f (couter crumples at az 45); rapture L wrist total 112 / joint 39 (71f) |

## Phase 2: ranked fix list, most visible first (rough time per item, gates A and B included)

1. evelyn combo R f44-56: hand/forearm re-key (k19-style regrip through the turn, elbow on its natural hinge, 6-8 frames instead of 2), and fix the §21 face-crossing at f50 in the same pass. About 2 h.
2. gideon_hoh swordcombo R f52-75: elbow / upper-arm roll re-key (inverted hinge, couter crumple). About 1.5 h.
3. gideon_hoh rapture L f95-125: shield-hand regrip, or a forearm_twist pass on L. About 1 h.
4. evelyn_judged verdict R f58-70: re-key the swing into the plant over 6+ frames, elbow on its hinge. About 1.5 h.
5. inquisitor: one regrip for all R clips (hand about 10-15 deg radial, handslot.r counter-rotated), then a forearm_twist pass for verdict, chains and roar. About 2.5-3 h.
6. evelyn and evelyn_judged: forearm_twist pass for the wrist totals of 95-127 (forearm_tw unkeyed), plus the queued inner-elbow gusset mesh fix. About 1.5 h, plus the mesh fix.
7. abbess crozier R regrip (sink, flood, hook, baptism, vespers) and the small bell-hand dev re-key. About 1.5 h.
8. cerberus paw re-key at the run/rush loop ends, run/rush R f4-5 and lap R f1-2. About 1 h.
9. gorger: ease the L lead-in (shared by 9 clips) and forks R f88-92. About 1 h.
10. evelyn_judged twohand, bound, lunge and sealslam R inverted elbows: upper-arm roll re-key, or exempt after a strip check. About 1 h.
11. Exemption candidates (no work, or 0.5 h each):
    - gideon shield L wrist;
    - bell_ringer lash L;
    - aria claws R;
    - abbess bell L;
    - evelyn_judged shield-L CAP;
    - gorger rats R;
    - the existing gideon_hoh groundstorm exemption.

About 14-17 h in total for items 1-10.

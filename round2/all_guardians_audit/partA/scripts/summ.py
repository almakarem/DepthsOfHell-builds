# Compact per-Guardian summary from out/<gid>/audit.json (+ holes.json)
import json, sys, os
ROOT = sys.argv[1]
for gid in sys.argv[2:]:
    J = json.load(open(os.path.join(ROOT, gid, "audit.json")))
    hp = os.path.join(ROOT, gid, "holes.json"); Hh = json.load(open(hp)) if os.path.exists(hp) else {}
    print("=====", gid, "align %.2f mm" % J["align_mean_mm"], "H %.2f" % J["height_glb"], "raw removed total %.0f cm2" % J["raw_removed_total_cm2"], "cur tris", J["cur_tris"], "cc0 tris", J["cur_hand_tris"], "mats", J["materials"])
    for S, a in J["arms"].items():
        print(" ", S, "up %.0f elb %.0f fore %.0f hand %.0f | above-wrist %.0f cm2 reach %.0f cm, isl>=5: %d, hand-island part %.0f | non-cc0 past wrist %.0f, forearm-skinned shell %.0f %s" % (
            a["upperarm_cm2"], a["elbow_cm2"], a["forearm_cm2"], a["hand_cm2"], a["above_wrist_cm2"], a["above_wrist_reach_cm"], a["island_losses_ge5cm2"],
            a["hand_island_above_wrist_cm2"], a["noncc0_past_wrist_cm2"], a["old_shell_forearm_skinned_cm2"], a["old_shell_bones"]))
        for i in a["islands_above_wrist"][:4]:
            print("     isl %(island_cm2).0f rm_above %(removed_above_wrist_cm2).0f rm_tot %(removed_total_cm2).0f frac %(removed_frac).2f hand %(reaches_hand)s reach %(reach_above_wrist_cm).0f at %(centre)s" % i)
    print("  contact", J["contact_zone_removed"], "other", J["other_removed_clusters"][:4])
    print("  pick", J["pick"], "test", J.get("test_pose_l"), J.get("test_pose_r"))
    for k, v in J["coverage"].items():
        print("  cov", k, " ".join("%s:%s" % (seg, "/".join("%d|%d|%d" % (r["all_pct"], r["body_side_pct"], r["first_hit_facing_axis"]) for r in rows)) for seg, rows in v.items()))
    print("  holes", Hh)

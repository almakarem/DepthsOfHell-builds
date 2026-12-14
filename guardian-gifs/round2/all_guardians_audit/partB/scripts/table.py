import json,sys
W=sys.argv[1]
for g in ["lucia","abbess","aria","bell_ringer","gorger","inquisitor","ravus"]:
    J=json.load(open(f"{W}/out/{g}/audit.json")); RS=json.load(open(f"{W}/out/{g}/render_stats.json"))
    print("==",g,"align",J["align_mm" if "align_mm" in J else "align_mean_mm"],"tot",J["totals"])
    for S in "RL":
        a=J["arms"][S]
        print(f" {S} fa rem15 {a['forearm']['removed15_cm2']} q{a['forearm_removed15_quarters_elbow_to_wrist_cm2']} elb {a['elbow']['removed15_cm2']} ua {a['upperarm']['removed15_cm2']} | >2cm {a['removed15_above_wrist_2cm_cm2']} reach {a['removed15_max_reach_above_wrist_cm']} | contact rem {a['contact_body']['removed15_cm2']} | hand rem {a['hand']['removed15_cm2']} | shell {a['old_shell_past_wrist_2cm_cm2']} fo {a['old_shell_past_wrist_forearm_skinned_cm2']} reach {a['old_shell_max_reach_past_wrist_cm']}")
        for i in a["islands_lost_above_wrist"][:3]: print("    isl",i)
        for limb in ("upperarm","forearm"):
            r=J["coverage"][f"{S}_{limb}_raw"]; c=J["coverage"][f"{S}_{limb}_cur"]
            print(f"   cov {limb} body raw {[x['body_side'] for x in r]} cur {[x['body_side'] for x in c]} layers {[x['layers'] for x in c]}")
    print("  render", {k:(v['enclosed_green_px'],v.get('backface_share')) for k,v in RS.items()})

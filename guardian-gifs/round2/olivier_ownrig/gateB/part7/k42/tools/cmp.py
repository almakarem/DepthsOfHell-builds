"""cmp.py CLIPS.glb game.jsonl -- guardian_lessons 20: the in-game probe vs the numpy prediction from the clips glb.
Each probed bone is compared in the hips' frame (rotation exact; position in m), per clip: max angle and position error.
Props: each held prop's pose relative to its slot bone in game must stay rigid (drift = max deviation from its median)."""
import sys, json, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "k34c", "eg"))
from forearm_twist import Glb, clip_times, world, qmul, qconj, qrot, qang
g = Glb(sys.argv[1]); rows = [json.loads(l) for l in open(sys.argv[2])]
def rel(p0, r0, p, r):
    return qrot(qconj(r0), p - p0), qmul(qconj(r0), r)
by = {}
for r in rows: by.setdefault(r["clip"].split("/")[-1], []).append(r)
worst_all = (0, 0)
for clip, rs in sorted(by.items()):
    if clip not in g.anims: print(clip, "not in glb"); continue
    T = np.array([r["f"] / 60.0 for r in rs])
    hp, hr = world(g, clip, "hips", T)
    ga = []; gp = []; worst = (0, 0, "", "")
    bones = sorted(set(k for r in rs for k in r["b"]) - {"hips"})
    # game hips not probed: use hand-independent reference = lowerarm? use the probe's own first bone set relative to lowerarm.r? -> compare pairs vs hand.r
    for b in bones:
        P, R = world(g, clip, b, T)
        ref = "lowerarm." + b.split(".")[-1] if not b.startswith("lowerarm") else "hand." + b.split(".")[-1]
        Pr, Rr = world(g, clip, ref, T)
        pp, pr = rel(Pr, Rr, P, R)
        G = np.array([r["b"][b] for r in rs]); Gr = np.array([r["b"][ref] for r in rs])
        gpp, gpr = rel(Gr[:, :3], Gr[:, 3:7], G[:, :3], G[:, 3:7])
        a = np.degrees(qang(pr, gpr)); d = np.linalg.norm(pp - gpp, axis=1)
        i = int(np.argmax(a)); j = int(np.argmax(d))
        if a[i] > worst[0]: worst = (a[i], worst[1], b + "@f%d" % rs[i]["f"], worst[3])
        if d[j] > worst[1]: worst = (worst[0], d[j], worst[2], b + "@f%d" % rs[j]["f"])
    drift = []
    for k in sorted(set(k for r in rs for k in r["p"])):
        V = [r["p"][k] for r in rs if k in r["p"] and r["p"][k][7]]
        if len(V) < 2: continue
        V = np.array([v[:7] for v in V], float)
        # rigidity vs the slot bone it hangs on
        slot = "handslot.l" if "handslot.l" in k else ("handslot.r" if "handslot.r" in k else None)
        if slot is None: continue
        S = np.array([r["b"][slot] for r in rs if k in r["p"] and r["p"][k][7]])
        lp, lr = rel(S[:, :3], S[:, 3:7], V[:, :3], V[:, 3:7])
        md = np.median(lp, 0); mq = lr[len(lr) // 2]
        drift.append("%s %.1fcm/%.1fdeg" % (k.split("@")[0].replace(".glb", ""), 100 * np.linalg.norm(lp - md, axis=1).max(), np.degrees(qang(lr, np.tile(mq, (len(lr), 1)))).max()))
    worst_all = (max(worst_all[0], worst[0]), max(worst_all[1], worst[1]))
    print("%-20s %3d fr | max angle %.2f deg (%s) | max pos %.2f cm (%s) | props rigid on slot: %s" % (clip, len(rs), worst[0], worst[2], 100 * worst[1], worst[3], "; ".join(drift) or "-"))
print("PROBE_MAX angle %.2f deg pos %.2f cm" % (worst_all[0], 100 * worst_all[1]))

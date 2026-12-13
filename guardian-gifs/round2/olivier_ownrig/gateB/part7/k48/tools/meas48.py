"""meas48.py CLIPS.glb: tithe open-book top vs head/chin + forward; judgement elbow/sway"""
import sys, json, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1])
ob = Glb(r"C:/Users/TheAMSA/Documents/Projects/DoH_rigs_ol/assets/models/guardian_weapons/olivier_ledger_open.glb")
mn = np.full(3, 1e9); mx = -mn
for m in ob.j["meshes"]:
    for p in m["primitives"]:
        a = ob.j["accessors"][p["attributes"]["POSITION"]]; mn = np.minimum(mn, a["min"]); mx = np.maximum(mx, a["max"])
C8 = np.array([[x, y, z, 1] for x in (mn[0], mx[0]) for y in (mn[1], mx[1]) for z in (mn[2], mx[2])])
def M4(p, q): m = np.eye(4); m[:3, :3] = qmat(q); m[:3, 3] = p; return m
def mount(h): m = np.eye(4); m[:3, :3] = eul(h["rot"]) * h["scale"]; m[:3, 3] = h["pos"]; return m
an = "olivier_tithe"; ti, T = clip_times(g, an); u = T / T[-1]; h = MM[2]
Sp, Sq = world(g, an, "handslot.l", T); Hp, Hq = world(g, an, "head", T); Cp, Cq = world(g, an, "chest", T); Np, _ = world(g, an, "neck", T) if "neck" in g.idx else (None, None)
worst = -9
for f in range(len(T)):
    if not where(h, an, u[f]): continue
    P = (M4(Sp[f], Sq[f]) @ mount(h) @ C8.T).T[:, :3]
    top = P[:, 2].max() if False else P[:, 1].max()
    Rc = qmat(Cq[f]); fwd = (Rc.T @ (P.mean(0) - Cp[f]))
    worst = max(worst, top - Hp[f][1])
    if f % 6 == 0 or f == len(T) - 1: print("tithe f%d u%.2f book top %.3f head-bone %.3f (top-head %+.3f) centre in chest %s" % (f, u[f], top, Hp[f][1], top - Hp[f][1], np.round(fwd, 3).tolist()))
print("TITHE worst top-headbone %+.3f m" % worst)

"""head45.py RIG IN.glb OUT.glb [report] -- k45: the Balance never within CLR (8 cm + margin) of his skull.
Skull = head-weighted (>0.5) rig vertices above 1.9 m (olgate's set), carried rigidly by the head bone. The Balance =
its mesh (pans at rest) on its mount, where HeldStow puts it. Where it comes closer than CLR, the slot carrying it is
turned about the gripping hand's palm point (the pole stays in the fist) so the nearest point moves straight away from
the skull; the turn is eased over +-EASE frames. Writes handslot translation/rotation tracks of those clips only."""
import os, sys
import numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
CLR = float(os.environ.get("CLR", 0.095)); EASE = int(os.environ.get("EASE", 12)); IDEAL = np.array([0.0, 0.06, -0.047])
ONLY = os.environ.get("ONLY", "olivier_ledger,olivier_slam,olivier_interest").split(",")
rig = Glb(sys.argv[1]); g = Glb(sys.argv[2]); rep = open(sys.argv[4], "w") if len(sys.argv) > 4 else sys.stdout
sk = rig.j["skins"][0]; jn = [rig.nodes[i]["name"] for i in sk["joints"]]
IBM = rig.acc(sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1)
pr = rig.j["meshes"][0]["primitives"][0]; P = rig.acc(pr["attributes"]["POSITION"]); J = rig.acc(pr["attributes"]["JOINTS_0"]).astype(int); Wt = rig.acc(pr["attributes"]["WEIGHTS_0"])
hw = (Wt * (J == jn.index("head"))).sum(1); SK = P[(hw > 0.5) & (P[:, 1] > 1.9)]
SKh = (IBM[jn.index("head")] @ np.c_[SK, np.ones(len(SK))].T).T[:, :3]   # skull in the head bone's frame
bg = Glb(r"C:/Users/TheAMSA/Documents/Projects/DoH_rigs_ol/assets/models/guardian_weapons/olivier_balance.glb")
BP = bg.acc(bg.j["meshes"][0]["primitives"][0]["attributes"]["POSITION"])[::7]
bal = MM[0]


def m2q(R):
    w = np.sqrt(max(0, 1 + R[0, 0] + R[1, 1] + R[2, 2])) / 2
    x = np.sqrt(max(0, 1 + R[0, 0] - R[1, 1] - R[2, 2])) / 2; y = np.sqrt(max(0, 1 - R[0, 0] + R[1, 1] - R[2, 2])) / 2; z = np.sqrt(max(0, 1 - R[0, 0] - R[1, 1] + R[2, 2])) / 2
    x = np.copysign(x, R[2, 1] - R[1, 2]); y = np.copysign(y, R[0, 2] - R[2, 0]); z = np.copysign(z, R[1, 0] - R[0, 1])
    return np.array([x, y, z, w])


def rodr(ax, a):
    ax = ax / np.linalg.norm(ax); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K


for an in [a for a in ONLY if a in g.anims]:
    ti, T = clip_times(g, an); n = len(T); u = T / T[-1]
    hp_, hr_ = world(g, an, "head", T)
    need = np.zeros(n); ax_ = np.zeros((n, 3)); piv = np.zeros((n, 3)); car = [None] * n; dmin = np.full(n, 9.0)
    sl = {s: world(g, an, "handslot." + s, T) for s in "lr"}; hd = {s: world(g, an, "hand." + s, T) for s in "lr"}
    for i in range(n):
        w_ = where(bal, an, u[i])
        if not w_ or not w_[0].startswith("handslot"): continue
        bone, m = w_; s = bone[-1]; car[i] = s
        Rs = qmat(sl[s][1][i]); B = sl[s][0][i] + (Rs @ (eul(m["rot"]) @ (BP.T * m["scale"]) + np.array(m["pos"])[:, None])).T
        S = hp_[i] + SKh @ qmat(hr_[i]).T
        c0 = S.mean(0); B2 = B[np.linalg.norm(B - c0, axis=1) < 0.6]
        if not len(B2): continue
        D2 = np.linalg.norm(B2[:, None] - S[None], axis=2); k, jj = np.unravel_index(np.argmin(D2), D2.shape); dmin[i] = D2[k, jj]
        B = B2; d = D2.min(1); j = np.full(len(B2), jj)
        if d[k] >= CLR: continue
        Pv = hd[s][0][i] + qmat(hd[s][1][i]) @ IDEAL; lev = B[k] - Pv; away = B[k] - S[j[k]]; away /= np.linalg.norm(away)
        a = np.cross(lev, away)
        if np.linalg.norm(a) < 1e-6: continue
        need[i] = (CLR - d[k]) / max(np.linalg.norm(lev), 0.05); ax_[i] = a / np.linalg.norm(a); piv[i] = Pv
    if need.max() <= 0:
        print("%s: Balance >= %.3f m from the skull everywhere (min %.3f)" % (an, CLR, dmin.min()), file=rep); continue
    # ease: each frame takes the largest eased need of its neighbours (same carrier), axis/pivot from the worst frame
    ang = np.zeros(n); src_i = np.zeros(n, int)
    for i in range(n):
        best = 0
        for j in range(max(0, i - EASE), min(n, i + EASE + 1)):
            if need[j] <= 0 or car[j] != car[i]: continue
            e = 1 - abs(i - j) / (EASE + 1); e = e * e * (3 - 2 * e); v = need[j] * e
            if v > best: best = v; src_i[i] = j
        ang[i] = best
    for s in "lr":
        idx = [i for i in range(n) if ang[i] > 0 and car[i] == s]
        if not idx: continue
        tl = local_loc(g, an, "handslot." + s, T).copy(); ql = local_rot(g, an, "handslot." + s, T).copy()
        for i in idx:
            j = src_i[i]; Rh = qmat(hd[s][1][i]); Rs = qmat(sl[s][1][i]); sp = sl[s][0][i]
            Pv = hd[s][0][i] + Rh @ IDEAL
            Ra = rodr(ax_[j], ang[i])
            tl[i] = Rh.T @ (Pv + Ra @ (sp - Pv) - hd[s][0][i]); ql[i] = m2q(Rh.T @ Ra @ Rs)
        for path, vals, typ in (("translation", tl, "VEC3"), ("rotation", ql, "VEC4")):
            sm_ = g.channel(an, "handslot." + s, path); out = g.new_acc(vals, typ)
            if sm_ is None:
                a = g.anims[an]; a["samplers"].append({"input": ti, "output": out, "interpolation": "LINEAR"})
                a["channels"].append({"sampler": len(a["samplers"]) - 1, "target": {"node": g.idx["handslot." + s], "path": path}})
            else:
                sm_["input"], sm_["output"], sm_["interpolation"] = ti, out, "LINEAR"
        print("%s slot.%s: Balance turned off the skull on %d frames (f%d-%d), max %.1f deg; raw min %.3f m @%d" % (an, s, len(idx), idx[0], idx[-1], np.degrees(ang.max()), dmin.min(), int(np.argmin(dmin))), file=rep)
g.save(sys.argv[3])

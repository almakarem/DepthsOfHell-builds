"""tucksearch.py CLIPS.glb DUMPDIR: grid-search a chest-socketed tuck pose for the closed ledger (slam, interest hold
frames): no body/arm/wing verts inside the book box, its inner face in contact (gap small)."""
import sys, itertools, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1]); DD = sys.argv[2]
SC = MM[1]["scale"]; lo = np.array(BOOK[0]) * SC; hi = np.array(BOOK[1]) * SC
def M4(p, q): m = np.eye(4); m[:3, :3] = qmat(q); m[:3, 3] = p; return m
FR = {"olivier_slam": range(12, 108, 8), "olivier_interest": range(12, 130, 12)}
data = []
for an, fr in FR.items():
    ti, T = clip_times(g, an); Cp, Cq = world(g, an, "chest", T); short = an.split("_")[1]
    for f in fr:
        f2 = f - f % 2
        V = np.load("%s/%s_f%03d.npy" % (DD, short, f2)).astype(float); V = np.c_[V[:, 0], V[:, 2], -V[:, 1]]  # -> glTF y-up
        C = M4(Cp[f2], Cq[f2]); Vc = (np.linalg.inv(C) @ np.c_[V, np.ones(len(V))].T).T[:, :3]
        Vc = Vc[(np.abs(Vc[:, 0] - 0.25) < 0.45) & (Vc[:, 1] < 0.35) & (Vc[:, 1] > -0.8)]
        data.append(Vc[::3])
res = []
ALL = np.concatenate(data); fid = np.concatenate([np.full(len(d), k) for k, d in enumerate(data)]); starts = np.r_[0, np.cumsum([len(d) for d in data])[:-1]]
X = np.arange(0.16, 0.37, 0.03); Y = np.arange(-0.45, -0.05, 0.05); Z = np.arange(-0.30, 0.01, 0.05)
PS = np.array(list(itertools.product(X, Y, Z)))
for rx, ry, rz in itertools.product((-10, 0, 10), (80, 90, 100), (-10, 0, 10)):
    R = eul([rx, ry, rz]); L0 = ALL @ R
    for j in range(0, len(PS), 16):
        P = PS[j:j + 16]; L = L0[None] - (P @ R)[:, None]
        dd = np.maximum(np.maximum(lo - L, L - hi), 0); dist = np.linalg.norm(dd, axis=2)
        inside = ((L > lo + 0.005) & (L < hi - 0.005)).all(2)
        ins = inside.sum(1); fmin = np.minimum.reduceat(dist, starts, axis=1)
        for k in range(len(P)):
            res.append((int(ins[k]), float(fmin[k].mean()), float(fmin[k].max()), *P[k], rx, ry, rz))
res.sort(key=lambda r: (r[0], r[2]))
for r in res[:25]: print("inside %d gap mean %.3f max %.3f pos %.2f %.2f %.2f rot %d %d %d" % r)

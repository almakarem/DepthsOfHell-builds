"""tuckchk.py CLIPS.glb DUMPDIR RIG 'x,y,z' 'rx,ry,rz': per frame verts inside the tucked book, by dominant bone group"""
import sys, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1]); DD = sys.argv[2]; rig = Glb(sys.argv[3])
sk = rig.j["skins"][0]; jn = [rig.nodes[i]["name"] for i in sk["joints"]]
doms = []
for p in rig.j["meshes"][0]["primitives"]:
    J = rig.acc(p["attributes"]["JOINTS_0"]).astype(int); Wt = rig.acc(p["attributes"]["WEIGHTS_0"]); doms.append(np.array(jn)[J[np.arange(len(J)), Wt.argmax(1)]])
dom = np.concatenate(doms); CLS = np.load(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/parts4_v6.npz")["cls"]
SC = MM[1]["scale"]; lo = np.array(BOOK[0]) * SC; hi = np.array(BOOK[1]) * SC
p = np.array([float(v) for v in sys.argv[4].split(",")]); R = eul([float(v) for v in sys.argv[5].split(",")])
def M4(p, q): m = np.eye(4); m[:3, :3] = qmat(q); m[:3, 3] = p; return m
for an in ("olivier_slam", "olivier_interest"):
    ti, T = clip_times(g, an); Cp, Cq = world(g, an, "chest", T); short = an.split("_")[1]
    for f in range(4, len(T) - 4, 8):
        f2 = f - f % 2; V = np.load("%s/%s_f%03d.npy" % (DD, short, f2)).astype(float); V = np.c_[V[:, 0], V[:, 2], -V[:, 1]]
        Vc = (np.linalg.inv(M4(Cp[f2], Cq[f2])) @ np.c_[V, np.ones(len(V))].T).T[:, :3]
        L = (Vc - p) @ R; ins = ((L > lo + 0.005) & (L < hi - 0.005)).all(1)
        if ins.sum():
            u, c = np.unique(CLS[ins], return_counts=True); Li = L[ins]
            print(an, f2, ins.sum(), dict(zip(u.tolist(), c.tolist())), "book-local mean", np.round(Li.mean(0), 3).tolist(), "chest-frame mean", np.round(Vc[ins].mean(0), 3).tolist())

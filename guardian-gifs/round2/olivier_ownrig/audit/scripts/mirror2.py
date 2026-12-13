import bpy, sys, numpy as np, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
W = sys.argv[sys.argv.index("--")+1]
d = np.load(W + "/mesh.npz", allow_pickle=True); a = np.load(W + "/an.npz", allow_pickle=True)
bones = json.loads(str(d["bones"]))
def dist_poly(C, pts):
    best = np.full(len(C), 1e9); tt = np.zeros(len(C)); seg = np.zeros(len(C), int)
    for k, (A, B) in enumerate(zip(pts[:-1], pts[1:])):
        AB = B - A; t = np.clip(((C - A) @ AB) / (AB @ AB), 0, 1); dd = np.linalg.norm(C - (A + np.outer(t, AB)), axis=1)
        m = dd < best; best[m] = dd[m]; seg[m] = k; tt[m] = t[m]
    return best, seg
res = {}
for name, V, Tg in (("raw", d["V0"], a["Tg0"]), ("cur", d["V1"], a["Tg1"])):
    P = V[Tg]; area = np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) / 2; C = P.mean(1)
    bvh = BVHTree.FromPolygons([tuple(p) for p in V], [tuple(t) for t in Tg], all_triangles=True)
    for S in "RL":
        s = "." + S.lower(); ch = [np.array(bones[b + s][0]) for b in ("upperarm", "lowerarm", "wrist", "hand")] + [np.array(bones["hand" + s][1])]
        dd, seg = dist_poly(C, ch); sel = dd < 0.15
        for tol in (0.003, 0.01, 0.02):
            for k, part in enumerate(("upperarm", "forearm", "hand")):
                m = sel & ((seg == k) if k < 2 else (seg >= 2))
                miss = sum(ar for c, ar in zip(C[m], area[m]) if bvh.find_nearest(Vector((-c[0], c[1], c[2])), tol)[0] is None)
                res[f"{name}_{S}_{part}_tol{int(tol*1000)}mm"] = [round(float(area[m].sum()) * 1e4, 1), round(float(miss) * 1e4, 1)]
for k, v in res.items(): print("M2", k, v)
json.dump(res, open(W + "/mirror2.json", "w"), indent=1)

import bpy, sys, numpy as np, json, math, collections
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
W = sys.argv[sys.argv.index("--")+1]
d = np.load(W + "/mesh.npz", allow_pickle=True)
bones = json.loads(str(d["bones"]))
gnames = [str(x) for x in d["gnames"]]
V0, T0, V1, T1, W1, TM1 = d["V0"], d["T0"], d["V1"], d["T1"], d["W1"], d["TM1"]
out = {}
def weld(V, key_extra=None, tol=1e-5):
    k = np.round(V / tol).astype(np.int64)
    if key_extra is not None: k = np.hstack([k, key_extra])
    _, inv = np.unique(k, axis=0, return_inverse=True)
    return inv.reshape(-1)
def region_of_group(n):
    s = n[-2:] if n[-2:] in (".l", ".r") else ""
    S = {".l": "L", ".r": "R"}.get(s, "")
    b = n[:-2] if s else n
    if b.startswith("spring_cape") or b.startswith("cloak"): return "cape"
    if b.startswith("wing"): return S + ("_winglow" if b.startswith("wing_low") else "_wing")
    if b.startswith("spring_hair"): return "head_neck"
    if b == "sleeve": return S + "_forearm"
    if n.startswith("spring_cape_l"): return "cape"
    if b in ("upperarm", "upperarm_tw", "deltoid", "pit", "elbow_h"): return S + "_upperarm"
    if b in ("lowerarm", "forearm_tw"): return S + "_forearm"
    if b in ("wrist", "hand", "handslot") or b.split("_")[0] in ("index", "middle", "pinky", "ring", "thumb"): return S + "_hand"
    if b == "shoulder": return S + "_shoulder"
    if b in ("upperleg", "thigh_tw", "knee_h"): return S + "_thigh"
    if b == "lowerleg": return S + "_shin"
    if b in ("foot", "toes"): return S + "_foot"
    if b in ("head", "haloslot"): return "head_neck"
    return "torso"
G2R = [region_of_group(n) for n in gnames]
REG = sorted(set(G2R))
lab1 = np.array([REG.index(G2R[i]) for i in W1.argmax(1)])
# raw labels: nearest current vertex (within 8 mm) else nearest current vertex anyway (flag far)
kd1 = KDTree(len(V1))
for i, p in enumerate(V1): kd1.insert(Vector(p), i)
kd1.balance()
lab0 = np.empty(len(V0), int); far0 = np.zeros(len(V0), bool)
for i, p in enumerate(V0):
    q, j, dd = kd1.find(Vector(p)); lab0[i] = lab1[j]; far0[i] = dd > 0.008
def tri_lab(T, lab):
    # majority of corners
    a = lab[T]; m = a[:, 0].copy()
    m[(a[:, 1] == a[:, 2])] = a[(a[:, 1] == a[:, 2]), 1]
    return m
def stats(name, V, T, wid, lab):
    Tw = wid[T]
    good = (Tw[:, 0] != Tw[:, 1]) & (Tw[:, 1] != Tw[:, 2]) & (Tw[:, 0] != Tw[:, 2])
    degen = int((~good).sum())
    Tw = Tw[good]; Tg = T[good]
    tl = tri_lab(Tg, lab)
    e = np.concatenate([Tw[:, [0, 1]], Tw[:, [1, 2]], Tw[:, [2, 0]]])
    et = np.tile(np.arange(len(Tw)), 3)
    es = np.sort(e, 1)
    dirn = (e[:, 0] < e[:, 1])
    key = es[:, 0] * (wid.max() + 1) + es[:, 1]
    uk, inv, cnt = np.unique(key, return_inverse=True, return_counts=True)
    ecnt = cnt[inv]
    bnd = ecnt == 1; nm = ecnt > 2
    # winding: manifold edges with both tris same direction
    m2 = np.where(cnt == 2)[0]
    order = np.argsort(inv, kind="stable"); sinv = inv[order]
    starts = np.searchsorted(sinv, m2)
    a_ = order[starts]; b_ = order[starts + 1]
    flipped_e = dirn[a_] == dirn[b_]
    # islands via union-find on tris sharing welded verts
    par = np.arange(wid.max() + 1)
    def find(x):
        r = x
        while par[r] != r: r = par[r]
        while par[x] != r: par[x], x = r, par[x]
        return r
    for t in Tw:
        ra, rb, rc = find(t[0]), find(t[1]), find(t[2])
        par[rb] = ra; par[find(rc)] = ra
    root = np.array([find(t[0]) for t in Tw])
    isl, isl_inv, isl_cnt = np.unique(root, return_inverse=True, return_counts=True)
    Pv = V[Tg]
    cr = np.cross(Pv[:, 1] - Pv[:, 0], Pv[:, 2] - Pv[:, 0]); area = np.linalg.norm(cr, axis=1) / 2
    # signed volume per island
    sv = np.einsum("ij,ij->i", Pv[:, 0], np.cross(Pv[:, 1], Pv[:, 2])) / 6
    isl_vol = np.bincount(isl_inv, sv); isl_area = np.bincount(isl_inv, area)
    isl_bnd = np.bincount(isl_inv[et[bnd]], minlength=len(isl))
    isl_c = np.array([np.bincount(isl_inv, Pv[:, :, k].mean(1)) / isl_cnt for k in range(3)]).T
    # real edge lengths
    loc = np.concatenate([Tg[:, [0, 1]], Tg[:, [1, 2]], Tg[:, [2, 0]]])
    elen = np.linalg.norm(V[loc[:, 0]] - V[loc[:, 1]], axis=1)
    r = {"verts_welded": int(len(np.unique(Tw))), "tris": int(len(Tw)), "degenerate_tris": degen,
         "boundary_edges": int(bnd.sum()), "boundary_len_m": round(float(elen[bnd].sum()), 3),
         "nonmanifold_edge_uses": int(nm.sum()), "winding_flip_edges": int(flipped_e.sum()),
         "islands": int(len(isl)), "islands_closed": int((isl_bnd == 0).sum()),
         "islands_closed_inside_out": int(((isl_bnd == 0) & (isl_vol < 0)).sum()),
         "islands_small_lt50tris": int((isl_cnt < 50).sum()), "area_m2": round(float(area.sum()), 4)}
    per = {}
    for ri, rn in enumerate(REG):
        tm = tl == ri
        if not tm.any(): continue
        em = tm[et]
        we = flipped_e
        per[rn] = {"verts": int(len(np.unique(Tw[tm]))), "tris": int(tm.sum()), "area_m2": round(float(area[tm].sum()), 4),
                   "boundary_edges": int((bnd & em).sum()), "boundary_len_m": round(float(elen[bnd & em].sum()), 3),
                   "nonmanifold": int((nm & em).sum()), "winding_flips": int(flipped_e[np.isin(et[a_], np.where(tm)[0])].sum()),
                   "islands_touching": int(len(np.unique(isl_inv[tm])))}
    r["regions"] = per
    big = np.argsort(-isl_cnt)[:40]
    r["islands_top"] = [[int(isl_cnt[i]), round(float(isl_area[i]), 4), int(isl_bnd[i]), round(float(isl_vol[i]), 5),
                         [round(float(x), 3) for x in isl_c[i]]] for i in big]
    print("STATS", name, json.dumps({k: v for k, v in r.items() if k not in ("regions", "islands_top")}))
    for rn, v in per.items(): print("  REG", name, rn, json.dumps(v))
    return r, dict(bnd_edges=loc[bnd], tl=tl, Tg=Tg, area=area, cr=cr, isl_inv=isl_inv, isl_bnd=isl_bnd, isl_cnt=isl_cnt)
w0 = weld(V0)
out["raw"], A0 = stats("raw", V0, T0, w0, lab0)
w1p = weld(V1)
out["cur_pos"], A1 = stats("cur_pos", V1, T1, w1p, lab1)
w1w = weld(V1, np.round(W1 * 200).astype(np.int64))
out["cur_posweights"], A1w = stats("cur_posw", V1, T1, w1w, lab1)
# also: tris per material (cc0 hands)
out["cur_material_tris"] = {int(k): int(v) for k, v in zip(*np.unique(TM1, return_counts=True))}
# ---- bvh both
bvh0 = BVHTree.FromPolygons([tuple(p) for p in V0], [tuple(t) for t in T0], all_triangles=True)
bvh1 = BVHTree.FromPolygons([tuple(p) for p in V1], [tuple(t) for t in T1], all_triangles=True)
def cover(Vs, Ts, bvh_other, Vo_lab, tl, area, cr, name):
    C = Vs[Ts].mean(1); N = cr / (np.linalg.norm(cr, axis=1, keepdims=True) + 1e-12)
    miss = np.zeros(len(Ts), bool); flip = np.zeros(len(Ts), bool)
    for i, c in enumerate(C):
        loc, nrm, idx, dist = bvh_other.find_nearest(Vector(c), 0.006)
        if loc is None: miss[i] = True
        else:
            if dist < 0.003 and Vector(N[i]).dot(nrm) < -0.5: flip[i] = True
    res = {}
    for ri, rn in enumerate(REG):
        m = tl == ri
        if m.any(): res[rn] = {"no_counterpart_area_m2": round(float(area[m & miss].sum()), 4),
                                "no_counterpart_tris": int((m & miss).sum()),
                                "flipped_vs_other_area_m2": round(float(area[m & flip].sum()), 5),
                                "flipped_vs_other_tris": int((m & flip).sum())}
    print("COVER", name, json.dumps(res))
    return res, miss, flip
out["raw_missing_in_cur"], miss0, flip0 = cover(V0, A0["Tg"], bvh1, None, A0["tl"], A0["area"], A0["cr"], "raw->cur")
out["cur_missing_in_raw"], miss1, flip1 = cover(V1, A1["Tg"], bvh0, None, A1["tl"], A1["area"], A1["cr"], "cur->raw")
# cluster centres of removed raw area and added current area (per region, 4 cm grid)
def clusters(V, Tg, m, area, tl, tag):
    C = V[Tg[m]].mean(1); a = area[m]; l = tl[m]
    g = np.round(C / 0.06).astype(int)
    keys, inv = np.unique(np.hstack([g, l[:, None]]), axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    A = np.bincount(inv, a)
    top = np.argsort(-A)[:25]
    rows = []
    for t in top:
        mm = inv == t
        rows.append([REG[keys[t][3]], round(float(A[t]) * 1e4, 1), [round(float(x), 3) for x in C[mm].mean(0)], int(mm.sum())])
    print("CLUSTERS", tag, json.dumps(rows))
    return rows
out["raw_removed_clusters_cm2"] = clusters(V0, A0["Tg"], miss0, A0["area"], A0["tl"], "removed")
out["cur_added_clusters_cm2"] = clusters(V1, A1["Tg"], miss1, A1["area"], A1["tl"], "added")
# new boundaries: current boundary edges (weld by position) not within 4 mm of a raw boundary edge
def bnd_mid(V, be): return (V[be[:, 0]] + V[be[:, 1]]) / 2
m0 = bnd_mid(V0, A0["bnd_edges"]); kd0 = KDTree(len(m0))
for i, p in enumerate(m0): kd0.insert(Vector(p), i)
kd0.balance()
def newb(V, be, lab, tag):
    mids = bnd_mid(V, be); L = np.linalg.norm(V[be[:, 0]] - V[be[:, 1]], axis=1)
    new = np.array([kd0.find(Vector(p))[2] > 0.004 for p in mids])
    bl = lab[be[:, 0]]
    res = {}
    for ri, rn in enumerate(REG):
        m = bl == ri
        if m.any(): res[rn] = {"boundary_edges": int(m.sum()), "new_vs_raw": int((m & new).sum()), "new_len_m": round(float(L[m & new].sum()), 3)}
    print("NEWBND", tag, json.dumps(res))
    g = np.round(mids[new] / 0.06).astype(int)
    keys, inv, cnt = np.unique(np.hstack([g, bl[new][:, None]]), axis=0, return_inverse=True, return_counts=True)
    top = np.argsort(-cnt)[:30]
    rows = [[REG[keys[t][3]], int(cnt[t]), [round(float(x), 3) for x in mids[new][inv.reshape(-1) == t].mean(0)]] for t in top]
    print("NEWBNDCL", tag, json.dumps(rows))
    return res, rows, mids[new]
out["cur_pos_new_boundaries"], out["cur_pos_new_boundary_clusters"], nbp = newb(V1, A1["bnd_edges"], lab1, "cur_pos")
out["cur_posw_new_boundaries"], out["cur_posw_new_boundary_clusters"], nbw = newb(V1, A1w["bnd_edges"], lab1, "cur_posw")
# boundaries per region in raw located (clusters)
def bclusters(V, be, lab, tag):
    mids = bnd_mid(V, be); bl = lab[be[:, 0]]
    g = np.round(mids / 0.06).astype(int)
    keys, inv, cnt = np.unique(np.hstack([g, bl[:, None]]), axis=0, return_inverse=True, return_counts=True)
    top = np.argsort(-cnt)[:30]
    rows = [[REG[keys[t][3]], int(cnt[t]), [round(float(x), 3) for x in mids[inv.reshape(-1) == t].mean(0)]] for t in top]
    print("BNDCL", tag, json.dumps(rows))
    return rows
out["raw_boundary_clusters"] = bclusters(V0, A0["bnd_edges"], lab0, "raw")
np.savez(W + "/an.npz", lab0=lab0, lab1=lab1, REG=np.array(REG), miss0=miss0, miss1=miss1, flip0=flip0, flip1=flip1,
         Tg0=A0["Tg"], Tg1=A1["Tg"], tl0=A0["tl"], tl1=A1["tl"], be0=A0["bnd_edges"], be1=A1["bnd_edges"], be1w=A1w["bnd_edges"])
json.dump(out, open(W + "/topology.json", "w"), indent=1)
print("DONE")

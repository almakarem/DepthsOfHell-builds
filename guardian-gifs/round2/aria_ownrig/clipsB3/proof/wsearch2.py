# wsearch2.py -- '<grid json>' <out.npz>: static run-wing poses on the run-lean body (stand drop 0.09, lean 16),
# as ariarun/wsearch.py (wing-wing and wing-trunk penetration >1.5 cm, roots 20 cm left out, rest overlaps
# subtracted) plus the closest approach of the two wings (gap) and each pose's wing pieces dumped for
# strut_gate's projection test (strut_eval.py). Grid: sw dp ro fn hs hb [tilt]
import sys, os, json, math, itertools
sys.path.insert(0, "C:/Users/TheAMSA/Documents/Projects/DoH_rigs_ar/tools/character_fit")
from gmoves import *
import numpy as np
from mathutils.bvhtree import BVHTree
A = sys.argv[sys.argv.index("--") + 1:]
G = json.load(open(A[0][1:])) if A[0].startswith("@") else json.loads(A[0]); OUT = A[1]
P, B = load("aria")
rig = P.rig
me = max((o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig), key=lambda o: len(o.data.vertices))
D = np.load(os.path.join(os.path.dirname(OUT), "b2_run.npz"))
allidx = D["allidx"]
gi = {g.index: g.name for g in me.vertex_groups}
dom = [gi[max(v.groups, key=lambda g: g.weight).group] if len(v.groups) else "" for v in me.data.vertices]
def reg(b):
    if b.startswith(("wing.", "wing_hand.")): return "w" + b[-1]
    if b.split(".")[0] in ("hips", "spine", "chest", "lumbar", "scapula", "root"): return "trunk"
    return ""
R_ = np.array([reg(b) for b in dom])
polys = [tuple(p.vertices) for p in me.data.polygons]
TF = {t: [p for p in polys if all(R_[i] == t for i in p)] for t in ("wl", "wr", "trunk")}
WI = {s: np.where(R_ == "w" + s)[0] for s in "lr"}
def coords():
    ev = me.evaluated_get(bpy.context.evaluated_depsgraph_get())
    X = np.empty(len(ev.data.vertices) * 3); ev.data.vertices.foreach_get("co", X)
    M = np.array(me.matrix_world)
    return X.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
P.rest(); bpy.context.view_layer.update()
X0 = coords()
TEST = {}
for s in "lr":
    h = np.array((rig.matrix_world @ rig.data.bones["wing." + s].head_local)[:])
    idx = WI[s]; TEST[s] = idx[np.linalg.norm(X0[idx] - h, axis=1) > 0.2][::2]
def pen(X, s, t, tree=None):
    tree = tree or BVHTree.FromPolygons([tuple(v) for v in X.tolist()], TF[t], all_triangles=False)
    n = 0; worst = 0; gap = 9.0
    for i in TEST[s]:
        p = Vector(X[i]); hit = tree.find_nearest(p, 0.3)
        if hit[0] is None: continue
        gap = min(gap, hit[3])
        d = (p - hit[0]).dot(hit[1])
        if d < -0.015: n += 1; worst = max(worst, -d)
    return n, worst, gap
res, XS, HZ = [], [], []
for prm in (G["list"] if isinstance(G, dict) else itertools.product(*G)):
    sw, dp, ro, fn, hs, hb = prm[:6]; tilt = prm[6] if len(prm) > 6 else 0.0
    P.rest(); stand(P, B, drop=0.09, lean=16)
    f = Frame(P, B)
    for s_ in "lr":
        sx = 1.0 if s_ == "l" else -1.0
        P.turn("wing." + s_, f.R @ V(0, 0, 1), sw * sx)
        P.turn("wing." + s_, f.R @ V(1, 0, 0), dp)
        if ro: P.twist("wing." + s_, ro * sx)
        if tilt: P.turn("wing." + s_, f.R @ V(0, 1, 0), tilt * sx)
        m_ = P.pb["wing_hand." + s_].matrix.to_3x3().normalized()
        if fn: P.turn("wing_hand." + s_, m_.col[2], fn * sx)
        if hs: P.turn("wing_hand." + s_, f.R @ V(0, 0, 1), hs * sx)
        if hb:
            m_ = P.pb["wing_hand." + s_].matrix.to_3x3().normalized(); P.turn("wing_hand." + s_, m_.col[0], hb)
    bpy.context.view_layer.update()
    X = coords()
    a = pen(X, "l", "wr"); b = pen(X, "l", "trunk"); c = pen(X, "r", "trunk")
    hips = rig.matrix_world @ P.pb["hips"].head; sh = rig.matrix_world @ P.pb["upperarm.l"].head
    w = X[WI["l"]]; root = np.array((rig.matrix_world @ P.pb["wing.l"].head)[:])
    far = w[np.argmax(np.linalg.norm(w - root, axis=1))]
    r = dict(sw=sw, dp=dp, ro=ro, fn=fn, hs=hs, hb=hb, tilt=tilt, ww=a[0], gap=round(a[2], 3), wt=b[0] + c[0], top=round(w[:, 2].max() - sh.z, 2),
             tz=round(far[2] - hips.z, 2), tb=round(far[1] - hips.y, 2), zmin=round(w[:, 2].min() - hips.z, 2), wx=round(np.abs(X[np.r_[WI["l"], WI["r"]]][:, 0] - hips.x).max(), 2))
    res.append(r); XS.append(X[allidx].astype(np.float32)); HZ.append([hips[:], hips[:]])
    print("WS", json.dumps(r), flush=True)
np.savez_compressed(OUT, X=np.array(XS), HZ=np.array(HZ), frames=np.arange(len(XS)), allidx=allidx,
                    res=json.dumps(res), **{k: D[k] for k in D.files if k[:2] in ("l_", "r_")})
print("WSDONE", len(res))

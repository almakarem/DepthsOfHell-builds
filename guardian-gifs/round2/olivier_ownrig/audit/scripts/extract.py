# Load RAW Tripo + CURRENT shipped glb, align raw onto current, dump numpy arrays.
import bpy, sys, numpy as np, json, math
from mathutils import Vector, Matrix, kdtree
a = sys.argv[sys.argv.index("--")+1:]
RAW, CUR, OUT = a[0], a[1], a[2]
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(p):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=p)
    return [o for o in bpy.data.objects if o not in before]
def mesh_arrays(o):
    me = o.data
    me.calc_loop_triangles()
    n = len(me.vertices)
    V = np.empty(n*3); me.vertices.foreach_get("co", V); V = V.reshape(-1,3)
    M = np.array(o.matrix_world); V = V @ M[:3,:3].T + M[:3,3]
    T = np.empty(len(me.loop_triangles)*3, dtype=np.int64); me.loop_triangles.foreach_get("vertices", T); T = T.reshape(-1,3)
    TM = np.empty(len(me.loop_triangles), dtype=np.int64); me.loop_triangles.foreach_get("material_index", TM)
    # uv per tri-corner
    uvl = me.uv_layers.active
    LT = np.empty(len(me.loop_triangles)*3, dtype=np.int64); me.loop_triangles.foreach_get("loops", LT)
    UV = np.empty(len(me.loops)*2); uvl.data.foreach_get("uv", UV); UV = UV.reshape(-1,2)[LT].reshape(-1,3,2)
    return V, T, TM, UV
ro = max([o for o in imp(RAW) if o.type=='MESH'], key=lambda o: len(o.data.vertices))
V0, T0, TM0, UV0 = mesh_arrays(ro)
objs = imp(CUR)
co = [o for o in objs if o.type=='MESH' and o.name.startswith('olivier')][0]
arm = [o for o in objs if o.type=='ARMATURE'][0]
V1, T1, TM1, UV1 = mesh_arrays(co)
# weights
names = [g.name for g in co.vertex_groups]
Wt = np.zeros((len(V1), len(names)), dtype=np.float32)
for v in co.data.vertices:
    for g in v.groups: Wt[v.index, g.group] = g.weight
bones = {b.name: (list(b.head_local), list(b.tail_local), b.use_deform) for b in arm.data.bones}
print("BONES", list(bones.keys()))
# --- align raw onto current
def score(P, tree, n=4000):
    idx = np.linspace(0, len(P)-1, n).astype(int)
    return float(np.mean([tree.find(Vector(P[i]))[2] for i in idx]))
t1 = kdtree.KDTree(len(V1))
for i, p in enumerate(V1): t1.insert(Vector(p), i)
t1.balance()
h0 = V0[:,2].max()-V0[:,2].min(); h1 = V1[:,2].max()-V1[:,2].min()
best = None
for k in range(4):
    for s in (h1/h0, 2.262*1.039/ h0 if False else h1/h0):
        R = np.array(Matrix.Rotation(k*math.pi/2, 3, 'Z'))
        P = (V0 @ R.T) * s
        c0 = (P.min(0)+P.max(0))/2; c1 = (V1.min(0)+V1.max(0))/2
        P = P + np.array([c1[0]-c0[0], c1[1]-c0[1], V1[:,2].min()-P[:,2].min()])
        sc = score(P, t1)
        print("ALIGN k", k, "s", round(s,4), "score", round(sc,4))
        if best is None or sc < best[0]: best = (sc, k, s, P)
sc, k, s, P = best
import os
NOICP = os.environ.get("NOALIGN")
if NOICP: P = V0.copy(); k = 0; s = 1.0
# ICP similarity (Umeyama) with outlier rejection, raw -> current
for it in range(0 if NOICP else 12):
    idx = np.linspace(0, len(P)-1, 12000).astype(int)
    src=[]; dst=[]
    for i in idx:
        q, j, d = t1.find(Vector(P[i]))
        if d < 0.03: src.append(P[i]); dst.append(V1[j])
    src=np.array(src); dst=np.array(dst)
    ms, md = src.mean(0), dst.mean(0); A = (dst-md).T @ (src-ms) / len(src)
    U, S, Vt = np.linalg.svd(A); D = np.eye(3); D[2,2] = np.sign(np.linalg.det(U@Vt))
    Rr = U@D@Vt; var = ((src-ms)**2).sum()/len(src); c = np.trace(np.diag(S)@D)/var
    P = (P-ms) @ (c*Rr).T + md
    print("ICP", it, len(src), "scale", round(c,5), "score", round(score(P,t1),5))
np.savez(OUT, V0=P, T0=T0, TM0=TM0, UV0=UV0, V1=V1, T1=T1, TM1=TM1, UV1=UV1, W1=Wt, gnames=np.array(names),
         bones=json.dumps(bones), align=json.dumps({"k":k, "s":s}))
print("SAVED", OUT, len(V0), len(T0), len(V1), len(T1))

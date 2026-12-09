# strut_dump.py -- <rig.glb> <clips.glb> <out.npz> [clip=aria_run] : Aria's wing pieces posed, every 60 fps frame.
# Each wing is two loose pieces once seam-split vertices are welded: the frame (leading strut, thumb hook,
# the fingers and their claws; ~1830 verts) and the membrane (~250 verts). Dumps their world coordinates per
# frame, their triangles, each vertex's wing_hand share, and the hips / wrist positions.
import bpy, sys, numpy as np
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, OUT = A[:3]; CLIP = A[3] if len(A) > 3 else "aria_run"
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
me = max((o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig), key=lambda o: len(o.data.vertices))
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
n = len(me.data.vertices)
co = np.array([(me.matrix_world @ v.co)[:] for v in me.data.vertices])
gi = {g.index: g.name for g in me.vertex_groups}
Wt = {k: np.zeros(n) for k in ("wing.l", "wing_hand.l", "wing.r", "wing_hand.r")}
for v in me.data.vertices:
    for g in v.groups:
        nm = gi[g.group]
        if nm in Wt: Wt[nm][v.index] = g.weight
par = np.arange(n)
def find(a):
    while par[a] != a:
        par[a] = par[par[a]]; a = par[a]
    return a
for e in me.data.edges:
    a, b = find(e.vertices[0]), find(e.vertices[1])
    if a != b: par[a] = b
key = {}
for i in range(n):
    k = tuple(np.round(co[i], 5))
    if k in key:
        a, b = find(i), find(key[k])
        if a != b: par[a] = b
    else: key[k] = i
lab = np.array([find(i) for i in range(n)])
me.data.calc_loop_triangles()
T = np.array([tuple(t.vertices) for t in me.data.loop_triangles])
out = {}
for s in "lr":
    ww = Wt["wing." + s] + Wt["wing_hand." + s]
    ids, cnt = np.unique(lab[ww > 0.5], return_counts=True)
    order = sorted(ids, key=lambda i: -(lab == i).sum())
    fr_, mb_ = order[0], order[1]
    for nm, L in (("frame", fr_), ("memb", mb_)):
        idx = np.nonzero(lab == L)[0]
        loc = -np.ones(n, int); loc[idx] = np.arange(len(idx))
        tri = T[np.all(np.isin(T, idx), axis=1)]
        out["%s_%s_idx" % (s, nm)] = idx
        out["%s_%s_tri" % (s, nm)] = loc[tri]
        out["%s_%s_h" % (s, nm)] = Wt["wing_hand." + s][idx]
        print("PIECE", s, nm, len(idx), len(tri))
act = next(a for a in bpy.data.actions if a.name.split("|")[-1] == CLIP)
rig.animation_data_create(); rig.animation_data.action = act
if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
f0, f1 = (int(round(x)) for x in act.frame_range)
X, HZ, WR = [], [], []
allidx = np.concatenate([out[k] for k in sorted(out) if k.endswith("_idx")])
M = np.array(me.matrix_world)
pb = rig.pose.bones
for f in range(f0, f1 + 1):
    bpy.context.scene.frame_set(f)
    ev = me.evaluated_get(bpy.context.evaluated_depsgraph_get())
    C = np.empty(len(ev.data.vertices) * 3); ev.data.vertices.foreach_get("co", C)
    C = C.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    X.append(C[allidx])
    HZ.append([(rig.matrix_world @ pb["hips"].head)[:], (rig.matrix_world @ pb["chest"].head)[:]])
    WR.append([(rig.matrix_world @ pb["wing_hand." + s].head)[:] for s in "lr"])
    # her whole silhouette (every 3rd vertex) for the outside-her-body variant
    if f == f0: body = np.setdiff1d(np.arange(n), allidx)[::3]
    out.setdefault("_body", []).append(C[body])
out["body"] = np.array(out.pop("_body"))
np.savez_compressed(OUT, X=np.array(X), allidx=allidx, HZ=np.array(HZ), WR=np.array(WR), frames=np.arange(f0, f1 + 1), **out)
print("DUMP", CLIP, f0, f1, OUT)

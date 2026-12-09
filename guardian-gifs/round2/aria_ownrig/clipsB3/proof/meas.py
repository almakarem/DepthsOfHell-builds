# meas.py -- <rig.glb> <clips.glb> <clip> [step]: Aria's run arms and wings per frame.
# elbow bend (0 = straight), forearm angle below horizontal, hand fwd of shoulder (m, + forward = -Y),
# wing mesh: top z over the shoulders, tip (farthest vertex from the wing root) z over the hips and
# behind the hips (m, + behind), the gap between the two wing meshes behind her back.
import sys, math
import numpy as np
import bpy
from mathutils import Vector
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, CLIP = A[:3]; STEP = int(A[3]) if len(A) > 3 else 1
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
me = max((o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig), key=lambda o: len(o.data.vertices))
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
gi = {g.index: g.name for g in me.vertex_groups}
dom = [gi[max(v.groups, key=lambda g: g.weight).group] if len(v.groups) else "" for v in me.data.vertices]
W = {s: np.array([i for i, b in enumerate(dom) if b in ("wing." + s, "wing_hand." + s)]) for s in "lr"}
M = rig.matrix_world
pb = rig.pose.bones
act = next(a for a in bpy.data.actions if a.name.split("|")[-1] == CLIP)
rig.animation_data_create(); rig.animation_data.action = act
if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]


def coords():
    ev = me.evaluated_get(bpy.context.evaluated_depsgraph_get())
    X = np.empty(len(ev.data.vertices) * 3); ev.data.vertices.foreach_get("co", X)
    Mm = np.array(me.matrix_world)
    return X.reshape(-1, 3) @ Mm[:3, :3].T + Mm[:3, 3]


def H(b): return M @ pb[b].head
def T(b): return M @ pb[b].tail


f0, f1 = (int(round(x)) for x in act.frame_range)
rows = []
for f in range(f0, f1 + 1, STEP):
    bpy.context.scene.frame_set(f)
    X = coords()
    hips = H("hips")
    r = {"f": f}
    for s in "lr":
        ua = (H("lowerarm." + s) - H("upperarm." + s)); la = (H("hand." + s) - H("lowerarm." + s))
        r["el" + s] = math.degrees(ua.angle(la))
        r["fa" + s] = math.degrees(math.asin(max(-1, min(1, -la.normalized().z))))  # + = pointing down
        r["hf" + s] = -(H("hand." + s).y - H("upperarm." + s).y)
        r["hz" + s] = H("hand." + s).z - hips.z
        w = X[W[s]]
        root = np.array(H("wing." + s)[:])
        far = w[np.argmax(np.linalg.norm(w - root, axis=1))]
        r["wt" + s] = w[:, 2].max() - H("upperarm." + s).z
        r["tz" + s] = far[2] - hips.z
        r["tb" + s] = far[1] - hips.y
        r["tx" + s] = far[0] - hips.x
    # the closest the two wings come (a sample)
    a = X[W["l"]][::7]; b = X[W["r"]][::7]
    d = np.sqrt(((a[:, None, :] - b[None, :, :]) ** 2).sum(-1)).min()
    r["gap"] = d
    r["foot"] = -(H("foot.l").y - H("foot.r").y)  # + = left foot ahead
    rows.append(r)
    print("M f%3d elb %5.0f %5.0f | fore-down %4.0f %4.0f | hand fwd %5.2f %5.2f z %5.2f %5.2f | wing top-over-shoulder %5.2f %5.2f | tip z-over-hips %5.2f %5.2f behind %5.2f %5.2f x %5.2f %5.2f | gap %.3f | L-foot ahead %5.2f" % (
        f, r["ell"], r["elr"], r["fal"], r["far"], r["hfl"], r["hfr"], r["hzl"], r["hzr"], r["wtl"], r["wtr"], r["tzl"], r["tzr"], r["tbl"], r["tbr"], r["txl"], r["txr"], r["gap"], r["foot"]))
for k in ("ell", "elr", "wtl", "wtr", "tzl", "tzr", "tbl", "tbr", "gap"):
    v = [r[k] for r in rows]
    print("SUM %-4s min %.2f max %.2f mean %.2f" % (k, min(v), max(v), sum(v) / len(v)))
hf = np.array([r["hfr"] - r["hfl"] for r in rows]); ft = np.array([r["foot"] for r in rows])
print("SUM pump corr (right hand ahead vs left foot ahead) %.2f" % np.corrcoef(hf, ft)[0, 1])

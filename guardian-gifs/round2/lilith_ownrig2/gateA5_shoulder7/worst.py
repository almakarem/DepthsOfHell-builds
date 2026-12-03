# worst.py -- <glb> <out.json>: the gate's fwd 90 pose (as the shoulder page: grips, helpers, correctives),
# the 10 worst stretched edges over the whole mesh, their rest/posed ends, weights and tile pixels (front, game)
import sys, os, math, json
import numpy as np
import bpy
from mathutils import Vector, Matrix
CF = "C:/Users/TheAMSA/Documents/Projects/DoH_rigs/tools/character_fit"
sys.path.insert(0, CF); sys.path.append(os.environ["DOH_PIL"])
import clips, helpers_drive as HD, gmoves as GM
A = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=A[0])
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
me = next(o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig)
HD.check = lambda *a, **k: None
P = clips.Poser(rig); pb = rig.pose.bones
mm = json.load(open(os.path.join(CF, "..", "..", "data", "mob_models.json"), encoding="utf-8"))
held = mm.get("lilith", {}).get("tripo", {}).get("held", [])
if held: GM.attach_held(rig, held)
CORR = json.loads(me.data.get("correctives", "{}")) if me.data.get("correctives") else {}
def settle():
    GM.book_hold(P, "l", 1.0); GM.fingers(P, "r", 1.0)
    HD._WROTE.clear(); HD.drive(pb, P._update)
    if CORR and me.data.shape_keys:
        m_ = HD.measure(pb); kb = me.data.shape_keys.key_blocks
        for nm, c in CORR.items():
            if nm in kb: kb[nm].value = max(0.0, min(1.0, (m_.get(c["joint"], 0.0) - c["from"]) / (c["to"] - c["from"])))
    bpy.context.view_layer.update()
def co():
    dg = bpy.context.evaluated_depsgraph_get(); ev = me.evaluated_get(dg); m = ev.to_mesh()
    c = np.empty(len(m.vertices) * 3); m.vertices.foreach_get("co", c); ev.to_mesh_clear()
    return c.reshape(-1, 3) @ np.array(me.matrix_world.to_3x3()).T + np.array(me.matrix_world.translation)
ED = np.empty(len(me.data.edges) * 2, np.int64); me.data.edges.foreach_get("vertices", ED); ED = ED.reshape(-1, 2)
P.rest(); settle(); c0 = co()
a = math.radians(90); d_ = Vector((0.1, -math.sin(a), -math.cos(a)))
P.rest()
for b in ("upperarm.l", "lowerarm.l", "hand.l"): P.aim(b, d_)
settle(); c1 = co()
l0 = np.linalg.norm(c0[ED[:, 0]] - c0[ED[:, 1]], axis=1); l1 = np.linalg.norm(c1[ED[:, 0]] - c1[ED[:, 1]], axis=1)
r = np.where(l0 > 1e-4, l1 / np.maximum(l0, 1e-9), 1.0)
print("max %.1f, %d edges > 2.2" % (r.max(), int((r > 2.2).sum())))
cen = rig.matrix_world @ pb["upperarm.l"].head
G = Matrix.Rotation(math.radians(45), 3, "Z") @ Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0))
def px(p, d):
    d = d.normalized(); R = d.to_track_quat("-Z", "Y").to_matrix(); q = Vector(p) - (cen - d * 8)
    return [((q @ R.col[0]) / 0.55 + 0.5) * 700, (0.5 - (q @ R.col[1]) / 0.55) * 700]
gi = {g.index: g.name for g in me.vertex_groups}
mt = me.data.materials[0]
img = next(n_.image for n_ in mt.node_tree.nodes if n_.type == "TEX_IMAGE" and n_.image)
w_, h_ = img.size; pxl = np.empty(w_ * h_ * 4, np.float32); img.pixels.foreach_get(pxl); pxl = pxl.reshape(h_, w_, 4)
uv = np.empty(len(me.data.loops) * 2, np.float32); me.data.uv_layers.active.data.foreach_get("uv", uv); uv = uv.reshape(-1, 2)
vi = np.empty(len(me.data.loops), np.int32); me.data.loops.foreach_get("vertex_index", vi)
tex = pxl[np.clip((uv[:, 1] % 1) * h_, 0, h_ - 1).astype(int), np.clip((uv[:, 0] % 1) * w_, 0, w_ - 1).astype(int), :3].mean(1)
bright = np.zeros(len(me.data.vertices)); cnt = np.zeros(len(me.data.vertices)); np.add.at(bright, vi, tex); np.add.at(cnt, vi, 1); bright /= np.maximum(cnt, 1)
def wts(i):
    return sorted(((round(g.weight, 2), gi[g.group]) for g in me.data.vertices[i].groups), reverse=True)[:4]
out = []
for e in np.argsort(-r)[:10]:
    i, j = ED[e]
    out.append({"ratio": round(float(r[e]), 1), "rest_len_mm": round(float(l0[e]) * 1000, 2), "rest": [c0[i].round(3).tolist(), c0[j].round(3).tolist()],
                "w": [wts(i), wts(j)], "front": [px(c1[i], Vector((0, 1, 0))), px(c1[j], Vector((0, 1, 0)))], "game": [px(c1[i], G), px(c1[j], G)],
                "bright": [round(float(bright[i]), 2), round(float(bright[j]), 2)]})
    print("E", out[-1]["ratio"], out[-1]["rest_len_mm"], out[-1]["rest"], out[-1]["bright"], out[-1]["w"])
json.dump(out, open(A[1], "w"), indent=1)

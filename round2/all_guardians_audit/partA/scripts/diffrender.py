# Raw Tripo arm (aligned) with the faces missing from the shipped mesh in yellow; shipped arm beside it.
# blender -b --factory-startup -P diffrender.py -- <outdir>   (reads diff.npz + audit.json)
import bpy, sys, json, math, os
import numpy as np
from mathutils import Vector, Matrix
OUT = sys.argv[sys.argv.index("--") + 1]
d = np.load(OUT + "/diff.npz"); J = json.load(open(OUT + "/audit.json"))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
mat = bpy.data.materials.new("m"); mat.use_nodes = True; nt = mat.node_tree; nt.nodes.clear()
o_ = nt.nodes.new("ShaderNodeOutputMaterial"); at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "col"
bs = nt.nodes.new("ShaderNodeBsdfDiffuse"); nt.links.new(at.outputs["Color"], bs.inputs["Color"]); nt.links.new(bs.outputs[0], o_.inputs["Surface"])
mat.use_backface_culling = False
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.05, 0.06, 0.12, 1)
for rot in ((50, 0, 30), (60, 0, 200), (120, 0, 100)):
    ld = bpy.data.lights.new("sun", "SUN"); ld.energy = 2.2; lo = bpy.data.objects.new("sun", ld); sc.collection.objects.link(lo); lo.rotation_euler = [math.radians(x) for x in rot]
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); cam.data.type = "ORTHO"; sc.collection.objects.link(cam); sc.camera = cam
sc.view_settings.view_transform = "Standard"; sc.render.resolution_x = 360; sc.render.resolution_y = 600
def mk(name, V, T, col):
    used = np.unique(T); rm = -np.ones(len(V), int); rm[used] = np.arange(len(used))
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in V[used]], [], [tuple(t) for t in rm[T]]); me.update()
    a = me.color_attributes.new("col", "FLOAT_COLOR", "CORNER"); cc = np.repeat(col, 3, axis=0)
    a.data.foreach_set("color", np.hstack([cc, np.ones((len(cc), 1))]).astype(np.float32).ravel())
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.data.materials.append(mat); return ob
def segd(C, A, B):
    AB = B - A; t = np.clip(((C - A) @ AB) / (AB @ AB), 0, 1); return np.linalg.norm(C - (A + np.outer(t, AB)), axis=1)
H = J["height_glb"]; objs = []
P = json.load(open(OUT + "/arm_pts.json"))
for S in "LR":
    sh, el, wr = (np.array(P[S][k]) for k in ("sh", "el", "wr")); ext = wr + (wr - el) * 0.8
    for name, V, T, miss, mc in (("raw", d["V0"], d["T0"], d["miss0"], (1.0, 0.85, 0.0)), ("cur", d["V1"], d["T1"], None, None)):
        C = V[T].mean(1); keep = np.minimum(np.minimum(segd(C, sh, el), segd(C, el, wr)), segd(C, wr, ext)) < 0.09 * H
        col = np.tile([0.55, 0.55, 0.52], (len(T), 1))
        if miss is not None: col[miss] = mc
        objs.append((S, name, mk(f"{S}_{name}", V, T[keep], col[keep]), sh, el, wr, ext))
for S, name, ob, sh, el, wr, ext in objs:
    for o2 in sc.objects:
        if o2.type == "MESH": o2.hide_render = (o2 != ob)
    ax = Vector((wr - sh).tolist()).normalized(); fr = Vector((0, -1, 0)); fr = (fr - ax * fr.dot(ax)).normalized()
    sgn = 1 if S == "L" else -1; out_ = ax.cross(fr).normalized()
    if out_.x * sgn < 0: out_ = -out_
    ctr = Vector(((sh + ext) / 2).tolist()); L_ = float(np.linalg.norm(ext - sh))
    for vn, dv in (("front", fr), ("back", -fr), ("inner", -out_), ("outer", out_)):
        up = -ax; up = (up - dv * up.dot(dv)).normalized(); z = dv; x = up.cross(z).normalized(); y = z.cross(x)
        cam.location = ctr + dv * 3; cam.rotation_euler = Matrix((x, y, z)).transposed().to_euler(); cam.data.ortho_scale = L_ * 1.25
        sc.render.filepath = f"{OUT}/diff/{S}_{name}_{vn}.png"; bpy.ops.render.render(write_still=True)
print("DONE")

import bpy, sys, numpy as np, json, math, os
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
W = sys.argv[sys.argv.index("--")+1]
d = np.load(W + "/mesh.npz", allow_pickle=True); a = np.load(W + "/an.npz", allow_pickle=True)
bones = json.loads(str(d["bones"])); REG = [str(x) for x in a["REG"]]
OUT = W + "/rd"; os.makedirs(OUT, exist_ok=True)
res = {}
# ---- mirror test (L vs R): area of one arm with no mirrored counterpart on the other arm within 3 mm
for name, V, Tg, tl in (("raw", d["V0"], a["Tg0"], a["tl0"]), ("cur", d["V1"], a["Tg1"], a["tl1"])):
    P = V[Tg]; area = np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) / 2; C = P.mean(1)
    bvh = BVHTree.FromPolygons([tuple(p) for p in V], [tuple(t) for t in Tg], all_triangles=True)
    for S, O in (("R", "L"), ("L", "R")):
        for part in ("shoulder", "upperarm", "forearm", "hand"):
            m = tl == REG.index(S + "_" + part)
            miss = 0.0
            for c, ar in zip(C[m], area[m]):
                q = Vector((-c[0], c[1], c[2]))
                loc, nrm, idx, dist = bvh.find_nearest(q, 0.003)
                if loc is None: miss += ar
            res[f"{name}_{S}_{part}"] = {"area_cm2": round(float(area[m].sum()) * 1e4, 1), "no_mirror_counterpart_cm2": round(miss * 1e4, 1)}
            print("MIRROR", name, S, part, res[f"{name}_{S}_{part}"])
json.dump(res, open(W + "/mirror.json", "w"), indent=1)
# ---- diff renders
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def make_mesh(name, V, T, keep, col):
    T = T[keep]; col = col[keep]
    used = np.unique(T); remap = -np.ones(len(V), int); remap[used] = np.arange(len(used))
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in V[used]], [], [tuple(t) for t in remap[T]]); me.update()
    at = me.color_attributes.new("col", "FLOAT_COLOR", "CORNER")
    cc = np.repeat(col, 3, axis=0); at.data.foreach_set("color", np.hstack([cc, np.ones((len(cc), 1))]).astype(np.float32).ravel())
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob
mat = bpy.data.materials.new("m"); mat.use_nodes = True; nt = mat.node_tree; nt.nodes.clear()
o = nt.nodes.new("ShaderNodeOutputMaterial"); geo = nt.nodes.new("ShaderNodeNewGeometry"); at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "col"
bs = nt.nodes.new("ShaderNodeBsdfDiffuse"); em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1, 0.05, 0.05, 1); em.inputs["Strength"].default_value = 0.8
mix = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(at.outputs["Color"], bs.inputs["Color"]); nt.links.new(geo.outputs["Backfacing"], mix.inputs[0]); nt.links.new(bs.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], o.inputs["Surface"])
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.05, 0.06, 0.12, 1)
for rot in ((50, 0, 30), (60, 0, 200), (120, 0, 100)):
    ld = bpy.data.lights.new("sun", "SUN"); ld.energy = 2.2; lo = bpy.data.objects.new("sun", ld); sc.collection.objects.link(lo); lo.rotation_euler = [math.radians(x) for x in rot]
cam_d = bpy.data.cameras.new("cam"); cam_d.type = "ORTHO"; cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
sc.render.engine = "BLENDER_EEVEE"; sc.view_settings.view_transform = "Standard"
sc.render.resolution_x = 360; sc.render.resolution_y = 600
def dist_poly(C, pts):
    best = np.full(len(C), 1e9)
    for A, B in zip(pts[:-1], pts[1:]):
        AB = B - A; t = np.clip(((C - A) @ AB) / (AB @ AB), 0, 1); best = np.minimum(best, np.linalg.norm(C - (A + np.outer(t, AB)), axis=1))
    return best
grey = np.array([0.55, 0.55, 0.52])
objs = []
for S in "RL":
    s = "." + S.lower(); ch = [np.array(bones[b + s][0]) for b in ("upperarm", "lowerarm", "wrist", "hand")] + [np.array(bones["hand" + s][1])]
    for name, V, Tg, miss in (("raw", d["V0"], a["Tg0"], a["miss0"]), ("cur", d["V1"], a["Tg1"], a["miss1"])):
        C = V[Tg].mean(1); keep = dist_poly(C, ch) < 0.17
        col = np.tile(grey, (len(Tg), 1)); col[miss] = (1.0, 0.85, 0.0) if name == "raw" else (0.0, 0.85, 1.0)
        ob = make_mesh(f"{S}_{name}", V, Tg, keep, col); ob.data.materials.append(mat); objs.append((S, name, ob, ch))
for S, name, ob, ch in objs:
    for o2 in sc.objects:
        if o2.type == "MESH": o2.hide_render = (o2 != ob)
    sgn = -1 if S == "R" else 1
    ax = Vector((ch[2] - ch[0]).tolist()).normalized(); fr = Vector((0, -1, 0)); fr = (fr - ax * fr.dot(ax)).normalized()
    out_ = ax.cross(fr).normalized()
    if out_.x * sgn < 0: out_ = -out_
    ctr = Vector(((ch[0] + ch[-1]) / 2).tolist()) - ax * 0.05; L_ = float(np.linalg.norm(ch[-1] - ch[0]))
    for vn, dv in (("front", fr), ("back", -fr), ("inner", -out_), ("inner_back", (-out_ - fr).normalized())):
        up = -ax; up = (up - dv * up.dot(dv)).normalized(); z = dv; x = up.cross(z).normalized(); y = z.cross(x)
        cam.location = ctr + dv * 3; cam.rotation_euler = Matrix((x, y, z)).transposed().to_euler(); cam_d.ortho_scale = L_ * 1.4
        sc.render.filepath = f"{OUT}/{S}_{name}_{vn}.png"; bpy.ops.render.render(write_still=True)
print("DONE")

import bpy, sys, numpy as np, json, math, os
from mathutils import Vector, Matrix
W = sys.argv[sys.argv.index("--")+1]; ONLY = sys.argv[sys.argv.index("--")+2] if len(sys.argv) > sys.argv.index("--")+2 else ""
d = np.load(W + "/mesh.npz", allow_pickle=True)
bones = json.loads(str(d["bones"]))
OUT = W + "/r"; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def make_mesh(name, V, T, keep=None):
    if keep is not None:
        T = T[keep]
    used = np.unique(T); remap = -np.ones(len(V), int); remap[used] = np.arange(len(used))
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in V[used]], [], [tuple(t) for t in remap[T]])
    me.update(); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    return ob
# material: front grey lit, back red emission
mat = bpy.data.materials.new("audit"); mat.use_nodes = True
nt = mat.node_tree; nt.nodes.clear()
o = nt.nodes.new("ShaderNodeOutputMaterial"); geo = nt.nodes.new("ShaderNodeNewGeometry")
bs = nt.nodes.new("ShaderNodeBsdfDiffuse"); bs.inputs["Color"].default_value = (0.55, 0.55, 0.52, 1)
em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1.0, 0.05, 0.05, 1); em.inputs["Strength"].default_value = 0.8
mix = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(geo.outputs["Backfacing"], mix.inputs[0]); nt.links.new(bs.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
nt.links.new(mix.outputs[0], o.inputs["Surface"])
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.05, 0.06, 0.12, 1); world.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
for rot in ((50, 0, 30), (60, 0, 200), (120, 0, 100)):
    ld = bpy.data.lights.new("sun", "SUN"); ld.energy = 2.2; lo = bpy.data.objects.new("sun", ld); sc.collection.objects.link(lo)
    lo.rotation_euler = [math.radians(a) for a in rot]
cam_d = bpy.data.cameras.new("cam"); cam_d.type = "ORTHO"; cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
sc.render.resolution_x = sc.render.resolution_y = 380
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "Standard"
def arm_chain(S):
    s = "." + S.lower()
    return [np.array(bones[b + s][0]) for b in ("upperarm", "lowerarm", "wrist", "hand")] + [np.array(bones["hand" + s][1])]
def dist_poly(C, pts):
    best = np.full(len(C), 1e9)
    for A, B in zip(pts[:-1], pts[1:]):
        AB = B - A; t = np.clip(((C - A) @ AB) / (AB @ AB), 0, 1); P = A + np.outer(t, AB)
        best = np.minimum(best, np.linalg.norm(C - P, axis=1))
    return best
VIEWS = {"front": Vector((0, -1, 0)), "back": Vector((0, 1, 0)), "outer": None, "inner": None, "top": Vector((0, 0, 1)), "bottom": Vector((0, 0, -1))}
def look(ob_center, dirv, size, up=None):
    cam.location = ob_center + dirv * 3.0
    if up is None: up = Vector((0, 0, 1)) if abs(dirv.z) < 0.9 else Vector((0, 1, 0)) * (1 if dirv.z > 0 else -1)
    up = (up - dirv * up.dot(dirv)).normalized()
    rot = (-dirv).to_track_quat("-Z", "Y")
    # build explicit: camera -Z looks at -dirv; Y up
    z = dirv.normalized(); x = up.cross(z).normalized(); y = z.cross(x)
    M = Matrix((x, y, z)).transposed()
    cam.rotation_euler = M.to_euler(); cam_d.ortho_scale = size
    cam_d.clip_start = 0.01; cam_d.clip_end = 10
def set_mode(mode):
    if mode == "xray":
        sc.render.engine = "BLENDER_WORKBENCH"
        sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "SINGLE"; sh.single_color = (0.85, 0.85, 0.8)
        sh.show_xray = True; sh.xray_alpha = 0.25; sh.show_backface_culling = False; sh.show_cavity = False
        sh.background_type = "WORLD" if hasattr(sh, "background_type") else None
    else:
        sc.render.engine = "BLENDER_EEVEE"
        mat.use_backface_culling = (mode == "cullON")
        if hasattr(mat, "use_backface_culling_shadow"): mat.use_backface_culling_shadow = False
d0 = (d["V0"], d["T0"]); d1 = (d["V1"], d["T1"])
jobs = []
for S in "RL":
    if ONLY and ONLY not in ("arms", S): continue
    ch = arm_chain(S)
    for name, (V, T) in (("raw", d0), ("cur", d1)):
        C = V[T].mean(1); keep = dist_poly(C, ch) < 0.20
        ob = make_mesh(f"{S}_{name}", V, T, keep); ob.data.materials.append(mat)
        ob.hide_render = True
        jobs.append((S, name, ob, ch))
for S, name, ob, ch in jobs:
    for o2 in sc.objects:
        if o2.type == "MESH": o2.hide_render = (o2 != ob)
    V = np.array([v.co for v in ob.data.vertices]); c = Vector(((V.min(0) + V.max(0)) / 2).tolist()); ext = float((V.max(0) - V.min(0)).max())
    sgn = -1 if S == "R" else 1
    ax = Vector((ch[2] - ch[0]).tolist()).normalized()   # shoulder -> wrist
    fr = Vector((0, -1, 0)); fr = (fr - ax * fr.dot(ax)).normalized()
    out_ = ax.cross(fr).normalized()
    if out_.x * sgn < 0: out_ = -out_
    vw = {"front": fr, "back": -fr, "outer": out_, "inner": -out_, "top": -ax, "bottom": ax}
    ups = {k: -ax for k in ("front", "back", "outer", "inner")}; ups["top"] = fr; ups["bottom"] = fr
    sc.render.resolution_x = 320; sc.render.resolution_y = 560
    L_ = float(np.linalg.norm(ch[-1] - ch[0]))
    for mode in ("cullOFF", "cullON", "xray"):
        set_mode(mode)
        for vn, dv in vw.items():
            look(Vector(((ch[0] + ch[-1]) / 2).tolist()), dv, (L_ * 1.3 if vn not in ("top", "bottom") else 0.62), ups[vn])
            sc.render.filepath = f"{OUT}/{S}_{name}_{mode}_{vn}.png"
            bpy.ops.render.render(write_still=True)
    print("RENDERED", S, name)
# whole body overview
if not ONLY or ONLY == "body":
    for name, (V, T) in (("raw", d0), ("cur", d1)):
        ob = make_mesh(f"body_{name}", V, T); ob.data.materials.append(mat)
        for o2 in sc.objects:
            if o2.type == "MESH": o2.hide_render = (o2 != ob)
        Vb = np.array([v.co for v in ob.data.vertices]); c = Vector(((Vb.min(0) + Vb.max(0)) / 2).tolist())
        sc.render.resolution_x = 300; sc.render.resolution_y = 520
        for mode in ("cullOFF", "cullON"):
            set_mode(mode)
            for vn, dv in (("front", Vector((0, -1, 0))), ("back", Vector((0, 1, 0))), ("left", Vector((1, 0, 0))), ("right", Vector((-1, 0, 0)))):
                look(c, dv, 2.45); sc.render.filepath = f"{OUT}/body_{name}_{mode}_{vn}.png"; bpy.ops.render.render(write_still=True)
        sc.render.resolution_x = sc.render.resolution_y = 380
        print("RENDERED body", name)
print("DONE")

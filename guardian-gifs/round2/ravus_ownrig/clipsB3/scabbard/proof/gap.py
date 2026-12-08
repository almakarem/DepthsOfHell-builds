# cu.py -- <rig.glb> <clips.glb> <outdir> <spec> : sabre-arm close-ups, game camera + his right side (+front)
# spec "idle:0,90;walk:0" (frame -1 = last). Tiles saved as <clip>_f<N>_<view>.png. MARK=1 marks the tip red, hand green.
import sys, os, json, math
sys.path.append(os.environ["DOH_PIL"])
import bpy
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, OUT, SPEC = A[:4]
R = "C:/Users/TheAMSA/Documents/Projects/DoH_rigs_rv"
sys.path.insert(0, R + "/tools/character_fit")
import helpers_drive as HD, gmoves as GM
from PIL import Image, ImageDraw
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
me = max((o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig), key=lambda o: len(o.data.vertices))
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
b4 = set(bpy.data.objects)
GM.attach_held(rig, json.load(open(R + "/data/mob_models.json", encoding="utf-8"))["ravus"]["tripo"]["held"])
props = [o for o in set(bpy.data.objects) - b4 if o.type == "MESH"]
if os.environ.get("NOPROP"):
    for o in props: o.hide_render = True
CORR = json.loads(me.data.get("correctives", "{}")) if me.data.get("correctives") else {}
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "TEXTURE"
sc.view_settings.exposure = 0.4; sc.display.shading.show_backface_culling = True
RES = int(os.environ.get("RES", 420)); sc.render.resolution_x = sc.render.resolution_y = RES
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_end = 40
GAME = Matrix.Rotation(math.radians(45), 3, "Z") @ Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0))
DIRS = {"game": GAME, "side": Vector((1, 0, 0)), "front": Vector((0, 1, 0)),
        "gfront": Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0)), "top": Vector((0, 0.01, -1)),
        "game_r": Matrix.Rotation(math.radians(-45), 3, "Z") @ Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0))}
VIEWS = os.environ.get("VIEWS", "game,side").split(",")
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0))
fl = bpy.context.active_object; fm = bpy.data.materials.new("floor"); fm.diffuse_color = (0.18, 0.17, 0.16, 1); fl.data.materials.append(fm)
mk = []
if os.environ.get("MARK"):
    for c in ((1, 0, 0, 1), (0, 1, 0, 1)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.03); o = bpy.context.active_object
        m = bpy.data.materials.new("m"); m.diffuse_color = c; o.data.materials.append(m); mk.append(o)
def correctives():
    if not CORR or not me.data.shape_keys: return
    m_ = HD.measure(rig.pose.bones); kb = me.data.shape_keys.key_blocks
    for name, c in CORR.items():
        if name in kb:
            a_ = m_.get(c["joint"], 0.0); kb[name].value = max(0.0, min(1.0, (a_ - c["from"]) / (c["to"] - c["from"])))
acts = {a.name[6:]: a for a in bpy.data.actions if a.name.startswith("ravus_")}
pb = rig.pose.bones; Wm = rig.matrix_world; tipi = None
# ---- gap: SPEC "strip=panel,strip=panel" (loose part ids); SHOTS env "clip:frame;..." : per strip vertex, its rest
# nearest panel vertex; then in each shot the posed distance (max / mean) and the weights of the worst pair
import bmesh, collections
from mathutils import kdtree
V = me.data.vertices; gn = {g.index: g.name for g in me.vertex_groups}
bm = bmesh.new(); bm.from_mesh(me.data); bm.verts.ensure_lookup_table()
pid = {}; parts = []
for v in bm.verts:
    if v.index in pid: continue
    st = [v]; comp = []; pid[v.index] = len(parts)
    while st:
        x = st.pop(); comp.append(x.index)
        for e in x.link_edges:
            y = e.other_vert(x)
            if y.index not in pid: pid[y.index] = len(parts); st.append(y)
    parts.append(comp)
def wd(i): return {gn.get(g.group, "?"): round(g.weight, 2) for g in V[i].groups if g.weight > 0.02}
pairs = {}
for sp in SPEC.split(","):
    s, p = (int(x) for x in sp.split("="))
    kd = kdtree.KDTree(len(parts[p]))
    for i in parts[p]: kd.insert(me.matrix_world @ V[i].co, i)
    kd.balance(); pairs[s] = []
    for i in parts[s]:
        co, j, d = kd.find(me.matrix_world @ V[i].co); pairs[s].append((i, j, d))
    print("REST strip %d -> panel %d: rest gap mean %.3f max %.3f" % (s, p, sum(x[2] for x in pairs[s]) / len(pairs[s]), max(x[2] for x in pairs[s])))
for sh in os.environ.get("SHOTS", "walk:0").split(";"):
    c_, f_ = sh.split(":"); act = acts[c_]; GM.HELD_CLIP[0] = act.name
    rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    sc.frame_set(int(f_)); sc.frame_set(int(f_)); correctives(); bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get(); ev = me.evaluated_get(dg); em = ev.to_mesh(); P = [ev.matrix_world @ v.co for v in em.vertices]
    for s, pr in pairs.items():
        g = [((P[i] - P[j]).length - d, i, j) for i, j, d in pr]; g.sort(reverse=True)
        print("POSE %s f%s strip %d: gap growth max %.3f mean %.3f | worst strip %s panel %s" % (c_, f_, s, g[0][0], sum(x[0] for x in g) / len(g), wd(g[0][1]), wd(g[0][2])))
    ev.to_mesh_clear()

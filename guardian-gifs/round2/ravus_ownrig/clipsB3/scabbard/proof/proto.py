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
# ---- hl: SPEC = "clip:frame:view:x0,y0,x1,y1|view:..." picks body verts along screen segments, grows them to
# their loose parts, prints the parts, paints them red and renders SHOTS (env, "clip:frame;...") in VIEWS + rest
from bpy_extras.object_utils import world_to_camera_view
import collections, bmesh
nm, fr, segs = SPEC.split(":", 2)
def pose(nm, fr):
    act = acts[nm]; GM.HELD_CLIP[0] = act.name
    rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    f0, f1 = (int(round(x)) for x in act.frame_range); f = f1 if int(fr) < 0 else int(fr)
    sc.frame_set(f); sc.frame_set(f); correctives(); bpy.context.view_layer.update(); return f
def aim(v):
    hip = Wm @ pb["hips"].head; head = Wm @ pb["head"].head
    c_ = Vector(((hip.x + head.x) / 2, (hip.y + head.y) / 2, (hip.z + head.z) / 2 - 0.15)); d = DIRS[v].normalized()
    cam.data.ortho_scale = float(os.environ.get("ORTHO", 2.6)); cam.location = c_ - d * 8
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); bpy.context.view_layer.update(); return d
pose(nm, fr)
dg = bpy.context.evaluated_depsgraph_get(); ev = me.evaluated_get(dg); em = ev.to_mesh()
P = [ev.matrix_world @ v.co for v in em.vertices]
picked = set()
for seg in segs.split("|"):
    v, xy = seg.split(":"); x0, y0, x1, y1 = (float(t) for t in xy.split(",")); d = aim(v)
    A = Vector((x0, y0)); B = Vector((x1, y1)); AB = B - A
    for i, p in enumerate(P):
        s = world_to_camera_view(sc, cam, p); q = Vector((s.x * RES, (1 - s.y) * RES))
        t = max(0.0, min(1.0, (q - A).dot(AB) / AB.length_squared))
        if (A + AB * t - q).length > float(os.environ.get("TOL", 3)): continue
        h_ = sc.ray_cast(dg, p - d * 8, d)
        if h_[0] and (h_[1] - p).length > 0.02: continue
        picked.add(i)
bm = bmesh.new(); bm.from_mesh(me.data); bm.verts.ensure_lookup_table()
seen = {}; parts = []
for v in bm.verts:
    if v.index in seen: continue
    st = [v]; comp = []; seen[v.index] = len(parts)
    while st:
        x = st.pop(); comp.append(x.index)
        for e in x.link_edges:
            y = e.other_vert(x)
            if y.index not in seen: seen[y.index] = len(parts); st.append(y)
    parts.append(comp)
cnt = collections.Counter(seen[i] for i in picked)
V = me.data.vertices; gn = {g.index: g.name for g in me.vertex_groups}; hlv = set(); info = []
for k, c in cnt.most_common():
    comp = parts[k]; Rr = [me.matrix_world @ V[i].co for i in comp]
    lo = [round(min(r[j] for r in Rr), 2) for j in range(3)]; hi = [round(max(r[j] for r in Rr), 2) for j in range(3)]
    if os.environ.get("KEEP") and str(k) not in os.environ["KEEP"].split(","): continue
    if c < int(os.environ.get("MINPICK", 5)) or hi[2] - lo[2] < float(os.environ.get("MINH", 0.4)): continue
    w = collections.Counter()
    for i in comp:
        for g in V[i].groups: w[gn.get(g.group, "?")] += g.weight
    print("PART id %d n %d picked %d rest lo %s hi %s groups %s" % (k, len(comp), c, lo, hi, [(a, round(b / len(comp), 2)) for a, b in w.most_common(5)]))
    hlv |= set(comp); info.append(k)
# mirror parts (the other coat edge): same size, x mirrored
for k, comp in enumerate(parts):
    if os.environ.get("KEEP") or k in info or len(comp) < 30: continue
    Rr = [me.matrix_world @ V[i].co for i in comp]
    lo = [min(r[j] for r in Rr) for j in range(3)]; hi = [max(r[j] for r in Rr) for j in range(3)]
    for k2 in list(info):
        R2 = [me.matrix_world @ V[i].co for i in parts[k2]]
        lo2 = [min(r[j] for r in R2) for j in range(3)]; hi2 = [max(r[j] for r in R2) for j in range(3)]
        if abs(lo[0] + hi2[0]) < 0.06 and abs(hi[0] + lo2[0]) < 0.06 and abs(lo[2] - lo2[2]) < 0.06 and abs(hi[2] - hi2[2]) < 0.06:
            w = collections.Counter()
            for i in comp:
                for g in V[i].groups: w[gn.get(g.group, "?")] += g.weight
            print("MIRROR id %d (of %d) n %d rest lo %s hi %s groups %s" % (k, k2, len(comp), [round(x, 2) for x in lo], [round(x, 2) for x in hi], [(a, round(b / len(comp), 2)) for a, b in w.most_common(5)]))
            hlv |= set(comp); info.append(k); break
from mathutils import kdtree
kd = kdtree.KDTree(len(V)); nb = [i for i in range(len(V)) if i not in hlv]
for i in nb: kd.insert(me.matrix_world @ V[i].co, i)
kd.balance()
def wd(i): return {gn.get(g.group, "?"): round(g.weight, 2) for g in V[i].groups if g.weight > 0.01}
for k in info:
    diffs = []
    for i in parts[k]:
        co, j, dist = kd.find(me.matrix_world @ V[i].co); a_, b_ = wd(i), wd(j)
        diffs.append((sum(abs(a_.get(x, 0) - b_.get(x, 0)) for x in set(a_) | set(b_)), dist, i, j))
    diffs.sort(reverse=True); d0 = diffs[0]
    print("WDIFF part %d mean %.2f max %.2f (gap to the coat %.3f m) strip %s coat %s" % (k, sum(x[0] for x in diffs) / len(diffs), d0[0], d0[1], wd(d0[2]), wd(d0[3])))
json.dump({"parts": info, "verts": sorted(hlv)}, open(os.path.join(OUT, "strips.json"), "w"))
red = bpy.data.materials.new("HL"); red.diffuse_color = (1, 0.05, 0.05, 1); red.use_nodes = True
red.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (1, 0.05, 0.05, 1)
me.data.materials.append(red); ri = len(me.data.materials) - 1
for p_ in me.data.polygons:
    if all(i in hlv for i in p_.vertices): p_.material_index = ri
MODE = os.environ.get("MODE", "")
TGT = [int(x) for x in os.environ.get("TGT", "1191,153").split(",")]
if MODE:
    for p_ in me.data.polygons: p_.material_index = 0 if p_.material_index == ri else p_.material_index
    vs = [i for k in TGT for i in parts[k]]
    if MODE == "hide":
        import bmesh as _bm
        b_ = _bm.new(); b_.from_mesh(me.data); b_.verts.ensure_lookup_table()
        _bm.ops.delete(b_, geom=[b_.verts[i] for i in vs], context="VERTS"); b_.to_mesh(me.data); b_.free()
    elif MODE == "noshin":
        for side in "lr":
            lo_ = me.vertex_groups.get("lowerleg." + side); up_ = me.vertex_groups.get("upperleg." + side)
            for i in vs:
                try: w_ = lo_.weight(i)
                except RuntimeError: continue
                try: u_ = up_.weight(i)
                except RuntimeError: u_ = 0.0
                up_.add([i], u_ + w_, "REPLACE"); lo_.remove([i])
    elif MODE == "hipride":
        F = float(os.environ.get("HF", 0.6)); hg = me.vertex_groups["hips"]
        for i in vs:
            moved = 0.0
            for nm_ in ("upperleg.l", "upperleg.r", "lowerleg.l", "lowerleg.r", "knee_h.l", "knee_h.r", "thigh_tw.l", "thigh_tw.r"):
                g_ = me.vertex_groups.get(nm_)
                if not g_: continue
                try: w_ = g_.weight(i)
                except RuntimeError: continue
                g_.add([i], w_ * (1 - F), "REPLACE"); moved += w_ * F
            try: h_ = hg.weight(i)
            except RuntimeError: h_ = 0.0
            hg.add([i], h_ + moved, "REPLACE")
    print("MODE", MODE, "verts", len(vs))
for sh in os.environ.get("SHOTS", "%s:%s" % (nm, fr)).split(";"):
    c_, f_ = sh.split(":"); f = pose(c_, f_)
    for v in VIEWS:
        aim(v); sc.render.filepath = os.path.join(OUT, (os.environ.get("MODE", "hl") + "_%s_f%d_%s.png") % (c_, f, v)); bpy.ops.render.render(write_still=True); print("TILE", v)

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
# ---- id pass: every loose part its own flat colour; sample the segment pixels -> part ids
ca = me.data.color_attributes.new("pid", "FLOAT_COLOR", "POINT")
for k, comp in enumerate(parts):
    c = ((k * 37) % 251 + 2, (k // 251) * 40 + 10, 200)
    for vi in comp: ca.data[vi].color = (c[0] / 255.0, c[1] / 255.0, c[2] / 255.0, 1)
for o in props: o.hide_render = True
sc.display.shading.light = "FLAT"; sc.display.shading.color_type = "VERTEX"; sc.view_settings.view_transform = "Raw"; sc.view_settings.exposure = 0
sc.render.filter_size = 0; sc.display.render_aa = "OFF"; sc.display.shading.show_backface_culling = False
import numpy as np
for seg in segs.split("|"):
    v, xy = seg.split(":"); x0, y0, x1, y1 = (float(t) for t in xy.split(",")); aim(v)
    fp = os.path.join(OUT, "id_%s.png" % v); sc.render.filepath = fp; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(fp); W_, H_ = im.size; px = np.array(im.pixels[:]).reshape(H_, W_, 4)
    hits = collections.Counter()
    for t in np.linspace(0, 1, 60):
        x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t
        for dx in (-2, -1, 0, 1, 2):
            c = px[H_ - 1 - int(round(y)), int(round(x + dx))]
            r, g = int(round(c[0] * 255)), int(round(c[1] * 255))
            if abs(c[2] * 255 - 200) > 3: continue
            for k in range((g - 10) // 40 * 251, (g - 10) // 40 * 251 + 251):
                if (k * 37) % 251 + 2 == r: hits[k] += 1; break
    print("IDS", v, hits.most_common(12))
    for k, c in hits.most_common(8):
        comp = parts[k]; Rr = [me.matrix_world @ V_.co for V_ in (me.data.vertices[q] for q in comp)]
        print("  part %d n %d hits %d z %.2f..%.2f x %.2f..%.2f y %.2f..%.2f" % (k, len(comp), c, min(r[2] for r in Rr), max(r[2] for r in Rr), min(r[0] for r in Rr), max(r[0] for r in Rr), min(r[1] for r in Rr), max(r[1] for r in Rr)))
raise SystemExit

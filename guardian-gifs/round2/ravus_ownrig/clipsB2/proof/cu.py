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
        "gfront": Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0)), "top": Vector((0, 0.01, -1))}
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
for part in SPEC.split(";"):
    nm, frs = part.split(":")
    act = acts[nm]; GM.HELD_CLIP[0] = act.name
    rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    f0, f1 = (int(round(x)) for x in act.frame_range)
    for fs in frs.split(","):
        f = f1 if int(fs) < 0 else int(fs)
        sc.frame_set(f); sc.frame_set(f); correctives(); bpy.context.view_layer.update()
        H = Wm @ pb["handslot.r"].head
        if tipi is None:
            best = None
            for o in props:
                for v in o.data.vertices:
                    d = ((o.matrix_world @ v.co) - H).length
                    if best is None or d > best[0]: best = (d, o, v.index)
            tipi = best[1:]
        T = tipi[0].matrix_world @ tipi[0].data.vertices[tipi[1]].co
        if mk: mk[0].location = T; mk[1].location = H
        bpy.context.view_layer.update()
        hip = Wm @ pb["hips"].head; head = Wm @ pb["head"].head
        c_ = Vector(((hip.x + head.x) / 2, (hip.y + head.y) / 2, (hip.z + head.z) / 2 - 0.15))
        if os.environ.get("CENTER") == "hand": c_ = (Wm @ pb["hand.r"].head).copy()
        if os.environ.get("CENTER") in pb: c_ = (Wm @ pb[os.environ["CENTER"]].head).copy()
        for v in VIEWS:
            d = DIRS[v].normalized()
            cam.data.ortho_scale = float(os.environ.get("ORTHO", 2.6)); cam.location = c_ - d * 8
            cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
            p = os.path.join(OUT, "%s_f%d_%s.png" % (nm, f, v)); sc.render.filepath = p
            bpy.ops.render.render(write_still=True)
            print("TILE", p)

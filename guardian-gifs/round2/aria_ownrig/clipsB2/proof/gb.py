# gb.py -- <rig.glb> <clips.glb> <outdir> <spec>   gate B pages at AMSA's bar:
# each clip's frames at the game camera's zoom 12 and zoom 8 (720 px for 12 m /
# 8 m, drawn at the game's pixel size and enlarged without smoothing) and in
# medium close-ups of the whole upper body (waist to crown) and lower body
# (waist to soles) from the front, the game camera, his right side and the back.
# spec "clip:every:8;death:all"; rows of ROWS frames a page.
import sys, os, json, math
sys.path.append(os.environ["DOH_PIL"])
import bpy
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, OUT, SPEC = A[:4]
R = "C:/Users/TheAMSA/Documents/Projects/DoH_rigs_ar"; GID = os.environ.get("GID", "aria")
sys.path.insert(0, R + "/tools/character_fit")
import helpers_drive as HD, gmoves as GM
from PIL import Image, ImageDraw
TILE = int(os.environ.get("TILE", 300)); ROWS = int(os.environ.get("ROWS", 12)); BAR_RES = 280
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
me = max((o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig), key=lambda o: len(o.data.vertices))
b4 = set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - b4:
    bpy.data.objects.remove(o, do_unlink=True)
mm = json.load(open(R + "/data/mob_models.json", encoding="utf-8"))
b4 = set(bpy.data.objects)
GM.attach_held(rig, mm[GID]["tripo"]["held"])
PROPS_ = [o for o in set(bpy.data.objects) - b4 if o.type == "MESH"]
CORR = json.loads(me.data.get("correctives", "{}")) if me.data.get("correctives") else {}
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "STUDIO"
sc.display.shading.color_type = "TEXTURE"
sc.view_settings.exposure = 0.4
sc.display.shading.show_backface_culling = False
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_end = 40
GAME = Matrix.Rotation(math.radians(45), 3, "Z") @ Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0))
DIRS = {"front": Vector((0, 1, 0)), "back": Vector((0, -1, 0)), "side": Vector((1, 0, 0)), "game": GAME}
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0))
fl = bpy.context.active_object; fm = bpy.data.materials.new("floor"); fm.diffuse_color = (0.18, 0.17, 0.16, 1); fl.data.materials.append(fm)
VIEWS = os.environ["VIEWS"].split(",") if os.environ.get("VIEWS") else ["z12", "z8", "up_front", "up_game", "up_side", "up_back", "lo_front", "lo_game", "lo_side", "lo_back"]
LAB = {"z12": "game zoom 12 (x2.5)", "z8": "game zoom 8 (x2.5)"}
import numpy as np
def mesh_co():
    dg = bpy.context.evaluated_depsgraph_get(); ev = me.evaluated_get(dg)
    X = np.empty(len(ev.data.vertices) * 3); ev.data.vertices.foreach_get("co", X)
    X = X.reshape(-1, 3); M = np.array(me.matrix_world)
    return X @ M[:3, :3].T + M[:3, 3]
def correctives():
    if not CORR or not me.data.shape_keys: return
    m_ = HD.measure(rig.pose.bones); kb = me.data.shape_keys.key_blocks
    for name, c in CORR.items():
        if name in kb:
            a_ = m_.get(c["joint"], 0.0)
            kb[name].value = max(0.0, min(1.0, (a_ - c["from"]) / (c["to"] - c["from"])))
def frame_of(v):
    W_ = rig.matrix_world; pb = rig.pose.bones
    hip = W_ @ pb["hips"].head; crown = W_ @ pb["head"].tail
    feet = min((W_ @ pb["foot." + s].head).z for s in "lr")
    if v[0] in "ac" and v[1:].lstrip("-").isdigit():
        # the angle sheet: the game camera's 38 degree pitch, turned v[1:] degrees round her
        # (0 = she faces the camera); "a" at zoom 8's own pixels (x2.5), "c" a close tile
        yw = int(v[1:]); DIRS[v] = Matrix.Rotation(math.radians(yw), 3, "Z") @ Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0))
        LAB[v] = ("zoom 8, yaw %d" if v[0] == "a" else "game pitch, yaw %d") % yw
        c1 = mesh_co(); lo, hi = c1.min(0), c1.max(0)
        if v[0] == "a":
            return v, Vector(((lo + hi) / 2).tolist()), BAR_RES / 90.0, BAR_RES
        return v, Vector(((lo + hi) / 2).tolist()), max(hi[2] - lo[2], 1.6) * 1.15, TILE
    if v in ("z12", "z8"):
        c1 = mesh_co()
        if os.environ.get("GB_PROPS", "1") == "1":
            c1 = np.concatenate([c1] + [np.array([(o_.matrix_world @ v_.co)[:] for v_ in list(o_.data.vertices)[::7]]) for o_ in PROPS_])
        lo, hi = c1.min(0), c1.max(0)
        return "game", Vector(((lo + hi) / 2).tolist()), BAR_RES / (60.0 if v == "z12" else 90.0), BAR_RES
    part, dv = v.split("_")
    if part == "up":
        top, bot = max(crown.z, hip.z) + 0.12, min(hip.z, crown.z) - 0.12
        c_ = Vector(((hip.x + crown.x) / 2, (hip.y + crown.y) / 2, (top + bot) / 2))
        o_ = max(top - bot, 1.2, (crown - hip).length + 0.3) * 1.05
    else:
        top, bot = hip.z + 0.15, feet - 0.12
        c_ = Vector((hip.x, hip.y, (top + bot) / 2))
        o_ = max(top - bot, 1.2) * 1.05
    return dv, c_, o_, TILE
acts = {a.name: a for a in bpy.data.actions if a.name.startswith(GID + "_")}
pages = []
for part in SPEC.split(";"):
    nm, fr = part.split(":", 1)
    act = acts[GID + "_" + nm]
    f0, f1 = (int(round(x)) for x in act.frame_range)
    if fr == "all": frames = list(range(f0, f1 + 1))
    elif fr.startswith("f:"): frames = [x if x >= 0 else f1 for x in (int(v) for v in fr[2:].split(",")) if x <= f1]
    else:
        n = int(fr.split(":")[1]); frames = list(range(f0, f1 + 1, n))
        if frames[-1] != f1: frames.append(f1)
    for k in range(0, len(frames), ROWS):
        pages.append((nm, act, frames[k:k + ROWS], k // ROWS + 1, (len(frames) + ROWS - 1) // ROWS))
for nm, act, frames, pi, pn in pages:
    GM.HELD_CLIP[0] = GID + "_" + nm
    rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    page = Image.new("RGB", (len(VIEWS) * TILE, len(frames) * TILE + 30), (20, 20, 22))
    dr = ImageDraw.Draw(page)
    dr.text((8, 8), GID.title() + " gate B  %s  page %d/%d  (60 fps frames; double-sided as in game; z12/z8 = the game camera at its zoom, its pixels x2.5)" % (nm, pi, pn), fill="white")
    for j, f in enumerate(frames):
        sc.frame_set(f); correctives(); bpy.context.view_layer.update()
        for i, v in enumerate(VIEWS):
            dv, c_, o_, res = frame_of(v)
            d = DIRS[dv].normalized()
            cam.data.ortho_scale = o_; cam.location = c_ - d * 8
            cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
            sc.render.resolution_x = sc.render.resolution_y = res
            p = os.path.join(OUT, "_t.png"); sc.render.filepath = p
            bpy.ops.render.render(write_still=True)
            im = Image.open(p).convert("RGB")
            if res != TILE: im = im.resize((TILE, TILE), Image.NEAREST)
            page.paste(im, (i * TILE, 30 + j * TILE))
            dr.text((i * TILE + 5, 30 + j * TILE + 4), "f%d %s" % (f, LAB.get(v, v)), fill="yellow")
    fn = os.path.join(OUT, "gB_%s_p%02d.jpg" % (nm, pi))
    page.save(fn, quality=88)
    print("PAGE", fn)

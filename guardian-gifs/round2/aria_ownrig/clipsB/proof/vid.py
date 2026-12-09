# vid.py -- <rig.glb> <clips.glb> <outdir>: review frames (30 fps) of every clip, the game camera and the front side by side
import sys, os, json, math
sys.path.append(os.environ["DOH_PIL"])
import bpy
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, OUT = A[:3]
R = "C:/Users/TheAMSA/Documents/Projects/DoH_rigs_ar"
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
GM.attach_held(rig, json.load(open(R + "/data/mob_models.json", encoding="utf-8"))["aria"]["tripo"]["held"])
CORR = json.loads(me.data.get("correctives", "{}")) if me.data.get("correctives") else {}
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "TEXTURE"
sc.display.shading.show_shadows = True
sc.view_settings.exposure = 0.4; sc.display.shading.show_backface_culling = False
sc.render.resolution_x = sc.render.resolution_y = 540
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_end = 40; cam.data.ortho_scale = 3.9
GAME = Matrix.Rotation(math.radians(45), 3, "Z") @ Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0))
bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 0, 0))
fl = bpy.context.active_object; fm = bpy.data.materials.new("floor"); fm.diffuse_color = (0.2, 0.19, 0.18, 1); fl.data.materials.append(fm)
def corr():
    if not CORR or not me.data.shape_keys: return
    m_ = HD.measure(rig.pose.bones); kb = me.data.shape_keys.key_blocks
    for name, c in CORR.items():
        if name in kb:
            a_ = m_.get(c["joint"], 0.0); kb[name].value = max(0.0, min(1.0, (a_ - c["from"]) / (c["to"] - c["from"])))
order = ["idle", "walk", "run", "kiss", "charm", "mirror", "tail", "gust", "claws", "masquerade", "heartbreak", "hit", "roar", "death"]
acts = {a.name: a for a in bpy.data.actions}
k = 0
lab = open(os.path.join(OUT, "labels.txt"), "w")
for nm in order:
    act = acts["aria_" + nm]; GM.HELD_CLIP[0] = "aria_" + nm
    rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    f0, f1 = (int(round(x)) for x in act.frame_range)
    reps = 2 if nm in ("idle", "walk", "run") else 1
    for rp in range(reps):
        for f in range(f0, f1 + 1, 2):
            sc.frame_set(f); corr(); bpy.context.view_layer.update()
            c = rig.matrix_world @ rig.pose.bones["hips"].head
            c = Vector((c.x, c.y, max(1.35, c.z * 1.25)))
            ims = []
            for d in (GAME, Vector((1, 0, 0))):
                d = d.normalized(); cam.location = c - d * 10
                cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
                p = os.path.join(OUT, "_t.png"); sc.render.filepath = p
                bpy.ops.render.render(write_still=True); ims.append(Image.open(p).convert("RGB"))
            im = Image.new("RGB", (1080, 580), (18, 18, 20)); im.paste(ims[0], (0, 40)); im.paste(ims[1], (540, 40))
            ImageDraw.Draw(im).text((10, 12), os.environ.get("CAP", "Aria clipsB") + "   aria_%s   frame %d/%d   left: game camera, right: side" % (nm, f, f1), fill="white")
            im.save(os.path.join(OUT, "v_%05d.jpg" % k), quality=90); lab.write("%d\t%s %d\n" % (k, nm, f)); k += 1
print("VIDFRAMES", k)

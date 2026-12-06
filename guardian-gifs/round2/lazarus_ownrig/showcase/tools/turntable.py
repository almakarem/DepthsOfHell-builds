# turntable.py (Lilith's, made generic: GID env, default lazarus) -- rig.glb clips.glb outdir : EEVEE (video_l lighting, back faces culled), every clip at game
# speed under a slowly orbiting medium close-up camera; frames outdir/t_<n>.png, labels outdir/labels.txt
import sys, os, json, math
sys.dont_write_bytecode = True   # read-only use of the source worktree
import bpy
from mathutils import Vector, Matrix
CF = os.environ.get("CF", r"C:/Users/TheAMSA/Documents/Projects/DoH_rigs_b/tools/character_fit")
GID = os.environ.get("GID", "lazarus")
sys.path.insert(0, CF)
import gmoves as GM, helpers_drive as HD
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, OUT = A[:3]
os.makedirs(OUT, exist_ok=True)
FPS = int(os.environ.get("VFPS", 30))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
me = max((o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig), key=lambda o: len(o.data.vertices))
before = set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - before:
    bpy.data.objects.remove(o, do_unlink=True)
mm = json.load(open(os.path.join(CF, "..", "..", "data", "mob_models.json"), encoding="utf-8"))
GM.attach_held(rig, mm[GID]["tripo"]["held"])
CORR = json.loads(me.data.get("correctives", "{}")) if me.data.get("correctives") else {}
def correctives():
    if not CORR or not me.data.shape_keys: return
    m_ = HD.measure(rig.pose.bones); kb = me.data.shape_keys.key_blocks
    for name, c in CORR.items():
        if name in kb:
            kb[name].value = max(0.0, min(1.0, (m_.get(c["joint"], 0.0) - c["from"]) / (c["to"] - c["from"])))
for m_ in bpy.data.materials:
    m_.use_backface_culling = True
    try: m_.use_backface_culling_shadow = True
    except Exception: pass
sc.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE_NEXT"
try: sc.eevee.taa_render_samples = int(os.environ.get("SAMPLES", 16))
except Exception: pass
sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = 0.0
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True
bg = sc.world.node_tree.nodes.get("Background"); bg.inputs[0].default_value = (0.22, 0.22, 0.24, 1); bg.inputs[1].default_value = 0.9
def sun(name, rot, energy, angle=6):
    l = bpy.data.lights.new(name, "SUN"); l.energy = energy; l.angle = math.radians(angle)
    o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); o.rotation_euler = [math.radians(a) for a in rot]
sun("key", (50, 0, -35), 4.2); sun("fill", (70, 0, 140), 1.2, 20); sun("rim", (60, 0, 200), 0.8, 10)
bpy.ops.mesh.primitive_plane_add(size=160, location=(0, 0, 0))
fl = bpy.context.active_object; mfl = bpy.data.materials.new("floor"); mfl.use_nodes = True
mfl.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.24, 0.225, 0.21, 1)
mfl.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.85
fl.data.materials.append(mfl)
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 50; cam.data.clip_end = 60
acts = {a.name.split("|")[-1].replace(GID + "_", "", 1): a for a in bpy.data.actions}
def act(nm):
    return acts.get(nm) or next(a for k, a in acts.items() if k.endswith(nm))
ORDER = ["idle", "walk", "run", "charge", "guard", "block", "chop", "whirl", "toss", "graves", "roots", "burrow", "emerge", "roar", "brace", "hit", "death", "rise"]
if os.environ.get("ONLY"):
    ORDER = os.environ["ONLY"].split(",")
DEG_S = float(os.environ.get("ORBIT", 14))       # orbit speed, degrees a second
DIST = float(os.environ.get("DIST", 3.3))
labels = open(os.path.join(OUT, "labels.txt"), "w")
n = 0; t_total = 0.0
tgt_s = None
lift_s = None
def shoot(lab, clip):
    global n, t_total, tgt_s
    hp = rig.matrix_world @ rig.pose.bones["hips"].head
    tgt = Vector((hp.x, hp.y, max(0.3, min(1.75, 0.35 + (hp.z - 0.2) * float(os.environ.get("TGT_K", 1.42))))))
    dist = DIST + max(0.0, 1.05 - hp.z) * 1.6
    lift = max(0.0, 1.05 - hp.z) * 1.4
    t4 = Vector((tgt.x, tgt.y, tgt.z + lift * 0.0, dist))
    global lift_s
    lift_s = lift if lift_s is None else lift_s + (lift - lift_s) * 0.25
    tgt_s = t4 if tgt_s is None else tgt_s.lerp(t4, 0.25)         # (a steady follow, no jitter)
    t3, dd = tgt_s.xyz, tgt_s.w
    ang = math.radians(-25 + DEG_S * t_total)                         # start front-left three-quarter
    eye = Vector((t3.x - math.sin(ang) * dd, t3.y - math.cos(ang) * dd, t3.z + float(os.environ.get("EYE_UP", 0.25)) + lift_s))
    cam.location = eye
    cam.rotation_euler = (t3 - eye).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(OUT, "t_%05d.png" % n); bpy.ops.render.render(write_still=True)
    labels.write("%d\t%s\t%s\n" % (n, clip, lab)); n += 1; t_total += 1.0 / FPS
bfps = 60.0
for nm in ORDER:
    a = act(nm)
    rig.animation_data_create(); rig.animation_data.action = a
    if hasattr(a, "slots") and len(a.slots): rig.animation_data.action_slot = a.slots[0]
    f0, f1 = a.frame_range
    if nm == "idle":
        f1 = min(f1, f0 + float(os.environ.get("IDLE_S", 4.0)) * bfps)
    T = (f1 - f0) / bfps
    LOOPS = {"walk": 2, "run": 3}.get(nm, 1)
    for i in range(int(round(T * LOOPS * FPS)) + 1):
        fr = f0 + ((i / FPS * bfps) % (f1 - f0) if i < int(round(T * LOOPS * FPS)) else (f1 - f0))
        sc.frame_set(int(fr), subframe=fr - int(fr)); correctives(); bpy.context.view_layer.update()
        shoot("%.2f / %.2f s" % (i / FPS, T), nm)
    # a short hold on the last pose between clips
    for i in range(int(float(os.environ.get("HOLD", 0.45)) * FPS * (3 if nm == "death" else 1))):
        shoot("hold", nm)
    print("TT", nm, "%.2f s" % T, "frames", n)
labels.close()
print("TT DONE", n, "frames", "%.1f s" % (n / FPS))

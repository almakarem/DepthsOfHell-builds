# Visibility test: current olivier_tripo.glb posed by the shipped clips, game camera (ortho, pitch -38, size 8 / scale 1.1064)
import bpy, sys, math, os, json
from mathutils import Vector, Matrix, Euler
a = sys.argv[sys.argv.index("--")+1:]
CUR, CLIPS, OUT = a[0], a[1], a[2]; MODE = a[3] if len(a) > 3 else "pick"
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=CUR)
arm = [o for o in sc.objects if o.type == "ARMATURE"][0]
body = [o for o in sc.objects if o.type == "MESH" and o.name.startswith("olivier")][0]
for o in list(sc.objects):
    if o.type == "MESH" and o.name.startswith("Icosphere"): bpy.data.objects.remove(o)
keep = set(sc.objects)
acts_before = set(bpy.data.actions)
bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in list(sc.objects):
    if o not in keep: bpy.data.objects.remove(o)
acts = {x.name: x for x in bpy.data.actions if x.name.startswith("olivier_")}
print("ACTS", sorted(acts))
print("MATS", [(m.name, m.use_backface_culling) for m in body.data.materials])
ad = arm.animation_data or arm.animation_data_create()
def setact(n):
    ac = acts[n]; ad.action = ac
    if hasattr(ad, "action_slot") and len(getattr(ac, "slots", [])): ad.action_slot = ac.slots[0]
    return [int(x) for x in ac.frame_range]
def bw(n): return arm.matrix_world @ arm.pose.bones[n].head, arm.matrix_world @ arm.pose.bones[n].tail
def raise_deg(s):
    h, t = bw("upperarm." + s); v = (t - h).normalized(); return math.degrees(math.acos(max(-1, min(1, -v.z))))
def elbow_deg(s):
    h, t = bw("upperarm." + s); h2, t2 = bw("lowerarm." + s); return math.degrees((t - h).angle(t2 - h2))
CLIPL = ["olivier_interest", "olivier_slam", "olivier_hook", "olivier_ledger", "olivier_judgement", "olivier_tithe", "olivier_coins", "olivier_sweep"]
picks = {}
for n in CLIPL:
    if n not in acts: continue
    f0, f1 = setact(n); best = None
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        for s in "rl":
            r = raise_deg(s); e = elbow_deg(s)
            if best is None or r > best[0]: best = (r, f, s, e)
    picks[n] = {"frame": best[1], "side": best[2], "raise_deg": round(best[0], 1), "elbow_deg": round(best[3], 1), "range": [f0, f1]}
    print("PICK", n, picks[n])
json.dump(picks, open(OUT + "/picks.json", "w"), indent=1)
# ---- render setup
sc.render.engine = "BLENDER_EEVEE"; sc.view_settings.view_transform = "Standard"
sc.render.resolution_x = sc.render.resolution_y = 720
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
nt = world.node_tree; bg = nt.nodes["Background"]
amb = nt.nodes.new("ShaderNodeBackground"); amb.inputs["Color"].default_value = (0.55, 0.5, 0.6, 1); amb.inputs["Strength"].default_value = 0.6
lp = nt.nodes.new("ShaderNodeLightPath"); mx = nt.nodes.new("ShaderNodeMixShader"); wo = nt.nodes["World Output"]
nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); nt.links.new(amb.outputs[0], mx.inputs[1]); nt.links.new(bg.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], wo.inputs["Surface"])
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 3.0; sc.collection.objects.link(sun)
sun.rotation_euler = Euler((math.radians(50), 0, math.radians(-30)))
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_start = 0.01; cam.data.clip_end = 100
SCALE = 1.1064
def place(target, azim_deg, pitch_deg, size):
    # model front is -Y; azim 0 = camera in front; + = camera to the model's left (+X)
    az = math.radians(azim_deg); el = math.radians(pitch_deg)
    d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    cam.location = target + d * 20
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); cam.data.ortho_scale = size
def render(path, green):
    bg.inputs["Color"].default_value = (0.0, 1.0, 0.0, 1) if green else (0.09, 0.07, 0.08, 1)
    bg.inputs["Strength"].default_value = 1.0
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)
for n, p in picks.items():
    setact(n); sc.frame_set(p["frame"]); s = p["side"]
    mid = Vector((0, 0, 1.3 / SCALE))
    for tag, az in (("facing", 0), ("FL", 45), ("FR", -45)):
        place(mid, az, 38, 8 / SCALE)
        for g in (False, True): render(f"{OUT}/{n}_{tag}_{'g' if g else 'n'}.png", g)
    e = bw("lowerarm." + s)[0]; w = bw("wrist." + s)[0]; c = (e + w) / 2
    for tag, az, el in (("close", 0, 38), ("closeside", 60 if s == "l" else -60, 38), ("closelow", 0, -20)):
        place(c, az, el, 1.1)
        for g in (False, True): render(f"{OUT}/{n}_{tag}_{'g' if g else 'n'}.png", g)
    # looking straight into the cuff along the forearm, from past the hand
    ax = (e - w).normalized(); cam.location = w - ax * 3; cam.rotation_euler = ax.to_track_quat("-Z", "Z").to_euler(); cam.data.ortho_scale = 0.6
    for tag in ("cuff",):
        for g in (False, True): render(f"{OUT}/{n}_{tag}_{'g' if g else 'n'}.png", g)
    print("DONE", n)

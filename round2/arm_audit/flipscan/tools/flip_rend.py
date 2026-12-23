# flip_rend.py -- blender -b --factory-startup -P flip_rend.py -- GID JOBS.json OUTDIR [ROOT]
# Every-frame game-camera renders around a flip (READ-ONLY). Based on arm_b's arm_rend.py (Workbench, real texture,
# studio light, props attached as the game hangs them: gmoves.attach_held, HeldStow aware).
# Per job {tag, clip, arm, frames:[k], t:[s]}: for every frame k
#   gF  game camera: pitch 38, ortho 8/game_scale, 1080 px (the in-game pixel density at 1080p), from the side the
#       Guardian faces at the job's first frame (camera FIXED over the job, as in game)
#   gS  the same, 45 deg toward the arm's side
#   cu  a close-up from the game camera direction (gF), fixed box around the arm over the job, 480 px
# Writes OUTDIR/<tag>.f<k>.<view>.png and OUTDIR/<tag>.json (per frame the projected bone / prop points per view).
import bpy, sys, os, json, math
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
A = sys.argv[sys.argv.index("--") + 1:]
GID, JOBS, OUT = A[0], A[1], A[2]
ROOT = A[3] if len(A) > 3 else "E:/flipscan_work/wt"
sys.path.insert(0, ROOT + "/tools/character_fit")
sys.path.insert(0, ROOT + "/tools/character_fit/gideon_hoh_loco")
import gmoves as GM
from setact import setact
os.makedirs(OUT, exist_ok=True)
jobs = json.load(open(JOBS))
mm = json.load(open(ROOT + "/data/mob_models.json", encoding="utf-8"))[GID]
TR = mm.get("tripo") or mm
SCALE = float(TR.get("scale", 1.0))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 60
D = "%s/assets/characters/guardians/%s" % (ROOT, GID)
bpy.ops.import_scene.gltf(filepath="%s/%s_tripo.glb" % (D, GID))
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
for o in list(bpy.data.objects):
    if o.type == "MESH" and o.name.startswith("Icosphere"):
        bpy.data.objects.remove(o, do_unlink=True)
for a in list(bpy.data.actions):
    bpy.data.actions.remove(a)
b4 = set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath="%s/%s_clips.glb" % (D, GID))
for o in set(bpy.data.objects) - b4:
    bpy.data.objects.remove(o, do_unlink=True)
acts = {a.name.split("|")[-1]: a for a in bpy.data.actions}
FOLLOW = GM.attach_held(rig, TR.get("held", []))
PAIRS = FOLLOW.__closure__[FOLLOW.__code__.co_freevars.index("pairs")].cell_contents


def meshes_of(o):
    out = [o] if o.type == "MESH" else []
    for c in o.children:
        out += meshes_of(c)
    return out


def arm_props(s):
    """mesh objects of the props in hand s now (HeldStow aware)"""
    out = []
    for o, bone, local, m0, h, st in PAIRS:
        if bone == "handslot." + s and not (st and not GM.held_in_hand(h)):
            out += meshes_of(o)
    return out
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "STUDIO"
sc.display.shading.color_type = "TEXTURE"
sc.display.shading.show_cavity = True
sc.display.shading.cavity_type = "WORLD"
sc.view_settings.view_transform = "Standard"
sc.view_settings.exposure = 0.3
sc.render.film_transparent = False
w = bpy.data.worlds.new("w"); sc.world = w; w.color = (0.08, 0.08, 0.09)
sc.display.shading.background_type = "WORLD"
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_start = 0.001; cam.data.clip_end = 100
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
fl = bpy.context.active_object; fm = bpy.data.materials.new("floor"); fm.diffuse_color = (0.25, 0.24, 0.23, 1); fl.data.materials.append(fm)
MAP = {"cerberus": {"upperarm": "fleg", "lowerarm": "fleg_fore", "hand": "fleg_paw"}}.get(GID, {})


def bn(role, s):
    return MAP.get(role, role) + "." + s


def pb(n):
    return rig.pose.bones[n]


def wpos(n, tail=False):
    b = pb(n)
    return rig.matrix_world @ (b.tail if tail else b.head)


def goto(act, t):
    f0 = act.frame_range[0]
    fr = f0 + t * 60.0
    sc.frame_set(int(fr), subframe=fr - int(fr)); sc.frame_set(int(fr), subframe=fr - int(fr))


def shoot(path, res):
    sc.render.resolution_x = sc.render.resolution_y = res
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


def pts(s):
    P = {}
    for k, b in (("shoulder", bn("upperarm", s)), ("elbow", bn("lowerarm", s)), ("hand", bn("hand", s)), ("hips", "hips"),
                 ("head", "head"), ("foot_l", "foot.l"), ("foot_r", "foot.r")):
        if b in rig.pose.bones:
            P[k] = wpos(b)
    if bn("hand", s) in rig.pose.bones:
        P["hand_tip"] = wpos(bn("hand", s), tail=True)
    for i, b in enumerate(rig.pose.bones):
        P["b%03d" % i] = rig.matrix_world @ b.head
    k = 0
    for o in arm_props(s):
        for c in o.bound_box:
            P["p%03d" % k] = o.matrix_world @ Vector(c)
            k += 1
    return P


def proj(P):
    out = {}
    for k, v in P.items():
        q = world_to_camera_view(sc, cam, v)
        out[k] = [round(q.x, 5), round(q.y, 5)]
    return out


def aim(tgt, d, size, dist=30):
    cam.location = tgt + d * dist
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    cam.data.ortho_scale = size


for j in jobs:
    clip, s = j["clip"], j["arm"]
    act = acts[clip]
    setact(rig, act); GM.HELD_CLIP[0] = clip
    goto(act, j["t"][0])
    yaw_m = (rig.matrix_world @ pb("hips").matrix).to_3x3() @ (rig.matrix_world @ pb("hips").bone.matrix_local).to_3x3().inverted()
    fwd = (yaw_m @ Vector((0, -1, 0))); fwd.z = 0; fwd = fwd.normalized() if fwd.length > 1e-6 else Vector((0, -1, 0))
    hp = wpos("hips")
    tgt = Vector((hp.x, hp.y, 1.3 / SCALE))
    base_az = math.atan2(-fwd.x, -fwd.y)
    dirs = {}
    for vn, daz in (("gF", 0.0), ("gS", -45.0 if s == "l" else 45.0)):
        az = base_az + math.radians(daz)
        el = math.radians(38)
        d = Vector((math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el)))
        dirs[vn] = Vector((-d.x, -d.y, d.z))
    # close-up box: around the arm (shoulder, elbow, hand, prop) over all the job's frames
    acc = []
    for t in j["t"]:
        goto(act, t)
        bpy.context.view_layer.update()
        P = pts(s)
        acc += [P[k] for k in ("shoulder", "elbow", "hand", "hand_tip") if k in P] + [v for k, v in P.items() if k.startswith("p")]
    aim(tgt, dirs["gF"], 8.0 / SCALE)
    sc.render.resolution_x = sc.render.resolution_y = 1080
    bpy.context.view_layer.update()
    q = [world_to_camera_view(sc, cam, v) for v in acc]
    xs = [p.x for p in q]; ys = [p.y for p in q]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    half = max(max(xs) - min(xs), max(ys) - min(ys)) / 2 * 1.15 + 0.01
    # the close-up camera: gF direction, centred on that box, ortho size = the box
    right = cam.matrix_world.to_3x3() @ Vector((1, 0, 0)); up = cam.matrix_world.to_3x3() @ Vector((0, 1, 0))
    S8 = 8.0 / SCALE
    cu_tgt = tgt + right * ((cx - 0.5) * S8) + up * ((cy - 0.5) * S8)
    cu_size = 2 * half * S8
    meta = dict(tag=j["tag"], clip=clip, arm=s, scale=SCALE, cu_size_m=cu_size, frames={})
    for k, t in zip(j["frames"], j["t"]):
        goto(act, t)
        bpy.context.view_layer.update()
        P = pts(s)
        fm_ = {}
        for vn in ("gF", "gS"):
            aim(tgt, dirs[vn], S8)
            sc.render.resolution_x = sc.render.resolution_y = 1080
            bpy.context.view_layer.update()
            shoot("%s/%s.f%03d.%s.png" % (OUT, j["tag"], k, vn), 1080)
            fm_[vn] = proj(P)
        aim(cu_tgt, dirs["gF"], cu_size)
        shoot("%s/%s.f%03d.cu.png" % (OUT, j["tag"], k), 480)
        meta["frames"][str(k)] = fm_
        print("REND", j["tag"], k, flush=True)
    json.dump(meta, open("%s/%s.json" % (OUT, j["tag"]), "w"))
print("DONE", len(jobs))

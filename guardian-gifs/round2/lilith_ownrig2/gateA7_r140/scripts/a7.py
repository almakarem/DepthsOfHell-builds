# a7.py -- <rig.glb> <clips.glb> <outdir>
# Gate A7 items 2 and 3 on the right armpit: the gate's "up 140" (right arm) and
# the highest right-arm frames of lilith_roar / lilith_skycurse. For each state:
# stretch of every edge vs the rest mesh, the 10 worst near the right armpit,
# renders (back faces culled, as gate A / clip_frames) in back / side (her
# right) / game at the gate framing (upperarm.r head, ortho 0.85, 700 px) and
# at 3x (ortho 0.85/3, natively rendered), plus the side view at 3x on the old
# opening. Writes states.json with edge ends projected to every tile and
# whether each edge is in front (visible) or behind the surface.
import sys, os, json, math
import numpy as np
import bpy
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
CF = "C:/Users/TheAMSA/Documents/Projects/DoH_rigs/tools/character_fit"
sys.path.insert(0, CF); sys.path.append(os.environ["DOH_PIL"])
import clips, helpers_drive as HD, gmoves as GM
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, OUT = A[:3]
os.makedirs(OUT, exist_ok=True)
TILE = 700
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
me = max((o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig), key=lambda o: len(o.data.vertices))
before = set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - before:
    bpy.data.objects.remove(o, do_unlink=True)
HD.check = lambda *a, **k: None
P = clips.Poser(rig); pb = rig.pose.bones
mm = json.load(open(os.path.join(CF, "..", "..", "data", "mob_models.json"), encoding="utf-8"))
GM.attach_held(rig, mm["lilith"]["tripo"]["held"])
CORR = json.loads(me.data.get("correctives", "{}")) if me.data.get("correctives") else {}
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "STUDIO"
sc.display.shading.color_type = "TEXTURE"
sc.view_settings.exposure = 0.4
sc.display.shading.show_backface_culling = True
sc.render.resolution_x = sc.render.resolution_y = TILE
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_end = 40
GAME = Matrix.Rotation(math.radians(45), 3, "Z") @ Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0))
DIRS = {"back": Vector((0, -1, 0)), "side": Vector((1, 0, 0)), "game": GAME}


def correctives():
    if not CORR or not me.data.shape_keys:
        return
    m_ = HD.measure(pb); kb = me.data.shape_keys.key_blocks
    for nm, c in CORR.items():
        if nm in kb:
            kb[nm].value = max(0.0, min(1.0, (m_.get(c["joint"], 0.0) - c["from"]) / (c["to"] - c["from"])))


def settle():                       # as gate_a: grips (r fist, l book), helpers, correctives
    GM.fingers(P, "r", 1.0); GM.book_hold(P, "l", 1.0)
    HD._WROTE.clear(); HD.drive(pb, P._update); correctives()
    bpy.context.view_layer.update(); sc.frame_set(sc.frame_current)


def mesh():
    dg = bpy.context.evaluated_depsgraph_get(); ev = me.evaluated_get(dg); m = ev.to_mesh()
    c = np.empty(len(m.vertices) * 3); m.vertices.foreach_get("co", c)
    polys = [tuple(p.vertices) for p in m.polygons]
    ev.to_mesh_clear()
    c = c.reshape(-1, 3) @ np.array(me.matrix_world.to_3x3()).T + np.array(me.matrix_world.translation)
    return c, polys


ED = np.empty(len(me.data.edges) * 2, np.int64); me.data.edges.foreach_get("vertices", ED); ED = ED.reshape(-1, 2)
gi = {g.index: g.name for g in me.vertex_groups}
def wts(i):
    return sorted(((round(g.weight, 2), gi[g.group]) for g in me.data.vertices[i].groups), reverse=True)[:3]

P.rest(); settle()
c0, _ = mesh()
H0 = np.array((rig.matrix_world @ pb["upperarm.r"].head)[:])
CH0 = (rig.matrix_world @ pb["chest"].matrix).copy()
OPEN_REST = Vector((H0[0] + 0.01, H0[1] + 0.0, H0[2] - 0.11))   # the old opening, under the right armpit
mid0 = (c0[ED[:, 0]] + c0[ED[:, 1]]) / 2
NEAR = np.linalg.norm(mid0 - H0, axis=1) < 0.22                     # the right armpit / shoulder region
l0 = np.linalg.norm(c0[ED[:, 0]] - c0[ED[:, 1]], axis=1)


def px(p, c, d, ortho):
    R = d.to_track_quat("-Z", "Y").to_matrix(); q = Vector(p) - (c - d * 8)
    return [round(((q @ R.col[0]) / ortho + 0.5) * TILE, 1), round((0.5 - (q @ R.col[1]) / ortho) * TILE, 1)]


def render(path, c, d, ortho):
    cam.data.ortho_scale = ortho; cam.location = c - d * 8
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)


def shoot(tag, label):
    c1, polys = mesh()
    l1 = np.linalg.norm(c1[ED[:, 0]] - c1[ED[:, 1]], axis=1)
    r = np.where(l0 > 1e-4, l1 / np.maximum(l0, 1e-9), 1.0)
    rn = np.where(NEAR, r, 0)
    worst = np.argsort(-rn)[:10]
    bvh = BVHTree.FromPolygons([Vector(v) for v in c1], polys)
    head = Vector((rig.matrix_world @ pb["upperarm.r"].head)[:])
    cl = np.array([(c1[ED[e, 0]] + c1[ED[e, 1]]) / 2 for e in worst[:5]]).mean(0)
    opening = (rig.matrix_world @ pb["chest"].matrix) @ (CH0.inverted() @ OPEN_REST)
    st = {"tag": tag, "label": label, "max_all": round(float(r.max()), 1),
          "max_all_at": c1[ED[int(np.argmax(r)), 0]].round(3).tolist(),
          "max_near": round(float(rn.max()), 1), "edges_near_over_2.2": int((rn > 2.2).sum()), "edges_near_over_5": int((rn > 5).sum()),
          "frames": {}, "edges": []}
    frames = {"1x": (head, 0.85), "3x": (Vector(cl), 0.85 / 3), "open3x": (opening, 0.85 / 3)}
    for e in worst:
        i, j = ED[e]
        m_ = Vector(((c1[i] + c1[j]) / 2).tolist())
        vis = {}
        for v, d in DIRS.items():
            d = d.normalized()
            hit = bvh.ray_cast(m_ - d * 0.003, -d)       # towards the camera
            occl = hit[0] is not None and hit[1].dot(-d) > 0   # a front face between it and the camera
            vis[v] = not occl
        st["edges"].append({"ratio": round(float(r[e]), 1), "rest_mm": round(float(l0[e]) * 1000, 1),
                            "rest": [c0[i].round(3).tolist(), c0[j].round(3).tolist()], "posed": [c1[i].round(3).tolist(), c1[j].round(3).tolist()],
                            "w": [wts(i), wts(j)], "visible": vis,
                            "px": {"%s_%s" % (v, k): [px(c1[i], fc, DIRS[v].normalized(), fo), px(c1[j], fc, DIRS[v].normalized(), fo)]
                                   for v in DIRS for k, (fc, fo) in frames.items()}})
    for v, d in DIRS.items():
        for k, (fc, fo) in frames.items():
            if k == "open3x" and v != "side":
                continue
            p = os.path.join(OUT, "%s_%s_%s.png" % (tag, v, k))
            render(p, fc, d.normalized(), fo)
            st["frames"]["%s_%s" % (v, k)] = {"centre": [round(x, 3) for x in fc], "ortho": round(fo, 4),
                                              "box_in_1x": None}
        # the 3x and opening windows drawn on the 1x tile
        for k in ("3x", "open3x"):
            fc, fo = frames[k]
            a = px(fc, head, d.normalized(), 0.85); h = fo / 0.85 * TILE / 2
            st["frames"]["%s_1x" % v]["box_%s" % k] = [a[0] - h, a[1] - h, a[0] + h, a[1] + h]
    print("STATE", tag, label, st["max_all"], st["max_near"], st["edges_near_over_2.2"])
    return st


states = []
P.rest(); settle()
states.append(shoot("rest", "rest (gate A rest column)"))
a = math.radians(140)
P.rest()
up = Vector((-0.1, -math.sin(a), -math.cos(a)))
for b in ("upperarm.r", "lowerarm.r", "hand.r"):
    P.aim(b, up)
settle()
states.append(shoot("up140", "gate A up 140 (right arm, as the upperarm.r sheet column 7)"))

# the clips: the right arm's height every frame, then the highest frame(s)
acts = {a_.name.split("|")[-1]: a_ for a_ in bpy.data.actions}
P.rest()
rig.animation_data_create()
scan = {}
for nm in ("lilith_roar", "lilith_skycurse"):
    act = acts.get(nm) or next(a_ for k, a_ in acts.items() if k.endswith(nm))
    rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots):
        rig.animation_data.action_slot = act.slots[0]
    f0, f1 = (int(round(x)) for x in act.frame_range)
    hs = []
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        b = pb["upperarm.r"]
        dv = (rig.matrix_world.to_3x3() @ (b.tail - b.head)).normalized()
        hand = (rig.matrix_world @ pb["hand.r"].head).z - (rig.matrix_world @ b.head).z
        hs.append((f, round(math.degrees(math.acos(max(-1, min(1, -dv.z)))), 1), round(hand, 3)))
    scan[nm] = hs
    top = max(hs, key=lambda t: t[1])
    pick = sorted({top[0]} | ({44, 100} if nm.endswith("skycurse") else {52}))
    for f in pick:
        sc.frame_set(f); correctives(); bpy.context.view_layer.update()
        ang = next(t for t in hs if t[0] == f)
        states.append(shoot("%s_f%d" % (nm.split("_")[1], f),
                            "%s frame %d (upper arm %.0f deg from hanging%s)" % (nm, f, ang[1], ", the clip's highest" if f == top[0] else "")))
json.dump({"states": states, "scan": scan, "near_radius_m": 0.22, "rest_head": H0.round(3).tolist()}, open(os.path.join(OUT, "states.json"), "w"), indent=1)
print("DONE")

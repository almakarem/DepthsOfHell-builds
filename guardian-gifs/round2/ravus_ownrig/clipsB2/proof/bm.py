# bm.py -- <rig.glb> <clips.glb> <out.json> : per clip per frame, the sabre arm and blade
# tip vs hand height, blade angle above horizontal, its heading vs his facing (-Y of the hips),
# elbow, upper-arm forward/out angles, wrist; the left arm's hand forward/out.
import sys, os, json, math
import bpy
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, OUT = A[:3]
R = "C:/Users/TheAMSA/Documents/Projects/DoH_rigs_rv"
sys.path.insert(0, R + "/tools/character_fit")
import helpers_drive as HD, gmoves as GM
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
b4 = set(bpy.data.objects)
GM.attach_held(rig, json.load(open(R + "/data/mob_models.json", encoding="utf-8"))["ravus"]["tripo"]["held"])
props = [o for o in set(bpy.data.objects) - b4 if o.type == "MESH"]
sc = bpy.context.scene; pb = rig.pose.bones; Wm = rig.matrix_world
only = os.environ.get("BM_ONLY", "").split(",") if os.environ.get("BM_ONLY") else None
res = {}
tipi = None
for act in sorted((a for a in bpy.data.actions if a.name.startswith("ravus_")), key=lambda a: a.name):
    nm = act.name[6:]
    if only and nm not in only: continue
    GM.HELD_CLIP[0] = act.name
    rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    f0, f1 = (int(round(x)) for x in act.frame_range)
    rows = []
    for f in range(f0, f1 + 1):
        sc.frame_set(f); sc.frame_set(f); bpy.context.view_layer.update()
        H = Wm @ pb["handslot.r"].head
        pts = [(o.matrix_world, o) for o in props]
        if tipi is None:
            best = None
            for M, o in pts:
                for v in o.data.vertices:
                    d = ((M @ v.co) - H).length
                    if best is None or d > best[0]: best = (d, o, v.index)
            tipi = best[1:]
        T = tipi[0].matrix_world @ tipi[0].data.vertices[tipi[1]].co
        cm = Wm.to_3x3() @ (pb["chest"].matrix.to_3x3() @ rig.data.bones["chest"].matrix_local.to_3x3().inverted())
        cf = cm @ Vector((0, -1, 0)); cf.z = 0; cf.normalize()   # chest facing (for the arm's anatomy)
        cr = cf.cross(Vector((0, 0, 1)))
        fwd = Vector((0, -1, 0))   # his root facing = the foe
        right = fwd.cross(Vector((0, 0, 1)))
        v = T - H; hz = Vector((v.x, v.y, 0))
        ang = math.degrees(math.asin(max(-1, min(1, v.z / v.length))))
        head = math.degrees(math.atan2(hz.dot(-right), hz.dot(fwd))) if hz.length > 1e-4 else 0.0  # + = toward his left (across)
        m = HD.measure(pb)
        sh = Wm @ pb["upperarm.r"].head; el = Wm @ pb["lowerarm.r"].head
        ua = (el - sh).normalized()
        ua_fwd = math.degrees(math.atan2(ua.dot(cf), -ua.z))
        ua_out = math.degrees(math.atan2(ua.dot(cr), -ua.z))
        ua_root = math.degrees(math.atan2(ua.dot(fwd), -ua.z))
        fa = (Wm @ pb["hand.r"].head - el).normalized()
        fa_bl = math.degrees(fa.angle(v.normalized()))
        hip = Wm @ pb["hips"].head
        shl = Wm @ pb["upperarm.l"].head; Hl = Wm @ pb["hand.l"].head
        dl = Hl - shl; dl = Vector((dl.dot(cf), dl.dot(-cr), dl.z))
        rows.append(dict(f=f, tip_dz=round(v.z, 3), ang=round(ang, 1), head=round(head, 1), along=round(v.dot(fwd), 3),
                         tip_z=round(T.z, 3), hand_z=round(H.z, 3), hand_fwd=round((H - hip).dot(fwd), 3), hip_z=round(hip.z, 3),
                         elbow=round(m.get("elbow.r", 0), 1), roll=round(m.get("forearm_roll_signed.r", 0), 1),
                         wrist=round(m.get("wrist.r", 0), 1), ua_fwd=round(ua_fwd, 1), ua_out=round(ua_out, 1),
                         l_fwd=round(dl.x, 3), l_out=round(dl.y, 3), l_dz=round(dl.z, 3), fa_bl=round(fa_bl, 1), ua_root=round(ua_root, 1),
                         l_elbow=round(m.get("elbow.l", 0), 1)))
    res[nm] = rows
    a = [r["ang"] for r in rows]
    print("BM %-8s ang min %6.1f max %6.1f | head %6.1f..%6.1f | elbow %5.1f..%5.1f | ua_fwd %5.1f..%5.1f | wrist max %4.1f | hand_fwd %5.2f..%5.2f" % (
        nm, min(a), max(a), min(r["head"] for r in rows), max(r["head"] for r in rows), min(r["elbow"] for r in rows), max(r["elbow"] for r in rows),
        min(r["ua_fwd"] for r in rows), max(r["ua_fwd"] for r in rows), max(r["wrist"] for r in rows), min(r["hand_fwd"] for r in rows), max(r["hand_fwd"] for r in rows)) + " | hand-hip dz %5.2f..%5.2f | ua_out %5.1f..%5.1f | L elbow %5.1f..%5.1f fwd %5.2f..%5.2f out %5.2f..%5.2f" % (
        min(r["hand_z"] - r["hip_z"] for r in rows), max(r["hand_z"] - r["hip_z"] for r in rows), min(r["ua_out"] for r in rows), max(r["ua_out"] for r in rows),
        min(r["l_elbow"] for r in rows), max(r["l_elbow"] for r in rows), min(r["l_fwd"] for r in rows), max(r["l_fwd"] for r in rows), min(r["l_out"] for r in rows), max(r["l_out"] for r in rows)))
json.dump(res, open(OUT, "w"), indent=0)

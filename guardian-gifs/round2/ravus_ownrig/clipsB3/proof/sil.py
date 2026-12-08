# sil.py -- <rig.glb> <clips.glb> <out.json> <spec> : screen-space blade check per frame and view:
# body-only silhouette rendered (alpha), the blade sampled hand->tip (21 points) and projected;
# out = share of blade samples outside the body outline, tip_out, tip above hand (px, + = up), blade screen angle
import sys, os, json, math
import bpy, numpy as np
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, OUT, SPEC = A[:4]
R = "C:/Users/TheAMSA/Documents/Projects/DoH_rigs_rv"
sys.path.insert(0, R + "/tools/character_fit")
import gmoves as GM
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
b4 = set(bpy.data.objects)
GM.attach_held(rig, json.load(open(R + "/data/mob_models.json", encoding="utf-8"))["ravus"]["tripo"]["held"])
props = [o for o in set(bpy.data.objects) - b4 if o.type == "MESH"]
for o in props: o.hide_render = True
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"; sc.render.film_transparent = True
RES = 360; sc.render.resolution_x = sc.render.resolution_y = RES
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_end = 40; cam.data.ortho_scale = 2.8
GAME = Matrix.Rotation(math.radians(45), 3, "Z") @ Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0))
DIRS = {"gfront": Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0)), "game": GAME,
        "game_r": Matrix.Rotation(math.radians(-45), 3, "Z") @ Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0)), "side": Vector((1, 0, 0))}
VIEWS = os.environ.get("VIEWS", "gfront,game,game_r,side").split(",")
acts = {a.name[6:]: a for a in bpy.data.actions if a.name.startswith("ravus_")}
pb = rig.pose.bones; Wm = rig.matrix_world; tipi = None; res = []
for part in SPEC.split(";"):
    nm, frs = part.split(":", 1)
    act = acts[nm]; GM.HELD_CLIP[0] = act.name
    rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    f0, f1 = (int(round(x)) for x in act.frame_range)
    frames = range(f0, f1 + 1, int(frs[6:])) if frs.startswith("every") else [f1 if int(x) < 0 else int(x) for x in frs.split(",")]
    for f in frames:
        sc.frame_set(f); sc.frame_set(f); bpy.context.view_layer.update()
        H = Wm @ pb["handslot.r"].head
        if tipi is None:
            best = None
            for o in props:
                for v in o.data.vertices:
                    d = ((o.matrix_world @ v.co) - H).length
                    if best is None or d > best[0]: best = (d, o, v.index)
            tipi = best[1:]
        T = tipi[0].matrix_world @ tipi[0].data.vertices[tipi[1]].co
        hip = Wm @ pb["hips"].head; head = Wm @ pb["head"].head
        c_ = (hip + head) / 2
        for v in VIEWS:
            d = DIRS[v].normalized(); cam.location = c_ - d * 8
            cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); bpy.context.view_layer.update()
            p = os.path.join(os.path.dirname(OUT), "_sil.png"); sc.render.filepath = p
            bpy.ops.render.render(write_still=True)
            img = bpy.data.images.load(p); a = np.array(img.pixels[:]).reshape(RES, RES, 4)[:, :, 3]; bpy.data.images.remove(img)
            def px(P):
                q = world_to_camera_view(sc, cam, P); return q.x * RES, q.y * RES
            outs = []
            for i in range(21):
                x, y = px(H.lerp(T, 0.25 + 0.75 * i / 20))
                xi, yi = int(x), int(y)
                outs.append(1 if not (0 <= xi < RES and 0 <= yi < RES) or a[yi, xi] < 0.5 else 0)
            hx, hy = px(H); tx, ty = px(T)
            res.append(dict(clip=nm, f=f, view=v, out=round(sum(outs) / 21, 2), tip_out=bool(outs[-1]), tip_up_px=round(ty - hy, 1),
                            scr_ang=round(math.degrees(math.atan2(ty - hy, abs(tx - hx))), 1), len_px=round(math.hypot(tx - hx, ty - hy), 1)))
json.dump(res, open(OUT, "w"), indent=0)
import collections
g = collections.defaultdict(list)
for r in res: g[(r["clip"], r["view"])].append(r)
for (c, v), rs in sorted(g.items()):
    print("SIL %-7s %-7s n %3d  blade outside outline %.2f..%.2f  tip outside %d/%d  tip above hand px %.0f..%.0f  screen angle %.0f..%.0f  len px %.0f..%.0f" % (
        c, v, len(rs), min(r["out"] for r in rs), max(r["out"] for r in rs), sum(r["tip_out"] for r in rs), len(rs),
        min(r["tip_up_px"] for r in rs), max(r["tip_up_px"] for r in rs), min(r["scr_ang"] for r in rs), max(r["scr_ang"] for r in rs),
        min(r["len_px"] for r in rs), max(r["len_px"] for r in rs)))

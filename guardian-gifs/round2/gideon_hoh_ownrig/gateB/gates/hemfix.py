# hemfix.py -- <rig.glb> <clips.glb> <out.json> [clips,..]: on the exported clips (the game's skinning: glTF's 4 weights),
# per 60 fps frame, the cape bones (spring_cape_*, cloak.*) that own the lowest body vertex turned 4 deg at a time (X/Z)
# until the hem is >= 3 mm above the floor; writes {clip: {frame: {bone: quat}}} for after.txt's hem_pass to key.
import bpy, sys, json, math
import numpy as np
from mathutils import Quaternion, Vector
A = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = 60
bpy.ops.import_scene.gltf(filepath=A[0]); rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
meshes = [o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig]
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=A[1])
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
ONLY = A[3].split(",") if len(A) > 3 and A[3] else None
REG = []
for o in meshes:
    gn = {g.index: g.name for g in o.vertex_groups}
    dom = np.array([gn[max(v.groups, key=lambda g: g.weight).group] if v.groups else "" for v in o.data.vertices])
    base = np.array([d.split(".")[0] for d in dom])
    REG.append((o, dom, ~np.isin(base, ("foot", "toes"))))
def low():
    dg = bpy.context.evaluated_depsgraph_get(); best = (9.0, "")
    for o, dom, msk in REG:
        ev = o.evaluated_get(dg); m = ev.to_mesh(); co = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get("co", co); ev.to_mesh_clear()
        co = co.reshape(-1, 3) @ np.array(o.matrix_world.to_3x3()).T + np.array(o.matrix_world.translation)
        z = co[:, 2].copy(); z[~msk] = 9.0; i = int(z.argmin())
        if z[i] < best[0]: best = (float(z[i]), dom[i])
    return best
AX = [Quaternion(Vector(a), math.radians(d * s)) for a in ((1, 0, 0), (0, 0, 1), (0, 1, 0)) for s in (1, -1) for d in (4, 10)]
CAPE = ("cloak.", "spring_cape")
out = {}; tot = 0
for act in sorted(bpy.data.actions, key=lambda a: a.name):
    nm = act.name.split("|")[-1]
    if not nm.startswith("gideon_hoh_") or (ONLY and nm[11:] not in ONLY): continue
    rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    f0, f1 = (int(round(x)) for x in act.frame_range); fixes = {}; worst = 0.0; wi = None
    for fr in range(f0, f1 + 1):
        sc.frame_set(fr); z, who = low()
        if z >= 0.003 or not who.startswith(CAPE): continue
        touched = {}; target = who
        for it in range(48):
            if z >= 0.003 or not target.startswith(CAPE): break
            pb = rig.pose.bones[target]; pb.rotation_mode = "QUATERNION"; q0 = pb.rotation_quaternion.copy(); best = (z, None)
            for r in AX:
                pb.rotation_quaternion = q0 @ r; bpy.context.view_layer.update(); z2, w2 = low()
                if z2 > best[0] + 1e-4: best = (z2, pb.rotation_quaternion.copy(), w2)
            if best[1] is None:
                pb.rotation_quaternion = q0; bpy.context.view_layer.update()
                par = pb.parent.name if pb.parent else ""
                if not par.startswith(CAPE): break
                target = par; continue
            pb.rotation_quaternion = best[1]; bpy.context.view_layer.update(); touched[target] = tuple(best[1])
            z = best[0]; target = best[2] if best[2].startswith(CAPE) else target
        if touched:
            fixes[fr] = touched
        if z < worst: worst = z; wi = (fr, target, low()[1])
        # the frame's own keys come back on the next frame_set (nothing keyed here)
    out[nm] = fixes; tot += len(fixes)
    print("HEMFIX %s %d frames, still lowest %.3f %s" % (nm, len(fixes), worst, wi if worst < 0 else ""))
json.dump(out, open(A[2], "w")); print("HEMFIX_TOTAL", tot)

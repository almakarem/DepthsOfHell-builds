import bpy, sys
A = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=A[0])
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
sc = bpy.context.scene
for clip in A[1:]:
    act = bpy.data.actions.get(clip) or next(a for a in bpy.data.actions if a.name.startswith(clip))
    rig.animation_data.action = act
    f0, f1 = [int(x) for x in act.frame_range]
    best = []
    for s in "lr":
        pts = []
        for f in range(f0, f1 + 1):
            sc.frame_set(f)
            pts.append((rig.matrix_world @ rig.pose.bones["toes." + s].head))
        zmin = min(p.z for p in pts)
        v = []
        for i in range(1, len(pts)):
            if pts[i].z < zmin + 0.02 and pts[i - 1].z < zmin + 0.02:
                v.append(abs(pts[i].y - pts[i - 1].y) * sc.render.fps / sc.render.fps_base)
        best.append(sum(v) / max(1, len(v)))
    print("GSPEED", clip, f0, f1, sc.render.fps, ["%.2f" % b for b in best])

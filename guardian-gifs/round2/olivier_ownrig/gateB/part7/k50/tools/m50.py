import bpy, sys
A = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=A[0])
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
print("RIGMW", [list(r) for r in rig.matrix_world])
act = next(a for a in bpy.data.actions if a.name.split("|")[-1] == A[1])
ad = rig.animation_data or rig.animation_data_create(); ad.action = act
if hasattr(ad, "action_slot") and len(getattr(act, "slots", [])): ad.action_slot = act.slots[0]
print("RANGE", act.frame_range[:])
pb = rig.pose.bones
for f in range(int(A[2]), int(A[3]) + 1):
    bpy.context.scene.frame_set(f)
    s = pb["handslot.l"].matrix.to_translation(); h = pb["hand.l"].matrix.to_translation(); c = pb["chest"].matrix.to_translation()
    print("F %d slot %s hand %s chest %s off %s" % (f, tuple(round(x, 3) for x in s), tuple(round(x, 3) for x in h), tuple(round(x, 3) for x in c), tuple(round(x, 3) for x in (s - c))))

import bpy, sys
W = sys.argv[sys.argv.index("--")+1]
for gid in ["lucia","abbess","aria","bell_ringer","gorger","inquisitor","ravus"]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=f"{W}/in/{gid}_tripo.glb")
    arm = [o for o in bpy.data.objects if o.type=="ARMATURE"]
    ms = [(o.name, len(o.data.vertices), o.parent.name if o.parent else None, [ (m.name, m.use_backface_culling) for m in o.data.materials]) for o in bpy.data.objects if o.type=="MESH"]
    bn = [b.name for b in arm[0].data.bones] if arm else []
    print("GID", gid, "ARM", [a.name for a in arm], "NB", len(bn))
    print("  MESH", ms)
    print("  ARMBONES", [b for b in bn if any(k in b for k in ("arm","wrist","hand","shoulder","elbow","sleeve","pit","deltoid"))][:40])
    na = set(bpy.data.actions)
    bpy.ops.import_scene.gltf(filepath=f"{W}/in/{gid}_clips.glb")
    print("  ACTS", sorted(a.name for a in bpy.data.actions if a not in na))

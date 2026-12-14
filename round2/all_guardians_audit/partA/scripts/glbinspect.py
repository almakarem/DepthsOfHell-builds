import bpy, sys
from mathutils import Vector
a = sys.argv[sys.argv.index("--")+1:]
for p in a:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=p)
    print("FILE", p.split("/")[-1])
    for o in bpy.data.objects:
        s = f"  {o.name} {o.type} par={o.parent.name if o.parent else None}"
        if o.type == 'MESH':
            ws = [o.matrix_world @ Vector(c) for c in o.bound_box]
            s += f" v={len(o.data.vertices)} f={len(o.data.polygons)} vg={len(o.vertex_groups)} mats={[(m.name, m.use_backface_culling) for m in o.data.materials]} z={min(w.z for w in ws):.2f}..{max(w.z for w in ws):.2f} x={min(w.x for w in ws):.2f}..{max(w.x for w in ws):.2f}"
        if o.type == 'ARMATURE':
            bn = [b.name for b in o.data.bones]
            s += f" bones={len(bn)} arm={[b for b in bn if any(k in b for k in ('upperarm','lowerarm','wrist','hand.','shoulder'))]}"
        print(s)
    print("  ACTIONS", len(bpy.data.actions), sorted(x.name for x in bpy.data.actions)[:40])

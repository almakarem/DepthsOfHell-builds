import bpy, sys
from mathutils import Vector
p = sys.argv[sys.argv.index("--")+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=p)
for o in bpy.data.objects:
    s = f"{o.name} {o.type} parent={o.parent.name if o.parent else None} loc={tuple(round(x,3) for x in o.location)} rot={tuple(round(x,3) for x in o.rotation_euler)} sc={tuple(round(x,3) for x in o.scale)}"
    if o.type=='MESH':
        me=o.data; ws=[o.matrix_world@Vector(c) for c in o.bound_box]
        mn=[min(w[i] for w in ws) for i in range(3)]; mx=[max(w[i] for w in ws) for i in range(3)]
        s+=f" v={len(me.vertices)} f={len(me.polygons)} vg={len(o.vertex_groups)} mats={[m.name for m in me.materials]} bb={[round(x,3) for x in mn]}..{[round(x,3) for x in mx]} mods={[m.type for m in o.modifiers]}"
    if o.type=='ARMATURE': s+=f" bones={len(o.data.bones)}"
    print("OBJ", s)
print("ACTIONS", len(bpy.data.actions))

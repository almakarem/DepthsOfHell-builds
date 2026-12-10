# rig_shackle.py -- in.glb out.glb [nbones]: the Inquisitor's shackle on its own chain (spring_shackle_s_1..N,
# HeroSprings "shackle": hangs from the fist, sways). Each link island rigid on the bone whose span holds its
# centre; the cuff, its lugs and its ring rigid on the last bone.
import bpy, bmesh, sys, numpy as np
from mathutils import Vector
A = sys.argv[sys.argv.index("--") + 1:]
N = int(A[2]) if len(A) > 2 else 4
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=A[0])
for o in [o for o in bpy.data.objects if o.type == "MESH" and o.name.startswith("Icosphere")]:
    bpy.data.objects.remove(o)
me = next(o for o in bpy.data.objects if o.type == "MESH")
co = np.array([(me.matrix_world @ v.co)[:] for v in me.data.vertices])
bm = bmesh.new(); bm.from_mesh(me.data); bm.verts.ensure_lookup_table()
lab = -np.ones(len(co), int); k = 0
for v in bm.verts:
    if lab[v.index] >= 0: continue
    st = [v]; lab[v.index] = k
    while st:
        a = st.pop()
        for e in a.link_edges:
            b = e.other_vert(a)
            if lab[b.index] < 0: lab[b.index] = k; st.append(b)
    k += 1
bm.free()
cen = np.array([co[lab == i].mean(0) for i in range(k)]); ext = np.array([np.ptp(co[lab == i], 0).max() for i in range(k)])
# the cuff: the islands wider than a link (the cuff, its ring and lugs sit below the chain's end)
link = cen[:, 2] > -0.81   # the chain's links; the cuff ring, cuff and lugs hang below z -0.81
zt = co[:, 2].max(); zb = -0.81     # the chain's top and its end at the cuff ring
cut = np.linspace(zt, zb, N + 1)
print("SHACKLE islands", k, "links", int(link.sum()), "chain z", round(zt, 3), "->", round(zb, 3), "cuff below")
arm = bpy.data.armatures.new("shackle_rig"); ro = bpy.data.objects.new("shackle_rig", arm)
bpy.context.scene.collection.objects.link(ro); bpy.context.view_layer.objects.active = ro
bpy.ops.object.mode_set(mode="EDIT"); prev = None; names = []
x0, y0 = float(np.median(co[:, 0])), float(np.median(co[:, 1]))
for j in range(N):
    b = arm.edit_bones.new("spring_shackle_s_%d" % (j + 1))
    b.head = Vector((x0, y0, cut[j])); b.tail = Vector((x0, y0, cut[j + 1])); b.roll = 0.0
    if prev: b.parent = prev; b.use_connect = True
    prev = b; names.append(b.name)
bpy.ops.object.mode_set(mode="OBJECT")
for nm in names: me.vertex_groups.new(name=nm)
cnt = [0] * N
for i in range(k):
    vs = np.nonzero(lab == i)[0].tolist()
    if link[i]:
        j = int(np.clip(np.searchsorted(-cut, -cen[i, 2]) - 1, 0, N - 1))
    else:
        j = N - 1
    me.vertex_groups[names[j]].add(vs, 1.0, "REPLACE"); cnt[j] += 1
print("SHACKLE islands per bone", cnt)
me.parent = ro; md = me.modifiers.new("Armature", "ARMATURE"); md.object = ro
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=A[1], export_format="GLB", use_selection=True, export_skins=True, export_animations=False,
                          export_yup=True, export_apply=False)
print("SHACKLE wrote", A[1])

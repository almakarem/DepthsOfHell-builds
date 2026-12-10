# strut_parts.py -- glb out.npz : triangles and part classes (wing / hair / robe / rest) of the body mesh, rest coords
import bpy, sys, numpy as np
A=sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=A[0])
rig=next(o for o in bpy.data.objects if o.type=="ARMATURE")
me=max((o for o in bpy.data.objects if o.type=="MESH" and o.parent==rig), key=lambda o: len(o.data.vertices))
n=len(me.data.vertices); gi={g.index:g.name for g in me.vertex_groups}
co=np.array([(me.matrix_world@v.co)[:] for v in me.data.vertices])
chain=np.zeros(n); head=np.zeros(n); leg=np.zeros(n); hips=np.zeros(n)
for v in me.data.vertices:
    for g in v.groups:
        nm=gi[g.group]
        if nm.startswith("spring_chain"): chain[v.index]+=g.weight
        if nm=="head": head[v.index]+=g.weight
        if nm.startswith(("upperleg","lowerleg","knee_h","thigh_tw")): leg[v.index]+=g.weight
        if nm=="hips": hips[v.index]+=g.weight
me.data.calc_loop_triangles()
T=np.array([tuple(t.vertices) for t in me.data.loop_triangles])
cls=np.zeros(n,np.int8)  # 0 body, 1 chain, 2 hat brim, 3 robe (cassock, apron, sash tails)
cls[chain>0.5]=1
r_=np.hypot(co[:,0],co[:,1])
cls[(head>0.9)&(co[:,2]>2.12)&(r_>0.14)]=2
cls[(cls==0)&(co[:,2]<1.25)&(leg+hips>0.5)]=3
print("CLS", [(k,int((cls==k).sum())) for k in range(4)])
np.savez(A[1], T=T, cls=cls, rest=co)

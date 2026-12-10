# strut_parts.py -- glb out.npz : triangles and part classes (wing / hair / robe / rest) of the body mesh, rest coords
import bpy, sys, numpy as np
A=sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=A[0])
rig=next(o for o in bpy.data.objects if o.type=="ARMATURE")
me=max((o for o in bpy.data.objects if o.type=="MESH" and o.parent==rig), key=lambda o: len(o.data.vertices))
n=len(me.data.vertices); gi={g.index:g.name for g in me.vertex_groups}
co=np.array([(me.matrix_world@v.co)[:] for v in me.data.vertices])
wing=np.zeros(n); hair=np.zeros(n); leg=np.zeros(n); hips=np.zeros(n)
for v in me.data.vertices:
    for g in v.groups:
        nm=gi[g.group]
        if nm.startswith(("spring_chain","spring_belt")): wing[v.index]+=g.weight
        pass
        if nm.startswith(("upperleg","lowerleg","knee_h","thigh_tw")) or nm.startswith("spring_robe"): leg[v.index]+=g.weight
        if nm=="hips": hips[v.index]+=g.weight
# hair: the island(s) holding spring-hair weight (welded by place)
_,uid=np.unique(np.round(co/0.0005).astype(np.int64),axis=0,return_inverse=True); uid=uid.ravel()
par=np.arange(uid.max()+1)
def fd(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
me.data.calc_loop_triangles()
T=np.array([tuple(t.vertices) for t in me.data.loop_triangles])
for t in T:
    a,b,c=fd(uid[t[0]]),fd(uid[t[1]]),fd(uid[t[2]])
    if a!=b: par[a]=b
    b=fd(b)
    if b!=fd(c): par[b]=fd(c)
lab=np.array([fd(u) for u in uid])
cls=np.zeros(n,np.int8)  # 0 body, 1 wing, 2 hair, 3 robe
hl=[]
for l in hl:
    m=lab==l
    if (hair[m]>0.05).mean()>0.3: cls[m]=2
cls[(wing>0.5)]=1
cls[(cls==0)&(co[:,2]>1.25)&(leg+hips<0.5)]=2  # rags: cloth and edges above the belt
# robe: cloth below the belt that rides the legs / hips (not the leg armour: z test only above the shin plates' cloth)
robe=(cls==0)&(co[:,2]<1.25)&(leg+hips>0.5)
cls[robe]=3
print("CLS", [(k,int((cls==k).sum())) for k in range(4)])
np.savez(A[1], T=T, cls=cls, rest=co)

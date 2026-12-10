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
        if nm.startswith("wing"): wing[v.index]+=g.weight
        if "hair" in nm: hair[v.index]+=g.weight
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
cls=np.zeros(n,np.int8)  # 0 body, 1 veil, 2 scapular, 3 habit
# (Abbess) the veil: the welded piece holding the vertex nearest the back of the veil
iv=int(np.argmin(np.linalg.norm(co-np.array([0.0,0.27,1.70]),axis=1))); cls[lab==lab[iv]]=1
# the scapular: the habit's front strip (in front, within its width) from the belt to its hem
sc=(cls==0)&(co[:,1]<-0.17)&(np.abs(co[:,0])<0.15)&(co[:,2]<1.45)&(co[:,2]>0.35)
cls[sc]=2
robe=(cls==0)&(co[:,2]<1.30)&(leg+hips>0.5)
cls[robe]=3
print("RIG",rig.name); print("CLS", [(k,int((cls==k).sum())) for k in range(4)], "veil piece at", co[iv].round(3))
np.savez(A[1], T=T, cls=cls, rest=co)

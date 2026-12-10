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
# (Gorger) 1 bib + shoulder rags / hood (cloth above the belt, not skin), 2 crown (band and cutlery spikes),
# 3 robe below the belt with its rope tails, pot and ladle; 0 the rest (skin, arms, legs, feet)
cls=np.zeros(n,np.int8)
ids=np.unique(lab)
head=np.zeros(n)
for v in me.data.vertices:
    for g in v.groups:
        if gi[g.group]=="head": head[v.index]+=g.weight
for l in ids:
    m=lab==l; c=co[m].mean(0)
    if c[2]>2.45 and (head[m]>0.95).all() and co[m,2].max()>2.6: cls[m]=2       # crown pieces (whole on the head)
    if -0.3<c[0]<0.3 and c[1]<-0.15 and 1.75<c[2]<2.4 and m.sum()<3000: cls[m]=1  # the bib
cls[(cls==0)&(co[:,2]<1.40)&(leg+hips>0.5)]=3
print("CLS", [(k,int((cls==k).sum())) for k in range(4)])
np.savez(A[1], T=T, cls=cls, rest=co)

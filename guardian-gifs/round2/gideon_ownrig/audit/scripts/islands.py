import numpy as np, json
from sec import load
Tr,dr=load('raw'); _,dc=load('cur')
x=np.load('xf.npz'); Vr=(dr['co']@x['R'].T+x['t']); Vc=dc['co'].astype(np.float32)
key=np.round(dr['co']/1e-5).astype(np.int64)
_,uid=np.unique(key,axis=0,return_inverse=True); uid=uid.ravel()
tri=uid[dr['tri']]; n=uid.max()+1
par=np.arange(n)
def f(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
for t in tri:
    a,b,c=f(t[0]),f(t[1]),f(t[2]); par[b]=a; par[f(c)]=a
root=np.array([f(i) for i in range(n)])
Vm=np.zeros((n,3)); Vm[uid]=Vr
d=np.empty(n,np.float32)
for i in range(0,n,400): d[i:i+400]=np.sqrt(((Vm[i:i+400,None,:].astype(np.float32)-Vc[None])**2).sum(-1).min(1))
area=0.5*np.linalg.norm(np.cross(Tr[:,1]-Tr[:,0],Tr[:,2]-Tr[:,0]),axis=1)
troot=root[tri[:,0]]
out=[]
for r in np.unique(root):
    vs=np.where(root==r)[0]; ts=troot==r
    gone=(d[vs]>0.006).mean()
    if gone>0.5 and len(vs)>=40:
        P=Vm[vs]; out.append(dict(nv=int(len(vs)),gone=round(float(gone),2),area_cm2=round(float(area[ts].sum()*1e4),1),c=P.mean(0).round(3).tolist(),lo=P.min(0).round(3).tolist(),hi=P.max(0).round(3).tolist()))
out.sort(key=lambda o:-o['area_cm2'])
for o in out: print(o)
np.save('raw_root.npy',root); np.save('raw_uid.npy',uid); np.save('raw_vd.npy',d)
json.dump(out,open('islands_gone.json','w'))
# also islands total
print('islands total',len(np.unique(root)))

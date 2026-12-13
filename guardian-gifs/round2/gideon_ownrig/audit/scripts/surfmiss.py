# raw triangles with no current surface within TOL of their centroid and corners (deleted faces, incl. cut_contacts)
import numpy as np, sys, json
from sec import load
TOL=float(sys.argv[2]) if len(sys.argv)>2 else 0.006
Tr,dr=load('raw'); d=np.load(sys.argv[1]); Tc=d['co'][d['tri']]
if 'extra' in d.files: pass
bary=np.array([[1,0,0],[0,1,0],[0,0,1],[1/3,1/3,1/3],[.6,.2,.2],[.2,.6,.2],[.2,.2,.6],[.5,.5,0],[0,.5,.5],[.5,0,.5]])
S=np.einsum('bk,tkd->tbd',bary,Tc).reshape(-1,3)
# subdivide big tris more
area=0.5*np.linalg.norm(np.cross(Tc[:,1]-Tc[:,0],Tc[:,2]-Tc[:,0]),axis=1)
big=area>4e-5
if big.any():
    r=np.random.default_rng(0); u=r.random((big.sum(),40,2)); m=u.sum(-1)>1; u[m]=1-u[m]
    B=Tc[big]; S=np.concatenate([S,(B[:,None,0]+u[...,0:1]*(B[:,None,1]-B[:,None,0])+u[...,1:2]*(B[:,None,2]-B[:,None,0])).reshape(-1,3)])
cell=0.01; keys=np.floor(S/cell).astype(np.int64)
order=np.lexsort(keys.T[::-1]); ks=keys[order]; Ss=S[order]
uk,start,cnt=np.unique(ks,axis=0,return_index=True,return_counts=True)
H={tuple(k):(s,c) for k,s,c in zip(uk,start,cnt)}
def near(p):
    k=np.floor(p/cell).astype(int); best=1e9
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            for dz in (-1,0,1):
                e=H.get((k[0]+dx,k[1]+dy,k[2]+dz))
                if e: best=min(best,np.sqrt(((Ss[e[0]:e[0]+e[1]]-p)**2).sum(1)).min())
    return best
C=Tr.mean(1)
miss=np.array([near(c)>TOL for c in C])
# corners too: missing only if centroid and >=2 corners are off the surface
cm=np.zeros(len(Tr),int)
idx=np.where(miss)[0]
for i in idx: cm[i]=sum(near(p)>TOL for p in Tr[i])
miss=miss&(cm>=2)
ra=0.5*np.linalg.norm(np.cross(Tr[:,1]-Tr[:,0],Tr[:,2]-Tr[:,0]),axis=1)
np.save(sys.argv[1].replace('.npz','_miss.npy'),miss)
root=np.load('raw_root.npy'); uid=np.load('raw_uid.npy'); troot=root[uid[dr['tri'][:,0]]]
arm=set(int(r) for r in (1313,2030))
from collections import defaultdict
A=defaultdict(float)
for i in np.where(miss)[0]:
    x_,y_,z_=C[i]; s='R' if x_<0 else 'L'
    if troot[i] in arm: k=s+' ARM island (mail sleeve/forearm/hand)'
    elif abs(x_)>0.28 and 0.95<z_<1.95: k=s+' arm other (%s)'%('upper' if z_>1.47 else 'fore' if z_>1.24 else 'hand')
    else: k='body z%.1f'%(round(z_*5)/5)
    A[k]+=ra[i]
print('missing raw area cm2',round(ra[miss].sum()*1e4,1))
for k in sorted(A): print(f'  {k:42s} {A[k]*1e4:8.1f} cm2')

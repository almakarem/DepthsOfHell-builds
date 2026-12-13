import numpy as np, sys
r=np.load('raw.npz'); c=np.load(sys.argv[1] if len(sys.argv)>1 else 'cur.npz'); x=np.load('xf.npz')
rb=r['bnd'].reshape(-1,3)@x['R'].T+x['t']; rb=rb.reshape(-1,2,3); cb=c['bnd']
rm=rb.mean(1).astype(np.float32); cm=cb.mean(1).astype(np.float32)
# distance from each cur boundary edge midpoint to raw boundary polyline (approx by raw edge midpoints + endpoints)
RP=np.concatenate([rm,rb[:,0],rb[:,1]]).astype(np.float32)
d=np.empty(len(cm),np.float32)
for i in range(0,len(cm),500): d[i:i+500]=np.sqrt(((cm[i:i+500,None]-RP[None])**2).sum(-1).min(1))
L=np.linalg.norm(cb[:,1]-cb[:,0],axis=1)
new=d>0.004
print('cur boundary edges',len(cb),'new (not a raw border)',new.sum(),'length m',L[new].sum().round(2),'of',L.sum().round(2))
from collections import defaultdict
A=defaultdict(float)
for p,l in zip(cm[new],L[new]):
    x_,y_,z_=p; s='R' if x_<0 else 'L'
    if abs(x_)>0.28 and z_>0.95: k=s+(' upperarm' if z_>1.47 else ' forearm' if z_>1.24 else ' hand/cuff')
    else: k='body z%.1f %s'%(round(z_*5)/5, 'front' if y_<0 else 'back')
    A[k]+=l
for k in sorted(A): print(f'{k:24s} new open edge {A[k]*100:7.1f} cm')
np.save('newbnd_pts.npy',cm[new])

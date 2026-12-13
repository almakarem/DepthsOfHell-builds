import numpy as np
r=np.load('raw.npz'); c=np.load('cur.npz')
rc=r['co'].astype(np.float64); cc=c['co'].astype(np.float64)
rng=np.random.default_rng(0)
A=rc[rng.choice(len(rc),3000,replace=False)]; Bc=cc[rng.choice(len(cc),6000,replace=False)]
def nn(P,Q):
    d=np.full(len(P),1e9)
    for i in range(0,len(Q),1500):
        dd=((P[:,None,:]-Q[None,i:i+1500,:])**2).sum(-1).min(1); d=np.minimum(d,dd)
    return np.sqrt(d)
best=None
for k in range(4):
  for flip in (1,-1):
    th=k*np.pi/2; Rz=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1]])
    Rz=Rz@np.diag([flip,1,1])
    P=A@Rz.T
    s=(cc[:,2].max()-cc[:,2].min())/(rc[:,2].max()-rc[:,2].min())
    for s2 in (s, 2.262, 2.35):
        Q=P*s2; t=np.array([0,0,-Q[:,2].min()]) ; t[:2]=-(Q[:,:2].mean(0))+cc[:,:2].mean(0)
        e=np.median(nn(Q+t,Bc))
        if best is None or e<best[0]: best=(e,k,flip,s2,t,Rz)
print(best[:4])
e,k,flip,s,t,Rz=best
# refine translation + scale by small ICP (median of nn offsets)
P=A@Rz.T*s+t
for it in range(6):
    # nn indices
    idx=np.zeros(len(P),int); d=np.full(len(P),1e9)
    for i in range(0,len(Bc),1500):
        dd=((P[:,None,:]-Bc[None,i:i+1500,:])**2).sum(-1); j=dd.argmin(1); m=dd[np.arange(len(P)),j]<d
        idx[m]=j[m]+i; d[m]=dd[np.arange(len(P)),j][m]
    off=np.median(Bc[idx]-P,0); t=t+off; P=P+off
    print(it,np.median(np.sqrt(d)),off)
np.savez('xf.npz',R=Rz*s,t=t)
print('R*s',Rz*s,'t',t)

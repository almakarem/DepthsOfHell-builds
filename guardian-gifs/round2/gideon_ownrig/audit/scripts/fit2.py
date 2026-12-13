import numpy as np
r=np.load('raw.npz'); c=np.load('cur.npz'); x=np.load('xf.npz')
rc=r['co'].astype(np.float64); cc=c['co'].astype(np.float64)
rng=np.random.default_rng(1)
A0=rc[rng.choice(len(rc),4000,replace=False)]
# only legs+torso core (exclude arms/hands/cape) for the fit
Q=cc
def nnidx(P,Q):
    idx=np.zeros(len(P),int); d=np.full(len(P),1e9)
    for i in range(0,len(Q),2000):
        dd=((P[:,None,:]-Q[None,i:i+2000,:])**2).sum(-1); j=dd.argmin(1); v=dd[np.arange(len(P)),j]; m=v<d
        idx[m]=j[m]+i; d[m]=v[m]
    return idx,np.sqrt(d)
M=x['R'].copy(); t=x['t'].copy()
for it in range(10):
    P=A0@M.T+t; idx,d=nnidx(P,Q)
    sel=d<np.percentile(d,70)
    X=A0[sel]; Y=Q[idx[sel]]
    mx,my=X.mean(0),Y.mean(0); Xc,Yc=X-mx,Y-my
    U,S,Vt=np.linalg.svd(Yc.T@Xc); D=np.eye(3); D[2,2]=np.sign(np.linalg.det(U@Vt))
    Rm=U@D@Vt; s=(S*np.diag(D)).sum()/(Xc**2).sum()
    M=s*Rm; t=my-M@mx
    print(it,'median',np.median(d).round(5),'p70',np.percentile(d,70).round(5),'s',s.round(5))
np.savez('xf.npz',R=M,t=t); print(M,t)

import numpy as np, cv2, json, sys
J=dict(sh=(0.32,0.06,1.79),el=(0.47,0.07,1.47),wr=(0.565,0.01,1.24),kn=(0.60,-0.03,1.11),
       hip=(0.13,0.03,1.13),knee=(0.23,0.03,0.66),ank=(0.265,0.07,0.14))
def load(name):
    d=np.load(name+'.npz'); co=d['co'].astype(np.float64)
    if name.startswith('raw') :
        x=np.load('xf.npz'); co=co@x['R'].T+x['t']
    return co[d['tri']], d
def mir(p,side): p=np.array(p,float); p[0]*= (1 if side=='l' else -1); return p
def plane_basis(n):
    n=n/np.linalg.norm(n); a=np.array([0,-1.,0]) if abs(n[1])<0.9 else np.array([1.,0,0])
    u=np.cross(a,n); u/=np.linalg.norm(u); v=np.cross(n,u); return n,u,v
def slice_(T,c,n,R):
    n,u,v=plane_basis(n)
    d=(T-c)@n
    s=np.sign(d); m=~((s[:,0]==s[:,1])&(s[:,1]==s[:,2]))
    T=T[m]; d=d[m]; segs=[]
    for a,b in ((0,1),(1,2),(2,0)):
        da,db=d[:,a],d[:,b]; x=(da*db<0)
        t=np.where(x,da/(da-db+1e-12),0)
        P=T[:,a]+(T[:,b]-T[:,a])*t[:,None]
        segs.append((P,x))
    out=[]
    P0,P1,P2=[s[0] for s in segs]; X=np.stack([s[1] for s in segs],1)
    allP=np.stack([P0,P1,P2],1)
    for i in range(len(T)):
        pts=allP[i][X[i]]
        if len(pts)>=2: out.append(pts[:2])
    if not out: return np.zeros((0,2,2)),(n,u,v)
    S=np.array(out)-c; S2=np.stack([S@u,S@v],-1)
    keep=(np.linalg.norm(S2,axis=-1).max(1)<R); return S2[keep],(n,u,v)
def metrics(S2,R,px=0.002):
    N=int(2*R/px)+3; img=np.zeros((N,N),np.uint8)
    if len(S2)==0: return dict(n=0,enc=0,hull=0,cov=0,layers=0,rmax=0),img
    q=((S2+R)/px+1).astype(np.int32)
    for a,b in q: cv2.line(img,tuple(int(x) for x in a),tuple(int(x) for x in b),255,1)
    ff=img.copy(); mask=np.zeros((N+2,N+2),np.uint8); cv2.floodFill(ff,mask,(0,0),128)
    enc=(ff==0).sum()*px*px*1e4
    pts=q.reshape(-1,2); hull=cv2.contourArea(cv2.convexHull(pts.astype(np.float32)))*px*px*1e4
    # angular coverage around hull centroid, layers
    P=S2.reshape(-1,2); mids=S2.mean(1); P=np.concatenate([P,mids]); cen=P.mean(0)
    ang=np.arctan2(*(P-cen).T[::-1]); rr=np.linalg.norm(P-cen,axis=1)
    bins=((ang+np.pi)/(2*np.pi)*36).astype(int)%36
    cov=len(set(bins.tolist()))/36
    lay=[]
    for b in range(36):
        r=np.sort(rr[bins==b])
        if len(r)==0: lay.append(0); continue
        lay.append(1+int((np.diff(r)>0.008).sum()))
    return dict(n=len(S2),enc=round(enc,1),hull=round(hull,1),cov=round(cov,2),layers=round(float(np.median(lay)),1),rmax=round(float(rr.max()),3)),img
LIMBS={'upperarm':('sh','el',0.16),'forearm':('el','wr',0.13),'hand':('wr','kn',0.10),'thigh':('hip','knee',0.17),'shin':('knee','ank',0.14)}
if __name__=='__main__':
    res={}
    for name in ('raw','cur'):
        T,_=load(name)
        for limb,(a,b,R) in LIMBS.items():
            for side in ('l','r'):
                A=mir(J[a],side); Bp=mir(J[b],side); n=Bp-A
                for t in np.linspace(0.1,0.9,9):
                    c=A+n*t; S2,_=slice_(T,c,n,R); m,_=metrics(S2,R)
                    res[f'{name}|{limb}|{side}|{t:.1f}']=m
        # neck: horizontal
        for z in (1.88,1.92,1.96,2.0):
            S2,_=slice_(T,np.array([0,0.03,z]),np.array([0,0,1.]),0.2); m,_=metrics(S2,0.2); res[f'{name}|neck|c|{z}']=m
    json.dump(res,open('sec.json','w'),indent=0)
    for limb in LIMBS:
        print('==',limb,'  t | raw L enc/hull cov lay | raw R | cur L | cur R')
        for t in np.linspace(0.1,0.9,9):
            row=[]
            for name in ('raw','cur'):
                for side in ('l','r'):
                    m=res[f'{name}|{limb}|{side}|{t:.1f}']; row.append(f"{m['enc']:6.1f}/{m['hull']:6.1f} {m['cov']:.2f} {m['layers']:.0f}")
            print(f'{t:.1f} | '+' | '.join(row))
    for k,v in res.items():
        if 'neck' in k: print(k,v)

# gauntlet3d.py IN.glb(fix3: restored arm + sleeve) OUT.glb : REAL plate gauntlets on the CC0 hands (finger rig unchanged):
# 3 lames per finger (+ thumb) each rigid on its own finger bone and overlapping the next, a domed metacarpal plate with
# knuckle studs (geometry) on the hand bone, a flared cuff over the vambrace end, a thickened leather palm.
# Plates = offset shells of the hand's dorsal surface (outer + inner skin + side walls); new primitive, material gideon_gauntlet.
import sys, os, numpy as np, cv2
from glb import *
inp,out=sys.argv[1:3]; js,b=read(inp)
p=js['meshes'][0]['primitives'][1]
P=acc(js,b,p['attributes']['POSITION']).astype(np.float64); N=acc(js,b,p['attributes']['NORMAL']).astype(np.float64)
UV=acc(js,b,p['attributes']['TEXCOORD_0']); I=acc(js,b,p['indices']).reshape(-1,3).astype(np.int64)
Jt=acc(js,b,p['attributes']['JOINTS_0']).astype(int); Wt=acc(js,b,p['attributes']['WEIGHTS_0']); dj=Jt[np.arange(len(Jt)),Wt.argmax(1)]
sk=js['skins'][0]; IBM=acc(js,b,sk['inverseBindMatrices']).reshape(-1,4,4)
names=[js['nodes'][j]['name'] for j in sk['joints']]; idx={n:k for k,n in enumerate(names)}
H={k:np.linalg.inv(IBM[k].T)[:3,3] for k in range(len(names))}
key=np.round(P/1e-6).astype(np.int64); _,wid=np.unique(key,axis=0,return_inverse=True); wid=wid.ravel()
def wnorm(V,T):
    fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); kk=np.round(V/1e-6).astype(np.int64); _,w=np.unique(kk,axis=0,return_inverse=True); w=w.ravel()
    A=np.zeros((w.max()+1,3))
    for j in range(3): np.add.at(A,w[T[:,j]],fn)
    n=A[w]; return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
# dorsal factor per hand
dors=np.zeros(len(P))
for sg in (-1,1):
    m=np.sign(P[:,0])==sg; D=N[m&(UV[:,0]<0.5)].mean(0); D/=np.linalg.norm(D); dors[m]=N[m]@D
PL=[]   # (tri mask, joint, offset, thick, dome fn)
for sd in 'lr':
    m_s=np.sign(P[:,0])==(1 if sd=='l' else -1)
    h=H[idx['hand.'+sd]]; k1=H[idx['middle_1.'+sd]]; ax=(k1-h); L=np.linalg.norm(ax); ax/=L
    th=((P-h)@ax)/L
    for f in ('index','middle','ring','pinky','thumb'):
        fb=[idx[f'{f}_{n}.{sd}'] for n in (1,2,3)]
        fin=np.isin(dj,fb)
        for n in (1,2,3):
            a=H[fb[n-1]]; c=H[fb[n]] if n<3 else a+(a-H[fb[1]])*0.85
            sa=c-a; Ls=np.linalg.norm(sa); sa/=Ls; t=((P-a)@sa)/Ls
            lo=-0.40 if n>1 else (-0.05 if f!='thumb' else -0.2)
            vm=m_s&fin&(t>lo)&(t<1.08)&(dors>0.15)
            PL.append((vm[I].all(1),fb[n-1],0.0022+0.0007*(3-n),0.0013,None))
    # metacarpal plate: back of the hand up to the knuckles, domed
    vm=m_s&(th>-0.02)&(th<1.0)&(dors>0.3)&~np.isin(dj,[idx[f'thumb_{n}.{sd}'] for n in (1,2,3)])
    PL.append((vm[I].all(1),idx['hand.'+sd],0.0035,0.0018,(h,ax,L)))
gV=[];gN=[];gI=[];gJ=[];base=0
def shell(tm,joint,off,thick,dome):
    global base
    T=I[tm]
    if len(T)==0: return
    vs=np.unique(T); rm=-np.ones(len(P),int); rm[vs]=np.arange(len(vs)); T2=rm[T]
    n=N[vs]; o=np.full(len(vs),off)
    if dome is not None:
        h,ax,L=dome; th=((P[vs]-h)@ax)/L; o=o+0.004*np.sin(np.pi*np.clip(th,0,1))*np.clip(dors[vs],0,1)
    Vo=P[vs]+n*o[:,None]; Vi=P[vs]+n*(o-thick)[:,None]
    nv=len(vs); V=np.concatenate([Vo,Vi]); TT=[T2, T2[:,::-1]+nv]
    # side walls on the boundary
    e=np.concatenate([T2[:,[0,1]],T2[:,[1,2]],T2[:,[2,0]]]); es=np.sort(e,1); u,c=np.unique(es,axis=0,return_counts=True)
    bset=set(map(tuple,u[c==1]))
    for a_,b_ in e:
        if tuple(sorted((a_,b_))) in bset: TT.append(np.array([[a_,b_+nv,b_],[a_,a_+nv,b_+nv]]))
    TT=np.concatenate(TT)
    gV.append(V); gI.append(TT+base); gJ.append(np.full(len(V),joint)); base+=len(V)
for pl in PL: shell(*pl)
# knuckle studs (domes) on the ridge + cuff ring, rigid on the hand bone
def dome(c,nrm,r,joint):
    global base
    nrm=nrm/np.linalg.norm(nrm); u=np.cross(nrm,[0.3,0.5,0.8]); u/=np.linalg.norm(u); v=np.cross(nrm,u)
    V=[c+nrm*r*0.9]; T=[]
    for ring,(rr,hh) in enumerate(((0.75,0.55),(1.0,0.0))):
        for k in range(8):
            a=2*np.pi*k/8; V.append(c+r*rr*(np.cos(a)*u+np.sin(a)*v)+nrm*r*hh*0.9-nrm*0.001*(ring))
    for k in range(8):
        k2=(k+1)%8; T+= [(0,1+k,1+k2),(1+k,9+k,9+k2),(1+k,9+k2,1+k2)]
    gV.append(np.array(V)); gI.append(np.array(T)+base); gJ.append(np.full(len(V),joint)); base+=len(V)
for sd in 'lr':
    m_s=np.sign(P[:,0])==(1 if sd=='l' else -1)
    D=N[m_s&(UV[:,0]<0.5)].mean(0); D/=np.linalg.norm(D)
    hj=idx['hand.'+sd]; h=H[hj]; k1=H[idx['middle_1.'+sd]]; ax=(k1-h)/np.linalg.norm(k1-h)
    for f in ('index','middle','ring','pinky'):
        kn=H[idx[f'{f}_1.{sd}']]
        d=np.max((P[m_s]-kn)@D*(np.linalg.norm((P[m_s]-kn)-np.outer((P[m_s]-kn)@D,D),axis=1)<0.012)) if True else 0.02
        dome(kn+D*(d+0.0055)-ax*0.004,D,0.0045,hj)
    # flared cuff: rings around the hand axis from 3 cm up the forearm to 2.5 cm onto the hand
    Q=P[m_s]; s=(Q-h)@ax; sel=(s>0.0)&(s<0.03); C0=Q[sel].mean(0)-ax*((Q[sel]-h)@ax).mean()
    u=D; v=np.cross(ax,u); NS=28
    ang=2*np.pi*np.arange(NS)/NS; R=np.zeros(NS)
    rel=Q[sel]-C0; ru=rel@u; rv=rel@v; aa=np.arctan2(rv,ru); rr=np.hypot(ru,rv)
    for k in range(NS):
        d_=np.abs((aa-ang[k]+np.pi)%(2*np.pi)-np.pi)<np.pi/NS*1.5
        R[k]=rr[d_].max() if d_.any() else np.nan
    R=np.interp(np.arange(NS),np.where(~np.isnan(R))[0],R[~np.isnan(R)],period=NS)
    R=np.convolve(np.tile(R,3),np.ones(5)/5,'same')[NS:2*NS]
    rings=[(-0.022,0.030),(0.0,0.018),(0.02,0.009),(0.036,0.005)]
    V=[];T=[]
    for si,(sz,ex) in enumerate(rings):
        for k in range(NS): V.append(C0+ax*sz+(R[k]+ex)*(np.cos(ang[k])*u+np.sin(ang[k])*v))
    for si,(sz,ex) in enumerate(rings):
        for k in range(NS): V.append(C0+ax*sz+(R[k]+ex-0.002)*(np.cos(ang[k])*u+np.sin(ang[k])*v))
    nr=len(rings); off2=nr*NS
    for si in range(nr-1):
        for k in range(NS):
            a_=si*NS+k; b_=si*NS+(k+1)%NS; c_=a_+NS; d_=b_+NS
            T+=[(a_,b_,d_),(a_,d_,c_),(a_+off2,d_+off2,b_+off2),(a_+off2,c_+off2,d_+off2)]
    for si in (0,nr-1):
        for k in range(NS):
            a_=si*NS+k; b_=si*NS+(k+1)%NS; T+=[(a_,b_+off2,b_),(a_,a_+off2,b_+off2)]
    V=np.array(V); T=np.array(T)
    fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); cc=V[T].mean(1)-C0; rad=cc-np.outer(cc@ax,ax)
    outer=T.max(1)<off2
    flip=((np.einsum('ij,ij->i',fn,rad)<0)&outer)|((np.einsum('ij,ij->i',fn,rad)>0)&(T.min(1)>=off2))
    T[flip]=T[flip][:,::-1]
    gV.append(V); gI.append(T+base); gJ.append(np.full(len(V),hj)); base+=len(V)
    for k in range(0,NS,4): dome(C0+ax*(-0.012)+(R[k]+0.012)*(np.cos(ang[k])*u+np.sin(ang[k])*v),np.cos(ang[k])*u+np.sin(ang[k])*v,0.003,hj)
V=np.concatenate(gV); T=np.concatenate(gI); JJ=np.concatenate(gJ)
NV=wnorm(V,T)
# UVs into the steel strip (v 0.005..0.145) of the gauntlet texture: planar, continuous
c=V.mean(0); a1=np.array([0.7,0.0,0.7]); a2=np.array([0,1.0,0])
uu=(V-c)@a1; vv=(V-c)@a2
UVp=np.stack([0.03+0.94*(uu-uu.min())/np.ptp(uu),0.01+0.13*(vv-vv.min())/np.ptp(vv)],1)
# texture: leather hand (dark, grain kept) + brushed steel strip from his armour's tone
old=cv2.imread('hands.png')[...,::-1].astype(np.float32)/255; S=1024; old=cv2.resize(old,(S,S))
g=old.mean(2); g=g/g.mean()
img=np.ones((S,S,3),np.float32)*np.array([0.17,0.14,0.12])*(0.85+0.15*g)[...,None]
rng=np.random.default_rng(5); nz=cv2.GaussianBlur(rng.random((S,S)).astype(np.float32),(0,0),3); br=cv2.GaussianBlur(rng.random((S,S)).astype(np.float32),(31,1),0)
steel=np.array([0.56,0.56,0.55])*(0.88+0.12*(nz-0.5)*4+0.1*(br-0.5)*4)[...,None]
y1=int(0.155*S); img[:y1]=np.clip(steel[:y1],0,1)
png=cv2.imencode('.png',np.clip(img[...,::-1]*255,0,255).astype(np.uint8))[1].tobytes(); cv2.imwrite('g3d_tex.png',np.clip(img[...,::-1]*255,0,255).astype(np.uint8))
# leather palm thickness: palm side out 2 mm
P2=P+N*(np.clip(-dors,0,1)*0.002)[:,None]
def add(arr,ctype,typ,target=34962,minmax=False):
    global b
    arr=np.ascontiguousarray(arr.astype(CT[ctype]))
    while len(b)%4: b+=b'\0'
    o=len(b); b+=arr.tobytes(); bv={'buffer':0,'byteOffset':o,'byteLength':arr.nbytes}
    if target: bv['target']=target
    js['bufferViews'].append(bv)
    a={'bufferView':len(js['bufferViews'])-1,'componentType':ctype,'count':int(arr.shape[0] if typ!='SCALAR' else arr.size),'type':typ}
    if minmax: a['min']=arr.min(0).tolist(); a['max']=arr.max(0).tolist()
    js['accessors'].append(a); return len(js['accessors'])-1
p['attributes']['POSITION']=add(P2,5126,'VEC3',minmax=True); p['attributes']['NORMAL']=add(wnorm(P2,I),5126,'VEC3')
while len(b)%4: b+=b'\0'
o=len(b); b+=png; js['bufferViews'].append({'buffer':0,'byteOffset':o,'byteLength':len(png)})
im=[i for i in js['images'] if i.get('name')=='malakar_hands'][0]; im['bufferView']=len(js['bufferViews'])-1; im['mimeType']='image/png'; im['name']='gideon_gauntlet'
mat=js['materials'][1]; mat['name']='gideon_gauntlet'; pb=mat.setdefault('pbrMetallicRoughness',{}); pb['metallicFactor']=0.45; pb['roughnessFactor']=0.55
J8=np.zeros((len(V),4),np.uint8); J8[:,0]=JJ; W8=np.zeros((len(V),4),np.float32); W8[:,0]=1
Z=np.zeros((len(V),4))
attr={'POSITION':add(V,5126,'VEC3',minmax=True),'NORMAL':add(NV,5126,'VEC3'),'TEXCOORD_0':add(UVp,5126,'VEC2'),
      'JOINTS_0':add(J8,5121,'VEC4'),'JOINTS_1':add(Z,5121,'VEC4'),'WEIGHTS_0':add(W8,5126,'VEC4'),'WEIGHTS_1':add(Z,5126,'VEC4')}
js['meshes'][0]['primitives'].append({'attributes':attr,'indices':add(T.ravel().astype(np.uint32),5125,'SCALAR',target=34963),'material':1,'mode':4})
write(out,js,b); print('WROTE',out,'plate verts',len(V),'tris',len(T))

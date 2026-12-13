# restore.py CUR.glb RAW.glb OUT.glb : put back the Tripo arm shells (mail sleeve + forearm under the vambrace) that
# rig_a.replace_hands deleted as a 'loose piece', as a 3rd primitive (material 0, raw UVs = same atlas), skinned from
# the nearest kept arm vertices (k-NN, inverse distance) + weight smoothing over the restored shell.
import sys, numpy as np, json, os
from glb import *
cur,raw,out=sys.argv[1:4]
CUT=float(os.environ.get('CUT','0.03'))   # keep shell up to this far past the wrist joint (the kept cuff covers it)
K=int(os.environ.get('KNN','8')); SM=int(os.environ.get('SMOOTH','6'))
js,b=read(cur); jr,br=read(raw)
X=np.load('xf.npz'); M=X['R']; t=X['t']; s=np.cbrt(abs(np.linalg.det(M)))
def g2b(p): return np.stack([p[:,0],-p[:,2],p[:,1]],1)
def b2g(p): return np.stack([p[:,0],p[:,2],-p[:,1]],1)
pr=jr['meshes'][0]['primitives'][0]
RP=acc(jr,br,pr['attributes']['POSITION']).astype(np.float64); RN=acc(jr,br,pr['attributes']['NORMAL']).astype(np.float64)
RUV=acc(jr,br,pr['attributes']['TEXCOORD_0']); RI=acc(jr,br,pr['indices']).reshape(-1,3).astype(np.int64)
Pb=g2b(RP)@M.T+t; Nb=g2b(RN)@(M/s).T
uid=np.load('raw_uid.npy'); root=np.load('raw_root.npy')
vroot=root[uid]
# the two arm islands
roots,cnt=np.unique(root,return_counts=True)
arm_roots=[]
for r_,c_ in zip(roots,cnt):
    if c_<500: continue
    m=vroot==r_; c=Pb[m].mean(0)
    if abs(c[0])>0.4 and 1.1<c[2]<1.4: arm_roots.append((r_, 'r' if c[0]<0 else 'l', c_))
print('arm islands',arm_roots)
p0=js['meshes'][0]['primitives'][0]
CP=g2b(acc(js,b,p0['attributes']['POSITION']).astype(np.float64)); CN=g2b(acc(js,b,p0['attributes']['NORMAL']).astype(np.float64))
J=np.concatenate([acc(js,b,p0['attributes']['JOINTS_0']),acc(js,b,p0['attributes']['JOINTS_1'])],1).astype(np.int64)
Wt=np.concatenate([acc(js,b,p0['attributes']['WEIGHTS_0']),acc(js,b,p0['attributes']['WEIGHTS_1'])],1).astype(np.float64)
NJ=len(js['skins'][0]['joints']); Wd=np.zeros((len(CP),NJ)); np.add.at(Wd,(np.repeat(np.arange(len(CP)),8),J.ravel()),Wt.ravel())
p1=js['meshes'][0]['primitives'][1]; HP=g2b(acc(js,b,p1['attributes']['POSITION']).astype(np.float64))
allC=np.concatenate([CP,HP]).astype(np.float32)
def nnd(P,Q):
    d=np.empty(len(P),np.float32); j=np.empty(len(P),np.int64)
    for i in range(0,len(P),300):
        dd=((P[i:i+300,None,:]-Q[None])**2).sum(-1); j[i:i+300]=dd.argmin(1); d[i:i+300]=np.sqrt(dd[np.arange(len(dd)),j[i:i+300]])
    return d,j
JO={'r':(-0.47,0.07,1.47,-0.565,0.01,1.24),'l':(0.47,0.07,1.47,0.565,0.01,1.24)}
SIDEJ={'l':set(range(13,39)),'r':set(range(39,65))}
keep_tri=np.zeros(len(RI),bool); side_of_v={}
MISS=np.load(os.environ.get('MISS','cur_miss.npy'))
troot=root[uid[RI[:,0]]]
C=Pb[RI].mean(1)
for side in 'lr':
    sx=-1 if side=='r' else 1
    E=np.array(JO[side][:3]); Wr=np.array(JO[side][3:]); ax=(Wr-E)/np.linalg.norm(Wr-E)
    sax=(Pb-Wr)@ax
    # the deleted arm shell (cut just past the wrist: the CC0 hand + kept cuff take over there) and the small
    # arm pieces deleted with it (inner vambrace plate etc.)
    inarm=(C[:,0]*sx>0.28)&(C[:,2]>0.95)&(C[:,2]<1.95)
    tri_in=MISS & inarm & (sax[RI].max(1)<CUT)
    keep_tri|=tri_in
    for v in np.unique(RI[tri_in]): side_of_v[v]=side
ti=np.where(keep_tri)[0]
print('restored triangles',len(ti),'islands',np.unique(troot[ti],return_counts=True))
vs=np.unique(RI[ti]); remap=-np.ones(len(Pb),np.int64); remap[vs]=np.arange(len(vs))
NP=Pb[vs].copy(); NN=Nb[vs]/np.linalg.norm(Nb[vs],axis=1,keepdims=True); NUV=RUV[vs].copy(); NI=remap[RI[ti]]
# seam snap: a restored vertex within 1 mm of a kept vertex takes its position and normal
d,j=nnd(NP.astype(np.float32),CP.astype(np.float32)); sn=d<0.001; NP[sn]=CP[j[sn]]; NN[sn]=CN[j[sn]]
print('seam-snapped vertices',sn.sum(),'of',len(NP))
# weights: k nearest kept vertices of the same arm (their dominant joint in that arm's chain)
dom=Wd.argmax(1); NW=np.zeros((len(NP),NJ))
for side in 'lr':
    mv=np.array([side_of_v[v]==side for v in vs]); 
    if not mv.any(): continue
    cand=np.where(np.isin(dom,list(SIDEJ[side])))[0]; Q=CP[cand].astype(np.float32)
    idx=np.where(mv)[0]
    for i in range(0,len(idx),300):
        ii=idx[i:i+300]; dd=np.sqrt(((NP[ii,None,:].astype(np.float32)-Q[None])**2).sum(-1))
        kk=np.argsort(dd,1)[:,:K]; dk=np.take_along_axis(dd,kk,1); w=1/np.maximum(dk,0.003)**2; w/=w.sum(1,keepdims=True)
        NW[ii]=np.einsum('nk,nkj->nj',w,Wd[cand][kk])
# smooth over the restored shell's edges (seam-snapped vertices stay as their kept twin)
nb=[set() for _ in range(len(NP))]
for a,b_,c in NI: nb[a]|={b_,c}; nb[b_]|={a,c}; nb[c]|={a,b_}
# weld coincident (uv-split) vertices for smoothing
key=np.round(NP/1e-5).astype(np.int64); _,wid=np.unique(key,axis=0,return_inverse=True); wid=wid.ravel()
for it in range(SM):
    G=np.zeros((wid.max()+1,NJ)); np.add.at(G,wid,NW); cntw=np.bincount(wid)[:,None]; G/=cntw
    A=G[wid]; NW2=NW.copy()
    for v in range(len(NP)):
        if sn[v]: continue
        nbv=list(nb[v]); NW2[v]=0.5*A[v]+0.5*A[nbv].mean(0)
    NW=NW2
for v in np.where(sn)[0]: NW[v]=Wd[j[v]]
# top 8, normalise
top=np.argsort(-NW,1)[:,:8]; tw=np.take_along_axis(NW,top,1); tw[tw<1e-4]=0; tw/=tw.sum(1,keepdims=True)
top[tw==0]=0
print('weights: max joints used',(tw>0).sum(1).max(), 'dominant joints',np.unique(top[:,0],return_counts=True))
# append a primitive
def add(arr,ctype,typ,target=34962,minmax=False):
    global b
    arr=np.ascontiguousarray(arr.astype(CT[ctype]))
    while len(b)%4: b+=b'\0'
    off=len(b); b+=arr.tobytes()
    bv={'buffer':0,'byteOffset':off,'byteLength':arr.nbytes}
    if target: bv['target']=target
    js['bufferViews'].append(bv)
    a={'bufferView':len(js['bufferViews'])-1,'componentType':ctype,'count':int(arr.shape[0] if typ!='SCALAR' else arr.size),'type':typ}
    if minmax: a['min']=arr.min(0).tolist(); a['max']=arr.max(0).tolist()
    js['accessors'].append(a); return len(js['accessors'])-1
attr={'POSITION':add(b2g(NP),5126,'VEC3',minmax=True),'NORMAL':add(b2g(NN),5126,'VEC3'),'TEXCOORD_0':add(NUV,5126,'VEC2'),
      'JOINTS_0':add(top[:,:4],5121,'VEC4'),'JOINTS_1':add(top[:,4:],5121,'VEC4'),'WEIGHTS_0':add(tw[:,:4],5126,'VEC4'),'WEIGHTS_1':add(tw[:,4:],5126,'VEC4')}
ind=add(NI.ravel().astype(np.uint32) if len(NP)>65535 else NI.ravel().astype(np.uint16),5125 if len(NP)>65535 else 5123,'SCALAR',target=34963)
js['meshes'][0]['primitives'].append({'attributes':attr,'indices':ind,'material':0,'mode':4})
write(out,js,b)
np.savez('restored.npz',P=NP,I=NI,side=np.array([side_of_v[v] for v in vs]))
print('WROTE',out,'new verts',len(NP),'tris',len(NI))

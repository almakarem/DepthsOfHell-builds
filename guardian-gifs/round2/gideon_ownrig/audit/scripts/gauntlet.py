# gauntlet.py IN.glb OUT.glb : plate the CC0 hands as steel gauntlets: the back of the hand and the fingers get
# overlapping lames (geometry: outward steps along each finger bone / 3 lames on the hand back) and a steel paint with
# dark lame gaps and rivets; the palm becomes dark leather. Finger bones, weights and UVs unchanged.
import sys, os, numpy as np, cv2
from glb import *
inp,out=sys.argv[1:3]
js,b=read(inp)
p=js['meshes'][0]['primitives'][1]
P=acc(js,b,p['attributes']['POSITION']).astype(np.float64); N=acc(js,b,p['attributes']['NORMAL']).astype(np.float64)
UV=acc(js,b,p['attributes']['TEXCOORD_0']); I=acc(js,b,p['indices']).reshape(-1,3).astype(np.int64)
Jt=acc(js,b,p['attributes']['JOINTS_0']).astype(int); Wt=acc(js,b,p['attributes']['WEIGHTS_0'])
dj=Jt[np.arange(len(Jt)),Wt.argmax(1)]
sk=js['skins'][0]; IBM=acc(js,b,sk['inverseBindMatrices']).reshape(-1,4,4)
heads={}
for k,j in enumerate(sk['joints']):
    Mw=np.linalg.inv(IBM[k].T); heads[k]=Mw[:3,3]
names=[js['nodes'][j]['name'] for j in sk['joints']]; idx={n:k for k,n in enumerate(names)}
child={}
for k,j in enumerate(sk['joints']):
    for c in js['nodes'][j].get('children',[]):
        if c in sk['joints']: child.setdefault(k,[]).append(sk['joints'].index(c))
def seg(k):
    n=names[k]; s=n[-1]
    if n.startswith(('index','middle','ring','pinky','thumb')):
        f,num=n[:-2].split('_'); num=int(num)
        if num<3: return heads[k],heads[idx[f'{f}_{num+1}.{s}']]
        a=heads[idx[f'{f}_2.{s}']]; h=heads[k]; return h,h+(h-a)*0.8
    if n.startswith('hand'):
        return heads[k],heads[idx[f'middle_1.{s}']]
    if n.startswith('wrist'):
        return heads[k],heads[idx[f'hand.{s}']]
    return None
# along-bone phase
ph=np.zeros(len(P)); nl=np.ones(len(P))
for k in np.unique(dj):
    sg=seg(k); m=dj==k
    if sg is None: continue
    a,c=sg; ax=c-a; L=np.linalg.norm(ax); ax/=L
    t=np.clip(((P[m]-a)@ax)/L,0,0.999)
    n=3 if names[k].startswith('hand') else 1
    ph[m]=(t*n)%1.0; nl[m]=n
# hand back: phase from the projection on the hand axis (wrist -> middle knuckle) for EVERY vertex short of the knuckles,
# so the lame gaps run straight across the back of the hand instead of following the dominant-bone borders
for sd in 'lr':
    h=heads[idx[f'hand.{sd}']]; k1=heads[idx[f'middle_1.{sd}']]; ax=k1-h; L=np.linalg.norm(ax); ax/=L
    m=np.sign(P[:,0])==(1 if sd=='l' else -1)
    th=((P-h)@ax)/L
    fing=np.isin(dj,[idx[f'{f}_{n}.{sd}'] for f in ('index','middle','ring','pinky') for n in (1,2,3)])
    back=m&(th>-0.05)&(th<0.97)&~np.isin(dj,[idx[f'thumb_{n}.{sd}'] for n in (1,2,3)])
    back&=~(fing&(th>0.85))
    ph[back]=(np.clip(th[back],0,0.999)*3)%1.0
# dorsal factor: per hand, dorsal dir = mean normal of the UV left half (checked: faces away from the palm/hand slot)
dors=np.zeros(len(P))
for sgn in (-1,1):
    m=np.sign(P[:,0])==sgn
    D=N[m&(UV[:,0]<0.5)].mean(0); D/=np.linalg.norm(D)
    dors[m]=np.clip((N[m]@D)*1.6+0.15,0,1)
isw=np.isin(dj,[idx['wrist.l'],idx['wrist.r']])
H=float(os.environ.get('LAME','0.0022')); BASE=float(os.environ.get('BASEOFF','0.0018'))
# sawtooth step: rises along the bone, drops at the lame edge (overlapping plates)
saw=np.where(ph<0.85,ph/0.85,1-(ph-0.85)/0.15)
disp=dors*(BASE+H*saw)*(~isw)
P2=P+N*disp[:,None]
# normals recomputed (welded by position)
key=np.round(P/1e-6).astype(np.int64); _,wid=np.unique(key,axis=0,return_inverse=True); wid=wid.ravel()
fn=np.cross(P2[I[:,1]]-P2[I[:,0]],P2[I[:,2]]-P2[I[:,0]])
Nw=np.zeros((wid.max()+1,3))
for j in range(3): np.add.at(Nw,wid[I[:,j]],fn)
N2=Nw[wid]; N2/=np.maximum(np.linalg.norm(N2,axis=1,keepdims=True),1e-12)
# paint
S=1024; img=np.zeros((S,S,3),np.float32); cnt=np.zeros((S,S),np.float32)
steel=np.array([0.50,0.50,0.49]); leather=np.array([0.20,0.165,0.14]); gap=np.array([0.10,0.10,0.10])
col=np.zeros((len(P),3))
for v in range(len(P)):
    c=steel*(0.86+0.22*saw[v])
    if ph[v]>0.86 and not isw[v]: c=gap
    col[v]=leather*(1-dors[v])+c*dors[v]
old=cv2.imread('hands.png')[...,::-1].astype(np.float32)/255
old=cv2.resize(old,(S,S)); tex=(old/np.maximum(old.mean(),1e-3))  # keep the old texture's grain
out_img=np.zeros((S,S,3),np.float32); wsum=np.zeros((S,S),np.float32)
# gouraud raster of the per-vertex paint in UV space (per-vertex value: lame phase -> gap line drawn per pixel)
pv=np.concatenate([col,ph[:,None],dors[:,None],isw[:,None].astype(float),np.cos(2*np.pi*ph)[:,None],np.sin(2*np.pi*ph)[:,None]],1)
for t in I:
    q=UV[t]*S; x0,y0=np.floor(q.min(0)).astype(int); x1,y1=np.ceil(q.max(0)).astype(int)
    xs,ys=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); X=np.stack([xs.ravel()+0.5,ys.ravel()+0.5],1)
    T_=np.array([[q[0,0]-q[2,0],q[1,0]-q[2,0]],[q[0,1]-q[2,1],q[1,1]-q[2,1]]])
    if abs(np.linalg.det(T_))<1e-9: continue
    l=np.linalg.solve(T_,(X-q[2]).T).T; l=np.concatenate([l,1-l.sum(1,keepdims=True)],1)
    ok=(l>=-0.02).all(1)&(xs.ravel()>=0)&(ys.ravel()>=0)&(xs.ravel()<S)&(ys.ravel()<S)
    if not ok.any(): continue
    v=l[ok]@pv[t]; c=v[:,:3]
    # phase wraps at the lame edge: use the nearest corner's phase when the corners straddle the wrap
    v[:,3]=(np.arctan2(v[:,7],v[:,6])/(2*np.pi))%1.0
    g=((v[:,3]>0.90)|(v[:,3]<0.02))&(v[:,5]<0.5)
    c[g]=c[g]*(1-v[g,4:5])+gap*v[g,4:5]
    out_img[ys.ravel()[ok],xs.ravel()[ok]]=c
img=out_img
# soften, keep grain, dilate past the UV borders
mask=(img.sum(2)>0).astype(np.uint8)
img=cv2.GaussianBlur(img,(0,0),1.2); mb=cv2.GaussianBlur(mask.astype(np.float32),(0,0),1.2)
img=img/np.maximum(mb,1e-3)[...,None]*mask[...,None]
grain=cv2.GaussianBlur(tex.mean(2),(0,0),1.0); img*= (0.85+0.15*grain)[...,None]
for _ in range(12):
    dil=cv2.dilate(img,np.ones((3,3),np.uint8)); m2=cv2.dilate(mask,np.ones((3,3),np.uint8)); img=np.where(mask[...,None]>0,img,dil); mask=m2
# rivets: one per lame on the dorsal centre of the hand back and the first phalanges
for v in np.where((dors>0.9)&(ph>0.6)&(ph<0.66))[0][::25]:
    u=UV[v]; cv2.circle(img,(int(u[0]*S),int(u[1]*S)),3,(0.72,0.72,0.70),-1); cv2.circle(img,(int(u[0]*S),int(u[1]*S)),3,(0.15,0.15,0.15),1)
png=cv2.imencode('.png',np.clip(img[...,::-1]*255,0,255).astype(np.uint8))[1].tobytes()
cv2.imwrite('gauntlet_tex.png',np.clip(img[...,::-1]*255,0,255).astype(np.uint8))
def add(arr,ctype,typ,target=34962,minmax=False):
    global b
    arr=np.ascontiguousarray(arr.astype(CT[ctype]))
    while len(b)%4: b+=b'\0'
    o=len(b); b+=arr.tobytes(); bv={'buffer':0,'byteOffset':o,'byteLength':arr.nbytes}
    if target: bv['target']=target
    js['bufferViews'].append(bv)
    a={'bufferView':len(js['bufferViews'])-1,'componentType':ctype,'count':int(arr.shape[0]),'type':typ}
    if minmax: a['min']=arr.min(0).tolist(); a['max']=arr.max(0).tolist()
    js['accessors'].append(a); return len(js['accessors'])-1
p['attributes']['POSITION']=add(P2,5126,'VEC3',minmax=True); p['attributes']['NORMAL']=add(N2,5126,'VEC3')
while len(b)%4: b+=b'\0'
o=len(b); b+=png; js['bufferViews'].append({'buffer':0,'byteOffset':o,'byteLength':len(png)})
im=[i for i in js['images'] if i.get('name')=='malakar_hands'][0]; im['bufferView']=len(js['bufferViews'])-1; im['mimeType']='image/png'
im['name']='gideon_gauntlet'
mat=js['materials'][1]; mat['name']='gideon_gauntlet'; pb=mat.setdefault('pbrMetallicRoughness',{}); pb['metallicFactor']=0.45; pb['roughnessFactor']=0.55
write(out,js,b); print('WROTE',out,'max disp mm',round(disp.max()*1000,2),'dorsal verts',(dors>0.5).sum())

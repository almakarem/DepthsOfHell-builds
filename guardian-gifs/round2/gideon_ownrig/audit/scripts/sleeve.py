# sleeve.py IN.glb OUT.glb : a closed inner sleeve (dark mail) inside each arm's armour, shoulder -> wrist,
# radius fitted per ring/angle just inside the innermost arm-shell surface (open sides interpolated around the ring),
# skinned from the nearest arm vertices (k-NN) + ring smoothing; own material + tiling mail texture.
import sys, os, numpy as np, cv2
from glb import *
from sec import slice_, plane_basis
inp,out=sys.argv[1:3]
js,b=read(inp)
def g2b(p): return np.stack([p[:,0],-p[:,2],p[:,1]],1)
def b2g(p): return np.stack([p[:,0],p[:,2],-p[:,1]],1)
NJ=len(js['skins'][0]['joints'])
Ps=[];Ts=[];Ws=[];off=0
for k,p in enumerate(js['meshes'][0]['primitives']):
    if p.get('material')!=0: continue
    P=g2b(acc(js,b,p['attributes']['POSITION']).astype(np.float64)); I=acc(js,b,p['indices']).reshape(-1,3).astype(np.int64)
    Jt=np.concatenate([acc(js,b,p['attributes']['JOINTS_0']),acc(js,b,p['attributes']['JOINTS_1'])],1).astype(np.int64)
    Wt=np.concatenate([acc(js,b,p['attributes']['WEIGHTS_0']),acc(js,b,p['attributes']['WEIGHTS_1'])],1).astype(np.float64)
    Wd=np.zeros((len(P),NJ)); np.add.at(Wd,(np.repeat(np.arange(len(P)),8),Jt.ravel()),Wt.ravel())
    Ps.append(P);Ts.append(I+off);Ws.append(Wd);off+=len(P)
P=np.concatenate(Ps);T=np.concatenate(Ts);Wd=np.concatenate(Ws); dom=Wd.argmax(1)
SIDEJ={'l':list(range(13,39)),'r':list(range(39,65))}
J=dict(sh=(0.32,0.06,1.79),el=(0.47,0.07,1.47),wr=(0.565,0.01,1.24))
NSEG=int(os.environ.get('NSEG','20')); STEP=0.015; IN=float(os.environ.get('INSET','0.005'))
RMIN,RMAX=0.032,float(os.environ.get('RMAX','0.072'))
T0=float(os.environ.get('T0','0.10')); WEXT=float(os.environ.get('WEXT','0.015'))
allV=[];allI=[];allUV=[];allW=[];allN=[]; base=0
for side in 'lr':
    sx=1 if side=='l' else -1
    S=np.array(J['sh'])*[sx,1,1]; E=np.array(J['el'])*[sx,1,1]; Wr=np.array(J['wr'])*[sx,1,1]
    d1=(E-S)/np.linalg.norm(E-S); d2=(Wr-E)/np.linalg.norm(Wr-E)
    L1=np.linalg.norm(E-S); L2=np.linalg.norm(Wr-E)+WEXT
    sv=np.arange(T0*L1,L1+L2+1e-6,STEP); sv[-1]=L1+L2
    armv=np.isin(dom,SIDEJ[side]); tri_arm=armv[T].sum(1)>=2
    Tarm=P[T[tri_arm]]
    rings=[];frames=[]
    ref=np.array([0,-1.0,0])
    for s_ in sv:
        if s_<=L1: c=S+d1*s_
        else: c=E+d2*(s_-L1)
        # tangent blended over +-4 cm around the elbow
        w=np.clip((s_-(L1-0.04))/0.08,0,1); n=(1-w)*d1+w*d2; n/=np.linalg.norm(n)
        u=np.cross(ref,n); u/=np.linalg.norm(u); v=np.cross(n,u)
        # radius per angle: innermost arm-shell hit
        nn_,uu,vv=plane_basis(n)
        Sg,_=slice_(Tarm,c,n,0.16)
        ang=2*np.pi*np.arange(NSEG)/NSEG
        r=np.full(NSEG,np.nan)
        dirs=np.stack([np.cos(ang),np.sin(ang)],1)  # in (u,v) of this ring
        # convert segments to this ring's (u,v)
        if len(Sg):
            S3=Sg[...,0:1]*uu+Sg[...,1:2]*vv
            Q=np.stack([S3@u,S3@v],-1)
            p0=Q[:,0];p1=Q[:,1];e=p1-p0
            for k,dv in enumerate(dirs):
                den=dv[0]*e[:,1]-dv[1]*e[:,0]
                ok=np.abs(den)>1e-9
                tt=(p0[:,0]*e[:,1]-p0[:,1]*e[:,0])/np.where(ok,den,1)
                ss=(p0[:,0]*dv[1]-p0[:,1]*dv[0])/np.where(ok,den,1)
                hit=ok&(tt>0.02)&(ss>=0)&(ss<=1)
                if hit.any(): r[k]=tt[hit].min()
        r=r-IN
        r[(r<RMIN)|(r>RMAX+0.03)]=np.nan
        rings.append(r); frames.append((c,u,v))
    R=np.array(rings)
    have=~np.isnan(R)
    print(side,'ring/angle hits',round(have.mean(),2))
    # fill gaps: circular interpolation per ring, rings with too few hits take neighbours
    for i in range(len(R)):
        if have[i].sum()>=3:
            k=np.where(have[i])[0]; kk=np.concatenate([k-NSEG,k,k+NSEG]); rr=np.tile(R[i,k],3)
            R[i]=np.interp(np.arange(NSEG),kk,rr)
    good=have.sum(1)>=3
    for j in range(NSEG): R[:,j]=np.interp(np.arange(len(R)),np.where(good)[0],R[good,j])
    R=np.clip(R,RMIN,RMAX)
    # smooth: min-filter-ish (stay inside) then average along/around
    for it in range(3):
        R=np.minimum(R,(np.roll(R,1,1)+np.roll(R,-1,1)+R)/3+0.004)
        Ra=R.copy(); Ra[1:-1]=(R[:-2]+R[1:-1]+R[2:])/3; R=np.minimum(Ra,R+0.002)
    V=[];UV=[]
    for i,(c,u,v) in enumerate(frames):
        for k in range(NSEG+1):
            a=2*np.pi*k/NSEG; kk=k%NSEG
            V.append(c+R[i,kk]*(np.cos(a)*u+np.sin(a)*v))
            UV.append((k/NSEG*2*np.pi*0.055/0.035, sv[i]/0.035))
    V=np.array(V); UV=np.array(UV); nr=len(frames); M=NSEG+1
    I=[]
    for i in range(nr-1):
        for k in range(NSEG):
            a=i*M+k; b_=a+1; c_=a+M; d_=c_+1
            I+= [(a,c_,b_),(b_,c_,d_)]
    I=np.array(I)
    # orientation: outward normals
    fn=np.cross(V[I[:,1]]-V[I[:,0]],V[I[:,2]]-V[I[:,0]]); cen=np.array([frames[i//M][0] for i in I[:,0]])
    if (np.einsum('ij,ij->i',fn,V[I[:,0]]-cen)<0).mean()>0.5: I=I[:,[0,2,1]]
    # end caps (fans)
    Vl=list(V); UVl=list(UV); Il=list(I)
    for i,flip in ((0,True),(nr-1,False)):
        c=frames[i][0]; ci=len(Vl); Vl.append(c); UVl.append((0.5,sv[i]/0.035))
        for k in range(NSEG):
            a=i*M+k; t=(ci,a+1,a) if flip else (ci,a,a+1); Il.append(t)
    V=np.array(Vl);UV=np.array(UVl);I=np.array(Il)
    # normals
    N=np.zeros_like(V); fn=np.cross(V[I[:,1]]-V[I[:,0]],V[I[:,2]]-V[I[:,0]])
    for j in range(3): np.add.at(N,I[:,j],fn)
    # seam columns share normals
    for i in range(nr): N[i*M]=N[i*M+NSEG]=N[i*M]+N[i*M+NSEG]
    N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    # weights: k-NN over this arm's vertices
    cand=np.where(armv)[0]; Q=P[cand].astype(np.float32)
    W=np.zeros((len(V),NJ))
    for i in range(0,len(V),200):
        dd=np.sqrt(((V[i:i+200,None,:].astype(np.float32)-Q[None])**2).sum(-1))
        kk=np.argsort(dd,1)[:,:12]; dk=np.take_along_axis(dd,kk,1); w=1/np.maximum(dk,0.004)**2; w/=w.sum(1,keepdims=True)
        W[i:i+200]=np.einsum('nk,nkj->nj',w,Wd[cand][kk])
    # smooth around each ring and along (keeps the sleeve a smooth tube)
    ringW=W[:nr*M].reshape(nr,M,NJ)
    for it in range(int(os.environ.get('WSM','4'))):
        ringW=0.5*ringW+0.25*(np.roll(ringW,1,1)+np.roll(ringW,-1,1))
        ringW[:,NSEG]=ringW[:,0]
        rw=ringW.copy(); rw[1:-1]=0.5*ringW[1:-1]+0.25*(ringW[:-2]+ringW[2:]); ringW=rw
    W[:nr*M]=ringW.reshape(-1,NJ); W[nr*M]=ringW[0].mean(0); W[nr*M+1]=ringW[-1].mean(0)
    allV.append(V);allI.append(I+base);allUV.append(UV);allW.append(W);allN.append(N);base+=len(V)
    np.save(f'sleeve_R_{side}.npy',R)
V=np.concatenate(allV);I=np.concatenate(allI);UV=np.concatenate(allUV);W=np.concatenate(allW);N=np.concatenate(allN)
top=np.argsort(-W,1)[:,:8]; tw=np.take_along_axis(W,top,1); tw[tw<1e-4]=0; tw/=tw.sum(1,keepdims=True); top[tw==0]=0
# mail texture (tiling): dark iron rings on a near-black padded backing, his chain colour (~0.35 grey) on the highlights
S_=256; img=np.zeros((S_,S_,3),np.float32); yy,xx=np.mgrid[0:S_,0:S_]
nr_=8; cell=S_/nr_
for oy in range(-1,nr_+1):
    for ox in range(-1,nr_+1):
        cx=(ox+0.5*(oy%2))*cell; cy=oy*cell
        for dx in (-S_,0,S_):
            for dy in (-S_,0,S_):
                d=np.sqrt((xx-cx-dx)**2+(yy-cy-dy)**2); ring=np.exp(-((d-cell*0.42)/(cell*0.11))**2)
                lit=0.55+0.45*np.clip(((xx-cx-dx)*-0.6+(yy-cy-dy)*-0.8)/(cell*0.5),-1,1)
                img=np.maximum(img,(ring*lit)[...,None]*np.array([1,1,1.0]))
base_c=np.array([0.075,0.07,0.065]); hi=np.array([0.36,0.36,0.35])
col=base_c+(hi-base_c)*img
noise=cv2.GaussianBlur(np.random.default_rng(3).random((S_,S_)).astype(np.float32),(0,0),6); noise=(noise-noise.mean())/noise.std()
col*=(1+0.06*noise)[...,None]
png=cv2.imencode('.png',np.clip(col[...,::-1]*255,0,255).astype(np.uint8))[1].tobytes()
cv2.imwrite('sleeve_tex.png',np.clip(col[...,::-1]*255,0,255).astype(np.uint8))
def add_raw(data):
    global b
    while len(b)%4: b+=b'\0'
    o=len(b); b+=data; js['bufferViews'].append({'buffer':0,'byteOffset':o,'byteLength':len(data)}); return len(js['bufferViews'])-1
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
js['images'].append({'bufferView':add_raw(png),'mimeType':'image/png','name':'gideon_sleeve'})
js.setdefault('samplers',[]).append({'magFilter':9729,'minFilter':9987,'wrapS':10497,'wrapT':10497})
js['textures'].append({'sampler':len(js['samplers'])-1,'source':len(js['images'])-1})
js['materials'].append({'name':'gideon_sleeve','doubleSided':True,'pbrMetallicRoughness':{'baseColorTexture':{'index':len(js['textures'])-1},'metallicFactor':0.3,'roughnessFactor':0.75}})
attr={'POSITION':add(b2g(V),5126,'VEC3',minmax=True),'NORMAL':add(b2g(N),5126,'VEC3'),'TEXCOORD_0':add(UV,5126,'VEC2'),
      'JOINTS_0':add(top[:,:4],5121,'VEC4'),'JOINTS_1':add(top[:,4:],5121,'VEC4'),'WEIGHTS_0':add(tw[:,:4],5126,'VEC4'),'WEIGHTS_1':add(tw[:,4:],5126,'VEC4')}
js['meshes'][0]['primitives'].append({'attributes':attr,'indices':add(I.ravel().astype(np.uint16),5123,'SCALAR',target=34963),'material':len(js['materials'])-1,'mode':4})
write(out,js,b); print('WROTE',out,'sleeve verts',len(V),'tris',len(I))

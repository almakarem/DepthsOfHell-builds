# strut_lucia.py <parts.npz> <dump dir> <out.json> [viz dir] [pose glob]: Abbess strut gate (Lucia's) (after Aria's strut_gate.py,
# thin mode, for feathered wings, hair and robe). At the game camera's pitch (38 deg down, orthographic) from yaw 0,
# +-45, +-70, +-90, each dumped pose: her whole silhouette at 0.5 cm a pixel; what an opening with a THIN (8 cm) disc
# removes is the thin stuff that stands out of her mass. Every connected thin run that holds pixels of a part
# (wing / hair / robe) is a strut: how far it reaches off her mass (distance from the opened silhouette). Gate: no strut longer than LMAX (0.25 m).
import sys, os, json, math, glob, fnmatch
import numpy as np, cv2
A=sys.argv[1:]; Pz=np.load(A[0]); DD=A[1]; OUT=A[2]; VIZ=A[3] if len(A)>3 and A[3]!="-" else None; PAT=A[4] if len(A)>4 else "*"
T=Pz["T"]; cls=Pz["cls"]
THIN=float(os.environ.get("THIN",0.08)); PX=0.005; LMAX=float(os.environ.get("LMAX",0.25)); PITCH=38.0
YAWS=[0,45,-45,70,-70,90,-90]; NAMES={1:"veil",2:"scapular",3:"habit"}
tcls=np.array([np.bincount(cls[t],minlength=4).argmax() for t in T])
def basis(yaw):
    y,p=math.radians(yaw),math.radians(PITCH)
    d=np.array([-math.sin(y)*math.cos(p), math.cos(y)*math.cos(p), -math.sin(p)])
    u=np.cross(d,[0,0,1.0]); u/=np.linalg.norm(u); v=np.cross(u,d); return d,u,v
k_=int(round(THIN/PX))|1; KER=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k_,k_))
files=sorted(f for f in glob.glob(os.path.join(DD,"*.npy")) if fnmatch.fnmatch(os.path.basename(f),PAT))
res={}
for f in files:
    pose=os.path.basename(f)[:-4]; C=np.load(f).astype(float)
    for yaw in YAWS:
        d,u,v=basis(yaw); Q=np.stack([C@u,-(C@v)],1); lo=Q.min(0)-0.1; hi=Q.max(0)+0.1
        shape=(int((hi[1]-lo[1])/PX)+1,int((hi[0]-lo[0])/PX)+1)
        q=np.round((Q-lo)/PX).astype(np.int32)
        pm={}
        for c_ in (0,1,2,3):
            m=np.zeros(shape,np.uint8)
            for t in q[T[tcls==c_]]: cv2.fillConvexPoly(m,t,1)
            pm[c_]=m
        sil=pm[0]|pm[1]|pm[2]|pm[3]
        op=cv2.morphologyEx(sil,cv2.MORPH_OPEN,KER); thin=(sil&(1-op)).astype(np.uint8)
        # how far each pixel lies off her mass (the opened silhouette)
        off=cv2.distanceTransform((1-op).astype(np.uint8),cv2.DIST_L2,5)*PX
        n,lab=cv2.connectedComponents(thin,connectivity=8)
        if n<2: continue
        for c_ in (1,2,3):
            ks=np.unique(lab[(thin>0)&(pm[c_]>0)]); ks=ks[ks>0]
            best=(0.0,None)
            for k in ks:
                ys,xs=np.nonzero(lab==k)
                if len(xs)<4: continue
                # the part's own share of that run decides whose it is
                if (pm[c_][ys,xs]>0).mean()<0.5: continue
                pts=np.stack([xs,ys],1).astype(float); cc=pts-pts.mean(0)
                L=float(off[ys,xs].max())
                if L>best[0]: best=(L,k)
            key="%s|yaw%+d"%(NAMES[c_],yaw); r=res.setdefault(key,{"max_len":0.0,"over":[]})
            if best[0]>LMAX: r["over"].append([pose,round(best[0],3)])
            if best[0]>r["max_len"]:
                r.update(max_len=round(best[0],3),pose=pose)
                if VIZ:
                    im=np.zeros(shape+(3,),np.uint8); im[sil>0]=(70,70,70); im[thin>0]=(0,200,255); im[lab==best[1]]=(0,0,255)
                    cv2.imwrite(os.path.join(VIZ,"strut_%s_yaw%+d.png"%(NAMES[c_],yaw)),im)
    print("done",pose,flush=True)
fails=0
for k in sorted(res):
    r=res[k]; fails+=len(r["over"])
    print("STRUT %-14s max %.3f m (%s) poses over %.2f: %d %s"%(k,r["max_len"],r.get("pose"),LMAX,len(r["over"]),r["over"][:4]))
print("STRUT_FAILS",fails)
json.dump(res,open(OUT,"w"),indent=1)
